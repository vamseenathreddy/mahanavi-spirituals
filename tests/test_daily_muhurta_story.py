"""The daily muhurta animation: Brahma muhurtam comes first, and the screen shows 24-hour times."""
import datetime as dt

import pytest

from channels.stories.daily import build, stories
from mahanavi.content import muhurta_today as mf
from mahanavi.core.models import PanchangData

DAY = dt.date(2026, 12, 27)


def data(brahma: str) -> PanchangData:
    return PanchangData(
        date_=DAY, tithi="", nakshatram="", varjyam="05:19 AM - 06:48 AM", rahu_kalam="04:26 PM - 05:49 PM",
        yamagandam="12:16 PM - 01:40 PM", gulika_kalam="03:03 PM - 04:26 PM", durmuhurtham="04:21 PM - 05:05 PM",
        abhijit_muhurtham="", sunrise=dt.time(6, 44), sunset=dt.time(17, 49), brahma_muhurtham=brahma, source="prokerala")


@pytest.fixture
def cleared():
    yield
    mf._PROKERALA.pop(DAY, None)
    mf.facts.cache_clear()


@pytest.mark.parametrize("given, shown", [("05:02 AM - 05:54 AM", "05:02 - 05:54"),  # Prokerala's own
                                          ("", "05:08 - 05:56")])  # else 96 to 48 minutes before sunrise
def test_brahma_muhurtham_is_the_first_time_of_the_day(cleared, given, shown):
    mf.use_prokerala(DAY, data(given))
    scenes = stories.muhurta(DAY, mf.facts(DAY))["scenes"]
    assert (scenes[1]["key"], scenes[1]["show"][0]["big"]) == ("brahma", shown)


def test_screen_times_are_24_hour(cleared):
    mf.use_prokerala(DAY, data(""))
    shown = {s["key"]: s["show"][0]["big"] for s in stories.muhurta(DAY, mf.facts(DAY))["scenes"]}
    assert shown["rahu"] == "16:26 - 17:49" and shown["yama"] == "12:16 - 13:40"


def test_a_long_video_loses_whole_spare_scenes_for_facebook():
    keys = ["hook", "brahma", "varjyam1", "varjyam2", "good1", "yama", "good2", "gulika", "durm1", "rahu", "close"]
    starts = [0.25, 8, 17, 26, 35, 45, 55, 65, 76, 86, 96]
    assert build.fit_parts(keys, starts, 106.0, 89.8, build.SPARE["muhurta"]) == [(7.9, 95.9)]  # the opening and closing go
    assert build.fit_parts(keys, starts, 106.0, 70.0, build.SPARE["muhurta"]) == [(7.9, 16.9), (34.9, 95.9)]
