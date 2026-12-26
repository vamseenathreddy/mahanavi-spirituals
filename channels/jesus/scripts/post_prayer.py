"""One finished animated prayer Short to the Jesus YouTube channel only (owner, 26 Dec 2026). The words come from a JSON
spec; youtube.mp4 and thumb.jpg are the exact files kept on a media branch.

    python3 -m channels.jesus.scripts.post_prayer --spec s.json --dir files [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--spec", required=True, type=Path)
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    title = spec["title"]
    description = "\n".join(spec["description"]) + "\n\n" + " ".join(spec["hashtags"])
    video, thumb = a.dir / "youtube.mp4", a.dir / "thumb.jpg"
    if a.dry_run:
        print(f"{title}\n\n{description}\n\nvideo present: {video.is_file()}. Dry run: nothing was posted.")
        return 0

    from googleapiclient.http import MediaFileUpload

    from channels.engine import upload
    from channels.jesus import bank
    from mahanavi.config import get_settings
    from mahanavi.publishers import post_ledger
    from mahanavi.publishers.recent_titles import is_posted, recent_titles

    settings = get_settings()
    yt = upload.service(settings.jesus_youtube_token_file)
    channel = yt.channels().list(part="snippet", mine=True).execute()["items"][0]["snippet"]["title"]
    if "jesus" not in channel.lower():
        print(f"::error::NOT posting: the saved token acts as channel '{channel}'")
        return 1
    if is_posted(recent_titles(yt), spec["needle"]):
        print("SKIP: already on the channel")
        return 0
    try:
        video_id = upload.upload_video(yt, str(video), title, description, spec["tags"], language="te")
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        return 0
    print(f"posted https://youtube.com/shorts/{video_id}")
    for name, step in (
        ("thumbnail", lambda: yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb))).execute()),
        ("playlist", lambda: yt.playlistItems().insert(part="snippet", body={"snippet": {
            "playlistId": bank.playlist_id("quotes", settings.jesus_playlist_id),
            "resourceId": {"kind": "youtube#video", "videoId": video_id}}}).execute()),
        *([("comment", lambda: upload.add_comment(yt, video_id, spec["comment"]))] if spec.get("comment") else []),
    ):
        try:
            step()
            print(f"{name}: done")
        except Exception as exc:  # noqa: BLE001  the Short is already up
            print(f"Note: {name} skipped ({type(exc).__name__}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
