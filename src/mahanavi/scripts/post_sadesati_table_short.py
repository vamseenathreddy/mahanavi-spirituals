"""Posts the Sade Sati table Short (ఏలినాటి శని కాలవ్యవధి వివరాలు: 12 rashis with dates, status and what రాజయోగం means) on Mahanavi, public.

Owner 2026-12-22 10:47 IST: "Ok do this now", with the title words of the competitor's Short. The duplicate guard (post ledger plus the channel's recent titles) stops a re-run.
    python -m mahanavi.scripts.post_sadesati_table_short --dry-run | --public"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_sadesati as sd
from mahanavi.content.branding import brand_title
from mahanavi.publishers import post_ledger
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.scripts.post_sadesati_short import STOP_REASONS, set_thumbnail
from mahanavi.video import rashi_sadesati_table_card as card


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    settings = get_settings()
    today = dt.datetime.now(ZoneInfo("Asia/Kolkata")).date()
    seo = sd.table_seo(today)
    uploader = YouTubeShortsUploader(settings)
    yt = None if a.dry_run else uploader._build_service()  # noqa: SLF001
    if yt is not None:
        try:
            post_ledger.check(settings.youtube_token_file, brand_title(seo.title), seo.description)
            posted = is_posted(recent_titles(yt), sd.TABLE_NEEDLE)
        except post_ledger.DuplicatePost as dup:
            print(f"SKIP: {dup}")
            posted = True
        if posted:
            print("SKIP: the Sade Sati table Short is already on the channel. Nothing was uploaded.")
            return 0
    out = settings.output_dir / "sadesati_table.mp4"
    thumb = settings.output_dir / "sadesati_table.jpg"
    card.render(today, out)
    card.thumbnail(today, thumb)
    print(f"Rendered {out}")
    if a.dry_run:
        print(seo.title, len(seo.title))
        print(seo.full_caption())
        return 0
    res = uploader.upload(out, seo, privacy_status="public" if a.public else "unlisted", language="te", localizations=sd.table_localizations(today))
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 2 if any(k in (res.error_message or "") for k in STOP_REASONS) else 1
    print(f"Uploaded: {res.post_url}")
    set_thumbnail(yt, res.video_id, thumb)
    print("Blog post " + ("published." if post_to_blogger(settings, res.video_id, seo.title, seo.full_caption(), publish_at="") else "skipped (not configured or failed)."))
    try:
        from channels.engine import upload

        pid = upload.find_or_create_playlist(yt, sd.SERIES, sd.SERIES_DESC, "te")
        print("Added to the Shani playlist." if uploader.add_to_playlist(res.video_id, pid) else "Playlist add skipped.")
    except Exception as exc:  # noqa: BLE001
        print(f"Note: playlist step skipped ({type(exc).__name__}: {str(exc)[:160]}).")
    print(f"VIDEO_ID={res.video_id}")
    if a.public:
        from mahanavi.notifications.telegram_alert import send_telegram_alert

        send_telegram_alert(f"Sade Sati table Short posted: {seo.title}", settings)
    return 0


if __name__ == "__main__":
    sys.exit(main())
