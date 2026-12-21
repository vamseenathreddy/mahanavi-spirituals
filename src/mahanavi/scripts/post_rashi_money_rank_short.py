"""Posts the one money ranking Short ("2027లో డబ్బు ఎక్కువగా కలిసివచ్చే రాశులు | Money Rashi 2027") with a go-live time.

Owner 2026-12-21 02:03 IST: title 1 and the description approved, "Push this tomorrow at 6:34 am" (Tue 22 Dec 2026), Mahanavi music. The Short is uploaded private with that go-live
time (YouTube makes it public itself). The duplicate guard (post ledger plus the channel's recent titles) makes a re-run safe.

    python -m mahanavi.scripts.post_rashi_money_rank_short --plan                         print the go-live time, nothing else
    python -m mahanavi.scripts.post_rashi_money_rank_short --public                       render, upload and schedule for 22 Dec 06:34 IST
    python -m mahanavi.scripts.post_rashi_money_rank_short --public --at 2026-12-22T06:34 another go-live time (IST)
    python -m mahanavi.scripts.post_rashi_money_rank_short --check ID                     read-only look at the uploaded Short"""
from __future__ import annotations

import argparse
import sys
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_money_rank as mr
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import STOP_REASONS, check, set_thumbnail, utc_stamp

DEFAULT_AT = "2026-12-22T06:34"


def reschedule(settings, video_id: str, when: datetime) -> int:
    """owner 2026-12-21 09:47 IST: "don't publish now, make money ranking on Wednesday morning 8 am". Moves the private Short's go-live time and, best effort, its scheduled blog post."""
    stamp = utc_stamp(when)
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    got = yt.videos().list(part="status", id=video_id).execute().get("items", [])
    if not got:
        print(f"::error::{video_id} was not found on the channel.", file=sys.stderr)
        return 1
    st = dict(got[0]["status"])
    st["privacyStatus"] = "private"
    st["publishAt"] = stamp
    yt.videos().update(part="status", body={"id": video_id, "status": st}).execute()
    print(f"{video_id}: goes public {when:%a %d %b %I:%M %p} IST")
    try:
        from mahanavi.publishers.blogger_publisher import _build_service as blogger_service

        svc = blogger_service(settings)
        blog = settings.blogger_blog_id
        moved = 0
        for post in svc.posts().list(blogId=blog, status=["scheduled"], fetchBodies=True, maxResults=50).execute().get("items", []):
            if video_id in post.get("content", ""):
                svc.posts().patch(blogId=blog, postId=post["id"], body={"published": stamp}).execute()
                moved += 1
        print(f"Blog post moved to the same time: {moved} found.")
    except Exception as exc:  # noqa: BLE001
        print(f"Note: the blog post time was not changed ({type(exc).__name__}: {str(exc)[:160]}).")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Short to go public at its time (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print the go-live time, then stop")
    ap.add_argument("--at", default=DEFAULT_AT, help="go-live time, YYYY-MM-DDTHH:MM in IST (default: Tue 22 Dec 2026 06:34)")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); tests only")
    ap.add_argument("--reschedule", metavar="VIDEO_ID", default=None, help="move the uploaded Short (and its scheduled blog post) to the go-live time given by --at")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how uploaded Shorts are set up on YouTube")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    when = datetime.fromisoformat(a.at).replace(tzinfo=tz)
    print(f"  {when:%a %d %b %I:%M %p} IST  {mr.HEADLINE}")
    if a.reschedule:
        return reschedule(settings, a.reschedule, when)
    if a.plan:
        return 0
    if a.public and when <= now + timedelta(minutes=8):
        print(f"::error::The go-live time {when:%a %d %b %I:%M %p} is too close or already past. Nothing was uploaded.", file=sys.stderr)
        return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_money_rank_card as card

    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    seo = mr.build_seo()
    try:
        post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
        posted = is_posted(recent_titles(yt), mr.NEEDLE)
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("SKIP: the money ranking Short is already on the channel (published or scheduled).")
        return 0
    out = settings.output_dir / "rashi_money_rank_2027.mp4"
    thumb = out.with_suffix(".jpg")
    card.render(out)
    card.thumbnail(thumb)
    print(f"Rendered {out} and {thumb}")
    publish_at = utc_stamp(when) if a.public else ""
    res = uploader.upload(out, seo, privacy_status="unlisted", publish_at=publish_at, language="te", localizations=mr.localizations())
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(x in (res.error_message or "") for x in STOP_REASONS) else 1
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        set_thumbnail(yt, res.video_id, thumb)
        blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
        print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed)."))
        print(f"VIDEO_ID={res.video_id} GO_LIVE={when:%a %d %b %I:%M %p} IST" if a.public else f"VIDEO_ID={res.video_id} (unlisted test)")
    if a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Money ranking Short scheduled: goes live {when:%a %d %b %I:%M %p} IST.", settings)
    return 0


if __name__ == "__main__":
    sys.exit(main())
