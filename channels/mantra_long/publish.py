"""Upload a built long video to Divine Mantra Sangam, scheduled; later add comment and playlist; report to Telegram.
    python -m channels.mantra_long.publish upload DIR      (DIR/<slug>/video.mp4, thumb.jpg, chapters.txt)
    python -m channels.mantra_long.publish after | report
Never uploads a slug twice (state key mantra_long).
"""
from __future__ import annotations

import datetime as dt
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

from channels.mantra_long import plan

PLAYLIST = ("दिव्य स्तोत्र | अर्थ सहित रोज़ सुनें", "पवित्र स्तोत्र, हिंदी अर्थ और सम्पूर्ण पाठ के साथ।")
TAGS = ["स्तोत्र", "स्तोत्र अर्थ सहित", "मंत्र", "भक्ति", "सम्पूर्ण पाठ", "stotram", "mantra with meaning", "daily mantra", "bhakti", "sanskrit stotra"]


def _channel():
    from channels import verse_series as vs
    from mahanavi.config import get_settings
    from mahanavi.scripts.post_verse_series import _youtube_for

    return _youtube_for(get_settings(), vs.SERIES["sangam_top_hi"])


def upload(folder: str, only: list[str]) -> int:
    from googleapiclient.http import MediaFileUpload

    from channels.engine import gate, state
    from mahanavi.publishers.youtube_shorts_uploader import DEFAULT_CATEGORY_ID

    youtube, channel = _channel()
    print(f"Channel: {channel}")
    data = state.load()
    done = data.setdefault("mantra_long", {})
    specs = sorted((plan.load(p.name) for p in Path(folder).iterdir() if (p / "video.mp4").exists() and (not only or p.name in only)), key=lambda s: (s["date"], s["time"]))
    failed = 0
    for spec in specs:
        slug = spec["slug"]
        if slug in done:
            print(f"{slug}: already uploaded")
            continue
        here = Path(folder) / slug
        now = dt.datetime.now(gate.IST)
        planned = dt.datetime.fromisoformat(f"{spec['date']}T{spec['time']}:00").replace(tzinfo=gate.IST)
        when = max(planned, now + dt.timedelta(minutes=20))
        description = (f"{spec['name']} अर्थ सहित। {spec['hook'][0]}\n\n{(here / 'chapters.txt').read_text(encoding='utf-8')}\n\n"
                       + "\n\n".join("\n".join(v["text"]) for v in spec["verses"])
                       + f"\n\n{spec['question']}\n\n#स्तोत्र #भक्ति #मंत्र")
        body = {"snippet": {"title": spec["title"][:100], "description": description[:4900], "tags": [spec["name"], *TAGS],
                            "categoryId": DEFAULT_CATEGORY_ID, "defaultLanguage": "hi", "defaultAudioLanguage": "hi"},
                "status": {"privacyStatus": "private", "publishAt": when.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                           "selfDeclaredMadeForKids": False, "containsSyntheticMedia": True}}
        try:
            media = MediaFileUpload(str(here / "video.mp4"), mimetype="video/mp4", chunksize=8 * 1024 * 1024, resumable=True)
            request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
            response = None
            while response is None:
                _, response = request.next_chunk(num_retries=3)
        except Exception as exc:  # noqa: BLE001
            print(f"{slug}: upload failed: {type(exc).__name__}: {str(exc)[-200:]}", file=sys.stderr)
            failed += 1
            continue
        done[slug] = str(response["id"])
        state.save(data)
        print(f"{slug}: https://www.youtube.com/watch?v={done[slug]} public at {when:%d %b %H:%M} IST")
        try:
            youtube.thumbnails().set(videoId=done[slug], media_body=MediaFileUpload(str(here / "thumb.jpg"), mimetype="image/jpeg")).execute()
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: {slug} thumbnail: {type(exc).__name__}: {str(exc)[-200:]}", file=sys.stderr)
    return 1 if failed else 0


def after() -> int:
    """for videos now public: playlist, and the question as the first comment"""
    from channels import extra_playlists
    from channels.beej import playlists
    from channels.engine import state, upload as up

    youtube, _ = _channel()
    data = state.load()
    done = data.get("mantra_long", {})
    noted = data.setdefault("mantra_long_commented", [])
    if not done:
        return 0
    pid = up.find_or_create_playlist(youtube, *PLAYLIST, "hi")
    status = {v["id"]: v["status"]["privacyStatus"] for v in youtube.videos().list(part="status", id=",".join(done.values())).execute()["items"]}
    for slug, vid in done.items():
        print(f"{slug}: {vid} {status.get(vid, 'missing')}")
        if status.get(vid) != "public":
            continue
        try:
            extra_playlists._retry404(lambda v=vid: playlists.add_once(youtube, v, pid))  # noqa: SLF001
            if slug not in noted:
                youtube.commentThreads().insert(part="snippet", body={"snippet": {
                    "videoId": vid, "topLevelComment": {"snippet": {"textOriginal": plan.load(slug)["question"]}}}}).execute()
                noted.append(slug)
                state.save(data)
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: {slug}: {type(exc).__name__}", file=sys.stderr)
    return 0


def report() -> int:
    """the numbers go to Telegram only, never to the public log"""
    from channels.engine import state

    youtube, _ = _channel()
    done = state.load().get("mantra_long", {})
    if not done:
        print("nothing uploaded")
        return 0
    items = youtube.videos().list(part="statistics", id=",".join(done.values())).execute()["items"]
    stats = {v["id"]: v["statistics"] for v in items}
    order = sorted(done.items(), key=lambda kv: -int(stats.get(kv[1], {}).get("viewCount", 0)))
    lines = [f"{plan.load(k)['name']}: {stats.get(v, {}).get('viewCount', 0)} views, {stats.get(v, {}).get('likeCount', 0)} likes, "
             f"{stats.get(v, {}).get('commentCount', 0)} comments\nhttps://youtu.be/{v}" for k, v in order]
    total = sum(int(s.get("viewCount", 0)) for s in stats.values())
    text = f"Long stotra videos, {len(done)} posted, total {total} views\n\n" + "\n".join(lines)
    urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
                           data=urllib.parse.urlencode({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": text[:4000]}).encode(), timeout=30)
    print(f"sent for {len(done)} videos")
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1]
    sys.exit(upload(sys.argv[2], sys.argv[3:]) if cmd == "upload" else after() if cmd == "after" else report())
