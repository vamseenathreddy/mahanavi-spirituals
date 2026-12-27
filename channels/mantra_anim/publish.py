"""Animated mantra Shorts on Divine Mantra Sangam, one in each six-hour slot (owner, 27 Dec 2026), from channels/mantra_anim/queue.

    python -m channels.mantra_anim.publish decide [--force SLOT]   -> GitHub outputs post, slot, item
    python -m channels.mantra_anim.publish post SLOT ITEM          -> render and upload public

Each slot takes the first queued item of its kind that was never posted; with none waiting, nothing is posted.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

from channels.engine import gate, state

QUEUE = Path(__file__).resolve().parent / "queue"
WINDOWS = {  # slot: (window start, minutes, latest) IST, six hours apart, a random minute each day
    "morning": (dt.time(5, 20), 30, dt.time(8, 30)),
    "noon": (dt.time(11, 20), 30, dt.time(14, 30)),
    "evening": (dt.time(17, 20), 30, dt.time(20, 30)),
    "night": (dt.time(23, 20), 25, dt.time(23, 59, 59)),
}
PLAYLIST = ("दिव्य मंत्र | रोज़ सुनें | Daily Divine Mantras and Slokas",
            "सुबह, दोपहर, शाम और रात के पवित्र मंत्र, हिंदी अर्थ के साथ। Divine mantras and slokas with meaning in Hindi.")
TAGS = ["mantra", "divine mantras and slokas", "peaceful mantra chanting", "sanskrit shloka", "mantra with meaning", "daily mantra",
        "bhakti mantras india", "morning mantra", "evening mantra", "vedic chant", "hindu mantra", "Shorts"]


def waiting(slot: str, data: dict) -> str:
    done = set(data.get("mantra_done", []))
    for folder in sorted(QUEUE.iterdir()):
        spec = folder / "spec.json"
        if spec.exists() and folder.name not in done and json.loads(spec.read_text(encoding="utf-8"))["slot"] == slot:
            return folder.name
    return ""


def decide(force: str) -> int:
    now = dt.datetime.now(gate.IST)
    data = state.load()
    out = ["post=false"]
    for slot, (start, minutes, latest) in WINDOWS.items():
        if force and slot != force:
            continue
        os.environ["POST_SLOT"] = f"mantra_{slot}"
        post, message, _ = gate.decide(f"mantra_{slot}", now, data, start, minutes, latest, force=bool(force))
        print(f"{slot}: {message}")
        item = waiting(slot, data) if post else ""
        if post and not item:
            print(f"{slot}: nothing waiting in the queue")
        if item:
            out = ["post=true", f"slot={slot}", f"item={item}"]
            break
    target = os.environ.get("GITHUB_OUTPUT")
    if target:
        with open(target, "a", encoding="utf-8") as f:
            f.write("\n".join(out) + "\n")
    print(out)
    return 0


def post(slot: str, item: str) -> int:
    from googleapiclient.http import MediaFileUpload

    from channels import verse_series as vs
    from channels.engine import upload
    from channels.mantra_anim.render import render
    from mahanavi.config import get_settings
    from mahanavi.publishers.youtube_shorts_uploader import DEFAULT_CATEGORY_ID
    from mahanavi.scripts.post_beej_mantra import music_for
    from mahanavi.scripts.post_verse_series import _youtube_for

    os.environ["POST_SLOT"] = f"mantra_{slot}"
    data = state.load()
    if item in data.get("mantra_done", []):
        print(f"SKIP: {item} was already posted")
        return 0
    spec = json.loads((QUEUE / item / "spec.json").read_text(encoding="utf-8"))
    settings = get_settings()
    now = dt.datetime.now(gate.IST)
    today = (now - dt.timedelta(hours=4)).date() if slot == "night" else now.date()  # a late night post counts for the day before
    video = settings.output_dir / "mantra" / f"{item}.mp4"
    video.parent.mkdir(parents=True, exist_ok=True)
    render(QUEUE / item, video, music_for("mantra_sangam", today, None))
    youtube, channel = _youtube_for(settings, vs.SERIES["sangam_top_hi"])
    mantra = "\n".join(spec["mantra"])
    description = (f"{spec['hook']}\n\n{mantra}\n\nअर्थ: {spec['meaning']}\n\n{spec['ask']}\n\n"
                   f"Divine mantras and slokas with meaning in Hindi. Peaceful mantra chanting for daily prayer. New every six hours.\n\n"
                   f"#मंत्र #SanskritShloka #DivineMantras #Bhakti #Shorts")
    body = {"snippet": {"title": f"{spec['title']} #Shorts"[:100], "description": description, "tags": TAGS,
                        "categoryId": DEFAULT_CATEGORY_ID, "defaultLanguage": "hi", "defaultAudioLanguage": "hi"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False}}
    media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
    video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
    print(f"Channel: {channel}\nUploaded: https://www.youtube.com/watch?v={video_id}")
    data["mantra_done"] = [*data.get("mantra_done", []), item]
    state.mark_posted(data, today.isoformat(), item, video_id, True, dt.datetime.now(gate.IST).isoformat())
    state.save(data)
    try:  # the thumbnail: the opening picture with its words
        thumb = video.with_suffix(".jpg")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.5", "-i", str(video), "-frames:v", "1", "-q:v", "2", str(thumb)], check=True)
        youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
    except Exception as exc:  # noqa: BLE001
        print(f"WARNING: thumbnail: {type(exc).__name__}: {exc}", file=sys.stderr)
    try:  # a playlist failure must never lose the upload
        from channels import extra_playlists
        from channels.beej import playlists

        pid = upload.find_or_create_playlist(youtube, *PLAYLIST, "hi")
        extra_playlists._retry404(lambda: playlists.add_once(youtube, video_id, pid))  # noqa: SLF001
    except Exception as exc:  # noqa: BLE001
        print(f"WARNING: playlist: {type(exc).__name__}: {exc}", file=sys.stderr)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("decide")
    d.add_argument("--force", default="", choices=("", *WINDOWS))
    p = sub.add_parser("post")
    p.add_argument("slot", choices=WINDOWS)
    p.add_argument("item")
    a = ap.parse_args()
    return decide(a.force) if a.cmd == "decide" else post(a.slot, a.item)


if __name__ == "__main__":
    sys.exit(main())
