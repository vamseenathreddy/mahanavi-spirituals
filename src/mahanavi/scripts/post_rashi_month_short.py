"""Posts ONE monthly Rashi Phalalu Short (Telugu, static card) per run, in a fixed order, in the daily Purana slot.

Order inside a month: lucky rashis card(s), careful rashis card(s), Rahu-Ketu card (December only), then Mesha .. Meena.
What is next is decided from the channel itself (first item whose title is not in the recent uploads), so a missed day
never skips a card and a re-run never duplicates one. Exit code 3 = nothing due today (before the start date, or the
month is finished), so the workflow falls back to the normal Purana rotation.

    python -m mahanavi.scripts.post_rashi_month_short [--public] [--dry-run] [--only kind:index] [--date YYYY-MM-DD]
"""
from __future__ import annotations

import argparse
import calendar
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from mahanavi.config import get_settings
from mahanavi.content import rashi_monthly as rm
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.publishers.blogger_publisher import post_to_blogger
from mahanavi.publishers.recent_titles import is_posted, recent_titles
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader
from mahanavi.video import rashi_month_short as rms

APPROVED = False  # paused 2026-12-05: owner is considering one long monthly video instead of daily cards; set True to start
# (year, month, judged-from day, first post date, last post date, with the Rahu-Ketu card)
MONTHS = [(2026, 12, 7, date(2026, 12, 7), date(2026, 12, 31), True),
          (2027, 1, 1, date(2026, 12, 29), date(2027, 1, 31), False)]
SERIES = "Monthly Rasi Phalalu 2026-27 | నెలవారీ రాశి ఫలాలు"


def items(data: dict, rahu: bool) -> list[tuple[str, int]]:
    out = [("lucky5", p) for p in range(rms.pages("lucky5", data))] if data["best5"] else []
    out += [("careful3", p) for p in range(rms.pages("careful3", data))] if data["worst3"] else []
    out += [("rahu", 0)] if rahu else []
    return out + [("rashi", i) for i in range(12)]


def labels(kind: str, index: int, data: dict) -> tuple[str, str]:
    """(needle that identifies this card in a title, full title)."""
    m, y, en = data["month_te"], data["year"], calendar.month_name[data["month"]]
    if kind == "rashi":
        c = data["cards"][index]
        needle = f"{c['name']} రాశి {m} {y} రాశి ఫలాలు"
        return needle, f"{needle} | {c['name_en']} Rasi Phalalu {en} {y}"
    if kind in ("lucky5", "careful3"):
        n = len(data["best5"] if kind == "lucky5" else data["worst3"])
        pg, tot = index + 1, rms.pages(kind, data)
        page = f" {pg}/{tot}" if tot > 1 else ""
        if kind == "lucky5":
            needle = f"ఈ {n} రాశుల వారికి అదృష్టం ({m} {y}){page}" if n > 1 else f"{data['cards'][data['best5'][0]]['name']} రాశి వారికి అదృష్టం ({m} {y})"
            return needle, f"{needle} | Lucky Rasis {en} {y}"
        needle = f"ఈ {n} రాశుల వారు జాగ్రత్త ({m} {y}){page}" if n > 1 else f"{data['cards'][data['worst3'][0]]['name']} రాశి వారు జాగ్రత్త ({m} {y})"
        return needle, f"{needle} | Careful Rasis {en} {y}"
    needle = f"రాహు కేతు సంచారం {m} {y}"
    return needle, f"{needle} | Rahu Ketu Transit {en} {y}"


def build_seo(kind: str, index: int, data: dict) -> ShortSeoContent:
    m, y, en = data["month_te"], data["year"], calendar.month_name[data["month"]]
    _needle, title = labels(kind, index, data)
    if kind == "rashi":
        c = data["cards"][index]
        body = "\n".join(f"{lab}: {txt}" for lab, _ico, txt in c["rows"])
        te = (f"{c['name']} రాశి వారికి {m} {y} నెల ఫలితాలు.\n{c['reason']}.\n\n{body}\n\nపరిహారం: {c['mantra']}\n\n"
              "ఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు.")
        en_txt = f"{c['name_en']} monthly horoscope for {en} {y} in Telugu, based on the real transits of Saturn, Jupiter and Rahu. General guidance by Moon sign."
        tags = ["#Shorts", "#రాశిఫలాలు", f"#{c['name']}రాశి", "#MonthlyHoroscope", "#MahanaviSpirituals"]
        words = f"{c['name']} రాశి {m} రాశి ఫలాలు, {c['name_en']} rasi phalalu {en} {y}, {c['name_en']} monthly horoscope telugu, నెలవారీ రాశి ఫలాలు"
    elif kind in ("lucky5", "careful3"):
        good = kind == "lucky5"
        sel = data["best5"] if good else data["worst3"]
        rows = [data["cards"][r] for r in sel]
        body = "\n\n".join(f"{c['name']}\n{c['why'].replace(' | ', chr(10))}\n{c['do']}\n{c['avoid']}" for c in rows)
        head = f"{m} {y} నెలలో గ్రహ సంచారం ప్రకారం అదృష్టం పట్టే రాశులు." if good else f"{m} {y} నెలలో జాగ్రత్తగా ఉండాల్సిన రాశులు."
        te = f"{head}\n\n{body}\n\nపరిహారం: శనివారం శని, గురువారం గురు మంత్రం జపించండి.\n\nఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు."
        en_txt = f"Which rasis are favoured in {en} {y} and which should be careful, based on the real transits of Saturn and Jupiter. General guidance by Moon sign."
        tags = ["#Shorts", "#రాశిఫలాలు", "#అదృష్టరాశులు" if good else "#జాగ్రత్త", "#MonthlyHoroscope", "#MahanaviSpirituals"]
        words = f"{m} రాశి ఫలాలు, {en} {y} rasi phalalu, lucky rasis {en}, careful rasis {en}, అదృష్ట రాశులు, నెలవారీ రాశి ఫలాలు"
    else:
        te = (f"రాహువు మకర రాశిలోకి, కేతువు కర్కాటక రాశిలోకి మారుతున్నారు.\nలాభం ఉండే రాశులు: {', '.join(rm.RASHIS[r][0] for r in data['rahu_good'])}\n"
              f"జాగ్రత్త అవసరమైన రాశులు: {', '.join(rm.RASHIS[r][0] for r in data['rahu_bad'])}\n\nపరిహారం: ఓం రాహవే నమః, ఓం కేతవే నమః\n\n"
              "ఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు.")
        en_txt = f"Rahu Ketu transit {en} {y}: Rahu enters Makara and Ketu enters Karka. Which rasis gain and which should be careful."
        tags = ["#Shorts", "#రాహుకేతు", "#రాశిఫలాలు", "#RahuKetuTransit", "#MahanaviSpirituals"]
        words = f"రాహు కేతు సంచారం {y}, rahu ketu transit {y} telugu, rahu ketu gochar, రాహువు మకరం"
    desc = f"{te}\n\n{en_txt}\n\nప్రతిరోజూ రాశి ఫలాలు, పంచాంగం కోసం Mahanavi Spirituals ను Subscribe చేయండి.\n\nSearch words: {words}."
    return ShortSeoContent(title=title[:100], description=desc, hashtags=tags)


def playlist_ids(yt, month_te: str, year: int, kind: str) -> list[str]:
    """Series playlist plus the one for this card type; created on first use. Any failure just returns what was found."""
    from channels.engine import upload
    want = [(SERIES, "ప్రతి నెలా అన్ని రాశులకు గ్రహ సంచారం ఆధారంగా ఫలితాలు. Monthly rasi phalalu in Telugu for all 12 rasis, based on real planet transits.")]
    if kind == "rashi":
        want.append((f"రాశి ఫలాలు {month_te} {year} | Rasi Phalalu {calendar.month_name[rm.TE_MONTHS.index(month_te)]} {year}",
                     f"{month_te} {year} నెలలో 12 రాశుల ఫలితాలు."))
    elif kind in ("lucky5", "careful3"):
        want.append(("అదృష్ట రాశులు, జాగ్రత్త రాశులు | Lucky and Careful Rasis", "ప్రతి నెలా ఏ రాశులకు అదృష్టం, ఏ రాశులు జాగ్రత్తగా ఉండాలి."))
    else:
        want.append(("రాహు కేతు సంచారం 2026-27 | Rahu Ketu Transit", "రాహు కేతు సంచారం ఏ రాశులకు ఎలా ఉంటుంది."))
    out = []
    for title, desc in want:
        try:
            out.append(upload.find_or_create_playlist(yt, title, desc, "te"))
        except Exception as exc:  # noqa: BLE001
            print(f"Note: playlist '{title}' skipped ({type(exc).__name__}).")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", default=None, help="kind:index of the first month in MONTHS (test, no date gate)")
    ap.add_argument("--date", default=None)
    a = ap.parse_args()
    if not APPROVED:
        print("Rashi monthly Shorts are not approved yet.")
        return 3
    settings = get_settings()
    today = date.fromisoformat(a.date) if a.date else datetime.now(ZoneInfo(settings.timezone)).date()
    uploader = YouTubeShortsUploader(settings)
    yt = None if a.dry_run else uploader._build_service()  # noqa: SLF001
    titles = [] if (a.only or yt is None) else recent_titles(yt)
    pick = None
    for y, mo, sd, first, last, rahu in MONTHS:
        if a.only:
            data = rm.build(y, mo, sd)
            kind, idx = a.only.split(":")
            pick = (data, kind, int(idx))
            break
        if today < first or today > last:
            continue
        data = rm.build(y, mo, sd)
        todo = [(k, i) for k, i in items(data, rahu) if not is_posted(titles, labels(k, i, data)[0])]
        if todo:
            pick = (data, *todo[0])
            break
    if not pick:
        print(f"No rashi Short due on {today}.")
        return 3
    data, kind, idx = pick
    seo = build_seo(kind, idx, data)
    print(f"Card {kind}:{idx}: {seo.title}")
    out = settings.output_dir / f"rashi_{data['year']}_{data['month']:02d}_{kind}_{idx}.mp4"
    if a.dry_run:
        print(seo.full_caption())
        return 0
    rms.render(kind, data, idx, Path(out))
    res = uploader.upload(Path(out), seo, privacy_status="public" if a.public else "unlisted")
    if not res.success:
        print(f"Upload FAILED: {res.error_message}", file=sys.stderr)
        return 1
    print(f"Uploaded: {res.post_url}")
    if res.video_id:
        for pid in playlist_ids(yt, data["month_te"], data["year"], kind):
            try:
                uploader.add_to_playlist(res.video_id, pid)
            except Exception as exc:  # noqa: BLE001
                print(f"Note: add to playlist skipped ({type(exc).__name__}).")
        post_to_blogger(settings, res.video_id, seo.title, seo.full_caption())
    return 0


if __name__ == "__main__":
    sys.exit(main())
