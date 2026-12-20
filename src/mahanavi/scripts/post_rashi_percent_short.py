"""Posts the twelve percentage Shorts (2027 love, money and health out of 100, one per rashi) at random minutes between 9:00 and 10:00 AM IST.

A viewer asked for it in a comment (19 Dec 2026). Owner 2026-12-19 22:06 IST: "make 12 rasis 12 shorts and push them tomorrow morning after 9 am to 10 am randomly. First show me
then wait for approval to push, don't delete any existing". Nothing here runs until the owner approves the cards, the titles and the time plan.

The go-live minutes are drawn once from a fixed seed (the date), so the plan the owner approved is exactly what the run schedules: twelve different minutes between
09:01 and 09:59, at least 2 minutes apart, in a shuffled rashi order. Each Short is uploaded private with its go-live time (YouTube makes it public itself). A private scheduled
video cannot be put in a playlist (409), so `--sync` files the public ones in the series playlist afterwards (a new playlist can answer 404 for a few seconds, so it retries).

    python -m mahanavi.scripts.post_rashi_percent_short --plan --date 2026-12-20        print the time plan, nothing else
    python -m mahanavi.scripts.post_rashi_percent_short --public --date 2026-12-20      render, upload and schedule all twelve
    python -m mahanavi.scripts.post_rashi_percent_short --sync                           file the public ones in the series playlist
    python -m mahanavi.scripts.post_rashi_percent_short --check ID[,ID...]               read-only look at uploaded Shorts

--only 1,5,12 limits a run to those rashis (1 = Mesha .. 12 = Meena; their go-live minutes do not depend on which others are in the run). The duplicate guard
(post ledger plus the channel's recent titles) stops a re-run from posting a rashi twice, and a quota stop ends the run with exit code 2 so the rest can be re-run.
"""
from __future__ import annotations

import argparse
import random
import re
import sys
import time as _time
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_percent as rp
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import STOP_REASONS, check, set_thumbnail, utc_stamp

FIRST_MIN, LAST_MIN, GAP = 1, 59, 2          # minutes after 09:00
START_HOUR = 9
PLAYLIST = (rp.SERIES, rp.SERIES_DESC)


def schedule(day: date, tz: ZoneInfo, seed: str | None = None, hour: int = START_HOUR) -> dict[int, datetime]:
    """{rashi index: go-live time}: 12 distinct minutes in 09:01..09:59, at least GAP minutes apart, shuffled over the rashis. Same day and seed, same plan."""
    rng = random.Random(seed or f"percent-shorts-{day.isoformat()}" + ("" if hour == START_HOUR else f"-{hour}"))
    slots = LAST_MIN - FIRST_MIN - GAP * 11 + 1                     # 38 start slots; adding GAP*i to the i-th sorted pick keeps the gap
    picks = sorted(rng.sample(range(slots), 12))
    minutes = [FIRST_MIN + p + GAP * i for i, p in enumerate(picks)]
    order = list(range(12))
    rng.shuffle(order)
    return {r: datetime.combine(day, time(hour), tzinfo=tz) + timedelta(minutes=m) for r, m in zip(order, minutes)}


def parse_only(text: str) -> list[int]:
    out = []
    for x in re.split(r"[,\s]+", text or ""):
        if not x:
            continue
        if not x.isdigit() or not 1 <= int(x) <= 12:
            raise SystemExit(f"::error::--only takes rashi numbers 1 to 12, got {x!r}.")
        out.append(int(x) - 1)
    return sorted(set(out)) or list(range(12))


def sync(uploader: YouTubeShortsUploader, yt, say=print, tries: int = 3, wait: float = 20.0, max_pages: int = 8) -> int:
    """put every PUBLIC percentage Short that is not yet in the series playlist into it. Never raises."""
    from channels.engine import upload

    try:
        uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        needles = {r: rp.needle(r) for r in range(12)}
        public: dict[int, str] = {}
        token = None
        for _ in range(max_pages):
            r = yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50, pageToken=token).execute()
            for it in r.get("items", []):
                if it.get("status", {}).get("privacyStatus") != "public":
                    continue
                for k, n in needles.items():
                    if n in it["snippet"]["title"]:
                        public.setdefault(k, it["snippet"]["resourceId"]["videoId"])
            token = r.get("nextPageToken")
            if not token:
                break
        if not public:
            say("No percentage Short is public yet, nothing to file.")
            return 0
        pid = upload.find_or_create_playlist(yt, *PLAYLIST, "te")
        have: set[str] = set()
        for n in range(tries):
            try:
                have = set()
                page = None
                for _ in range(4):
                    res = yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50, pageToken=page).execute()
                    have |= {i["snippet"]["resourceId"]["videoId"] for i in res.get("items", [])}
                    page = res.get("nextPageToken")
                    if not page:
                        break
                break
            except Exception as exc:  # noqa: BLE001  a just-created playlist can 404 for a moment
                if n == tries - 1:
                    raise
                say(f"Playlist not ready yet ({type(exc).__name__}); waiting {wait:.0f} s.")
                _time.sleep(wait)
        added = 0
        for k in sorted(public):
            vid = public[k]
            if vid in have:
                say(f"{rp.TRANSLIT[k]}: {vid} is already in {pid}.")
            elif uploader.add_to_playlist(vid, pid):
                added += 1
                say(f"{rp.TRANSLIT[k]}: added {vid} to {pid}.")
            else:
                say(f"{rp.TRANSLIT[k]}: could not add {vid} to {pid}.")
        say(f"{len(public)} public of 12 found, {added} added to the playlist now.")
        return added
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist sync skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return 0


def print_plan(times: dict[int, datetime]) -> None:
    for r, t in sorted(times.items(), key=lambda kv: kv[1]):
        d = rp.build(r)
        print(f"  {t:%a %d %b %I:%M %p} IST  {d['name']:10s} {rp.seo_title(r)}")


def publish_now(settings, video_ids: str, min_gap: float = 2.0, max_gap: float = 4.0, now=None) -> int:
    """owner's call (2026-12-20 13:57 IST "Publish now only", 14:00 "In 2+ mins random intervals"): the first id goes public right now, each next one 2 to 4 minutes
    (random) after the one before, in the order given. Their old go-live times are replaced. Only touches the ids given."""
    from datetime import datetime, timedelta, timezone

    ids = list(dict.fromkeys(i for i in re.split(r"[,\s]+", video_ids or "") if i))
    if not ids:
        print("::error::--publish-now needs video ids.", file=sys.stderr)
        return 1
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    got = {v["id"]: v for v in yt.videos().list(part="status", id=",".join(ids)).execute().get("items", [])}
    rng = random.Random(f"publish-now-{ids[0]}")
    at = now or datetime.now(timezone.utc)
    tz = ZoneInfo(settings.timezone)
    bad = 0
    for n, vid in enumerate(ids):
        v = got.get(vid)
        if not v:
            print(f"::error::{vid} was not found on the channel.", file=sys.stderr)
            bad += 1
            continue
        st = dict(v["status"])
        if n == 0:
            st.pop("publishAt", None)
            st["privacyStatus"] = "public"
            print(f"{vid}: public now")
        else:
            at = at + timedelta(minutes=rng.uniform(min_gap, max_gap))
            st["privacyStatus"] = "private"
            st["publishAt"] = at.replace(microsecond=0).strftime("%Y-%m-%dT%H:%M:%SZ")
            print(f"{vid}: goes public {at.astimezone(tz):%a %d %b %I:%M:%S %p} IST")
        yt.videos().update(part="status", body={"id": vid, "status": st}).execute()
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Shorts to go public at their times (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print the go-live times, then stop")
    ap.add_argument("--only", default="", help="rashi numbers, 1 = Mesha .. 12 = Meena, e.g. 1,5,12 (default: all twelve)")
    ap.add_argument("--date", default=None, help="the day the Shorts go live, YYYY-MM-DD (default: today, IST)")
    ap.add_argument("--hour", type=int, default=START_HOUR, help="the window opens at this hour, IST (default 9: 09:01 to 09:59)")
    ap.add_argument("--seed", default=None, help="another seed for the random minutes (default: from the date)")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); plan and tests only")
    ap.add_argument("--publish-now", metavar="VIDEO_ID", default=None, help="make these uploaded Shorts public right now (drops their go-live time)")
    ap.add_argument("--sync", action="store_true", help="only file the public Shorts in the series playlist")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how uploaded Shorts are set up on YouTube")
    a = ap.parse_args(argv)

    settings = get_settings()
    if a.check:
        return check(settings, a.check)
    if a.publish_now:
        return publish_now(settings, a.publish_now)
    if a.sync:
        up = YouTubeShortsUploader(settings)
        sync(up, up._build_service())  # noqa: SLF001
        return 0
    tz = ZoneInfo(settings.timezone)
    now = datetime.fromisoformat(a.now).astimezone(tz) if a.now else datetime.now(tz)
    day = date.fromisoformat(a.date) if a.date else now.date()
    rashis = parse_only(a.only)
    times = schedule(day, tz, a.seed, a.hour)
    print_plan(times)
    if a.plan:
        return 0
    first = min(times[r] for r in rashis)
    if a.public and first <= now + timedelta(minutes=8):
        print(f"::error::The first go-live time {first:%a %d %b %I:%M %p} is too close or already past. Nothing was uploaded.", file=sys.stderr)
        return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_percent_card as card

    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    done, skipped, failed, stopped = [], [], [], False
    for r in sorted(rashis, key=lambda x: times[x]):                    # earliest go-live first, so a quota stop leaves the latest ones for the re-run
        name = rp.TRANSLIT[r]
        seo = rp.build_seo(r)
        print(f"::group::{name}: {seo.title}")
        try:
            try:
                post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
                posted = is_posted(recent_titles(yt), rp.needle(r))
            except post_ledger.DuplicatePost as dup:
                print(f"SKIP: {dup}")
                posted = True
            if posted:
                print(f"SKIP: {name} is already on the channel (published or scheduled).")
                skipped.append(name)
                continue
            out = settings.output_dir / f"rashi_percent_{r + 1:02d}_{name.lower()}.mp4"
            thumb = out.with_suffix(".jpg")
            card.render(r, out)
            card.thumbnail(r, thumb)
            print(f"Rendered {out} and {thumb}")
            publish_at = utc_stamp(times[r]) if a.public else ""
            res = uploader.upload(out, seo, privacy_status="unlisted", publish_at=publish_at, language="te", localizations=rp.localizations(r))
            if not res.success:
                if "DUPLICATE BLOCKED" in (res.error_message or ""):
                    print(f"SKIP: {res.error_message}")
                    skipped.append(name)
                    continue
                print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
                failed.append(name)
                if any(x in (res.error_message or "") for x in STOP_REASONS):
                    stopped = True
                    break
                continue
            print(f"Uploaded: {res.post_url}")
            if res.video_id:
                set_thumbnail(yt, res.video_id, thumb)
                blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
                print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed)."))
                print(f"VIDEO_ID={res.video_id} GO_LIVE={times[r]:%a %d %b %I:%M %p} IST RASHI={name}" if a.public else f"VIDEO_ID={res.video_id} RASHI={name} (unlisted test)")
            done.append(name)
        finally:
            print("::endgroup::")
    print(f"Summary: {len(done)} uploaded {done}, {len(skipped)} skipped {skipped}, {len(failed)} failed {failed}" + (" (quota or upload limit reached, the rest was not tried)" if stopped else ""))
    if done and a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Percentage Shorts scheduled: {len(done)} of 12 go live {day:%a %d %b} between {a.hour}:00 and {a.hour + 1}:00 IST.", settings)
    if stopped:
        return 2
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
