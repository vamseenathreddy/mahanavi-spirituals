"""YouTube comment replies for Mahanavi Spirituals (owner, 2026-12-30).

Same rules as Instagram (channels/comments/instagram.py). Abuse and link spam are held for
review, never deleted. A reply costs 50 quota units out of the day's upload budget, so a
run sends at most a few. Logs are public: only counts are printed.

    python -m channels.comments.youtube preview|live
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.auth.exceptions import GoogleAuthError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

from channels.comments import nakshatra, rashi
from channels.comments.instagram import HOURS, answer, classify, dressed, send
from channels.engine import meta

STATE = Path("out/comments/youtube_state.json")
TOKEN_FILE = os.environ.get("MAHANAVI_YOUTUBE_TOKEN_FILE", "data/youtube_token.json")
MAX_REPLIES = 5  # per run


def service():
    creds = Credentials.from_authorized_user_file(TOKEN_FILE)
    if not creds.valid and creds.refresh_token:
        creds.refresh(Request())
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def waiting(yt, me: str, since: datetime) -> list[dict]:
    """Comments by other people, newer than since, that the channel has not answered."""
    rows = yt.commentThreads().list(part="snippet,replies", allThreadsRelatedToChannelId=me,
                                    order="time", maxResults=100, textFormat="plainText").execute()
    out = []
    stamps = [t["snippet"]["topLevelComment"]["snippet"]["publishedAt"] for t in rows.get("items", [])]
    print(f"threads read: {len(stamps)} | newer than the window: "
          f"{sum(datetime.fromisoformat(x.replace('Z', '+00:00')) >= since for x in stamps)}")
    others = []
    for t in rows.get("items", []):
        top = t["snippet"]["topLevelComment"]
        s = top["snippet"]
        replies = (t.get("replies") or {}).get("comments", [])
        mine = lambda x: (x.get("authorChannelId") or {}).get("value") == me
        if not mine(s):
            others.append(t)
        written = datetime.fromisoformat(s["publishedAt"].replace("Z", "+00:00"))
        if mine(s) or any(mine(r["snippet"]) for r in replies) or written < since:
            continue
        out.append({"id": top["id"], "text": s.get("textDisplay", ""), "who": s.get("authorDisplayName", "?"),
                    "link": f"https://youtube.com/watch?v={s.get('videoId', '')}&lc={top['id']}"})
    print(f"by other people: {len(others)} | of those waiting for a reply: {len(out)}")
    return out


def run(live: bool) -> None:
    yt = service()
    me = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    state = json.loads(STATE.read_text()) if STATE.exists() else {}
    since = datetime.now(timezone.utc) - timedelta(hours=HOURS)
    if live:
        state.setdefault("start", since.isoformat())
        since = max(since, datetime.fromisoformat(state["start"]))
    done = set(state.get("done", []))
    found = [c for c in waiting(yt, me, since) if c["id"] not in done]
    lines, counts = [], {"reply": 0, "hide": 0, "owner": 0, "failed": 0}
    for c in found:
        action, kind = classify(c["text"])
        special = nakshatra.reply(c["text"]) if any(v in c["link"] for v in nakshatra.VIDEOS) else ""
        topic = "nakshatra"
        if not special and rashi.ours(c["link"], ""):
            special, topic = rashi.reply(c["text"]), "rashi"
        if special and action != "hide":
            action = "reply"
        who = f"YouTube {c['who']}: {c['text'][:300]}"
        if action == "reply" and counts["reply"] >= MAX_REPLIES:
            continue  # next run
        try:
            if live and action == "reply":
                yt.comments().insert(part="snippet", body={"snippet": {
                    "parentId": c["id"], "textOriginal": (dressed(special, topic, True) if special else answer(c["id"], kind, True))}}).execute()
            elif live and action == "hide":
                yt.comments().setModerationStatus(id=c["id"], moderationStatus="heldForReview").execute()
        except HttpError as err:
            counts["failed"] += 1
            print(f"one {action} failed: HTTP {err.resp.status}")
            continue
        counts[action] += 1
        done.add(c["id"])
        if action == "owner":
            lines.append(f"❓ మీ reply కావాలి\n{who}\n{c['link']}")
        elif action == "hide":
            lines.append(f"🚫 {'Held' if live else 'Would hold'}\n{who}")
        elif not live:
            lines.append(f"💬 {who}\n↳ {dressed(special, topic, True) if special else answer(c['id'], kind, True)}")
    if not live:
        lines.insert(0, f"YouTube SAMPLE: {len(found)} comments, reply {counts['reply']}, "
                        f"మీకు {counts['owner']}, hide {counts['hide']}")
    send(lines)
    print(f"comments waiting: {len(found)} | " + " | ".join(f"{k} {v}" for k, v in counts.items()))
    if live:
        state["done"] = sorted(done)[-3000:]
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state))


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode not in ("preview", "live"):
        print("usage: python -m channels.comments.youtube preview|live")
        return 2
    try:
        run(mode == "live")
    except HttpError as err:
        print(f"YOUTUBE COMMENTS: FAILED (HTTP {err.resp.status})")
        return 1
    except (GoogleAuthError, OSError, ValueError, meta.MetaError) as err:
        print(f"YOUTUBE COMMENTS: FAILED ({type(err).__name__})")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
