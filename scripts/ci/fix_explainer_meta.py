"""One-off: calmer description (and thumbnail, if the channel allows it) for the 2026-12-13 explainer."""
from pathlib import Path

from googleapiclient.http import MediaFileUpload

from mahanavi.config import get_settings
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

VID = "0ZdeoI7hgRk"
yt = YouTubeShortsUploader(get_settings())._build_service()  # noqa: SLF001
sn = yt.videos().list(part="snippet", id=VID).execute()["items"][0]["snippet"]
sn["description"] = Path("content/tech_videos/desc_fix.txt").read_text(encoding="utf-8")
yt.videos().update(part="snippet", body={"id": VID, "snippet": sn}).execute()
print("META: description updated")
try:
    yt.thumbnails().set(videoId=VID, media_body=MediaFileUpload("content/tech_videos/thumb_fix.jpg", mimetype="image/jpeg")).execute()
    print("META: thumbnail set")
except Exception as exc:  # noqa: BLE001
    print(f"META: thumbnail refused: {type(exc).__name__}: {str(exc)[:200]}")
