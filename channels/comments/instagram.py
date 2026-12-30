"""Instagram comment replies for Mahanavi Spirituals (owner, 2026-12-30).

Simple devotional comments get a short Telugu reply, abuse and link spam are hidden
(never deleted), and everything else gets a reply written from the video's caption (writer.py). Logs are public:
only counts are printed, never a name or a comment.

    python -m channels.comments.instagram preview   # Telegram only, changes nothing
    python -m channels.comments.instagram live      # replies and hides
"""
from __future__ import annotations

import base64
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
import urllib.request
import zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path

from channels.comments import nakshatra, rashi, writer
from channels.engine import meta

STATE = Path(os.environ.get("COMMENT_STATE", "out/comments/state.json"))
MAX_REPLIES = 60  # per run; the rest go in the next run, ten minutes later
GAP = 3  # seconds between replies, so a burst does not look like a bot flood
HOURS = 48
DAYS = 7  # Instagram looks this far back, so a late run never loses a comment

REPLIES = {  # short and plain, the way a person types (the owner, 30 Dec)
    "rama": ["జై శ్రీరామ్ 🙏"],
    "shiva": ["ఓం నమః శివాయ 🙏"],
    "govinda": ["గోవిందా గోవింద 🙏"],
    "krishna": ["హరే కృష్ణ 🙏"],
    "hanuman": ["జై హనుమాన్ 🙏"],
    "amma": ["ఓం శ్రీ మాత్రే నమః 🙏"],
    "ganesha": ["జై గణేశ 🙏"],
    "surya": ["ఓం సూర్యాయ నమః 🙏"],
    "thanks": ["థాంక్స్ అండి 🙏", "ధన్యవాదాలు అండి 🙏"],
    "namaste": ["🙏", "🙏🙏"],
}
# A reply goes out only when EVERY word of the comment is in this list.
WORDS = {
    "rama": "ram rama raam siya sriram srirama shriram రామ్ రామ శ్రీరామ్ శ్రీరామ జైశ్రీరామ్",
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


# One short line that keeps the talk going, and two hashtags (the owner, 30 Dec). Follow or subscribe only,
# never a like, share or comment ask.
TAGS = {"rama": "#జైశ్రీరామ్", "shiva": "#హరహరమహాదేవ", "govinda": "#గోవిందా", "krishna": "#హరేకృష్ణ",
        "hanuman": "#జైహనుమాన్", "amma": "#అమ్మవారు", "ganesha": "#గణపతి", "surya": "#సూర్యభగవాన్",
        "nakshatra": "#నక్షత్రం", "rashi": "#రాశులు"}


def final(c: dict, kind: str, special: str, topic: str, written: str, care: bool, youtube: bool = False) -> str:
    """The text to post: a fixed rule's answer, or the written one. No follow line under someone in distress."""
    if written:
        return written if care else dressed(written, "general", youtube)
    return dressed(special, topic, youtube) if special else answer(c["id"], kind, youtube)


def dressed(base: str, kind: str, youtube: bool = False) -> str:
    if kind == "nakshatra":
        line = "మీ ఇంట్లో వాళ్ళ నక్షత్రం ఏంటి? 😊"
    else:
        line = f"ఇలాంటి కథల కోసం {'సబ్‌స్క్రైబ్ చేయండి' if youtube else 'ఫాలో అవ్వండి'} 😊"
    tags = " ".join(t for t in (TAGS.get(kind), "#MahanaviSpirituals") if t)
    return f"{base}\n{line}\n{tags}"


def answer(comment_id: str, kind: str, youtube: bool = False) -> str:
    rows = REPLIES[kind]
    return dressed(rows[zlib.crc32(comment_id.encode()) % len(rows)], kind, youtube)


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
    for media in pages(f"{ig_id}/media", posting, get, 4, limit=50, fields="id,permalink,caption,comments_count"):
        if not media.get("comments_count"):
            continue
        for c in pages(f"{media['id']}/comments", posting, get, 20, limit=50, fields=fields):
            replied = any((r.get("username") or "").lower() == me for r in (c.get("replies") or {}).get("data", []))
            if c.get("hidden") or replied or (c.get("username") or "").lower() == me or when(c["timestamp"]) < since:
                continue
            out.append({**c, "link": media.get("permalink", ""), "caption": media.get("caption") or ""})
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
            time.sleep(GAP)  # Telegram refuses a burst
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
    lines, counts = [], {"reply": 0, "hide": 0, "skip": 0, "failed": 0}
    for c in found:
        action, kind = classify(c.get("text", ""))
        special = nakshatra.reply(c.get("text", "")) if any(v in c["link"] for v in nakshatra.VIDEOS) else ""
        topic = "nakshatra"
        if not special and rashi.ours(c["link"], c.get("caption", "")):
            special, topic = rashi.reply(c.get("text", "")), "rashi"
        if special and action != "hide":
            action = "reply"
        who = f"@{c.get('username', '?')}: {c.get('text', '')[:300]}"
        if action in ("reply", "owner") and counts["reply"] >= MAX_REPLIES:
            continue  # next run
        written, care = "", False
        if action == "owner":
            action, written = writer.write(c.get("text", ""), c.get("caption", ""))
            if action == "later":
                counts["failed"] += 1
                continue  # tried again in the next run
            care, action = action == "care", "reply" if action == "care" else action
        try:
            if live and action == "reply":
                meta.call("POST", f"{meta.GRAPH}/{c['id']}/replies", posting,
                          {"message": final(c, kind, special, topic, written, care)})
                time.sleep(GAP)
            elif live and action == "hide":
                meta.call("POST", f"{meta.GRAPH}/{c['id']}", posting, {"hide": "true"})
        except meta.MetaError as err:
            counts["failed"] += 1
            print(f"one {action} failed: {err}")
            continue
        counts[action] += 1
        done.add(c["id"])
        if action == "hide":
            lines.append(f"🚫 {'Hidden' if live else 'Would hide'}\n{who}")
        elif action == "reply":  # the owner reads every one on Telegram
            head = "✅ Instagram reply posted" if live else "💬"
            lines.append(f"{head}\n{who}\n↳ {final(c, kind, special, topic, written, care)}\n{c['link']}")
    if not live:
        lines.insert(0, f"SAMPLE (ఏమీ post కాలేదు): {len(found)} comments, reply {counts['reply']}, "
                        f"skip {counts['skip']}, hide {counts['hide']}")
    send(lines)
    print(f"comments waiting: {len(found)} | " + " | ".join(f"{k} {v}" for k, v in counts.items()))
    if live:
        state["done"] = sorted(done)[-3000:]
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state))


def seal(rows: list) -> str:
    """The rows encrypted to REPLY_CERT: the log is public, so no name or text may go in it as it is."""
    with tempfile.NamedTemporaryFile("wb") as cert:
        cert.write(base64.b64decode(os.environ["REPLY_CERT"]))
        cert.flush()
        sealed = subprocess.run(["openssl", "cms", "-encrypt", "-binary", "-aes-256-cbc", "-outform", "DER", cert.name],
                                input=json.dumps(rows).encode(), capture_output=True, check=True).stdout
    return base64.b64encode(sealed).decode()


def history(token: str) -> list[dict]:
    """Every comment on the last 200 posts with the replies under it."""
    where = meta.targets(token)
    posting, ig_id = where["token"], where["instagram"]
    me = (meta.get(ig_id, posting, fields="username").get("username") or "").lower()
    fields = "id,text,username,timestamp,hidden,replies{username,text,timestamp}"
    rows = []
    for media in pages(f"{ig_id}/media", posting, meta.get, 4, limit=50, fields="id,permalink,caption,comments_count"):
        if not media.get("comments_count"):
            continue
        for c in pages(f"{media['id']}/comments", posting, meta.get, 20, limit=50, fields=fields):
            if (c.get("username") or "").lower() == me:
                continue
            rows.append({"user": c.get("username", "?"), "text": c.get("text", ""), "at": c.get("timestamp", ""),
                         "hidden": bool(c.get("hidden")), "link": media.get("permalink", ""),
                         "post": (media.get("caption") or "").split("\n")[0][:80],
                         "replies": [{"mine": (r.get("username") or "").lower() == me, "user": r.get("username", "?"),
                                      "text": r.get("text", "")} for r in (c.get("replies") or {}).get("data", [])]})
    return rows


def everything(token: str) -> None:
    """The history, sealed (the log is public)."""
    rows = history(token)
    print(f"comments read: {len(rows)}")
    sealed = seal(rows)
    for i in range(0, len(sealed), 4000):  # the log drops a very long line
        print("SEALED " + sealed[i:i + 4000])


def told(row: dict) -> str:
    """One comment and what we replied, as the owner reads it."""
    ours = [r["text"].split("\n")[0] for r in row["replies"] if r["mine"]]
    reply = "\n".join(f"↳ {t}" for t in ours) or ("↳ (hidden)" if row["hidden"] else "↳ (reply ఇవ్వలేదు)")
    return f"@{row['user']}: {row['text'][:300]}\n{reply}\n{row['link']}"


def digest(token: str) -> None:
    """All comments and our replies to the owner's Telegram, oldest first."""
    rows = sorted(history(token), key=lambda r: r["at"])
    send([f"📒 Instagram: {len(rows)} comments, పాతవి ముందు"] + [told(r) for r in rows])
    print(f"comments sent to Telegram: {len(rows)}")


def pending(token: str) -> None:
    """Unanswered comments, sealed."""
    where = meta.targets(token)
    since = datetime.now(timezone.utc) - timedelta(hours=HOURS)
    rows = [{k: c.get(k, "") for k in ("id", "username", "text", "link")}
            for c in waiting(where["instagram"], where["token"], since)]
    print(f"comments waiting: {len(rows)}")
    sealed = seal(rows)
    for i in range(0, len(sealed), 4000):  # the log drops a very long line
        print("SEALED " + sealed[i:i + 4000])


def reply_to(token: str) -> None:
    """Send the replies the owner approved: REPLIES_JSON is {comment id: text}."""
    posting = meta.targets(token)["token"]
    sent = failed = 0
    for comment_id, text in json.loads(os.environ["REPLIES_JSON"]).items():
        try:
            if not comment_id.isdigit():
                raise meta.MetaError("not a comment id")
            meta.call("POST", f"{meta.GRAPH}/{comment_id}/replies", posting, {"message": text})
            sent += 1
            time.sleep(GAP)
        except meta.MetaError as err:
            failed += 1
            print(f"one reply failed: {err}")
    print(f"approved replies: sent {sent}, failed {failed}")


def comment_on(token: str) -> None:
    """A comment of our own on a post, for the owner to pin, and corrections under a viewer's comment.
    REPLIES_JSON is [{"post": shortcode, "text": ...}], with "under": username and "has": words for a reply."""
    where = meta.targets(token)
    posting, ig_id = where["token"], where["instagram"]
    media = {m.get("permalink", "").rstrip("/").split("/")[-1]: m["id"]
             for m in pages(f"{ig_id}/media", posting, meta.get, 4, limit=50, fields="id,permalink")}
    sent = failed = 0
    for row in json.loads(os.environ["REPLIES_JSON"]):
        try:
            if row["post"] not in media:
                raise meta.MetaError("no such post")
            target = f"{media[row['post']]}/comments"
            if row.get("under"):
                found = [c for c in pages(target, posting, meta.get, 20, limit=50, fields="id,text,username")
                         if c.get("username") == row["under"] and row["has"] in c.get("text", "")]
                if not found:
                    raise meta.MetaError("no such comment")
                target = f"{found[0]['id']}/replies"
            meta.call("POST", f"{meta.GRAPH}/{target}", posting, {"message": row["text"]})
            sent += 1
            time.sleep(GAP)
        except meta.MetaError as err:
            failed += 1
            print(f"one comment failed: {err}")
    print(f"own comments: sent {sent}, failed {failed}")


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    token = os.environ.get(meta.TOKEN_ENV, "").strip()
    if mode not in ("preview", "live", "pending", "send", "all", "digest", "comment") or not token:
        print("usage: python -m channels.comments.instagram preview|live (needs the Meta key)")
        return 2
    try:
        if mode == "all":
            everything(token)
        elif mode == "digest":
            digest(token)
        elif mode == "pending":
            pending(token)
        elif mode == "comment":
            comment_on(token)
        elif mode == "send":
            reply_to(token)
        else:
            if mode == "live" and os.path.exists(os.path.join(os.path.dirname(__file__), "auto_reply_paused.txt")):
                print("auto reply is paused by the owner, nothing read or sent")
            else:
                run(mode == "live", token)
    except meta.MetaError as err:
        print(f"COMMENTS: FAILED ({err})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
