"""scheduled_videos.py: list (and, only with --delete, remove) the channel's SCHEDULED videos
(private with a future publishAt). Owner asked on 2026-12-16 to clear the doubled calendar cards scheduled ahead.
Usage: python scripts/ci/scheduled_videos.py [--delete | --unschedule]
--unschedule keeps each video private and removes its release time (reversible).
Only videos that are private AND have a future publishAt are ever touched; public or unlisted videos are never deleted."""
from __future__ import annotations
import sys
from datetime import datetime, timezone

from mahanavi.config import get_settings
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader


def scheduled(yt) -> list[dict]:
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids, tok = [], None
    while True:
        r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50, pageToken=tok).execute()
        ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
        tok = r.get("nextPageToken")
        if not tok:
            break
    now, out = datetime.now(timezone.utc), []
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,status", id=",".join(ids[k:k + 50])).execute().get("items", []):
            pa = v["status"].get("publishAt")
            if v["status"]["privacyStatus"] == "private" and pa and datetime.fromisoformat(pa.replace("Z", "+00:00")) > now:
                out.append({"id": v["id"], "title": v["snippet"]["title"], "at": pa})
    return sorted(out, key=lambda x: (x["at"], x["title"]))


def recent(yt, since: str) -> list[str]:
    ch = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    r = yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=25).execute()
    ids = [i["contentDetails"]["videoId"] for i in r.get("items", [])]
    vs = yt.videos().list(part="snippet,status", id=",".join(ids)).execute().get("items", []) if ids else []
    return [f"{v['snippet']['publishedAt'][:16]}  {v['id']}  {v['status']['privacyStatus']}"
            for v in vs if v["snippet"]["publishedAt"] >= since]


def main() -> int:
    yt = YouTubeShortsUploader(get_settings())._build_service()  # noqa: SLF001
    items = scheduled(yt)
    titles = [i["title"] for i in items]
    print(f"{len(items)} scheduled videos, {len(set(titles))} distinct titles")
    for i in items:
        print(f"{i['at'][:16]}  {i['id']}  {i['title'][:70]}")
    print("uploads published since 2026-12-27T02:10Z:")
    for line in recent(yt, "2026-12-27T02:10"):
        print(" ", line)
    if "--unschedule" in sys.argv:
        for i in items:
            status = yt.videos().list(part="status", id=i["id"]).execute()["items"][0]["status"]
            status["privacyStatus"] = "private"
            status.pop("publishAt", None)
            yt.videos().update(part="status", body={"id": i["id"], "status": status}).execute()
            print("unscheduled", i["id"])
        print(f"unscheduled {len(items)} videos")
    elif "--delete" in sys.argv:
        for i in items:
            yt.videos().delete(id=i["id"]).execute()
            print("deleted", i["id"])
        print(f"deleted {len(items)} scheduled videos")
    return 0


if __name__ == "__main__":
    sys.exit(main())
