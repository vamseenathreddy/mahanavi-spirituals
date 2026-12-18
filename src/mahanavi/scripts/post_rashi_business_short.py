"""Posts ONE 2027 business Short (one rashi, animated stars) per day, going live inside that day's Abhijit Muhurtham or Amrit Kaal.

Owner 2026-12-18: "post mesharasi today in subhasamayam or amrutha kaalam, do same daily one rasi for next 12 days".
The rashi comes from the date (Mesha on SERIES_START, then one a day for SERIES_DAYS days). The video is rendered here and uploaded
private with a go-live time inside the first clean window left today (good_time: Abhijit or Amrit from the channel's panchang, then the
local ephemeris, then Shubh/Labh as the backup; never inside Rahu Kalam, Yamagandam, Gulika, Durmuhurtham or Varjyam). The channel's own
recent titles and the post ledger stop a second post of the same rashi, so a re-run on the same day does nothing.

    python -m mahanavi.scripts.post_rashi_business_short [--public] [--publish-now] [--plan] [--dry-run] [--rashi N] [--date YYYY-MM-DD]

Without --public the video is uploaded unlisted and not scheduled (a test run). --plan only prints the windows and the chosen time.
--publish-now (owner 2026-12-18 14:57 IST: "post remaining all 11 rasi business series now") uploads the Short as PUBLIC at once, outside the
good-time windows, and still runs the duplicate guard, so running it twice for the same rashi posts it once.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_business_seo as seo_mod
from mahanavi.panchang import good_time as gt
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

SERIES_START = date(2026, 12, 18)          # Mesha goes out on this day, then one rashi a day
SERIES_DAYS = 12                            # one pass through the 12 rashis, then stop
THEME = "emerald"
STOP_REASONS = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded")      # YouTube answers that no further upload will work today


def rashi_for(day: date) -> int:
    return (day - SERIES_START).days % 12


def utc_stamp(t: datetime) -> str:
    """RFC 3339 UTC, the format YouTube's status.publishAt and Blogger's scheduled posts take."""
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def set_thumbnail(yt, video_id: str, thumb: Path) -> bool:
    try:
        from googleapiclient.http import MediaFileUpload

        yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
        print("Custom thumbnail set.")
        return True
    except Exception as exc:  # noqa: BLE001  the Short is already uploaded; a thumbnail problem must not fail the run
        print(f"Note: custom thumbnail skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return False


def sync_series_playlist(uploader: YouTubeShortsUploader, yt, say=print, max_pages: int = 8) -> int:
    """Put every PUBLIC business Short of this series that is not yet in the series playlist into it. YouTube refused to add the
    first Short while it was still private and scheduled (409), so each Short is added by a later run, once it is live.
    Never raises: a playlist problem must not fail a day's post. Returns how many were added."""
    try:
        from channels.engine import upload

        pid = upload.find_or_create_playlist(yt, seo_mod.SERIES, seo_mod.SERIES_DESC, "te")
        have: set[str] = set()
        token = None
        while True:
            r = yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=token).execute()
            have |= {i["snippet"]["resourceId"]["videoId"] for i in r.get("items", [])}
            token = r.get("nextPageToken")
            if not token:
                break
        needles = [n for r in range(12) for n in seo_mod.needles(r)]
        uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        added, token = 0, None
        for _ in range(max_pages):
            r = yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50, pageToken=token).execute()
            for it in r.get("items", []):
                vid = it["snippet"]["resourceId"]["videoId"]
                if vid in have or it.get("status", {}).get("privacyStatus") != "public" or not any(n in it["snippet"]["title"] for n in needles):
                    continue
                if uploader.add_to_playlist(vid, pid):
                    have.add(vid)
                    added += 1
                    say(f"Added {vid} to the series playlist.")
            token = r.get("nextPageToken")
            if not token:
                break
        return added
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist sync skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return 0


def check(settings, video_ids: str) -> int:
    """Read-only look at uploaded Shorts, one id or several separated by commas or spaces: privacy and scheduled go-live, title, language,
    localizations, thumbnail, uploads list, series playlist. The channel's lists are read once however many ids are given. Returns 1 if an
    id is not on the channel."""
    ids = list(dict.fromkeys(i for i in re.split(r"[,\s]+", video_ids or "") if i))
    if not ids:
        print("::error::--check needs a video id (several may be separated by commas).", file=sys.stderr)
        return 1
    tz = ZoneInfo(settings.timezone)
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    found: dict[str, dict] = {}
    for k in range(0, len(ids), 50):                    # videos.list takes at most 50 ids a call
        for v in yt.videos().list(part="snippet,status,contentDetails,localizations", id=",".join(ids[k:k + 50])).execute().get("items", []):
            found[v["id"]] = v
    uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    first = [i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=uploads, maxResults=50).execute().get("items", [])]
    pid = None
    for pl in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", []):
        if pl["snippet"]["title"].strip() == seo_mod.SERIES.strip():
            pid = pl["id"]
    in_playlist: list[str] = []
    if pid:
        token = None
        for _ in range(4):                              # up to 200 videos; the series holds 12
            got = yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=token).execute()
            in_playlist += [i["snippet"]["resourceId"]["videoId"] for i in got.get("items", [])]
            token = got.get("nextPageToken")
            if not token:
                break
    missing = 0
    for video_id in ids:
        v = found.get(video_id)
        if not v:
            print(f"::error::{video_id} was not found on the channel.", file=sys.stderr)
            missing += 1
            continue
        if len(ids) > 1:
            print(f"== {video_id} ==")
        sn, st = v["snippet"], v["status"]
        at = st.get("publishAt")
        when = f" | goes public {datetime.fromisoformat(at.replace('Z', '+00:00')).astimezone(tz):%a %d %b %I:%M %p} IST" if at else ""
        print(f"title: {sn['title']}")
        print(f"privacy: {st['privacyStatus']}{when}")
        print(f"language: {sn.get('defaultLanguage')} / audio {sn.get('defaultAudioLanguage')} | duration {v['contentDetails']['duration']}")
        print(f"description: {len(sn['description'])} chars | tags: {len(sn.get('tags', []))} | first line: {sn['description'].splitlines()[0][:90]}")
        print(f"localizations: {sorted(v.get('localizations', {}))} | thumbnails: {sorted(sn['thumbnails'])}")
        print(f"uploads list (newest 50): this Short {'IS' if video_id in first else 'is NOT'} in it, at position {first.index(video_id) + 1 if video_id in first else '-'}")
        if pid:
            print(f"series playlist {pid}: {len(in_playlist)} video(s), this Short {'IS' if video_id in in_playlist else 'is NOT'} in it, "
                  f"{in_playlist.count(video_id)} time(s)")
        else:
            print("series playlist: not found on page 1 of the channel's playlists")
    if len(ids) > 1:
        public = sum(1 for v in found.values() if v["status"]["privacyStatus"] == "public")
        filed = sum(1 for i in ids if i in found and i in in_playlist)
        print(f"summary: {len(found)} of {len(ids)} found, {public} public, {filed} in the series playlist, {missing} not found")
    return 1 if missing else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Short to go public inside today's window (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print today's windows and the chosen go-live time, then stop")
    ap.add_argument("--dry-run", action="store_true", help="render the video and print the text, no upload")
    ap.add_argument("--publish-now", action="store_true", help="upload as PUBLIC at once, outside the good-time windows (the owner's call); the duplicate guard still runs")
    ap.add_argument("--rashi", type=int, default=None, help="force one rashi (0 = Mesha), ignoring the series window and the duplicate check")
    ap.add_argument("--date", default=None, help="act as if today were this date (YYYY-MM-DD)")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); plan and tests only")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how an uploaded Short (or several, separated by commas) is set up on YouTube, then stop")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    today = date.fromisoformat(a.date) if a.date else now.date()
    if a.rashi is None and not 0 <= (today - SERIES_START).days < SERIES_DAYS:
        print("SKIP: outside the 12-day series window.")
        if not (a.plan or a.dry_run) and 0 <= (today - SERIES_START).days < SERIES_DAYS + 3:
            up = YouTubeShortsUploader(settings)
            sync_series_playlist(up, up._build_service())  # noqa: SLF001  the last Short goes live on the final day
        return 0
    rashi = a.rashi if a.rashi is not None else rashi_for(today)
    needle, title = seo_mod.labels(rashi)
    seo = seo_mod.build_seo(rashi)
    print(f"Rashi {rashi}: {title}")

    # The duplicate guard comes BEFORE the good-time windows. A rashi that is already on the channel is a clean SKIP whatever the time: a late
    # backup run (GitHub's schedule ran one at 16:18 IST on 18 Dec 2026, after the day's windows had closed) used to fail with "no window is
    # left" for a Short that was long posted, and every skipping run spent Prokerala credits on windows it did not need.
    uploader = None if a.plan else YouTubeShortsUploader(settings)
    yt = None
    if uploader is not None and not a.dry_run:
        yt = uploader._build_service()  # noqa: SLF001
        if a.rashi is None or a.publish_now:                # a forced rashi skips the guard, except when posting now: then a re-run must not double-post
            from mahanavi.content.branding import brand_title
            from mahanavi.publishers import post_ledger

            try:
                post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
                posted = is_posted(recent_titles(yt), *seo_mod.needles(rashi))
            except post_ledger.DuplicatePost as dup:
                print(f"SKIP: {dup}")
                posted = True
            if posted:
                print(f"SKIP: {needle} is already on the channel (published or scheduled).")
                sync_series_playlist(uploader, yt)
                return 0

    srcs, pick = None, None
    if a.publish_now:
        print("Go-live: at once, public now (the owner asked for it; the good-time windows are not used).")
        if a.plan:
            return 0
    else:
        srcs = gt.sources(today, settings)
        pick = gt.choose_from(srcs, now)
        print(f"Go-live: {pick[2]:%a %d %b %I:%M %p} IST, inside {pick[1].text()} ({pick[0]})" if pick else "Go-live: no clean window is left today.")
        if a.plan:
            return 0 if pick else 1
        if a.public and not pick and not a.dry_run:
            print(f"::error::No Abhijit, Amrit or Shubh/Labh window is left today for {title}. Nothing was uploaded.", file=sys.stderr)
            return 1

    from mahanavi.video import rashi_business_anim as anim

    out = settings.output_dir / f"rashi_business_{rashi:02d}.mp4"
    thumb = settings.output_dir / f"rashi_business_{rashi:02d}.jpg"
    anim.render(rashi, out, theme=THEME)
    anim.thumbnail(rashi, thumb, theme=THEME)
    print(f"Rendered {out} and {thumb}")
    if a.dry_run:
        print(seo.full_caption())
        return 0

    publish_at = ""
    if a.public and not a.publish_now:
        pick = gt.choose_from(srcs, now if a.now else datetime.now(tz))     # rendering took a while: take the first slot that is still ahead
        if not pick:
            print(f"::error::The window closed while the video was rendering ({title}). Nothing was uploaded.", file=sys.stderr)
            return 1
        publish_at = utc_stamp(pick[2])
        print(f"Scheduled go-live: {pick[2]:%a %d %b %I:%M %p} IST inside {pick[1].text()} ({pick[0]})")

    res = uploader.upload(out, seo, privacy_status="public" if a.publish_now else "unlisted", publish_at=publish_at, language="te",
                          localizations=seo_mod.localizations(rashi))
    if not res.success:
        if "DUPLICATE BLOCKED" in (res.error_message or ""):     # the ledger already holds this exact Short: nothing to do, not a failure
            print(f"SKIP: {res.error_message}")
            sync_series_playlist(uploader, yt)
            return 0
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(k in (res.error_message or "") for k in STOP_REASONS) else 1     # 2: the daily quota or upload limit is used up, trying more rashis is pointless
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        set_thumbnail(yt, res.video_id, thumb)
        blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
        print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed; see the warning above)."))
        print(f"VIDEO_ID={res.video_id}")
        if publish_at and pick:
            from mahanavi.notifications.telegram_alert import send_telegram_alert

            send_telegram_alert(f"Business Short ready: {title}\nGoes live {pick[2]:%a %d %b %I:%M %p} IST, inside {pick[1].text()}.\n{res.post_url}", settings)
        elif a.publish_now:
            from mahanavi.notifications.telegram_alert import send_telegram_alert

            send_telegram_alert(f"Business Short is live now: {title}\n{res.post_url}", settings)
    sync_series_playlist(uploader, yt)               # yesterday's Short is public by now: put it in the series playlist
    return 0


if __name__ == "__main__":
    sys.exit(main())
