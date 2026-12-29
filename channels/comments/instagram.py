"""Instagram comment replies for Mahanavi Spirituals (owner, 2026-12-30).

Simple devotional comments get a short Telugu reply, abuse and link spam are hidden
(never deleted), and everything else goes to the owner on Telegram. Logs are public:
only counts are printed, never a name or a comment.

    python -m channels.comments.instagram preview   # Telegram only, changes nothing
    python -m channels.comments.instagram live      # replies and hides
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path

from channels.engine import meta

STATE = Path(os.environ.get("COMMENT_STATE", "out/comments/state.json"))
MAX_REPLIES = 60  # per run; the rest go in the next run, ten minutes later
GAP = 3  # seconds between replies, so a burst does not look like a bot flood
HOURS = 48
DAYS = 7  # Instagram looks this far back, so a late run never loses a comment

REPLIES = {
    "rama": ["జై శ్రీరామ్ 🙏", "జై శ్రీరామ్! శ్రీరాముని ఆశీస్సులు మీకు ఉండాలి 🙏", "శ్రీరామ జయరామ జయజయ రామ 🙏"],
    "shiva": ["ఓం నమః శివాయ 🙏", "హర హర మహాదేవ! శివయ్య దీవెనలు మీకు ఉండాలి 🙏"],
    "govinda": ["గోవిందా గోవిందా 🙏", "ఓం నమో వేంకటేశాయ 🙏"],
    "krishna": ["హరే కృష్ణ 🙏", "కృష్ణం వందే జగద్గురుం 🙏"],
    "hanuman": ["జై హనుమాన్ 🙏"],
    "amma": ["ఓం శ్రీ మాత్రే నమః 🙏"],
    "ganesha": ["ఓం గం గణపతయే నమః 🙏"],
    "surya": ["ఓం సూర్యాయ నమః 🙏"],
    "thanks": ["ధన్యవాదాలు 🙏 మీకు శుభం కలగాలి", "మీ ఆదరణకు ధన్యవాదాలు 🙏", "ధన్యవాదాలండి 🌸"],
    "namaste": ["🙏🌸", "శుభమస్తు 🙏", "సర్వేజనా సుఖినోభవంతు 🙏"],
}
# A reply goes out only when EVERY word of the comment is in this list.
WORDS = {
    "rama": "ram rama raam sriram srirama shriram రామ్ రామ శ్రీరామ్ శ్రీరామ జైశ్రీరామ్",
    "shiva": "shiva siva sivaya shivaya namah namaha mahadev mahadeva శివ శివాయ శివయ్య నమః నమశ్శివాయ మహాదేవ",
    "govinda": "govinda govinda venkatesaya venkateswara గోవిందా గోవింద వేంకటేశాయ వెంకటేశ్వర",
    "krishna": "krishna krisna radhe కృష్ణ కృష్ణా రాధే",
    "hanuman": "hanuman anjaneya హనుమాన్ ఆంజనేయ",
    "amma": "matre matha durga lakshmi ammavaru మాత్రే మాత దుర్గా లక్ష్మి అమ్మవారు",
    "ganesha": "ganesha ganapati ganapathaye గణేశ గణపతి గణపతయే",
    "surya": "surya suryaya suryanarayana సూర్య సూర్యాయ",
    "thanks": "thanks thank tq ty nice super good great excellent beautiful wonderful awesome "
              "ధన్యవాదాలు సూపర్ చాలా బాగుంది బాగా చెప్పారు అద్భుతం మంచి",
}
FILLER = set("om jai jay sri sree shri shree hare hara namo you u so very mam madam sir anna akka andi garu "
             "video info information ఓం జై శ్రీ హరే హర నమో నమ అండి గారు వీడియో".split())
ABUSE = ("fuck", "bitch", "bastard", "asshole", "porn", "sex video", "lanja", "lanjha", "dengu", "modda",
         "puku", "gudda", "లంజ", "దెంగ", "మొడ్డ", "పూకు", "http://", "https://", "wa.me", "t.me/",
         "earn money", "loan available", "dm for promotion")


def classify(text: str) -> tuple[str, str]:
    """('reply', kind), ('hide', '') or ('owner', '')."""
    low = text.lower()
    if any(w in low for w in ABUSE):
        return "hide", ""
    if "?" in low or re.search(r"\d", low):
        return "owner", ""
    words = [w for w in re.split(r"[^a-z\u0c00-\u0c7f]+", low.replace("\u200c", "")) if w]
    if not words:
        if "🙏" in text or any(c in text for c in "🌸🌺❤💐🕉🚩👏"):
            return "reply", "namaste"
        return "owner", ""
    if len(words) > 10:
        return "owner", ""
    known = {w: kind for kind, row in WORDS.items() for w in row.split()}
    if any(w not in known and w not in FILLER for w in words):
        return "owner", ""
    kinds = [known[w] for w in words if w in known]
    deity = next((k for k in kinds if k != "thanks"), "")
    if deity:
        return "reply", deity
    return "reply", "thanks" if kinds else "namaste"


def answer(comment_id: str, kind: str) -> str:
    rows = REPLIES[kind]
    return rows[zlib.crc32(comment_id.encode()) % len(rows)]


def when(stamp: str) -> datetime:
    return datetime.strptime(stamp, "%Y-%m-%dT%H:%M:%S%z")


def pages(path: str, posting: str, get, most: int, **params):
    """Every row of a listing, following its cursor for at most `most` pages."""
    for _ in range(most):
        page = get(path, posting, **params)
        yield from page.get("data") or []
        paging = page.get("paging") or {}
        after = (paging.get("cursors") or {}).get("after")
        if not (after and paging.get("next")):
            return
        params["after"] = after


def waiting(ig_id: str, posting: str, since: datetime, get=meta.get) -> list[dict]:
    """Comments by other people, newer than since, that we have not answered."""
    me = (get(ig_id, posting, fields="username").get("username") or "").lower()
    out = []
    fields = "id,text,username,timestamp,hidden,replies{username}"
    for media in pages(f"{ig_id}/media", posting, get, 4, limit=50, fields="id,permalink,comments_count"):
        if not media.get("comments_count"):
            continue
        for c in pages(f"{media['id']}/comments", posting, get, 20, limit=50, fields=fields):
            replied = any((r.get("username") or "").lower() == me for r in (c.get("replies") or {}).get("data", []))
            if c.get("hidden") or replied or (c.get("username") or "").lower() == me or when(c["timestamp"]) < since:
                continue
            out.append({**c, "link": media.get("permalink", "")})
    return sorted(out, key=lambda c: when(c["timestamp"]))  # oldest first


def telegram(text: str) -> None:
    token, chat = os.environ.get("TELEGRAM_BOT_TOKEN"), os.environ.get("TELEGRAM_CHAT_ID")
    if not (token and chat):
        raise meta.MetaError("Telegram is not set up")
    body = urllib.parse.urlencode({"chat_id": chat, "text": text[:4000], "disable_web_page_preview": "true"}).encode()
    try:
        urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=body, timeout=30).read()
    except OSError:
        raise meta.MetaError("Telegram did not accept the message") from None


def send(lines: list[str]) -> None:
    block = ""
    for line in lines:
        if len(block) + len(line) > 3500 and block:
            telegram(block)
            block = ""
        block += line + "\n\n"
    if block:
        telegram(block)


def run(live: bool, token: str) -> None:
    where = meta.targets(token)
    posting, ig_id = where["token"], where["instagram"]
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    now = datetime.now(timezone.utc)
    since = now - timedelta(days=DAYS)
    if live:  # from two days before the first live run onwards
        state.setdefault("start", (now - timedelta(hours=HOURS)).isoformat())
        since = max(since, datetime.fromisoformat(state["start"]))
    done = set(state.get("done", []))
    found = [c for c in waiting(ig_id, posting, since) if c["id"] not in done]
    lines, counts = [], {"reply": 0, "hide": 0, "owner": 0, "failed": 0}
    for c in found:
        action, kind = classify(c.get("text", ""))
        who = f"@{c.get('username', '?')}: {c.get('text', '')[:300]}"
        if action == "reply" and counts["reply"] >= MAX_REPLIES:
            continue  # next run
        try:
            if live and action == "reply":
                meta.call("POST", f"{meta.GRAPH}/{c['id']}/replies", posting, {"message": answer(c["id"], kind)})
                time.sleep(GAP)
            elif live and action == "hide":
                meta.call("POST", f"{meta.GRAPH}/{c['id']}", posting, {"hide": "true"})
        except meta.MetaError as err:
            counts["failed"] += 1
            print(f"one {action} failed: {err}")
            continue
        counts[action] += 1
        done.add(c["id"])
        if action == "owner":
            lines.append(f"❓ మీ reply కావాలి\n{who}\n{c['link']}")
        elif action == "hide":
            lines.append(f"🚫 {'Hidden' if live else 'Would hide'}\n{who}")
        elif not live:
            lines.append(f"💬 {who}\n↳ {answer(c['id'], kind)}")
    if not live:
        lines.insert(0, f"SAMPLE (ఏమీ post కాలేదు): {len(found)} comments, reply {counts['reply']}, "
                        f"మీకు {counts['owner']}, hide {counts['hide']}")
    send(lines)
    print(f"comments waiting: {len(found)} | " + " | ".join(f"{k} {v}" for k, v in counts.items()))
    if live:
        state["done"] = sorted(done)[-3000:]
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state))


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    token = os.environ.get(meta.TOKEN_ENV, "").strip()
    if mode not in ("preview", "live") or not token:
        print("usage: python -m channels.comments.instagram preview|live (needs the Meta key)")
        return 2
    try:
        run(mode == "live", token)
    except meta.MetaError as err:
        print(f"COMMENTS: FAILED ({err})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
