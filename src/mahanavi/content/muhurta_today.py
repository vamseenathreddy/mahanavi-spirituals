"""Facts and words for the combined daily "నేటి ముహూర్తాలు" Short (owner 2026-12-22: all the muhurta Shorts in one, from 23 Dec 2026).

The times come from the Prokerala panchang for Hyderabad, the same source and numbers as the three separate Rahu Kalam / Shubha Ghadiyalu / Durmuhurtham
Shorts (owner 2026-12-23: this Short runs next to them and must agree with them). The poster loads the day with use_prokerala(); without it, or when Prokerala
does not answer, the local Swiss Ephemeris panchang is used. The card (video/muhurta_today_card.py) draws the facts; this module also words the YouTube title,
description, tags and English localisation. The tithi is always the local sunrise tithi, as in the titles of the three Shorts.

    Shubha ghadiyalu with Prokerala = Abhijit Muhurtham and Amrit Kaal, exactly as the Shubha Ghadiyalu Short shows them (Wednesdays have no Abhijit, and Amrit
    Kaal can be at night).
    Shubha ghadiyalu in the local fallback = Abhijit Muhurtham (when clear of Rahu, Yama, Gulika and Durmuhurtham) plus the first Amrit / Shubh / Labh
    chaughadiya, cut down to the part none of them touches and at least 30 minutes long (two in all, at least one every day of the year).
    Wording on the card tells viewers what to start and what not to start in each period."""
from __future__ import annotations

import datetime as dt
import functools
import re

from mahanavi.content import rashi_daily as rd
from mahanavi.content.alert_seo import telugu_tithi
from mahanavi.content.branding import BRAND_TITLE_SUFFIX
from mahanavi.content.rashi_luck import LuckSeo
from mahanavi.core.models import PanchangData
from mahanavi.images.telugu_text import PANCHANG_LABELS
from mahanavi.panchang.local_provider import HYDERABAD, LocalPanchangProvider

TITLE = "నేటి ముహూర్తాలు"
NAMES = {
    "shubha": "శుభ ఘడియలు", "rahu": "రాహు కాలం", "yama": "యమగండం",
    "gulika": "గుళిక కాలం", "durm": "దుర్ముహూర్తం", "varjyam": "వర్జ్యం",
}
NOTES = {  # one line under the times: what to start and what not to start in each period
    "shubha": "కొత్త పనులు, ప్రయాణాలు ఈ సమయాల్లో మొదలుపెట్టండి",
    "rahu": "కొత్త పనులు, శుభకార్యాలు మొదలుపెట్టకండి",
    "yama": "ప్రయాణాలు, శుభకార్యాలు మొదలుపెట్టకండి",
    "gulika": "శుభకార్యాలు మొదలుపెట్టకండి, పని మళ్లీ మళ్లీ జరుగుతుందని నమ్మకం",
    "durm": "శుభకార్యాలు, కొత్త పనులు మొదలుపెట్టకండి",
    "varjyam": "శుభ పనులు మొదలుపెట్టకండి",
}
NOTES_EN = {
    "shubha": "a good time to start new work and travel",
    "rahu": "avoid starting new work or auspicious events",
    "yama": "avoid travel and auspicious events",
    "gulika": "avoid starting auspicious events; work begun is believed to repeat",
    "durm": "avoid auspicious events and new work",
    "varjyam": "avoid auspicious work",
}
NAMES_EN = {"shubha": "Auspicious times", "rahu": "Rahu Kalam", "yama": "Yamagandam", "gulika": "Gulika Kalam", "durm": "Durmuhurtham", "varjyam": "Varjyam"}
LABEL_EN = {"అభిజిత్ ముహూర్తం": "Abhijit Muhurtham", "అమృత కాలం": "Amrit Kaal", "అమృత ఘడియ": "Amrit Ghadiya", "శుభ ఘడియ": "Shubh Ghadiya",
            "లాభ ఘడియ": "Labh Ghadiya"}
_PROKERALA: dict[dt.date, PanchangData] = {}     # the day's Prokerala data once the poster has loaded it (use_prokerala)
NEEDED = ("rahu_kalam", "yamagandam", "gulika_kalam", "durmuhurtham")     # a Prokerala answer without one of these is not used
SERIES = "Daily Muhurtams (Rahu Kalam, Shubha Ghadiyalu, Durmuhurtham)"     # the channel's existing muhurta playlist (playlist_links.TITLES["muhurtas"])
SERIES_DESC = ("నేటి ముహూర్తాలు: రాహు కాలం, యమగండం, గుళిక కాలం, దుర్ముహూర్తం, వర్జ్యం, శుభ ఘడియలు, ప్రతి రోజూ ఉదయం. "
               "Daily muhurtams in Telugu: Rahu Kalam, Yamagandam, Gulika, Durmuhurtham, Varjyam and good times.")
ENGAGE = "మీ ఊరిలో ఈ సమయాలు ఎలా ఉన్నాయో కామెంట్ చేయండి, ఈ షార్ట్ షేర్ చేయండి."
SUBSCRIBE = "ప్రతి రోజూ ఉదయం ముహూర్తాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, బెల్ ఐకాన్ నొక్కండి."
PLACE_TE = "ఈ సమయాలు హైదరాబాద్ ప్రాంతం ప్రకారం (IST), మీ ఊరిని బట్టి కొన్ని నిమిషాలు తేడా ఉండవచ్చు. సంప్రదాయ పంచాంగ లెక్కల ఆధారంగా ఇచ్చే సాధారణ సమాచారం."
PLACE_EN = "Timings are for Hyderabad (IST); other towns may differ by a few minutes. General information from traditional panchang calculations."
# Own short footers without links: every description goes through strip_links (no links, owner 2026-11-01), which would leave the old footers with dangling headings.
FOOTER_TE = "మహానవి స్పిరిచువల్స్ - తెలుగు భక్తి ఛానల్. ప్రతిరోజు పంచాంగం, రాహు కాలం, శుభ ముహూర్తాలు, మంత్రాలు, భక్తి సమాచారం అందిస్తాము."
FOOTER_EN = "Mahanavi Spirituals is a Telugu devotional channel with daily Panchangam, Rahu Kalam, muhurtams and mantras."
MAX_DESC_BYTES = 4000        # the description we write; YouTube allows 5000 bytes in all (Telugu is 3 bytes a letter) and the card text and hashtags are added on upload


def _t(s: str) -> str:
    """'12:15 PM - 01:38 PM' -> '12:15 PM నుంచి 1:38 PM వరకు' (no leading zeros; several ranges separated by commas stay on separate lines)."""
    out = []
    for part in [p.strip() for p in s.split(",") if p.strip()]:
        a, _, b = part.partition(" - ")
        a, b = re.sub(r"\b0(\d:)", r"\1", a), re.sub(r"\b0(\d:)", r"\1", b)
        out.append(f"{a} నుంచి {b} వరకు")
    return "\n".join(out)


def _mins(s: str) -> list[tuple[int, int]]:
    """'08:05 AM - 09:28 AM, 02:50 PM - 03:35 PM' -> [(485, 568), (890, 935)] minutes after midnight."""
    def one(x: str) -> int:
        t = dt.datetime.strptime(x.strip(), "%I:%M %p")
        return t.hour * 60 + t.minute
    return [(one(a), one(b)) for a, _, b in (part.partition(" - ") for part in s.split(",") if part.strip())]


def _overlap(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


def _fmt(m: int) -> str:
    """Minutes after midnight -> '09:40 AM'."""
    h, mi = divmod(m, 60)
    return f"{(h % 12) or 12:02d}:{mi:02d} {'AM' if h < 12 else 'PM'}"


def _clear_parts(r: tuple[int, int], bad: list[tuple[int, int]], min_len: int = 30) -> list[tuple[int, int]]:
    """The parts of range r that no bad period touches, each at least min_len minutes long."""
    parts = [r]
    for b in bad:
        nxt = []
        for a0, a1 in parts:
            if b[1] <= a0 or b[0] >= a1:
                nxt.append((a0, a1))
                continue
            if a0 < b[0]:
                nxt.append((a0, b[0]))
            if b[1] < a1:
                nxt.append((b[1], a1))
        parts = nxt
    return [x for x in parts if x[1] - x[0] >= min_len]


def _nz(x: str) -> str:
    return re.sub(r"\b0(\d:)", r"\1", x.strip())


def _compact(s: str) -> str:
    """'12:15 PM - 01:38 PM' -> '12:15 PM-1:38 PM' (first range only; for titles)."""
    a, _, b = s.split(",")[0].strip().partition(" - ")
    return f"{_nz(a)}-{_nz(b)}"


def _en(s: str) -> str:
    """'12:15 PM - 01:38 PM, 02:50 PM - 03:35 PM' -> '12:15 PM to 1:38 PM, 2:50 PM to 3:35 PM'."""
    return ", ".join(f"{_nz(a)} to {_nz(b)}" for a, _, b in (p.strip().partition(" - ") for p in s.split(",") if p.strip()))


def missing_fields(data: PanchangData) -> list[str]:
    """The times a card cannot do without that are empty in `data`."""
    return [name for name in NEEDED if not getattr(data, name, "")]


def use_prokerala(day: dt.date, data: PanchangData) -> None:
    """From now on the card and the words for `day` use these Prokerala numbers. Call before anything is built for the day."""
    gaps = missing_fields(data)
    if gaps:
        raise ValueError(f"Prokerala data for {day} lacks {', '.join(gaps)}")
    _PROKERALA[day] = data
    facts.cache_clear()


def _local_good(day: dt.date, prov: LocalPanchangProvider, p: PanchangData) -> list[tuple[str, str]]:
    """The good times of the local fallback: Abhijit and chaughadiya, only the parts no bad period touches."""
    good: list[tuple[str, str]] = []
    bad = [r for x in (p.rahu_kalam, p.yamagandam, p.gulika_kalam, p.durmuhurtham) for r in _mins(x)]
    if p.abhijit_muhurtham and not any(_overlap(_mins(p.abhijit_muhurtham)[0], b) for b in bad):    # left out when it overlaps a bad period: the card must not give two opposite instructions
        good.append(("అభిజిత్ ముహూర్తం", p.abhijit_muhurtham))
    varj = _mins(p.varjyam) if p.varjyam else []
    for name, label in (("Amrit", "అమృత ఘడియ"), ("Shubh", "శుభ ఘడియ"), ("Labh", "లాభ ఘడియ")):       # the part of each daytime chaughadiya that no bad period touches
        if len(good) == 2:
            break
        parts = [x for r in prov.chaughadiya_ranges(day, name).split(", ") if r for x in _clear_parts(_mins(r)[0], bad)]
        parts.sort(key=lambda x: (any(_overlap(x, v) for v in varj), x[0]))                    # a window Varjyam does not touch first, then the earliest
        if parts:
            good.append((label, f"{_fmt(parts[0][0])} - {_fmt(parts[0][1])}"))
    good.sort(key=lambda g: _mins(g[1])[0][0])                                                   # in the order of the day
    return good


@functools.lru_cache(maxsize=64)
def facts(day: dt.date) -> dict:
    prov = LocalPanchangProvider(*HYDERABAD)
    local = prov.fetch(day)
    p = _PROKERALA.get(day)
    if p is None:
        p, source = local, "local"
        good = _local_good(day, prov, local)
    else:
        source = "prokerala"     # the two windows the Shubha Ghadiyalu Short shows, in its order
        good = [(PANCHANG_LABELS[k], v) for k, v in (("abhijit_muhurtham", p.abhijit_muhurtham), ("amrit_kaal", p.amrit_kaal)) if v]
    fmt = lambda t: re.sub(r"^0", "", t.strftime("%I:%M %p"))  # noqa: E731
    brahma = p.brahma_muhurtham.split(",")[0].strip()
    brahma_from = source if brahma else "sunrise"
    if not brahma:  # the traditional rule: it starts 96 minutes before sunrise and lasts 48
        rise = p.sunrise.hour * 60 + p.sunrise.minute
        brahma = f"{_fmt(rise - 96)} - {_fmt(rise - 48)}"
    return {
        "brahma": brahma, "brahma_from": brahma_from,
        "good": good, "rahu": p.rahu_kalam, "yama": p.yamagandam, "gulika": p.gulika_kalam, "durm": p.durmuhurtham,
        "varjyam": p.varjyam, "tithi": local.tithi or "", "sun": f"సూర్యోదయం {fmt(p.sunrise)}  •  సూర్యాస్తమయం {fmt(p.sunset)}", "source": source,
    }


def panels(f: dict) -> list[tuple[str, list[tuple[str, str]]]]:
    """[(key, [(small label, time text)])] in the order shown; a panel with no time is left out."""
    order = [("shubha", [(lab, _t(t)) for lab, t in f["good"]]), ("rahu", [("", _t(f["rahu"]))]), ("yama", [("", _t(f["yama"]))]),
             ("gulika", [("", _t(f["gulika"]))]), ("durm", [("", _t(f["durm"]))]), ("varjyam", [("", _t(f["varjyam"]))])]
    return [(k, rows) for k, rows in order if any(t for _, t in rows)]


def raw_times(f: dict) -> list[tuple[str, str, str]]:
    """[(key, label, raw '12:15 PM - 01:38 PM' text)] for every time on the card, in the order shown."""
    out = [("shubha", lab, t) for lab, t in f["good"]]
    out += [(k, "", f[k]) for k in ("rahu", "yama", "gulika", "durm", "varjyam") if f[k]]
    return out


def needle(day: dt.date) -> str:
    """what the duplicate guard looks for in the channel's titles to know today's card is already there"""
    return f"{TITLE} {rd.date_line(day)}"


def seo_title(day: dt.date) -> str:
    """'నేటి ముహూర్తాలు 23 డిసెంబర్ 2026 బుధవారం | రాహు కాలం 12:15 PM-1:38 PM'; a special tithi (ఏకాదశి, పౌర్ణమి ...) joins the weekday when it still fits
    in 100 characters together with the channel name that is added to every title."""
    f = facts(day)
    base = f"{needle(day)} {rd.weekday(day)}"
    tail = f" | రాహు కాలం {_compact(f['rahu'])}"
    te, special = telugu_tithi(f["tithi"])
    if special and te:
        titled = f"{base}, {te}{tail}"
        if len(titled) + len(BRAND_TITLE_SUFFIX) <= 100:
            return titled
    return base + tail


def title_en(day: dt.date) -> str:
    f = facts(day)
    return f"Today Muhurtham, {rd.EN_DAYS[day.weekday()]} {rd.en_date(day)}: Rahu Kalam {_en(f['rahu'])}, Durmuhurtham, Yamagandam, Gulika, Varjyam, Good Times"[:100]


def _te_lines(f: dict) -> list[str]:
    lines = []
    for key, rows in panels(f):
        for lab, t in rows:
            name = f"{NAMES[key]} ({lab})" if lab else NAMES[key]
            lines.append(f"• {name}: {t.replace(chr(10), ', ')}")
        lines.append(f"  {NOTES[key]}")
    return lines


def _en_lines(f: dict, notes: bool = True) -> list[str]:
    lines = []
    for key in NAMES:
        rows = [(lab, raw) for k, lab, raw in raw_times(f) if k == key]
        for lab, raw in rows:
            name = f"{NAMES_EN[key]} ({LABEL_EN.get(lab, lab)})" if lab else NAMES_EN[key]
            lines.append(f"• {name}: {_en(raw)}")
        if rows and notes:
            lines.append(f"  {NOTES_EN[key].capitalize()}.")
    return lines


def english_block(day: dt.date, compact: bool = False) -> str:
    """The English text: the full version is the English localisation, the compact one (no notes, no subscribe line) sits in the Telugu description."""
    f = facts(day)
    head = f"Today's muhurtham, {rd.EN_DAYS[day.weekday()]} {rd.en_date(day)}: Rahu Kalam, Yamagandam, Gulika Kalam, Durmuhurtham, Varjyam and the auspicious times"
    if compact:
        return f"{head} in one Telugu Short.\n\n" + "\n".join(_en_lines(f, notes=False))
    how = "Abhijit Muhurtham and Amrit Kaal" if f["source"] == "prokerala" else "Abhijit Muhurtham and the best Amrit, Shubh or Labh chaughadiya"
    return (f"{head} ({how}) in one Telugu Short, with what to start and what not to start in each period.\n\n"
            + "\n".join(_en_lines(f)) + f"\n\n{PLACE_EN}\n\nSubscribe to Mahanavi Spirituals and press the bell icon for every morning's muhurtham.")


def build_seo(day: dt.date) -> LuckSeo:
    f = facts(day)
    title = seo_title(day)
    ds, wd = rd.date_line(day), rd.weekday(day)
    te_tithi, _ = telugu_tithi(f["tithi"])
    tithi = f" తిథి: {te_tithi}." if te_tithi else ""
    hook = f"{ds} {wd} నేటి ముహూర్తాలు, అన్నీ ఈ ఒక్క షార్ట్‌లో.{tithi} కొత్త పని మొదలుపెట్టే ముందు ఒకసారి చూసుకోండి."
    search_line = (f"{ds} {wd} - ఈరోజు రాహు కాలం, శుభ ముహూర్తం, దుర్ముహూర్తం {day.year} | "
                   f"Rahu Kalam and muhurtham today, {rd.en_date(day)} {rd.EN_DAYS[day.weekday()]}")
    words = "today rahu kalam, today muhurtham telugu, panchangam today telugu, hyderabad rahu kalam today"
    desc = "\n\n".join([
        f"Daily Muhurtham by Mahanavi Spirituals\n\n{search_line}", hook, f"నేటి ముహూర్తాలు, {ds}:\n" + "\n".join(_te_lines(f)),
        PLACE_TE, f"{ENGAGE}\n{SUBSCRIBE}", FOOTER_TE, english_block(day, compact=True), f"Search: {words}", FOOTER_EN,
    ])
    hashtags = ["#Shorts", "#నేటిముహూర్తాలు", "#రాహుకాలం", "#పంచాంగం", "#TodayMuhurtham"]
    extra = ["నేటి ముహూర్తాలు", "ఈరోజు రాహు కాలం", "రాహు కాలం", "శుభ ఘడియలు", "దుర్ముహూర్తం", "యమగండం", "గుళిక కాలం", "వర్జ్యం", "అభిజిత్ ముహూర్తం",
             f"{ds} రాహు కాలం", "today muhurtham telugu", "rahu kalam today", "panchangam today telugu", "telugu panchangam", "hyderabad rahu kalam"]
    return LuckSeo(title=title, description=desc, hashtags=hashtags, extra_tags=extra)


def localizations(day: dt.date) -> dict[str, dict[str, str]]:
    return {"en": {"title": title_en(day), "description": english_block(day)}}
