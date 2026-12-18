"""Posts the Sade Sati duration Short (ఏలినాటి శని ఎప్పటివరకు?), one video for all twelve rashis, and files it in the Shani playlist.

Owner 2026-12-19 00:22 IST: "in description add best SEO and push it now". Public at once with --public (the owner asked for it now); without
--public the Short goes up unlisted as a test. The duplicate guard (post ledger plus the channel's recent titles) stops a re-run from posting it twice.

    python -m mahanavi.scripts.post_sadesati_short --dry-run          render and print the text, no upload
    python -m mahanavi.scripts.post_sadesati_short --public           render, upload public, thumbnail, blog post, playlist
    python -m mahanavi.scripts.post_sadesati_short --check ID         read-only look at the uploaded Short
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from mahanavi.config import get_settings
from mahanavi.content import rashi_sadesati as sd
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

STOP_REASONS = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded")
NEEDLE = "ఏలినాటి శని ఎప్పటివరకు"                 # the opening words of the title: how the channel's own earlier post is recognised


def set_thumbnail(yt, video_id: str, thumb: Path) -> bool:
    try:
        from googleapiclient.http import MediaFileUpload

        yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
        print("Custom thumbnail set.")
        return True
    except Exception as exc:  # noqa: BLE001  the Short is already up; a thumbnail problem must not fail the run
        print(f"Note: custom thumbnail skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return False


def check(settings, video_ids: str) -> int:
    ids = list(dict.fromkeys(i for i in re.split(r"[,\s]+", video_ids or "") if i))
    if not ids:
        print("::error::--check needs a video id.", file=sys.stderr)
        return 1
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    got = {v["id"]: v for v in yt.videos().list(part="snippet,status,contentDetails,localizations", id=",".join(ids)).execute().get("items", [])}
    pid = next((p["id"] for p in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", [])
                if p["snippet"]["title"].strip() == sd.SERIES.strip()), None)
    in_pl: list[str] = []
    if pid:
        in_pl = [i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50).execute().get("items", [])]
    bad = 0
    for vid in ids:
        v = got.get(vid)
        if not v:
            print(f"::error::{vid} was not found on the channel.", file=sys.stderr)
            bad += 1
            continue
        sn, st = v["snippet"], v["status"]
        print(f"== {vid} ==\ntitle: {sn['title']}\nprivacy: {st['privacyStatus']} | language {sn.get('defaultLanguage')} / audio {sn.get('defaultAudioLanguage')} | {v['contentDetails']['duration']}")
        print(f"description: {len(sn['description'])} chars | tags: {len(sn.get('tags', []))} | localizations: {sorted(v.get('localizations', {}))} | thumbnails: {sorted(sn['thumbnails'])}")
        print(f"playlist {pid}: this Short {'IS' if vid in in_pl else 'is NOT'} in it")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="upload public now (otherwise unlisted, a test)")
    ap.add_argument("--dry-run", action="store_true", help="render and print the text, no upload")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how the uploaded Short is set up on YouTube")
    ap.add_argument("--file", metavar="VIDEO_ID", default=None, help="only file this Short in the Shani playlist, then stop")
    a = ap.parse_args(argv)
    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    if a.file:
        from channels.engine import upload

        up = YouTubeShortsUploader(settings)
        yt = up._build_service()  # noqa: SLF001
        pid = upload.find_or_create_playlist(yt, sd.SERIES, sd.SERIES_DESC, "te")
        have = {i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50).execute().get("items", [])}
        print(f"Playlist {pid} holds {len(have)} video(s); {a.file} is {'already in it' if a.file in have else 'not in it'}.")
        if a.file not in have:
            print("Added to the Shani playlist." if up.add_to_playlist(a.file, pid) else "Playlist add failed.")
        return 0

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_sadesati_anim as anim

    seo = sd.build_seo()
    uploader = YouTubeShortsUploader(settings)
    yt = None if a.dry_run else uploader._build_service()  # noqa: SLF001
    if yt is not None:
        try:
            post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
            posted = is_posted(recent_titles(yt), NEEDLE)
        except post_ledger.DuplicatePost as dup:
            print(f"SKIP: {dup}")
            posted = True
        if posted:
            print("SKIP: the Sade Sati Short is already on the channel. Nothing was uploaded.")
            return 0
    out = settings.output_dir / "sadesati.mp4"
    thumb = settings.output_dir / "sadesati.jpg"
    anim.render(out)
    anim.thumbnail(thumb)
    print(f"Rendered {out} and {thumb}")
    if a.dry_run:
        print(seo.title)
        print(seo.full_caption())
        return 0
    res = uploader.upload(out, seo, privacy_status="public" if a.public else "unlisted", publish_at="", language="te", localizations=sd.localizations())
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(k in (res.error_message or "") for k in STOP_REASONS) else 1
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        set_thumbnail(yt, res.video_id, thumb)
        blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at="")
        print("Blog post " + ("published." if blogged else "skipped (Blogger not configured or it failed)."))
        try:
            from channels.engine import upload

            pid = upload.find_or_create_playlist(yt, sd.SERIES, sd.SERIES_DESC, "te")
            print("Added to the Shani playlist." if uploader.add_to_playlist(res.video_id, pid) else "Playlist add skipped.")
        except Exception as exc:  # noqa: BLE001
            print(f"Note: playlist step skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        print(f"VIDEO_ID={res.video_id}")
    if a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Sade Sati Short posted: {seo.title}", settings)
    return 0


if __name__ == "__main__":
    sys.exit(main())
