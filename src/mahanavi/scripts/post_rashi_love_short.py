"""Posts the twelve 2027 LOVE LIFE Shorts (one per rashi), scheduled to go live inside ONE day's Abhijit Muhurtham, and keeps their series playlist.

Owner 2026-12-18 22:21 IST: "make playlist and publish all tomorrow morning in abhijit muhurtam". The twelve go live 3 minutes apart (Mesha first,
Meena last) inside the first clean piece of that day's Abhijit Muhurtham from the channel's own panchang (never inside Rahu Kalam, Yamagandam,
Gulika, Durmuhurtham or Varjyam); if the piece is too short for 3 minutes each, the gap shrinks, down to all twelve in one minute. Each Short is
uploaded private with that go-live time (YouTube flips it public), so nothing needs to run at the time itself. YouTube refuses to put a private,
scheduled video in a playlist (409), so the playlist is filled by `--sync` once the Shorts are public.

    python -m mahanavi.scripts.post_rashi_love_short --plan --date 2026-12-19           print the windows and the 12 go-live times, nothing else
    python -m mahanavi.scripts.post_rashi_love_short --public --date 2026-12-19         render, upload and schedule all twelve (and make the playlist)
    python -m mahanavi.scripts.post_rashi_love_short --sync                              file every public love Short in the series playlist
    python -m mahanavi.scripts.post_rashi_love_short --check ID[,ID...]                  read-only look at uploaded Shorts

Without --public the Shorts are uploaded unlisted and not scheduled (a test). --rashi 0,3 limits the run (the go-live time of a rashi does not depend
on which others are in the run). The duplicate guard (post ledger plus the channel's recent titles) stops a re-run from posting a rashi twice.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_love_seo as seo_mod
from mahanavi.panchang import good_time as gt
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

STOP_REASONS = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded")      # YouTube answers that no further upload will work today
STEP = timedelta(minutes=3)                                                        # gap between two go-live times


def utc_stamp(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def parse_rashis(text: str) -> list[int]:
    out = [int(x) for x in re.split(r"[,\s]+", text or "") if x != ""]
    if any(not 0 <= r <= 11 for r in out):
        raise SystemExit("::error::rashi numbers run from 0 (Mesha) to 11 (Meena).")
    return list(dict.fromkeys(out)) or list(range(12))


def abhijit_slots(srcs, n: int = 12, step: timedelta = STEP):
    """(source name, window, [n go-live times]) from the first source that has a clean piece of Abhijit Muhurtham, else None. The times start
    gt.SETTLE after the piece opens and keep gt.TAIL clear of its end; the gap is `step`, or less when the piece is short."""
    for name, wins in srcs:
        for w in sorted((w for w in wins if w.label.lower().startswith("abhijit")), key=lambda w: w.start):
            first, last = gt._ceil_minute(w.start + gt.SETTLE), w.end - gt.TAIL      # noqa: SLF001
            if last < first:
                continue
            gap = min(step, timedelta(minutes=int((last - first).total_seconds() // 60 // max(1, n - 1))))
            return name, w, [first + i * gap for i in range(n)]
    return None


def set_thumbnail(yt, video_id: str, thumb: Path) -> bool:
    try:
        from googleapiclient.http import MediaFileUpload

        yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
        print("Custom thumbnail set.")
        return True
    except Exception as exc:  # noqa: BLE001  the Short is already uploaded; a thumbnail problem must not fail the run
        print(f"Note: custom thumbnail skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return False


def series_playlist(yt) -> str:
    from channels.engine import upload

    return upload.find_or_create_playlist(yt, seo_mod.SERIES, seo_mod.SERIES_DESC, "te")


def sync_series_playlist(uploader: YouTubeShortsUploader, yt, say=print, max_pages: int = 8) -> int:
    """Put every PUBLIC love Short of the series that is not yet in the series playlist into it. Never raises. Returns how many were added."""
    try:
        pid = series_playlist(yt)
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
        say(f"Series playlist {pid}: {len(have)} video(s) in it, {added} added now.")
        return added
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist sync skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return 0


def check(settings, video_ids: str) -> int:
    """Read-only look at uploaded love Shorts: privacy and go-live, title, language, localizations, thumbnails, series playlist."""
    ids = list(dict.fromkeys(i for i in re.split(r"[,\s]+", video_ids or "") if i))
    if not ids:
        print("::error::--check needs a video id (several may be separated by commas).", file=sys.stderr)
        return 1
    tz = ZoneInfo(settings.timezone)
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    found: dict[str, dict] = {}
    for k in range(0, len(ids), 50):
        for v in yt.videos().list(part="snippet,status,contentDetails,localizations", id=",".join(ids[k:k + 50])).execute().get("items", []):
            found[v["id"]] = v
    pid, in_playlist = None, []
    for pl in yt.playlists().list(part="snippet", mine=True, maxResults=50).execute().get("items", []):
        if pl["snippet"]["title"].strip() == seo_mod.SERIES.strip():
            pid = pl["id"]
    if pid:
        token = None
        for _ in range(4):
            got = yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=token).execute()
            in_playlist += [i["snippet"]["resourceId"]["videoId"] for i in got.get("items", [])]
            token = got.get("nextPageToken")
            if not token:
                break
    missing = 0
    for vid in ids:
        v = found.get(vid)
        if not v:
            print(f"::error::{vid} was not found on the channel.", file=sys.stderr)
            missing += 1
            continue
        sn, st = v["snippet"], v["status"]
        at = st.get("publishAt")
        when = f" | goes public {datetime.fromisoformat(at.replace('Z', '+00:00')).astimezone(tz):%a %d %b %I:%M %p} IST" if at else ""
        print(f"== {vid} ==\ntitle: {sn['title']}\nprivacy: {st['privacyStatus']}{when}")
        print(f"language: {sn.get('defaultLanguage')} / audio {sn.get('defaultAudioLanguage')} | duration {v['contentDetails']['duration']}")
        print(f"description: {len(sn['description'])} chars | tags: {len(sn.get('tags', []))} | localizations: {sorted(v.get('localizations', {}))} | thumbnails: {sorted(sn['thumbnails'])}")
        print(f"series playlist {pid}: this Short {'IS' if vid in in_playlist else 'is NOT'} in it")
    if len(ids) > 1:
        print(f"summary: {len(found)} of {len(ids)} found, {sum(1 for v in found.values() if v['status']['privacyStatus'] == 'public')} public, "
              f"{sum(1 for i in ids if i in in_playlist)} in the series playlist, {missing} not found")
    return 1 if missing else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Shorts to go public inside the day's Abhijit Muhurtham (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print the windows and the go-live times, then stop")
    ap.add_argument("--dry-run", action="store_true", help="render the first video and print its text, no upload")
    ap.add_argument("--rashi", default="", help="rashi numbers, 0 = Mesha ... 11 = Meena, such as 0,3,7 (default: all twelve)")
    ap.add_argument("--date", default=None, help="the day the Shorts go live, YYYY-MM-DD (default: tomorrow, IST)")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); plan and tests only")
    ap.add_argument("--sync", action="store_true", help="only file the public love Shorts in the series playlist")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how uploaded Shorts are set up on YouTube, then stop")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    if a.sync:
        up = YouTubeShortsUploader(settings)
        sync_series_playlist(up, up._build_service())  # noqa: SLF001
        return 0
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    day = date.fromisoformat(a.date) if a.date else now.date() + timedelta(days=1)
    rashis = parse_rashis(a.rashi)

    pick = abhijit_slots(gt.sources(day, settings))
    if not pick:
        print(f"::error::{day:%a %d %b %Y} has no clean Abhijit Muhurtham window. Nothing was uploaded.", file=sys.stderr)
        return 1
    src, win, times = pick
    print(f"Go-live day {day:%a %d %b %Y}: {win.text()} ({src}); {len(times)} Shorts from {times[0]:%I:%M %p} to {times[-1]:%I:%M %p} IST, "
          f"{int((times[1] - times[0]).total_seconds() // 60) if len(times) > 1 else 0} minute(s) apart")
    for r in range(12):
        print(f"  {r:2d} {seo_mod.ENGLISH[r]:10s} {times[r]:%I:%M %p}  {seo_mod.seo_title(r)}")
    if a.plan:
        return 0
    if a.public and times[0] <= now + gt.LEAD:
        print(f"::error::The first go-live time {times[0]:%a %d %b %I:%M %p} is too close or already past. Nothing was uploaded.", file=sys.stderr)
        return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_business_anim as engine
    from mahanavi.video import rashi_love_anim as anim

    uploader = YouTubeShortsUploader(settings)
    yt = None if a.dry_run else uploader._build_service()  # noqa: SLF001
    if yt is not None:
        try:
            print(f"Series playlist ready: {series_playlist(yt)}")
        except Exception as exc:  # noqa: BLE001  the playlist is filled later anyway
            print(f"Note: series playlist not created yet ({type(exc).__name__}: {str(exc)[:160]}).")
    done, skipped, failed, stopped = [], [], [], False
    for r in rashis:
        seo = seo_mod.build_seo(r)
        print(f"::group::Rashi {r} {seo_mod.ENGLISH[r]}: {seo.title}")
        try:
            if yt is not None:
                try:
                    post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
                    posted = is_posted(recent_titles(yt), *seo_mod.needles(r))
                except post_ledger.DuplicatePost as dup:
                    print(f"SKIP: {dup}")
                    posted = True
                if posted:
                    print(f"SKIP: {seo_mod.ENGLISH[r]} is already on the channel (published or scheduled).")
                    skipped.append(r)
                    continue
            out = settings.output_dir / f"rashi_love_{r:02d}.mp4"
            thumb = settings.output_dir / f"rashi_love_{r:02d}.jpg"
            engine.render(r, out, theme="love", cls=anim.LoveScene)
            engine.thumbnail(r, thumb, theme="love", cls=anim.LoveScene)
            print(f"Rendered {out} and {thumb}")
            if a.dry_run:
                print(seo.full_caption())
                return 0
            publish_at = utc_stamp(times[r]) if a.public else ""
            res = uploader.upload(out, seo, privacy_status="unlisted", publish_at=publish_at, language="te", localizations=seo_mod.localizations(r))
            if not res.success:
                if "DUPLICATE BLOCKED" in (res.error_message or ""):
                    print(f"SKIP: {res.error_message}")
                    skipped.append(r)
                    continue
                print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
                failed.append(r)
                if any(k in (res.error_message or "") for k in STOP_REASONS):
                    stopped = True                      # the daily quota or upload limit is used up: trying more is pointless
                    break
                continue
            print(f"Uploaded: {res.post_url}")
            if res.video_id:
                set_thumbnail(yt, res.video_id, thumb)
                blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
                print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed)."))
                print(f"VIDEO_ID={res.video_id} GO_LIVE={times[r]:%a %d %b %I:%M %p} IST" if a.public else f"VIDEO_ID={res.video_id} (unlisted test)")
            done.append(r)
        finally:
            print("::endgroup::")
    print(f"Summary: {len(done)} uploaded {done}, {len(skipped)} skipped {skipped}, {len(failed)} failed {failed}" + (" (quota or upload limit reached, the rest was not tried)" if stopped else ""))
    if done and a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Love life Shorts scheduled: {len(done)} of 12 go live {day:%a %d %b} from {times[0]:%I:%M %p} to {times[-1]:%I:%M %p} IST, "
                            f"inside {win.text()}.", settings)
    if stopped:
        return 2
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
