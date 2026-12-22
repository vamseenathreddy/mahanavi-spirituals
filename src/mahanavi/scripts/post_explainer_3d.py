"""Join the rendered parts of one 3D explainer and post it (Reddy Linux channel).

    python -m mahanavi.scripts.post_explainer_3d --name NAME --work WORK [--public] [--dry-run]
Content: content/tech_3d/NAME.json (format: its README). WORK holds timeline.json, sound.wav and the rendered parts (see mahanavi.video.explainer_3d).
Without --public the video is unlisted. If the file has publish_at (UTC, ISO 8601) a public video is uploaded private and YouTube opens it at that time."""
from __future__ import annotations

import argparse
import json
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from mahanavi.config import get_settings
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger
from mahanavi.video import explainer_3d as E

PLAYLIST = ("Technology in 3D: How It Really Works | Reddy Linux",
            "Realistic 3D explainers with real photos and an English voice: how the internet, chips, AI, phones and space technology really work.")


def stamp(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def metadata(g: dict, chapters: list, photos: dict | None = None, pages: dict | None = None) -> tuple[str, str, list[str]]:
    """title, description (no web links, as on all channels; photo credits stay complete) and tags"""
    host = lambda u: u.split("/")[2].removeprefix("www.")  # noqa: E731
    credit = [f"{p['file'].removeprefix('File:').rsplit('.', 1)[0]}: {p['credit'].removeprefix('Photo: ')}" for p in (photos or {}).values()]
    lines = [g["sub"], "", *([g["about"], ""] if g.get("about") else []),
             "Subscribe to Reddy Linux for technology explained in 3D, and tap the bell.", "",
             "Chapters:", *[f"{stamp(t)} {name}" for t, name in chapters], "", g["ask"], "",
             "Sources: " + ", ".join(dict.fromkeys(host(s["url"]) for s in g["sources"])) + ".",
             *(["Websites shown belong to their owners: " + ", ".join(dict.fromkeys(host(p["url"]) for p in pages.values())) + "."] if pages else []),
             *(["Photos, cropped and animated for this video: " + "; ".join(credit) + "."] if credit else []),
             "Earth images: NASA. The voice is computer generated. 3D scenes, music and sound were made for this video.", "",
             f"#{g['category'].replace(' ', '')} #Technology #3D #Explained"]
    tags, used = [], 0
    for t in dict.fromkeys(g["tags"]):
        cost = len(t) + (2 if " " in t else 0) + 1
        if used + cost <= 450:
            tags.append(t)
            used += cost
    return g["title"][:100], "\n".join(lines).replace("<", "").replace(">", "")[:4900], tags


def visibility(public: bool, publish_at: str | None, now: datetime | None = None) -> dict:
    status = {"privacyStatus": "public" if public else "unlisted", "selfDeclaredMadeForKids": False}
    if public and publish_at:
        if datetime.fromisoformat(publish_at.replace("Z", "+00:00")) > (now or datetime.now(timezone.utc)) + timedelta(minutes=10):
            return {**status, "privacyStatus": "private", "publishAt": publish_at}
        print(f"publish_at {publish_at} has passed: posting now")
    return status


def add_to_playlist(youtube: Any, video_id: str) -> None:
    from channels.beej import playlists as pl
    from channels.engine import upload

    pid = upload.find_or_create_playlist(youtube, PLAYLIST[0], PLAYLIST[1], "en")
    for k in range(5):      # YouTube needs a moment before a new playlist can be read
        try:
            print(f"Playlist: {'added' if pl.add_once(youtube, video_id, pid) else 'already listed'}")
            return
        except Exception as exc:  # noqa: BLE001
            if k == 4 or "404" not in str(exc):
                raise
            time.sleep(15)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--work", type=Path, required=True)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    settings = get_settings()
    try:
        g, js, m = E.load(a.name), json.loads((a.work / "timeline.json").read_text(encoding="utf-8")), json.loads((a.work / "assets.json").read_text(encoding="utf-8"))
        out = settings.output_dir / "tech3d"
        video = out / f"{a.name}.mp4"
        if not video.exists():
            E.join(a.work, video)
        thumb = E.thumbnail(a.work, out / f"{a.name}.jpg")
        title, desc, tags = metadata(g, js["chapters"], m.get("photos"), m.get("pages"))
        secs, (lo, hi) = E.duration(video), E.SECONDS[g["length"]]
        print(f"TITLE: {title}\n{desc}\nTAGS: {tags}\nJoined: {video} ({secs:.0f} s, target {lo} to {hi}, {video.stat().st_size / 1e6:.0f} MB)")
        if not lo - 15 <= secs <= hi + 15:
            print(f"::warning::length {secs:.0f} s is outside the {g['length']} target of {lo} to {hi} s", file=sys.stderr)
        if a.dry_run:
            return 0
        tok = settings.youtube_token_file
        try:
            has_token = bool(json.loads(tok.read_text(encoding="utf-8")).get("refresh_token"))
        except Exception:  # noqa: BLE001
            has_token = False
        if not has_token:
            print("SKIP: the Reddy Linux channel has no OAuth token yet.")
            return 0
        from googleapiclient.http import MediaFileUpload

        from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

        youtube = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
        print(f"Token acts as channel: {youtube.channels().list(part='snippet', mine=True).execute()['items'][0]['snippet']['title']}")
        if a.public:
            post_ledger.check(tok, title, desc)
            jitter.pause("tech 3d")
        status = visibility(a.public, g.get("publish_at"))
        if status.get("publishAt"):
            print(f"Scheduled to go public at {status['publishAt']}")
        body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": "en", "defaultAudioLanguage": "en"}, "status": status}
        media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
        if a.public:      # an unlisted sample may be made again, so only public videos count as posted
            post_ledger.record(tok, title, desc, video_id)
        try:
            youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
            print("Thumbnail: set")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: thumbnail not set: {type(exc).__name__}: {exc}", file=sys.stderr)
        if a.public:
            try:
                add_to_playlist(youtube, video_id)
            except Exception as exc:  # noqa: BLE001
                print(f"WARNING: could not add to the playlist: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 0
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        return 0
    except (MahanaviError, YouTubeUploadError) as exc:
        print(f"FAILED: {exc}", file=sys.stderr)
        return 1
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
