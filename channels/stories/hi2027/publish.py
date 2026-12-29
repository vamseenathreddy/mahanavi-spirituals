"""Hindi 2027 rashi Shorts on Divine Mantra Sangam (owner, 29 Dec 2026: all 12, tomorrow 4 to 6 AM IST).

    python -m channels.stories.hi2027.publish render OUT            -> the 12 films and thumbnails
    python -m channels.stories.hi2027.publish schedule OUT          -> upload private, YouTube makes each public at its time
    python -m channels.stories.hi2027.publish after                 -> playlist and first comment, once public
    python -m channels.stories.hi2027.publish report                -> view counts to Telegram (not to the public log)
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
KEYS = "mesha vrishabha mithuna karka simha kanya tula vrischika dhanu makara kumbha meena".split()
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
FIRST = dt.datetime(2026, 12, 30, 4, 5, tzinfo=IST)
STEP = dt.timedelta(minutes=10)
PLAYLIST = ("राशिफल 2027 | 12 राशियाँ", "सभी 12 राशियों का 2027 का वार्षिक राशिफल, हिंदी में।")


def ready() -> list[str]:
    return [k for k in KEYS if (HERE / "voice" / f"{k}.flac").exists()]


def render(out: Path) -> None:
    from channels.stories.hi2027 import film

    for key in ready():
        work = out / key
        work.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(HERE / "voice" / f"{key}.flac"), "-c:a", "pcm_s16le", str(work / "voice.wav")], check=True)
        (work / "cues.json").write_text((HERE / "voice" / f"{key}.cues.json").read_text(encoding="utf-8"), encoding="utf-8")
        film.render(key, work)
        (work / "voice.wav").unlink()


def _channel():
    from channels import verse_series as vs
    from mahanavi.config import get_settings
    from mahanavi.scripts.post_verse_series import _youtube_for

    return _youtube_for(get_settings(), vs.SERIES["sangam_top_hi"])


def _words(key: str) -> dict:
    return json.loads((HERE / f"{key}.json").read_text(encoding="utf-8"))["post"]


def schedule(out: Path) -> int:
    from googleapiclient.http import MediaFileUpload

    from channels.engine import state
    from mahanavi.publishers.youtube_shorts_uploader import DEFAULT_CATEGORY_ID

    youtube, channel = _channel()
    print(f"Channel: {channel}")
    data = state.load()
    done = data.setdefault("hi2027", {})
    failed = 0
    for i, key in enumerate(KEYS):
        video = out / key / f"{key}.mp4"
        if key in done or not video.exists():
            print(f"{key}: {'already uploaded' if key in done else 'no film'}")
            continue
        at = FIRST + i * STEP
        while at < dt.datetime.now(IST) + dt.timedelta(minutes=10):  # a late retry keeps the rashi's minute on the next morning
            at += dt.timedelta(days=1)
        w = _words(key)
        body = {"snippet": {"title": w["title"][:100], "description": w["description"], "tags": w["tags"], "categoryId": DEFAULT_CATEGORY_ID,
                            "defaultLanguage": "hi", "defaultAudioLanguage": "hi"},
                "status": {"privacyStatus": "private", "publishAt": at.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                           "selfDeclaredMadeForKids": False}}
        try:
            media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
            vid = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        except Exception as exc:  # noqa: BLE001  one failure must not stop the rest
            failed += 1
            print(f"{key}: upload failed: {type(exc).__name__}: {str(exc)[-200:]}", file=sys.stderr)
            continue
        done[key] = vid
        state.save(data)
        print(f"{key}: {vid} goes public {at:%d %b %H:%M} IST")
        try:
            youtube.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(video.with_suffix(".jpg")), mimetype="image/jpeg")).execute()
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: {key} thumbnail: {type(exc).__name__}", file=sys.stderr)
    return 1 if failed else 0


def after() -> int:
    from channels import extra_playlists
    from channels.beej import playlists
    from channels.engine import state, upload

    youtube, _ = _channel()
    data = state.load()
    done = data.get("hi2027", {})
    noted = data.setdefault("hi2027_commented", [])
    pid = upload.find_or_create_playlist(youtube, *PLAYLIST, "hi")
    status = {v["id"]: v["status"]["privacyStatus"] for v in youtube.videos().list(part="status", id=",".join(done.values())).execute()["items"]}
    for key, vid in done.items():
        print(f"{key}: {vid} {status.get(vid, 'missing')}")
        if status.get(vid) != "public":
            continue
        try:
            extra_playlists._retry404(lambda v=vid: playlists.add_once(youtube, v, pid))  # noqa: SLF001
            if key not in noted:
                youtube.commentThreads().insert(part="snippet", body={"snippet": {
                    "videoId": vid, "topLevelComment": {"snippet": {"textOriginal": _words(key)["question"]}}}}).execute()
                noted.append(key)
                state.save(data)
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: {key}: {type(exc).__name__}", file=sys.stderr)
    return 0


def report() -> int:
    from channels.engine import state

    youtube, _ = _channel()
    done = state.load().get("hi2027", {})
    items = youtube.videos().list(part="statistics", id=",".join(done.values())).execute()["items"]
    views = {v["id"]: int(v["statistics"].get("viewCount", 0)) for v in items}
    lines = [f"{key}: {views.get(vid, 0)}" for key, vid in sorted(done.items(), key=lambda kv: -views.get(kv[1], 0))]
    text = f"Hindi rashifal 2027 views, total {sum(views.values())}\n" + "\n".join(lines)
    urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
                           data=urllib.parse.urlencode({"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": text}).encode(), timeout=30)
    print(f"sent for {len(views)} videos")
    return 0


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "render":
        render(Path(sys.argv[2]))
    elif what == "schedule":
        sys.exit(schedule(Path(sys.argv[2])))
    else:
        sys.exit({"after": after, "report": report}[what]())
