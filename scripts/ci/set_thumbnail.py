"""Set the cover on one uploaded video and say why if YouTube refuses. Usage: set_thumbnail.py VIDEO_ID thumb.jpg"""
import sys

from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

from mahanavi.config import get_settings
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

video_id, thumb = sys.argv[1], sys.argv[2]
yt = YouTubeShortsUploader(get_settings())._build_service()
try:
    item = yt.videos().list(part="processingDetails,status,snippet", id=video_id).execute()["items"][0]
    print("processing:", item.get("processingDetails", {}).get("processingStatus"), "| privacy:", item["status"]["privacyStatus"])
    ch = yt.channels().list(part="status", mine=True).execute()["items"][0]["status"]
    print("long uploads (phone verification):", ch.get("longUploadsStatus"))
except (HttpError, IndexError, KeyError) as exc:
    print("could not read status:", str(exc)[:300])
try:
    yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(thumb, mimetype="image/jpeg")).execute()
    print("Custom thumbnail set.")
except HttpError as exc:
    print("::error::thumbnail refused:", exc.status_code, exc.reason)
    sys.exit(1)
