"""panchang_compare.py: read-only. For each date it prints the Prokerala panchang (what the old Rahu Kalam, Shubha Ghadiyalu and
Durmuhurtham Shorts post) next to the local Swiss Ephemeris panchang (what the combined Today Muhurtalu Short uses), with the
difference in minutes for every time. Nothing is posted and no state or Drive file is written. One Prokerala call (100 credits)
per date, so keep the list short.
  python scripts/ci/panchang_compare.py 2026-12-23[,2026-12-24 ...]"""
from __future__ import annotations

import datetime as dt
import sys
from typing import Any

from mahanavi.config import get_settings
from mahanavi.panchang.good_time import IST, parse_ranges
from mahanavi.panchang.local_provider import HYDERABAD, LocalPanchangProvider
from mahanavi.panchang.prokerala_provider import ProkeralaPanchangProvider

ROWS = (("Rahu Kalam", "rahu_kalam"), ("Yamagandam", "yamagandam"), ("Gulika", "gulika_kalam"),
        ("Durmuhurtham", "durmuhurtham"), ("Varjyam", "varjyam"), ("Abhijit", "abhijit_muhurtham"), ("Amrit Kaal", "amrit_kaal"))
BAD = ("rahu_kalam", "yamagandam", "gulika_kalam", "durmuhurtham", "varjyam")


def fetch_prokerala(settings: Any, day: dt.date) -> Any:
    """Account 1 first, then account 2, as the posting pipeline does. Says which one answered, or why one refused."""
    keys = ((settings.prokerala_client_id, settings.prokerala_client_secret, "prokerala_token.json"),
            (settings.prokerala_client_id_2, settings.prokerala_client_secret_2, "prokerala_token_2.json"))
    for n, (cid, secret, token) in enumerate(keys, 1):
        if not (cid and secret):
            print(f"Prokerala account {n}: no key set")
            continue
        try:
            provider = ProkeralaPanchangProvider(client_id=cid, client_secret=secret, latitude=settings.panchang_latitude,
                                                 longitude=settings.panchang_longitude,
                                                 token_cache_path=settings.output_dir.parent / token)
            data = provider.fetch(day)
        except Exception as exc:  # noqa: BLE001
            print(f"Prokerala account {n}: refused ({type(exc).__name__}: {str(exc)[:200]})")
            continue
        print(f"Prokerala account {n}: OK")
        return data
    return None


def _spans(text: str, day: dt.date) -> list[tuple[int, int]]:
    """'12:15 PM - 01:38 PM, ...' -> [(start, end)] in minutes after midnight of `day`, earliest first."""
    base = dt.datetime.combine(day, dt.time(0, 0), IST)
    return sorted((int((s - base).total_seconds() // 60), int((e - base).total_seconds() // 60)) for s, e in parse_ranges(text, day))


def _clock(minutes: int) -> str:
    h, m = divmod(minutes % 1440, 60)
    return f"{(h % 12) or 12}:{m:02d} {'AM' if h < 12 else 'PM'}"


def _verdict(prok: str, local: str, day: dt.date) -> str:
    if not prok and not local:
        return "none on both"
    if not prok or not local:
        return "ONLY " + ("Prokerala has it" if prok else "local has it")
    a, b = _spans(prok, day), _spans(local, day)
    if len(a) != len(b):
        return f"different number of windows ({len(a)} vs {len(b)})"
    return "; ".join(f"start {s1 - s2:+d} min, end {e1 - e2:+d} min" for (s1, e1), (s2, e2) in zip(a, b))


def compare(settings: Any, day: dt.date) -> None:
    print(f"\n=== {day} {day.strftime('%A')} ===")
    prok = fetch_prokerala(settings, day)
    local = LocalPanchangProvider(settings.panchang_latitude, settings.panchang_longitude).fetch(day)
    if prok is None:
        print("Prokerala gave no data (both accounts refused), so only the local numbers are shown:")
        for label, field in ROWS:
            print(f"  {label:<13} {getattr(local, field, '') or '-'}")
        return
    print(f"Prokerala location {settings.panchang_latitude},{settings.panchang_longitude} (Hyderabad is {HYDERABAD[0]},{HYDERABAD[1]})")
    print(f"sunrise   Prokerala {prok.sunrise:%H:%M}   local {local.sunrise:%H:%M}")
    print(f"sunset    Prokerala {prok.sunset:%H:%M}   local {local.sunset:%H:%M}")
    print(f"tithi     Prokerala {prok.tithi}   local {local.tithi}")
    print(f"nakshatra Prokerala {prok.nakshatram}   local {local.nakshatram}")
    print(f"\n{'':13}| {'Prokerala (old three Shorts)':<38}| {'local (combined Short)':<38}| difference (Prokerala minus local)")
    for label, field in ROWS:
        p, l = getattr(prok, field, "") or "", getattr(local, field, "") or ""
        print(f"{label:<13}| {p or '-':<38}| {l or '-':<38}| {_verdict(p, l, day)}")
    print("\nOld Shubha Ghadiyalu Short would show (Prokerala): "
          + (" | ".join(f"{n} {t}" for n, t in (("Abhijit", prok.abhijit_muhurtham), ("Amrit Kaal", prok.amrit_kaal)) if t) or "nothing"))
    bad = [(f, _spans(getattr(prok, f, "") or "", day)) for f in BAD]
    for name, text in (("Abhijit", prok.abhijit_muhurtham), ("Amrit Kaal", prok.amrit_kaal)):
        for s, e in _spans(text or "", day):
            touching = [f for f, spans in bad if any(s < be and bs < e for bs, be in spans)]
            print(f"  Prokerala {name} {_clock(s)} - {_clock(e)}: "
                  + (f"overlaps {', '.join(touching)}" if touching else "clear of every bad period"))
    try:
        from mahanavi.content.muhurta_today import facts
        good = facts(day)["good"]
        print("Combined Short good times (local chaughadiya logic): " + (" | ".join(f"{n} {t}" for n, t in good) or "nothing"))
    except Exception as exc:  # noqa: BLE001
        print(f"Combined Short good times: could not read ({type(exc).__name__}: {str(exc)[:120]})")


def main() -> int:
    raw = sys.argv[1] if len(sys.argv) > 1 else ""
    days = [dt.date.fromisoformat(x.strip()) for x in raw.split(",") if x.strip()] or [dt.datetime.now(IST).date()]
    settings = get_settings()
    for day in days:
        compare(settings, day)
    return 0


if __name__ == "__main__":
    sys.exit(main())
