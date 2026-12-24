"""File an already uploaded video in one of its channel's playlists, once. Uploads nothing.

  python scripts/ci/add_to_playlist.py VIDEO_ID "Playlist title"
"""
import sys
from pathlib import Path

from channels.beej.playlists import playlist_video_ids
from channels.engine import upload


def add(yt, video_id: str, title: str) -> str:
    """Add the video unless it is there already. The playlist is made if the channel has none by that name."""
    playlist = upload.find_or_create_playlist(yt, title, language="te")
    if video_id in playlist_video_ids(yt, playlist):
        return f"already in the playlist {playlist}"
    upload.add_to_playlist(yt, video_id, playlist)
    return f"added to the playlist {playlist}"


def main(argv: list[str]) -> int:
    video_id, title, token = argv[0], argv[1], argv[2] if len(argv) > 2 else "youtube_token.json"
    print(add(upload.service(Path("data") / Path(token).name), video_id, title))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
