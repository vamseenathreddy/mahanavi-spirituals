"""Posts today's "నేటి ముహూర్తాలు" Short on the Mahanavi channel: Rahu Kalam, Yamagandam, Gulika, Durmuhurtham, Varjyam and the good times in one card
(card: video/muhurta_today_card.py, words and SEO: content/muhurta_today.py). It runs next to the three separate Rahu Kalam / Shubha / Durmuhurtham Shorts and
takes its times from the same Prokerala panchang (MAHANAVI_PANCHANG_PROVIDER=prokerala); if Prokerala does not answer it uses the local calculation and says so on Telegram.

    python -m mahanavi.scripts.post_muhurta_today_short --dry-run [--date 2026-12-23]
    POST_SLOT=muhurta_today STATE_FILE=data/beej_state.json python -m mahanavi.scripts.post_muhurta_today_short --public
Skips quietly when today's card is already on the channel. Also sets the thumbnail, posts the category comment, the blog entry and files the Short in the muhurtam playlist."""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from zoneinfo import ZoneInfo

from channels import text_posts
from channels.engine import state as state_mod
from channels.engine import upload as eng_upload
from mahanavi.config import get_settings
from mahanavi.content import muhurta_today as C
from mahanavi.content.branding import brand_title
from mahanavi.content.category_comments import build_category_comment
from mahanavi.notifications.telegram_alert import send_telegram_alert
from mahanavi.panchang.factory import get_panchang_provider
from mahanavi.publishers import post_ledger
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_rashi_topics_short import set_thumbnail
from mahanavi.video import muhurta_today_card as card

IST = ZoneInfo("Asia/Kolkata")


def load_panchang(settings, day: dt.date) -> str:  # noqa: ANN001
    """Today's Prokerala numbers, the ones the three timing Shorts post (account 1, then account 2). Returns "prokerala" or "local"."""
    if str(getattr(settings, "panchang_provider", "")).lower() != "prokerala":
        return "local"
    try:
        data = get_panchang_provider(settings).fetch(day)
        C.use_prokerala(day, data)
    except Exception as exc:  # noqa: BLE001
        msg = (f"Today Muhurtalu Short {day}: Prokerala gave no usable data ({type(exc).__name__}: {str(exc)[:150]}), so it uses the local calculation. "
               "Its times can differ by a few minutes from the Rahu Kalam, Shubha Ghadiyalu and Durmuhurtham Shorts.")
        print(f"::warning::{msg}")
        send_telegram_alert(msg, settings)
        return "local"
    return "prokerala"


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
    out = settings.output_dir / f"muhurta_today_{day.isoformat()}.mp4"
    try:
        uploader = YouTubeShortsUploader(settings)
        yt = None if a.dry_run or a.meta_only else uploader._build_service()  # noqa: SLF001
        if yt is not None and is_posted(recent_titles(yt), C.needle(day)):    # asked first, so an already posted day costs no Prokerala credits
            print(f"SKIP: today's card ({C.needle(day)}) is already on the channel.")
            return 0
        print(f"Panchang: {load_panchang(settings, day)}")
        seo = C.build_seo(day)
        print(f"{day}: {seo.title}\n{seo.description[:700]}\n")
        if yt is not None:
            try:
                post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
            except post_ledger.DuplicatePost as dup:
                print(f"SKIP: {dup}")
                return 0
        thumb = text_posts.still_card("muhurta", day, out.with_suffix(".jpg"))
        text_posts.still_video(thumb, out)
        text_posts.prepare("muhurta", thumb, seo.title, seo.description)
        print(f"Rendered {out}")
        if a.dry_run or a.meta_only:
            return 0
        res = uploader.upload(out, seo, privacy_status="public" if a.public else "private", language="te", localizations=C.localizations(day))
        if not res.success:
            if "DUPLICATE BLOCKED" in (res.error_message or ""):
                print(f"SKIP: {res.error_message}")
                return 0
            print(f"FAILED: {res.error_message}", file=sys.stderr)
            print(f"::error::today's muhurta Short failed: {(res.error_message or '')[:300]}")
            return 1
        print(f"Uploaded: {res.post_url}")
        vid = res.video_id
        # The Short is live: whatever follows must never turn the run red or lose the posted marker.
        state = state_mod.load()
        state_mod.mark_posted(state, day.isoformat(), f"muhurta_today_{day.isoformat()}", vid, True, dt.datetime.now(IST).isoformat())
        state_mod.save(state)
        set_thumbnail(yt, vid, thumb)
        try:
            text = build_category_comment("muhurtas", day.toordinal())
            print("Category comment: " + (text if uploader.post_comment(vid, text) else "not posted (non-fatal)"))
        except Exception as exc:  # noqa: BLE001
            print(f"Note: category comment skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        try:
            from mahanavi.database.db import DatabaseManager
            from mahanavi.database.repositories import UploadLogRepository

            UploadLogRepository(DatabaseManager(settings.database_path)).log_upload(vid, "muhurtas", seo.title, day)
        except Exception as exc:  # noqa: BLE001
            print(f"Note: upload log skipped ({type(exc).__name__}: {str(exc)[:160]}).")
        print("Blog post " + ("done." if post_to_blogger(settings, vid, seo.title, seo.full_caption()) else "skipped (not configured or failed)."))
        try:
            pid = settings.playlist_id_muhurtas or eng_upload.find_or_create_playlist(yt, C.SERIES, C.SERIES_DESC, "te")
            print(f"Playlist: {'added' if uploader.add_to_playlist(vid, pid) else 'not added'}")
        except Exception as exc:  # noqa: BLE001
            print(f"WARNING: could not add to the playlist: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 0
    except Exception as exc:  # noqa: BLE001
        print(f"FAILED: {type(exc).__name__}: {exc}", file=sys.stderr)
        print(f"::error::today's muhurta Short failed: {type(exc).__name__}: {str(exc)[:300]}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
