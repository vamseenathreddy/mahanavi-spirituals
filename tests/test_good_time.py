"""The business Shorts go live inside Abhijit Muhurtham / Amrit Kaal and never inside an inauspicious period (owner 2026-12-18)."""
from __future__ import annotations

from datetime import date, datetime, timedelta
from types import SimpleNamespace

import pytest

from mahanavi.config import get_settings
from mahanavi.panchang import good_time as gt
from mahanavi.panchang.local_provider import HYDERABAD, LocalPanchangProvider

IST = gt.IST


def _at(day: date, hh: int, mm: int) -> datetime:
    return datetime(day.year, day.month, day.day, hh, mm, tzinfo=IST)


# Friday 18 Dec 2026 as the local provider computes it for Hyderabad
FRI = SimpleNamespace(
    abhijit_muhurtham="11:50 AM - 12:34 PM", amrit_kaal="09:26 AM - 10:49 AM",
    rahu_kalam="10:49 AM - 12:12 PM", yamagandam="03:00 PM - 04:24 PM", gulika_kalam="08:03 AM - 09:26 AM",
    durmuhurtham="08:52 AM - 09:37 AM, 12:34 PM - 01:19 PM", varjyam="")


def test_parse_ranges_reads_several_and_rolls_past_midnight() -> None:
    d = date(2026, 12, 18)
    r = gt.parse_ranges("11:50 AM - 12:34 PM, 11:30 PM - 01:00 AM", d)
    assert r[0] == (_at(d, 11, 50), _at(d, 12, 34))
    assert r[1] == (_at(d, 23, 30), _at(d + timedelta(days=1), 1, 0))
    assert gt.parse_ranges("", d) == [] and gt.parse_ranges("none today", d) == []


def test_subtract_leaves_both_sides_of_a_busy_span() -> None:
    d = date(2026, 12, 18)
    pieces = gt.subtract(_at(d, 9, 0), _at(d, 12, 0), [(_at(d, 10, 0), _at(d, 11, 0))])
    assert pieces == [(_at(d, 9, 0), _at(d, 10, 0)), (_at(d, 11, 0), _at(d, 12, 0))]
    assert gt.subtract(_at(d, 9, 0), _at(d, 10, 0), [(_at(d, 8, 0), _at(d, 11, 0))]) == []


def test_good_windows_cut_out_rahu_kalam_and_durmuhurtham() -> None:
    d = date(2026, 12, 18)
    wins = gt.good_windows(d, FRI)
    assert [(w.label, w.start.strftime("%H:%M"), w.end.strftime("%H:%M")) for w in wins] == [
        ("Amrit Kaal", "09:37", "10:49"),            # the Durmuhurtham at 08:52 trimmed its start
        ("Abhijit Muhurtham", "12:12", "12:34")]     # Rahu Kalam trimmed the start of Abhijit


def test_windows_are_clipped_to_waking_hours_and_tiny_pieces_dropped() -> None:
    d = date(2026, 12, 18)
    # 01:10-02:40 is the small hours, 08:50-10:30 PM clips to 10 minutes and 06:00-06:35 AM clips to 5: all too small to use
    night = SimpleNamespace(abhijit_muhurtham="", amrit_kaal="01:10 AM - 02:40 AM, 08:50 PM - 10:30 PM, 06:00 AM - 06:35 AM")
    assert gt.good_windows(d, night) == []
    evening = SimpleNamespace(abhijit_muhurtham="", amrit_kaal="08:30 PM - 10:30 PM")
    assert gt.good_windows(d, evening) == [gt.Window("Amrit Kaal", _at(d, 20, 30), _at(d, 21, 0))]


def test_pick_slot_waits_for_the_window_and_respects_the_tail() -> None:
    d = date(2026, 12, 18)
    wins = gt.good_windows(d, FRI)
    w, t = gt.pick_slot(wins, _at(d, 8, 58))
    assert (w.label, t) == ("Amrit Kaal", _at(d, 9, 40))                 # opens 09:37, go live 3 minutes later
    w, t = gt.pick_slot(wins, _at(d, 10, 17))
    assert (w.label, t) == ("Amrit Kaal", _at(d, 10, 25))                # window already running: now + 8 minutes
    w, t = gt.pick_slot(wins, _at(d, 10, 40))
    assert w.label == "Abhijit Muhurtham" and t == _at(d, 12, 15)        # 10:48 would leave under 5 minutes: next window
    assert gt.pick_slot(wins, _at(d, 12, 30)) is None                    # nothing left today


def test_pick_slot_rounds_up_to_a_whole_minute() -> None:
    d = date(2026, 12, 18)
    t = gt.pick_slot(gt.good_windows(d, FRI), datetime(2026, 12, 18, 10, 0, 20, tzinfo=IST))[1]
    assert t.second == 0 and t == _at(d, 10, 9)


def test_dummy_provider_gives_no_channel_windows() -> None:
    assert gt.provider_windows(date(2026, 12, 18), SimpleNamespace(panchang_provider="dummy")) == []


def test_wednesday_has_no_abhijit_and_falls_back_to_labh() -> None:
    s = get_settings()
    main, backup = gt.local_windows(date(2026, 12, 23), s)       # Abhijit is not counted on Wednesdays, Amrit sits inside Yamagandam
    assert main == []
    assert backup and all(w.label == "Labh chaughadiya" for w in backup)
    srcs = gt.sources(date(2026, 12, 23), s, say=lambda _m: None)
    assert gt.choose_from(srcs, _at(date(2026, 12, 23), 6, 17)) is not None


def test_every_day_of_the_series_goes_live_inside_a_clean_good_hour() -> None:
    """For the 12 days: a slot exists at every plausible run time and the go-live minute is clear of every inauspicious period."""
    s = get_settings()
    prov = LocalPanchangProvider(*HYDERABAD)
    for i in range(12):
        d = date(2026, 12, 18) + timedelta(days=i)
        data = prov.fetch(d)
        busy = [r for f in gt.BUSY_FIELDS for r in gt.parse_ranges(getattr(data, f), d)]
        srcs = gt.sources(d, s, say=lambda _m: None)
        for hh, mm in ((6, 17), (9, 0), (10, 17)):
            pick = gt.choose_from(srcs, _at(d, hh, mm))
            if hh == 6:
                assert pick is not None, f"{d}: no window for the 06:17 run"
            if pick is None:
                continue
            _src, w, t = pick
            assert w.start <= t < w.end and gt.WAKING[0] <= t.time() <= gt.WAKING[1]
            assert t >= _at(d, hh, mm) + gt.LEAD
            assert not any(bs <= t < be for bs, be in busy), f"{d} {t:%H:%M} lies inside an inauspicious period"


@pytest.mark.parametrize("name", ["Amrit", "Shubh", "Labh"])
def test_chaughadiya_ranges_lists_every_segment_with_that_name(name: str) -> None:
    prov = LocalPanchangProvider(*HYDERABAD)
    monday = date(2026, 12, 21)                                   # first and eighth segment are both Amrit on Monday
    got = prov.chaughadiya_ranges(monday, name)
    assert got and all(" - " in r for r in got.split(", "))
    if name == "Amrit":
        assert len(got.split(", ")) == 2 and got.split(", ")[0] == prov.amrit_chaughadiya(monday)
