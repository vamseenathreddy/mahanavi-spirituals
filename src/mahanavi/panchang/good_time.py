"""Auspicious publishing windows for one day: Abhijit Muhurtham and Amrit Kaal, with every inauspicious period cut out.

Owner 2026-12-18: the business Shorts go live "in Subha Samayam or Amrita Kaalam". A window counts only where it is clear of
Rahu Kalam, Yamagandam, Gulika Kalam, Durmuhurtham and Varjyam, and inside the hours people are awake (WAKING). The channel's own
panchang provider is asked first, so the times agree with the daily Shubha Ghadiyalu Short; the local Swiss Ephemeris provider
(no API, no quota) is the fallback when that provider is down or has no usable window.
"""
from __future__ import annotations

import re
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import date, datetime, time, timedelta
from typing import Any
from zoneinfo import ZoneInfo

IST = ZoneInfo("Asia/Kolkata")
WAKING = (time(6, 30), time(21, 0))        # windows are clipped to these hours
MIN_CLEAN = timedelta(minutes=12)          # a clean piece shorter than this is not worth using
LEAD = timedelta(minutes=8)                # the upload and YouTube's own processing need this much room before going live
TAIL = timedelta(minutes=5)                # never schedule the last minutes of a window
SETTLE = timedelta(minutes=3)              # inside a window that has not begun, go live this long after it opens
BUSY_FIELDS = ("rahu_kalam", "yamagandam", "gulika_kalam", "durmuhurtham", "varjyam")

_PAIR = re.compile(r"(\d{1,2}:\d{2}\s*[AaPp][Mm])\s*-\s*(\d{1,2}:\d{2}\s*[AaPp][Mm])")


@dataclass(frozen=True)
class Window:
    label: str
    start: datetime
    end: datetime

    def text(self) -> str:
        return f"{self.label} {self.start:%I:%M %p} - {self.end:%I:%M %p}"


def _at(day: date, raw: str, tz: ZoneInfo) -> datetime:
    t = datetime.strptime(re.sub(r"\s+", " ", raw.strip().upper()), "%I:%M %p").time()
    return datetime.combine(day, t, tz)


def parse_ranges(text: str, day: date, tz: ZoneInfo = IST) -> list[tuple[datetime, datetime]]:
    """'11:50 AM - 12:34 PM, 05:10 PM - 06:41 PM' -> [(start, end), ...] on `day` (an end before its start is the next day)."""
    out: list[tuple[datetime, datetime]] = []
    for a, b in _PAIR.findall(text or ""):
        s, e = _at(day, a, tz), _at(day, b, tz)
        if e <= s:
            e += timedelta(days=1)
        out.append((s, e))
    return out


def subtract(start: datetime, end: datetime, busy: Iterable[tuple[datetime, datetime]]) -> list[tuple[datetime, datetime]]:
    """The pieces of [start, end) that no busy span touches."""
    pieces = [(start, end)]
    for bs, be in busy:
        nxt: list[tuple[datetime, datetime]] = []
        for s, e in pieces:
            if be <= s or bs >= e:
                nxt.append((s, e))
                continue
            if bs > s:
                nxt.append((s, bs))
            if be < e:
                nxt.append((be, e))
        pieces = nxt
    return pieces


def good_windows(day: date, data: Any, *, spans: Iterable[tuple[str, str]] | None = None, tz: ZoneInfo = IST) -> list[Window]:
    """Clean pieces of the given (label, "HH:MM AM - HH:MM PM, ...") spans on `day`, earliest first. By default the spans are
    the Abhijit Muhurtham and Amrit Kaal of `data` (a PanchangData, or anything with the same fields)."""
    if spans is None:
        spans = (("Abhijit Muhurtham", getattr(data, "abhijit_muhurtham", "") or ""),
                 ("Amrit Kaal", getattr(data, "amrit_kaal", "") or ""))
    busy = [r for f in BUSY_FIELDS for r in parse_ranges(getattr(data, f, "") or "", day, tz)]
    lo, hi = datetime.combine(day, WAKING[0], tz), datetime.combine(day, WAKING[1], tz)
    out: list[Window] = []
    for label, text in spans:
        for s, e in parse_ranges(text, day, tz):
            s, e = max(s, lo), min(e, hi)
            if e - s < MIN_CLEAN:
                continue
            out += [Window(label, cs, ce) for cs, ce in subtract(s, e, busy) if ce - cs >= MIN_CLEAN]
    return sorted(out, key=lambda w: w.start)


def _ceil_minute(t: datetime) -> datetime:
    return (t + timedelta(seconds=59)).replace(second=0, microsecond=0)


def pick_slot(windows: Iterable[Window], now: datetime, lead: timedelta = LEAD, tail: timedelta = TAIL) -> tuple[Window, datetime] | None:
    """First window that still has room: the go-live time is 3 minutes after the window opens, or `now + lead` when the
    window is already running, and must leave `tail` before the window closes. None when today has no room left."""
    for w in sorted(windows, key=lambda w: w.start):
        t = _ceil_minute(max(w.start + SETTLE, now + lead))
        if t <= w.end - tail:
            return w, t
    return None


def local_windows(day: date, settings: Any) -> tuple[list[Window], list[Window]]:
    """(Abhijit + Amrit chaughadiya, Shubh + Labh chaughadiya) from the local Swiss Ephemeris provider. Abhijit uses the standard
    table (none on Wednesdays); the second list is the backup for days when the first has no clean piece left."""
    from mahanavi.panchang.local_provider import LocalPanchangProvider

    tz = ZoneInfo(getattr(settings, "timezone", "Asia/Kolkata"))
    prov = LocalPanchangProvider(settings.panchang_latitude, settings.panchang_longitude, str(tz))
    data = prov.fetch(day)
    main = good_windows(day, data, spans=(("Abhijit Muhurtham", data.abhijit_muhurtham),
                                          ("Amrit chaughadiya", prov.chaughadiya_ranges(day, "Amrit"))), tz=tz)
    backup = good_windows(day, data, spans=(("Shubh chaughadiya", prov.chaughadiya_ranges(day, "Shubh")),
                                            ("Labh chaughadiya", prov.chaughadiya_ranges(day, "Labh"))), tz=tz)
    return main, backup


def provider_windows(day: date, settings: Any, say: Callable[[str], None] = print) -> list[Window]:
    """Windows from the channel's configured panchang provider (Prokerala with its key fallback). [] when it is the dummy one."""
    if str(getattr(settings, "panchang_provider", "dummy")).lower() == "dummy":
        return []
    from mahanavi.panchang.factory import get_panchang_provider

    data = get_panchang_provider(settings).fetch(day)
    say("channel panchang as received: " + " | ".join(
        f"{label} {getattr(data, f, '') or '-'}" for label, f in (
            ("Abhijit", "abhijit_muhurtham"), ("Amrit Kaal", "amrit_kaal"), ("Rahu", "rahu_kalam"), ("Yama", "yamagandam"),
            ("Gulika", "gulika_kalam"), ("Durmuhurtham", "durmuhurtham"), ("Varjyam", "varjyam"))))
    return good_windows(day, data, tz=ZoneInfo(settings.timezone))


def sources(day: date, settings: Any, say: Callable[[str], None] = print) -> list[tuple[str, list[Window]]]:
    """[(source name, windows)] in the order they are tried: the channel's own panchang, the local ephemeris, then the local
    Shubh/Labh hours (only reached when Abhijit and Amrit have no room today)."""
    out: list[tuple[str, list[Window]]] = []

    def add(name: str, wins: list[Window]) -> None:
        say(f"{name}: " + ("; ".join(w.text() for w in wins) if wins else "no usable window"))
        out.append((name, wins))

    try:
        add("channel panchang", provider_windows(day, settings, say))
    except Exception as exc:  # noqa: BLE001  one source being down must not stop the series
        say(f"Note: channel panchang unavailable ({type(exc).__name__}: {str(exc)[:120]}).")
    try:
        main, backup = local_windows(day, settings)
        add("local ephemeris", main)
        add("local ephemeris, Shubh/Labh backup", backup)
    except Exception as exc:  # noqa: BLE001
        say(f"Note: local ephemeris unavailable ({type(exc).__name__}: {str(exc)[:120]}).")
    return out


def choose_from(srcs: list[tuple[str, list[Window]]], now: datetime) -> tuple[str, Window, datetime] | None:
    """(source, window, go-live time) from the first source that still has room at `now`, else None."""
    for name, wins in srcs:
        slot = pick_slot(wins, now)
        if slot:
            return name, slot[0], slot[1]
    return None


def choose(day: date, settings: Any, now: datetime, say: Callable[[str], None] = print) -> tuple[str, Window, datetime] | None:
    return choose_from(sources(day, settings, say), now)
