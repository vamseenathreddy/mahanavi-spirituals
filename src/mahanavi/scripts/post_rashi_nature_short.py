"""Posts the 2027 "rashis that never forget a betrayal" Short (all twelve rashis out of 100, the top four with a line about their nature). Dispatch only:
the owner sees the sample first.

    python -m mahanavi.scripts.post_rashi_nature_short --dry-run                 render the video and thumbnail only
    python -m mahanavi.scripts.post_rashi_nature_short --public                  post now
    python -m mahanavi.scripts.post_rashi_nature_short --public --at 18:00       upload private, YouTube makes it public at that IST time today
    python -m mahanavi.scripts.post_rashi_nature_short --sync                    after a scheduled release: 2027 playlist and the first comment
    python -m mahanavi.scripts.post_rashi_nature_short --check VIDEO_ID          read-only look at the uploaded Short

The duplicate guard (post ledger plus the channel's recent titles) stops a re-run from posting it twice.
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import card_text
from mahanavi.content import rashi_nature_2027 as T
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import PLAYLIST_2027, check, set_thumbnail, utc_stamp


def add_to_2027_playlist(uploader: YouTubeShortsUploader, yt, video_id: str, say=print) -> bool:
    """never raises: the Short is already live when this runs"""
    from channels.engine import upload

    try:
        pid = upload.find_or_create_playlist(yt, *PLAYLIST_2027, "te")
        have = {i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50).execute().get("items", [])}
        if video_id in have:
            say(f"Playlist: {video_id} is already in {pid}.")
            return True
        ok = uploader.add_to_playlist(video_id, pid)
        say(f"Playlist: {'added to ' + pid if ok else 'not added'}")
        return ok
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return False


def has_own_comment(yt, video_id: str) -> bool:
    mine = yt.channels().list(part="id", mine=True).execute()["items"][0]["id"]
    threads = yt.commentThreads().list(part="snippet", videoId=video_id, maxResults=100).execute().get("items", [])
    return any(t["snippet"]["topLevelComment"]["snippet"].get("authorChannelId", {}).get("value") == mine for t in threads)


def comment_once(uploader: YouTubeShortsUploader, yt, video_id: str, say=print) -> None:
    """a scheduled Short gets no comment at upload time (it is still private), so --sync adds it; never twice, never raises"""
    try:
        if has_own_comment(yt, video_id):
            say("Comment: already there.")
            return
        say("Comment: " + ("posted." if uploader.post_comment(video_id, T.comment_text()) else "not posted (non-fatal)."))
    except Exception as exc:  # noqa: BLE001
        say(f"Note: comment skipped ({type(exc).__name__}: {str(exc)[:160]}).")


def sync(uploader: YouTubeShortsUploader, yt, say=print) -> int:
    uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    for it in yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50).execute().get("items", []):
        if T.NEEDLE in it["snippet"]["title"] and it.get("status", {}).get("privacyStatus") == "public":
            vid = it["snippet"]["resourceId"]["videoId"]
            filed = add_to_2027_playlist(uploader, yt, vid, say)
            comment_once(uploader, yt, vid, say)
            return 0 if filed else 1
    say("This Short is not public yet among the newest uploads; nothing was added.")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="make it public (now, or at --at); otherwise unlisted")
    ap.add_argument("--at", default="", help="go public at this IST time (HH:MM) instead of now")
    ap.add_argument("--date", default="", help="the day for --at, YYYY-MM-DD (default: today, IST)")
    ap.add_argument("--dry-run", action="store_true", help="render only, no YouTube")
    ap.add_argument("--sync", action="store_true", help="after a scheduled release: 2027 playlist and the first comment")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how the Short is set up")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); tests only")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    when = None
    if a.at:
        h, m = (int(x) for x in a.at.split(":"))
        when = datetime.combine(date.fromisoformat(a.date) if a.date else now.date(), time(h, m), tzinfo=tz)
        if when <= now + timedelta(minutes=8):
            print(f"::error::{when:%a %d %b %I:%M %p} IST is too close or already past. Nothing was uploaded.", file=sys.stderr)
            return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_nature_card as card

    seo = T.build_seo()
    out = settings.output_dir / "rashi_nature_2027.mp4"
    if a.dry_run:
        card.render(out)
        card.thumbnail(out.with_suffix(".jpg"))
        print(f"Rendered {out}\n{seo.title}\n{seo.description[:900]}")
        return 0
    if a.sync:
        up = YouTubeShortsUploader(settings)
        return sync(up, up._build_service())  # noqa: SLF001

    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    try:
        post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
        posted = is_posted(recent_titles(yt), T.NEEDLE)
    except post_ledger.DuplicatePost as dup:
        print(f"SKIP: {dup}")
        posted = True
    if posted:
        print("SKIP: this Short is already on the channel (published or scheduled).")
        return 0

    card.render(out)
    thumb = card.thumbnail(out.with_suffix(".jpg"))
    print(f"Rendered {out} and {thumb}")
    # The description already carries every row: the card's own drawn text must not be appended
    # to it a second time (that would also push it past YouTube's 5000 byte limit). The comment gets the rows instead.
    card_text.LAST.clear()
    publish_at = utc_stamp(when) if (a.public and when) else ""
    res = uploader.upload(out, seo, privacy_status="public" if (a.public and not when) else "unlisted", publish_at=publish_at, language="te", localizations=T.localizations())
    if not res.success:
        if "DUPLICATE BLOCKED" in (res.error_message or ""):
            print(f"SKIP: {res.error_message}")
            return 0
        print(f"::error::Rashi nature Short failed: {(res.error_message or '')[:300]}", file=sys.stderr)
        return 1
    vid = res.video_id
    print(f"Uploaded: {res.post_url}")
    # The Short is uploaded: nothing below may turn the run red.
    set_thumbnail(yt, vid, thumb)
    print("Blog post " + ("done." if post_to_blogger(settings, vid, seo.title, seo.full_caption(), publish_at=publish_at) else "skipped (not configured or failed)."))
    if a.public and not when:
        print("Comment: " + ("posted." if uploader.post_comment(vid, T.comment_text()) else "not posted (non-fatal)."))
        add_to_2027_playlist(uploader, yt, vid)
    try:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"2027 rashi betrayal Short {'goes public ' + format(when, '%a %d %b %I:%M %p') + ' IST' if when else 'is posted'}: https://youtube.com/shorts/{vid}", settings)
    except Exception as exc:  # noqa: BLE001
        print(f"Note: Telegram alert skipped ({type(exc).__name__}).")
    print(f"VIDEO_ID={vid}" + (f" GO_LIVE={when:%a %d %b %I:%M %p} IST" if when else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
