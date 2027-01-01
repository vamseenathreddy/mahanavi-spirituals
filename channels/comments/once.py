"""One-time comment replies across every channel, on the owner's ask (1 Jan 2027). Auto replies stay paused:
this runs only by dispatch, lists the unanswered comments (sealed, the log is public) and sends the replies given.

    python -m channels.comments.once pending   # needs REPLY_CERT
    python -m channels.comments.once send      # REPLIES_JSON {key: text}
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

from google.auth.exceptions import GoogleAuthError
from googleapiclient.errors import HttpError

from channels.comments import instagram, youtube
from channels.engine import meta

META_KEYS = {"mahanavi": "META_SYSTEM_TOKEN", "jesus": "JWW_META_SYSTEM_TOKEN"}
PAGES = {"mahanavi": "Mahanavi Spirituals", "jesus": "Jesus Worship Waves"}
HIDE = "__hide__"
TOKENS = ["youtube_token.json", "youtube_token_jesus.json", "youtube_token_ramana.json", "youtube_token_mantra_sangam.json",
          "youtube_token_trance_beats.json", "youtube_token_reddy_linux.json", "youtube_token_pulse_boosting.json"]


def since(days: float) -> datetime:
    return datetime.now(timezone.utc) - timedelta(days=days)


def insta(name: str, token: str, days: float) -> list[dict]:
    meta.PAGE_NAME = PAGES[name]
    where = meta.targets(token)
    return [{"key": f"ig|{name}|{c['id']}", "who": c.get("username", "?"), "text": c.get("text", ""),
             "link": c["link"], "post": c.get("caption", "")[:200], "at": c.get("timestamp", "")}
            for c in instagram.waiting(where["instagram"], where["token"], since(days))]


def facebook(name: str, token: str, days: float) -> list[dict]:
    meta.PAGE_NAME = PAGES[name]
    where = meta.targets(token)
    page, posting, out = where["page"], where["token"], []
    fields = "id,message,permalink_url,comments.limit(50){id,message,from,created_time,comments.limit(20){from}}"
    for post in instagram.pages(f"{page}/posts", posting, meta.get, 4, limit=50, fields=fields):
        for c in (post.get("comments") or {}).get("data", []):
            mine = lambda x: (x.get("from") or {}).get("id") == page
            if mine(c) or any(mine(r) for r in (c.get("comments") or {}).get("data", [])):
                continue
            if instagram.when(c["created_time"]) < since(days):
                continue
            out.append({"key": f"fb|{name}|{c['id']}", "who": (c.get("from") or {}).get("name", "?"),
                        "text": c.get("message", ""), "link": post.get("permalink_url", ""),
                        "post": post.get("message", "")[:200], "at": c["created_time"]})
    return out


def tube(file: str, days: float) -> list[dict]:
    youtube.TOKEN_FILE = f"data/{file}"
    yt = youtube.service()
    me = yt.channels().list(part="id,snippet", mine=True).execute()["items"][0]
    out = []
    for c in youtube.waiting(yt, me["id"], since(days)):
        out.append({"key": f"yt|{file}|{c['id']}", "who": c["who"], "text": c["text"], "link": c["link"],
                    "post": youtube.caption(yt, c["link"])[:200], "channel": me["snippet"]["title"]})
    return out


def pending() -> None:
    rows: list[dict] = []
    sources = []
    for name, env in META_KEYS.items():
        token = os.environ.get(env, "").strip()
        if token:
            # Mahanavi Instagram: only the last two days; the owner said to leave the older ones
            sources.append((f"ig {name}", lambda n=name, t=token: insta(n, t, 2 if n == "mahanavi" else 7)))
            sources.append((f"fb {name}", lambda n=name, t=token: facebook(n, t, 3)))
    for i, file in enumerate(TOKENS):
        if Path("data", file).exists():
            sources.append((f"yt {i}", lambda f=file: tube(f, 3)))
    for label, read in sources:
        try:
            got = read()
            rows += got
            print(f"{label}: {len(got)} waiting")
        except meta.MetaError as err:
            print(f"{label}: failed ({err})")
        except HttpError as err:
            print(f"{label}: failed (HTTP {err.resp.status})")
        except (GoogleAuthError, OSError, ValueError, KeyError, IndexError) as err:
            print(f"{label}: failed ({type(err).__name__})")
    sealed = instagram.seal(rows)
    for i in range(0, len(sealed), 4000):
        print("SEALED " + sealed[i:i + 4000])


def send() -> None:
    sent, failed, blocked = {}, 0, set()
    for key, text in json.loads(os.environ["REPLIES_JSON"]).items():
        kind, name, cid = key.split("|", 2)
        if kind in blocked:
            continue
        if text == "__state__":  # Facebook only: is it hidden, may it be hidden; no name or text in the log
            posting = meta.targets(os.environ[META_KEYS[name]].strip())["token"]
            try:
                got = meta.get(cid, posting, fields="is_hidden,can_hide")
                print(f"state: hidden={got.get('is_hidden')} can_hide={got.get('can_hide')}")
            except meta.MetaError as err:
                print(f"state: failed ({err})")
            continue
        meta.PAGE_NAME = PAGES.get(name, meta.PAGE_NAME)
        try:
            if kind == "yt":
                if name not in TOKENS:
                    raise meta.MetaError("unknown channel")
                youtube.TOKEN_FILE = f"data/{name}"
                youtube.service().comments().insert(part="snippet", body={
                    "snippet": {"parentId": cid, "textOriginal": text}}).execute()
            else:
                meta.PAGE_NAME = PAGES[name]
                posting = meta.targets(os.environ[META_KEYS[name]].strip())["token"]
                if text == HIDE:  # reversible: the comment stays, only others stop seeing it
                    meta.call("POST", f"{meta.GRAPH}/{cid}", posting, {"hide": "true"} if kind == "ig" else {"is_hidden": "true"})
                    kind = f"{kind} hidden"
                else:
                    path = "replies" if kind == "ig" else "comments"
                    meta.call("POST", f"{meta.GRAPH}/{cid}/{path}", posting, {"message": text})
            sent[kind] = sent.get(kind, 0) + 1
            time.sleep(instagram.GAP)
        except meta.MetaError as err:
            failed += 1
            print(f"one {kind} reply failed: {err}")
            if "368" in str(err):  # Meta has blocked the action: stop, do not retry
                blocked.add(kind)
                print(f"{kind}: blocked by Meta, no more sent")
        except HttpError as err:
            failed += 1
            print(f"one {kind} reply failed: HTTP {err.resp.status}")
    print(f"replies sent: {sent} | failed {failed}")


if __name__ == "__main__":
    {"pending": pending, "send": send}[sys.argv[1]]()
