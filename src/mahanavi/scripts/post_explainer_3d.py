"""Post one 3D explainer video (Reddy Linux channel).

    python -m mahanavi.scripts.post_explainer_3d --name NAME [--shots DIR] [--public] [--dry-run] [--stills DIR] [--fake]
Content: content/tech_3d/NAME.json (format: its README). If the file has publish_at (UTC, ISO 8601) the video is uploaded private and YouTube
makes it public at that time: that is how two videos a day go out at random times."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from mahanavi.config import get_settings
from mahanavi.exceptions import MahanaviError, YouTubeUploadError
from mahanavi.publishers import jitter, post_ledger
from mahanavi.video import explainer_3d as E

PLAYLIST = ("3D Explained: How Technology Really Works | Reddy Linux",
            "3D explainers with an English voice: how networks, chips, AI, cloud and the internet really work.")


def stamp(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def metadata(g: dict, chapters: list[tuple[float, str]]) -> tuple[str, str, list[str]]:
    sites = list(dict.fromkeys(u.split("/")[2] for u in E.shot_urls(g)))
    lines = [f"{g['title']}. {g['sub']}", "",
             "Subscribe to Reddy Linux for 3D technology explainers, and tap the bell.", "",
             "Chapters:", *[f"{stamp(t)} {name}" for t, name in chapters], "",
             *(["Websites shown (all rights with their owners): " + ", ".join(sites), ""] if sites else []),
             g["ask"], "Like the video if you learned something, and share it with a friend.", "",
             f"#{g['category'].replace(' ', '')} #Technology #3D #Explained", "",
             "More: " + ", ".join(g["tags"][:10]) + "."]
    tags, used = [], 0
    for t in dict.fromkeys(g["tags"]):
        cost = len(t) + (2 if " " in t else 0) + 1
        if used + cost <= 450:
            tags.append(t)
            used += cost
    return g["title"][:100], "\n".join(lines), tags


def duration(path: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--name", required=True)
    ap.add_argument("--shots", type=Path, default=Path("data/generated/shots3d"))
    ap.add_argument("--stills", type=Path, help="save preview frames here and stop")
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    settings = get_settings()
    try:
        g = E.load(a.name)
        out_dir = settings.output_dir / "tech3d"
        if a.stills:
            spec = E.render(g, out_dir / "unused.mp4", a.shots, a.fake, a.stills, a.workers)
            title, desc, tags = metadata(g, spec["_chapters"])
            print(f"TITLE: {title}\n{desc}\nTAGS: {tags}\nVOICE SECONDS: {spec['_total']:.0f}")
            return 0
        video = out_dir / f"{a.name}.mp4"
        spec = E.render(g, video, a.shots, a.fake, None, a.workers)
        title, desc, tags = metadata(g, spec["_chapters"])
        secs = duration(video)
        lo, hi = E.SECONDS[g["length"]]
        print(f"TITLE: {title}\n{desc}\nTAGS: {tags}\nRendered: {video} ({secs:.0f} s, target {lo} to {hi})")
        if not lo - 15 <= secs <= hi + 15:
            print(f"::warning::length {secs:.0f} s is outside the {g['length']} target of {lo} to {hi} s", file=sys.stderr)
        thumb = out_dir / f"{a.name}.jpg"
        E.thumbnail(spec, a.shots, thumb)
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
        post_ledger.check(tok, title, desc)
        jitter.pause("tech 3d")
        status = {"privacyStatus": "public" if a.public else "unlisted", "selfDeclaredMadeForKids": False}
        publish_at = g.get("publish_at")
        if publish_at and datetime.fromisoformat(publish_at.replace("Z", "+00:00")) < datetime.now(timezone.utc) + timedelta(minutes=10):
            print(f"publish_at {publish_at} has passed: posting now")
            publish_at = None
        if a.public and publish_at:
            status = {"privacyStatus": "private", "publishAt": publish_at, "selfDeclaredMadeForKids": False}
            print(f"Scheduled to go public at {publish_at}")
        body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": "en", "defaultAudioLanguage": "en"}, "status": status}
        media = MediaFileUpload(str(video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
        post_ledger.record(tok, title, desc, video_id)
        try:
            youtube.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
            print("Thumbnail: set")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: thumbnail not set: {type(exc).__name__}: {exc}", file=sys.stderr)
        try:
            from channels.beej import playlists as pl
            from channels.engine import upload

            pid = upload.find_or_create_playlist(youtube, PLAYLIST[0], PLAYLIST[1], "en")
            print(f"Playlist: {'added' if pl.add_once(youtube, video_id, pid) else 'already listed'}")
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
