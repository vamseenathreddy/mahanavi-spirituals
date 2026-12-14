"""Posts ONE "2027 lo ye rasi variki ela untundi" Short (Telugu card: 12 months, star rating out of 5 for each) per run.

The rashi is the next one in the 12-day cycle, Mesha first (SERIES_START). Nothing is stored: the day number picks the rashi, and the channel's
recent titles stop a second post of the same rashi on the same cycle.

    python -m mahanavi.scripts.post_rashi_year_short [--public] [--dry-run] [--rashi N] [--date YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_year as ry
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.video import rashi_year_short as rys

SERIES_START = date(2026, 12, 14)          # Mesha goes out on this day, then one rashi a day
SERIES_DAYS = 12                            # owner 2026-12-14: one pass through the 12 rashis, then stop
SERIES = "2027 రాశి ఫలితాలు | 2027 Rasi Phalalu"


def rashi_for(day: date) -> int:
    return (day - SERIES_START).days % 12


def labels(rashi: int) -> tuple[str, str]:
    c = ry.build(rashi)
    needle = f"{c['disp']} రాశి {ry.YEAR} ఫలితాలు"
    return needle, f"{needle} | {c['name_en']} Rasi {ry.YEAR} Yearly Horoscope Telugu #Shorts"


def build_seo(rashi: int) -> ShortSeoContent:
    d = ry.build(rashi)
    _needle, title = labels(rashi)
    rows = "\n".join(f"{m['month_te']}: {'★' * m['stars']}{'☆' * (5 - m['stars'])}  {m['phrase']}" for m in d["months"])
    te = (f"{d['disp']} రాశి వారికి {ry.YEAR} లో నెల నెలా ఎలా ఉంటుందో 5 నక్షత్రాల్లో చూడండి.\n\n{rows}\n\n"
          f"మీకు బాగా కలిసొచ్చే నెల: {', '.join(d['best_months'][:2])}\n\n"
          "రేపటి రాశి ఫలితాల కోసం సబ్‌స్క్రైబ్ చేసి, నోటిఫికేషన్ ఆల్ ఆన్ చేయండి. రోజుకో రాశి చొప్పున 12 రాశుల ఫలితాలు వస్తాయి.\n"
          "మీ రాశి ఏదో కామెంట్ చేయండి, మీ ఫలితం కూడా చూసుకోండి.\n\n"
          "ఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు.")
    en = (f"{d['name_en']} ({d['disp']}) rasi {ry.YEAR} yearly horoscope in Telugu: a star rating out of 5 for every month, from the real transits of "
          "Saturn, Jupiter, Rahu and Ketu. Subscribe and turn on all notifications for the next rasi tomorrow. General guidance by Moon sign.")
    words = (f"{d['disp']} రాశి {ry.YEAR} ఫలితాలు, {d['name_en']} rasi {ry.YEAR} telugu, {ry.YEAR} రాశి ఫలాలు, {ry.YEAR} yearly horoscope telugu, "
             f"{d['name_en']} horoscope {ry.YEAR}, 2027 rasi phalalu, రాశి ఫలాలు 2027")
    desc = f"{te}\n\n{en}\n\nSearch: {words}"
    return ShortSeoContent(title=title[:100], description=desc, hashtags=["#Shorts", "#రాశిఫలాలు", f"#{d['disp']}రాశి", "#2027రాశిఫలాలు", "#MahanaviSpirituals"])


def playlist_ids(yt) -> list[str]:
    from channels.engine import upload
    try:
        return [upload.find_or_create_playlist(yt, SERIES, "2027 లో 12 రాశులకు నెలవారీ ఫలితాలు, 5 నక్షత్రాల రేటింగ్ తో. Month by month 2027 rasi phalalu in Telugu.", "te")]
    except Exception as exc:  # noqa: BLE001
        print(f"Note: playlist skipped ({type(exc).__name__}).")
        return []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--rashi", type=int, default=None, help="force one rashi (0 = Mesha), ignoring the day and the duplicate check")
    ap.add_argument("--date", default=None)
    a = ap.parse_args()
    settings = get_settings()
    today = date.fromisoformat(a.date) if a.date else datetime.now(ZoneInfo(settings.timezone)).date()
    if a.rashi is None and not 0 <= (today - SERIES_START).days < SERIES_DAYS:
        print("SKIP: outside the 12-day series window.")
        return 0
    rashi = a.rashi if a.rashi is not None else rashi_for(today)
    seo = build_seo(rashi)
    print(f"Rashi {rashi}: {seo.title}")
    if a.dry_run:
        print(seo.full_caption())
        return 0
    uploader = YouTubeShortsUploader(settings)
    yt = uploader._build_service()  # noqa: SLF001
    if a.rashi is None and is_posted(recent_titles(yt), labels(rashi)[0]):
        print(f"SKIP: {labels(rashi)[0]} is already on the channel.")
        return 0
    out = settings.output_dir / f"rashi_year_{ry.YEAR}_{rashi:02d}.mp4"
    rys.render(rashi, Path(out))
    res = uploader.upload(Path(out), seo, privacy_status="public" if a.public else "unlisted")
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 1
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        for pid in playlist_ids(yt):
            try:
                uploader.add_to_playlist(res.video_id, pid)
            except Exception as exc:  # noqa: BLE001
                print(f"Note: add to playlist skipped ({type(exc).__name__}).")
        post_to_blogger(settings, res.video_id, seo.title, seo.full_caption())
    return 0


if __name__ == "__main__":
    sys.exit(main())
