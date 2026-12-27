"""Posts the four text-only rashi card Shorts (careful months 2027, Ashtama Shani, powerful rashis 2027, Guru transit) at a fixed morning time.

Owner 2026-12-19 01:19 IST: "do best SEO ... and push all of them tomorrow morning 8 am". The four go live 3 minutes apart from the given time (default 08:00 IST on
the given date): careful 8:00, ashtama 8:03, shakti 8:06, guru 8:09. Each is uploaded private with its go-live time (YouTube makes it public itself). A private,
scheduled video cannot be put in a playlist (409), so `--sync` files the public ones afterwards: Ashtama in the Shani playlist, the others in the 2027 rashi playlist.

    python -m mahanavi.scripts.post_rashi_topics_short --plan --date 2026-12-19           print the go-live times, nothing else
    python -m mahanavi.scripts.post_rashi_topics_short --public --date 2026-12-19         render, upload and schedule all four
    python -m mahanavi.scripts.post_rashi_topics_short --sync                              file the public ones in their playlists
    python -m mahanavi.scripts.post_rashi_topics_short --check ID[,ID...]                  read-only look at uploaded Shorts

--topics ashtama,guru limits the run (the go-live time of a topic does not depend on which others are in the run). The duplicate guard (post ledger plus the channel's
recent titles) stops a re-run from posting a topic twice.
"""
from __future__ import annotations

import argparse
import re
import sys
from datetime import date, datetime, time, timedelta, timezone
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_sadesati as sd
from mahanavi.content import rashi_topics as rt
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

ORDER = ["careful", "ashtama", "shakti", "guru"]
STEP = timedelta(minutes=3)
NEEDLE = {"careful": "ఏ నెలల్లో జాగ్రత్తగా ఉండాలి", "ashtama": "అష్టమ శని, అర్ధాష్టమ శని ఏ రాశికి", "shakti": "అత్యంత శక్తివంతమైన రాశులు", "guru": "గురువు కర్కాటకంలోకి"}
PLAYLIST_2027 = ("రాశి ఫలాలు 2027 | Rashi Phalalu 2027 by Rashi", "2027 రాశి ఫలాలు, జాగ్రత్త నెలలు, శక్తివంతమైన రాశులు, గురు గోచారం: 12 రాశులకు షార్ట్స్. 2027 rashi predictions for all 12 rashis in Telugu.")
STOP_REASONS = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded")


def playlist_for(key: str) -> tuple[str, str]:
    return (sd.SERIES, sd.SERIES_DESC) if key == "ashtama" else PLAYLIST_2027


def utc_stamp(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")


def go_live(day: date, at: str, tz: ZoneInfo) -> dict[str, datetime]:
    h, m = (int(x) for x in at.split(":"))
    first = datetime.combine(day, time(h, m), tzinfo=tz)
    return {k: first + i * STEP for i, k in enumerate(ORDER)}


def parse_topics(text: str) -> list[str]:
    out = [x for x in re.split(r"[,\s]+", text or "") if x]
    bad = [x for x in out if x not in ORDER]
    if bad:
        raise SystemExit(f"::error::unknown topic {bad}; use {ORDER}.")
    return [k for k in ORDER if k in out] or list(ORDER)


def set_thumbnail(yt, video_id: str, thumb, waits=(0, 60, 120, 180), sleep=None) -> None:
    """YouTube can refuse a Short's cover (403) while it is still processing, so a 403 is tried again."""
    import time

    for n, wait in enumerate(waits):
        if wait:
            (sleep or time.sleep)(wait)
        try:
            from googleapiclient.http import MediaFileUpload

            yt.thumbnails().set(videoId=video_id, media_body=MediaFileUpload(str(thumb), mimetype="image/jpeg")).execute()
            print("Custom thumbnail set.")
            return
        except Exception as exc:  # noqa: BLE001  the Short is already uploaded; a thumbnail problem must not fail the run
            if getattr(getattr(exc, "resp", None), "status", None) == 403 and n + 1 < len(waits):
                continue
            print(f"::warning::custom thumbnail skipped ({type(exc).__name__}: {str(exc)[-200:]}).")
            return


def sync(uploader: YouTubeShortsUploader, yt, say=print, max_pages: int = 6) -> int:
    """put every PUBLIC Short of the four that is not yet in its playlist into it. Never raises."""
    from channels.engine import upload

    try:
        uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
        public: dict[str, str] = {}
        token = None
        for _ in range(max_pages):
            r = yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50, pageToken=token).execute()
            for it in r.get("items", []):
                if it.get("status", {}).get("privacyStatus") != "public":
                    continue
                for k, n in NEEDLE.items():
                    if n in it["snippet"]["title"]:
                        public.setdefault(k, it["snippet"]["resourceId"]["videoId"])
            token = r.get("nextPageToken")
            if not token:
                break
        added = 0
        for k, vid in public.items():
            pid = upload.find_or_create_playlist(yt, *playlist_for(k), "te")
            have = {i["snippet"]["resourceId"]["videoId"] for i in yt.playlistItems().list(part="snippet", playlistId=pid, maxResults=50).execute().get("items", [])}
            if vid in have:
                say(f"{k}: {vid} is already in {pid}.")
            elif uploader.add_to_playlist(vid, pid):
                added += 1
                say(f"{k}: added {vid} to {pid}.")
        say(f"{len(public)} public of {len(NEEDLE)} found, {added} added to playlists now.")
        return added
    except Exception as exc:  # noqa: BLE001
        say(f"Note: playlist sync skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        return 0


def check(settings, video_ids: str) -> int:
    ids = list(dict.fromkeys(i for i in re.split(r"[,\s]+", video_ids or "") if i))
    if not ids:
        print("::error::--check needs a video id.", file=sys.stderr)
        return 1
    tz = ZoneInfo(settings.timezone)
    yt = YouTubeShortsUploader(settings)._build_service()  # noqa: SLF001
    got = {v["id"]: v for v in yt.videos().list(part="snippet,status,contentDetails,localizations", id=",".join(ids)).execute().get("items", [])}
    bad = 0
    for vid in ids:
        v = got.get(vid)
        if not v:
            print(f"::error::{vid} was not found on the channel.", file=sys.stderr)
            bad += 1
            continue
        sn, st = v["snippet"], v["status"]
        at = st.get("publishAt")
        when = f" | goes public {datetime.fromisoformat(at.replace('Z', '+00:00')).astimezone(tz):%a %d %b %I:%M %p} IST" if at else ""
        print(f"== {vid} ==\ntitle: {sn['title']}\nprivacy: {st['privacyStatus']}{when} | language {sn.get('defaultLanguage')} / audio {sn.get('defaultAudioLanguage')}")
        print(f"description: {len(sn['description'])} chars | tags: {len(sn.get('tags', []))} | localizations: {sorted(v.get('localizations', {}))} | thumbnails: {sorted(sn['thumbnails'])}")
    if len(ids) > 1:
        print(f"summary: {len(got)} of {len(ids)} found, {sum(1 for v in got.values() if v['status']['privacyStatus'] == 'public')} public, {bad} not found")
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true", help="schedule the Shorts to go public at the given time (otherwise unlisted, not scheduled)")
    ap.add_argument("--plan", action="store_true", help="print the go-live times, then stop")
    ap.add_argument("--topics", default="", help="careful,ashtama,shakti,guru (default: all four)")
    ap.add_argument("--date", default=None, help="the day the Shorts go live, YYYY-MM-DD (default: today, IST)")
    ap.add_argument("--at", default="08:00", help="first go-live time, HH:MM IST")
    ap.add_argument("--now", default=None, help="act as if it were this ISO time (with offset); plan and tests only")
    ap.add_argument("--sync", action="store_true", help="only file the public Shorts in their playlists")
    ap.add_argument("--check", metavar="VIDEO_ID", default=None, help="read-only: show how uploaded Shorts are set up on YouTube")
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
    topics = parse_topics(a.topics)
    times = go_live(day, a.at, tz)
    for k in ORDER:
        print(f"  {k:8s} {times[k]:%a %d %b %I:%M %p} IST  {rt.ALL[k]().title}")
    if a.plan:
        return 0
    if a.public and times[topics[0]] <= now + timedelta(minutes=8):
        print(f"::error::The first go-live time {times[topics[0]]:%a %d %b %I:%M %p} is too close or already past. Nothing was uploaded.", file=sys.stderr)
        return 1

    from mahanavi.content.branding import brand_title
    from mahanavi.publishers import post_ledger
    from mahanavi.video import rashi_text_card as card

    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    done, skipped, failed, stopped = [], [], [], False
    for k in topics:
        t = rt.ALL[k]()
        seo = rt.build_seo(t)
        print(f"::group::{k}: {seo.title}")
        try:
            try:
                post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
                posted = is_posted(recent_titles(yt), NEEDLE[k])
            except post_ledger.DuplicatePost as dup:
                print(f"SKIP: {dup}")
                posted = True
            if posted:
                print(f"SKIP: {k} is already on the channel (published or scheduled).")
                skipped.append(k)
                continue
            out = settings.output_dir / f"rashi_{k}.mp4"
            thumb = settings.output_dir / f"rashi_{k}.jpg"
            card.render(k, out)
            card.thumbnail(k, thumb)
            print(f"Rendered {out} and {thumb}")
            publish_at = utc_stamp(times[k]) if a.public else ""
            res = uploader.upload(out, seo, privacy_status="unlisted", publish_at=publish_at, language="te",
                                  localizations={"en": {"title": t.title_en, "description": seo.description.split("\n\nTell us")[0][-1800:]}})
            if not res.success:
                if "DUPLICATE BLOCKED" in (res.error_message or ""):
                    print(f"SKIP: {res.error_message}")
                    skipped.append(k)
                    continue
                print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
                failed.append(k)
                if any(x in (res.error_message or "") for x in STOP_REASONS):
                    stopped = True
                    break
                continue
            print(f"Uploaded: {res.post_url}")
            if res.video_id:
                set_thumbnail(yt, res.video_id, thumb)
                blogged = post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at=publish_at)
                print("Blog post " + ("scheduled with the video." if blogged else "skipped (Blogger not configured or it failed)."))
                print(f"VIDEO_ID={res.video_id} GO_LIVE={times[k]:%a %d %b %I:%M %p} IST" if a.public else f"VIDEO_ID={res.video_id} (unlisted test)")
            done.append(k)
        finally:
            print("::endgroup::")
    print(f"Summary: {len(done)} uploaded {done}, {len(skipped)} skipped {skipped}, {len(failed)} failed {failed}" + (" (quota or upload limit reached, the rest was not tried)" if stopped else ""))
    if done and a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Rashi Shorts scheduled: {', '.join(done)} go live {day:%a %d %b} from {times[done[0]]:%I:%M %p} IST.", settings)
    if stopped:
        return 2
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
