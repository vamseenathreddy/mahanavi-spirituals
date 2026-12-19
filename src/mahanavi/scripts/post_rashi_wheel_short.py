"""Posts the compatibility Short in its solar system (wheel) version at a fixed morning time.

Owner 2026-12-19 20:41 IST: "Push this tomorrow morning at 8:01 am" (he chose the wheel version out of table and wheel). The Short is uploaded private with its go-live time
(YouTube makes it public itself). A private, scheduled video cannot be put in a playlist (409), so `--sync` files it afterwards.

    python -m mahanavi.scripts.post_rashi_wheel_short --plan --date 2026-12-20            print the go-live time, nothing else
    python -m mahanavi.scripts.post_rashi_wheel_short --public --date 2026-12-20          render, upload and schedule at 08:01 IST
    python -m mahanavi.scripts.post_rashi_wheel_short --sync                              file the public Short in its playlist
    python -m mahanavi.scripts.post_rashi_wheel_short --check ID                          read-only look at the uploaded Short

The duplicate guard (post ledger plus the channel's recent titles) stops a re-run from posting it twice.
"""
from __future__ import annotations

import argparse
import sys
import time
from datetime import date, datetime, time as dtime, timedelta
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_topics as rt
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import STOP_REASONS, check, set_thumbnail, utc_stamp

NEEDLE = "ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి"
PLAYLIST = ("రాశి పొంతన | Rashi Compatibility", "ఏ రాశి వారు ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి: రాశుల పొంతన, షడష్టకం, 12 రాశులు. Rashi compatibility for all 12 Moon signs in Telugu.")


def go_live(day: date, at: str, tz: ZoneInfo) -> datetime:
    h, m = (int(x) for x in at.split(":"))
    return datetime.combine(day, dtime(h, m), tzinfo=tz)


def sync(uploader: YouTubeShortsUploader, yt, say=print, tries: int = 3, wait: float = 20.0) -> int:
    """put the PUBLIC Short into its playlist if it is not there yet; a brand-new playlist can answer 404 for a few seconds, so it retries. Never raises."""
    from channels.engine import upload

    try:
        uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        vid = None
        token = None
        for _ in range(6):
            r = yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50, pageToken=token).execute()
            for it in r.get("items", []):
                if it.get("status", {}).get("privacyStatus") == "public" and NEEDLE in it["snippet"]["title"]:
                    vid = vid or it["snippet"]["resourceId"]["videoId"]
            token = r.get("nextPageToken")
            if vid or not token:
                break
        if not vid:
            say("The Short is not public yet, nothing to file.")
            return 0
        pid = upload.find_or_create_playlist(yt, *PLAYLIST, "te")
        for n in range(tries):
            try:
                have = {i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50).execute().get("items", [])}
                break
            except Exception as exc:  # noqa: BLE001  a just-created playlist can 404 for a moment
                if n == tries - 1:
                    raise
                say(f"Playlist not ready yet ({type(exc).__name__}); waiting {wait:.0f} s.")
                time.sleep(wait)
        if vid in have:
            say(f"{vid} is already in {pid}.")
            return 0
        ok = uploader.add_to_playlist(vid, pid)
        say(f"added {vid} to {pid}." if ok else f"could not add {vid} to {pid}.")
        return 1 if ok else 0
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist sync skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Short to go public at the given time (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print the go-live time, then stop")
    ap.add_argument("--date", default=None, help="the day the Short goes live, YYYY-MM-DD (default: today, IST)")
    ap.add_argument("--at", default="08:01", help="go-live time, HH:MM IST")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); plan and tests only")
    ap.add_argument("--sync", action="store_true", help="only file the public Short in its playlist")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how the uploaded Short is set up on YouTube")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    if a.sync:
        up = YouTubeShortsUploader(settings)
        sync(up, up._build_service())  # noqa: SLF001
        return 0
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    day = date.fromisoformat(a.date) if a.date else now.date()
    when = go_live(day, a.at, tz)
    t = rt.people()
    print(f"  wheel  {when:%a %d %b %I:%M %p} IST  {t.title}")
    if a.plan:
        return 0
    if a.public and when <= now + timedelta(minutes=8):
        print(f"::error::The go-live time {when:%a %d %b %I:%M %p} is too close or already past. Nothing was uploaded.", file=sys.stderr)
        return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_wheel_card as wheel

    seo = rt.build_seo(t)
    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    try:
        post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
        posted = is_posted(recent_titles(yt), NEEDLE)
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("SKIP: the compatibility Short is already on the channel (published or scheduled). Nothing was uploaded.")
        return 0
    out = settings.output_dir / "rashi_wheel.mp4"
    thumb = settings.output_dir / "rashi_wheel.jpg"
    wheel.render(out)
    wheel.thumbnail(thumb)
    print(f"Rendered {out} and {thumb}")
    publish_at = utc_stamp(when) if a.public else ""
    res = uploader.upload(out, seo, privacy_status="unlisted", publish_at=publish_at, language="te",
                          localizations={"en": {"title": t.title_en, "description": seo.description.split("\n\nTell us")[0][-1800:]}})
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(k in (res.error_message or "") for k in STOP_REASONS) else 1
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        set_thumbnail(yt, res.video_id, thumb)
        blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
        print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed)."))
        print(f"VIDEO_ID={res.video_id} GO_LIVE={when:%a %d %b %I:%M %p} IST" if a.public else f"VIDEO_ID={res.video_id} (unlisted test)")
    if a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Compatibility Short scheduled for {when:%a %d %b %I:%M %p} IST.", settings)
    return 0


if __name__ == "__main__":
    sys.exit(main())
