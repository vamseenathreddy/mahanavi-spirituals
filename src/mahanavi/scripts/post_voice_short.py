"""Upload a narrated Reddy Linux Short that tech_voice_short already rendered, using the spec's "seo" block.

    python -m mahanavi.scripts.post_voice_short SPEC VIDEO [--public]
Skips quietly (exit 0) when the channel has no OAuth token or the identical Short is already on the channel."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from mahanavi.config import get_settings
from mahanavi.publishers import jitter, post_ledger


def _playlist(youtube, video_id: str, seo: dict) -> bool:
    """File the video in its playlist; a playlist created a moment ago is not readable yet, so retry."""
    import time

    from channels.beej import playlists as pl
    from channels.engine import upload

    for attempt in range(6):
        try:
            pid = upload.find_or_create_playlist(youtube, seo["playlist"][0], seo["playlist"][1], "en")
            print(f"Playlist: {'added' if pl.add_once(youtube, video_id, pid) else 'already listed'}")
            return True
        except Exception as exc:  # noqa: BLE001
            print(f"Playlist not ready ({type(exc).__name__}), waiting 30 s ({attempt + 1}/6)")
            time.sleep(30)
    return False


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec", type=Path)
    ap.add_argument("video", type=Path)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--add-only", default="", metavar="VIDEO_ID", help="Skip the upload, only file this video in the playlist.")
    a = ap.parse_args(argv)
    seo = json.loads(a.spec.read_text(encoding="utf-8"))["seo"]
    title, desc, tags = seo["title"], seo["description"], seo["tags"]
    assert len(title) <= 100 and len(desc.encode()) < 5000 and sum(len(t) + 1 for t in tags) <= 480
    settings = get_settings()
    tok = settings.youtube_token_file
    try:
        has_token = bool(json.loads(tok.read_text(encoding="utf-8")).get("refresh_token"))
    except Exception:  # noqa: BLE001
        has_token = False
    if not has_token:
        print("SKIP: the Reddy Linux channel has no OAuth token.")
        return 0
    from googleapiclient.http import MediaFileUpload

    from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

    try:
        youtube = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
        if a.add_only:
            return 0 if _playlist(youtube, a.add_only, seo) else 1
        got = youtube.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]["title"]
        print(f"Token acts as channel: {got}\nTITLE: {title}")
        post_ledger.check(tok, title, desc)
        jitter.pause("voice short")
        body = {"snippet": {"title": title, "description": desc, "tags": tags, "categoryId": "28", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "status": {"privacyStatus": "public" if a.public else "unlisted", "selfDeclaredMadeForKids": False}}
        media = MediaFileUpload(str(a.video), mimetype="video/mp4", chunksize=-1, resumable=True)
        video_id = str(youtube.videos().insert(part="snippet,status", body=body, media_body=media).execute()["id"])
        print(f"Uploaded: https://www.youtube.com/watch?v={video_id}")
        post_ledger.record(tok, title, desc, video_id)
        _playlist(youtube, video_id, seo)
        return 0
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
