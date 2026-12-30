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

from channels.comments import nakshatra, rashi, writer
from channels.comments.instagram import HOURS, classify, final, send, told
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


def digest() -> None:
    """The channel's latest 200 comment threads and our replies, to the owner's Telegram, oldest first."""
    yt = service()
    me = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    threads, page = [], None
    for _ in range(2):
        got = yt.commentThreads().list(part="snippet,replies", allThreadsRelatedToChannelId=me, order="time",
                                       maxResults=100, textFormat="plainText", pageToken=page).execute()
        threads += got.get("items", [])
        page = got.get("nextPageToken")
        if not page:
            break
    mine = lambda x: (x.get("authorChannelId") or {}).get("value") == me
    rows = []
    for t in threads:
        s = t["snippet"]["topLevelComment"]["snippet"]
        if mine(s):
            continue
        ours = [r["snippet"].get("textDisplay", "") for r in (t.get("replies") or {}).get("comments", [])
                if mine(r["snippet"])]
        rows.append({"user": s.get("authorDisplayName", "?").lstrip("@"), "text": s.get("textDisplay", ""),
                     "at": s["publishedAt"], "hidden": False,
                     "link": f"https://youtube.com/watch?v={s.get('videoId', '')}&lc={t['snippet']['topLevelComment']['id']}",
                     "replies": [{"mine": True, "text": x} for x in ours]})
    rows.sort(key=lambda r: r["at"])
    send([f"📒 YouTube: {len(rows)} comments, పాతవి ముందు"] + [told(r) for r in rows])
    print(f"comments sent to Telegram: {len(rows)}")


def caption(yt, link: str) -> str:
    """The title and description of the video a comment sits under."""
    video = link.partition("v=")[2].partition("&")[0]
    try:
        items = yt.videos().list(part="snippet", id=video).execute().get("items") or []
    except HttpError:
        return ""
    return f"{items[0]['snippet']['title']}\n{items[0]['snippet']['description']}" if items else ""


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
    lines, counts = [], {"reply": 0, "hide": 0, "skip": 0, "failed": 0}
    for c in found:
        action, kind = classify(c["text"])
        special = nakshatra.reply(c["text"]) if any(v in c["link"] for v in nakshatra.VIDEOS) else ""
        topic = "nakshatra"
        if not special and rashi.ours(c["link"], ""):
            special, topic = rashi.reply(c["text"]), "rashi"
        if special and action != "hide":
            action = "reply"
        who = f"YouTube {c['who']}: {c['text'][:300]}"
        if action in ("reply", "owner") and counts["reply"] >= MAX_REPLIES:
            continue  # next run
        written, care = "", False
        if action == "owner":
            action, written = writer.write(c["text"], caption(yt, c["link"]))
            if action == "later":
                counts["failed"] += 1
                continue  # tried again in the next run
            care, action = action == "care", "reply" if action == "care" else action
        try:
            if live and action == "reply":
                yt.comments().insert(part="snippet", body={"snippet": {
                    "parentId": c["id"], "textOriginal": final(c, kind, special, topic, written, care, True)}}).execute()
            elif live and action == "hide":
                yt.comments().setModerationStatus(id=c["id"], moderationStatus="heldForReview").execute()
        except HttpError as err:
            counts["failed"] += 1
            print(f"one {action} failed: HTTP {err.resp.status}")
            continue
        counts[action] += 1
        done.add(c["id"])
        if action == "hide":
            lines.append(f"🚫 {'Held' if live else 'Would hold'}\n{who}")
        elif action == "reply":  # the owner reads every one on Telegram
            head = "✅ YouTube reply posted" if live else "💬"
            lines.append(f"{head}\n{who}\n↳ {final(c, kind, special, topic, written, care, True)}\n{c['link']}")
    if not live:
        lines.insert(0, f"YouTube SAMPLE: {len(found)} comments, reply {counts['reply']}, "
                        f"skip {counts['skip']}, hide {counts['hide']}")
    send(lines)
    print(f"comments waiting: {len(found)} | " + " | ".join(f"{k} {v}" for k, v in counts.items()))
    if live:
        state["done"] = sorted(done)[-3000:]
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(state))


def comment_on() -> None:
    """A top comment of our own for the owner to pin: COMMENT_VIDEO and COMMENT_TEXT."""
    body = {"snippet": {"videoId": os.environ["COMMENT_VIDEO"],
                        "topLevelComment": {"snippet": {"textOriginal": os.environ["COMMENT_TEXT"]}}}}
    service().commentThreads().insert(part="snippet", body=body).execute()
    print("own comment: posted")


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode not in ("preview", "live", "digest", "comment"):
        print("usage: python -m channels.comments.youtube preview|live")
        return 2
    try:
        if mode == "comment":
            comment_on()
        elif mode == "digest":
            digest()
        else:
            if mode == "live" and os.path.exists(os.path.join(os.path.dirname(__file__), "auto_reply_paused.txt")):
                print("auto reply is paused by the owner, nothing read or sent")
            else:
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
