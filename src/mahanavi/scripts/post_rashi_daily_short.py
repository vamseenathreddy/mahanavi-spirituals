"""Posts today's "నేటి రాశి ఫలాలు" Short on the Mahanavi channel (card: video/rashi_daily_card.py, words: content/rashi_daily.py).

    python -m mahanavi.scripts.post_rashi_daily_short --dry-run [--date 2026-12-23]
    POST_SLOT=rashi_daily STATE_FILE=data/beej_state.json python -m mahanavi.scripts.post_rashi_daily_short --public
Skips quietly when today's card is already on the channel. Also posts the blog entry, sets the thumbnail and files the Short in the series playlist."""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from zoneinfo import ZoneInfo

from channels import text_posts
from channels.engine import state as state_mod
from channels.engine import upload as eng_upload
from mahanavi.config import get_settings
from mahanavi.content import rashi_daily as rd
from mahanavi.content.branding import brand_title
from mahanavi.publishers import post_ledger
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import set_thumbnail
from mahanavi.video import rashi_daily_card as card

IST = ZoneInfo("Asia/Kolkata")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--meta-only", action="store_true", help="only make the Facebook and Instagram photo and caption")
    ap.add_argument("--date", default="")
    a = ap.parse_args(argv)
    settings = get_settings()
    day = dt.date.fromisoformat(a.date) if a.date else dt.datetime.now(IST).date()
    if day < text_posts.FIRST_DAY and not (a.dry_run or a.meta_only):
        print("SKIP: the text cards start on 30 Dec.")
        return 0
    seo = rd.build_seo(day)
    print(f"{day}: {seo.title}\n{seo.description[:600]}\n")
    out = settings.output_dir / f"rashi_daily_{day.isoformat()}.mp4"
    try:
        uploader = YouTubeShortsUploader(settings)
        yt = None if a.dry_run or a.meta_only else uploader._build_service()  # noqa: SLF001
        if yt is not None:
            try:
                post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
                if is_posted(recent_titles(yt), rd.needle(day)):
                    print(f"SKIP: today's card ({rd.needle(day)}) is already on the channel.")
                    return 0
            except post_ledger.DuplicatePost as dup:
                print(f"SKIP: {dup}")
                return 0
        thumb = text_posts.still_card("rasi", day, out.with_suffix(".jpg"))
        text_posts.still_video(thumb, out)
        text_posts.prepare("rasi", thumb, seo.title, seo.description)
        print(f"Rendered {out}")
        if a.dry_run or a.meta_only:
            return 0
        res = uploader.upload(out, seo, privacy_status="public" if a.public else "private", language="te", localizations=rd.localizations(day))
        if not res.success:
            if "DUPLICATE BLOCKED" in (res.error_message or ""):
                print(f"SKIP: {res.error_message}")
                return 0
            print(f"FAILED: {res.error_message}", file=sys.stderr)
            print(f"::error::daily rashi Short failed: {(res.error_message or '')[:300]}")
            return 1
        print(f"Uploaded: {res.post_url}")
        vid = res.video_id
        set_thumbnail(yt, vid, thumb)
        print("Blog post " + ("done." if post_to_blogger(settings, vid, seo.title, seo.full_caption()) else "skipped (not configured or failed)."))
        state = state_mod.load()
        state_mod.mark_posted(state, day.isoformat(), f"rashi_daily_{day.isoformat()}", vid, True, dt.datetime.now(IST).isoformat())
        state_mod.save(state)
        try:
            pid = eng_upload.find_or_create_playlist(yt, rd.SERIES, rd.SERIES_DESC, "te")
            print(f"Playlist: {'added' if uploader.add_to_playlist(vid, pid) else 'not added'}")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: could not add to the playlist: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        print(f"::error::daily rashi Short failed: {type(exc).__name__}: {str(exc)[:300]}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
