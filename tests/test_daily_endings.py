"""Each platform's ending: YouTube asks to subscribe, Facebook and Instagram only to follow."""
import datetime as dt
from pathlib import Path

import numpy as np
import pytest

from channels.stories import narration
from channels.stories.daily import build, stories

DAY = dt.date(2026, 12, 27)
FACTS = {"rahu": "04:23 PM - 05:46 PM", "yama": "12:17 PM - 01:39 PM", "gulika": "03:01 PM - 04:23 PM",
         "durm": "04:18 PM - 05:02 PM", "varjyam": "05:18 AM - 06:48 AM", "good": [], "brahma": "05:11 AM - 05:59 AM"}


def story(kind: str) -> dict:
    if kind == "muhurta":
        return stories.muhurta(DAY, FACTS)
    made = getattr(stories, kind)(DAY)
    return made[0] if isinstance(made, tuple) else made


def fake_takes(made: dict) -> dict:
    takes = {}
    for take in dict.fromkeys(s["take"] for s in made["scenes"] if not s.get("recorded")):
        count = sum(s["take"] == take for s in made["scenes"])
        takes[take] = (np.full(24000 * 2 * count, 0.2, np.float32), 24000, [(2.0 * i, 2.0 * i + 1.5) for i in range(count)])
    return takes


def test_the_muhurta_video_ends_by_saying_what_to_do_in_the_other_hours():
    last = story("muhurta")["scenes"][-1]
    assert last["key"] == "free" and last["say"].startswith(stories.FREE_TIME)


@pytest.mark.parametrize("kind", ["rasi", "muhurta", "maata", "gita"])
def test_youtube_asks_to_subscribe_and_the_others_to_follow(kind):
    made = story(kind)
    youtube, meta = (stories.for_platform(made, p)["scenes"][-1] for p in ("youtube", "meta"))
    voice = "male" if kind == "gita" else "female"
    assert Path(youtube["recorded"]).name == f"ask_youtube_{voice}.wav" and "సబ్‌స్క్రైబ్" in youtube["say"]
    assert Path(meta["recorded"]).name == f"ask_follow_{voice}.wav" and "సబ్" not in meta["say"]
    assert Path(youtube["recorded"]).is_file() and Path(meta["recorded"]).is_file()


def test_the_prayer_for_facebook_and_instagram_swaps_the_subscribe_ask_for_a_follow(tmp_path):
    made = story("jesus")
    assert stories.for_platform(made, "youtube") is made
    full = stories.for_platform(made, "meta")
    assert [s["key"] for s in full["scenes"]] == ["word", "pray", "bless", "ask"]
    assert full["scenes"][-1]["show"][0]["follow"] and "సబ్" not in full["scenes"][-1]["say"]
    mine = build.platform_takes(made, fake_takes(made), full, tmp_path, "no key is needed")
    assert list(mine) == ["word", "pray", "bless", "ask_follow_jesus"]
    assert mine["bless"][2] == [(0.0, 1.5)]  # the Amen stays, the subscribe sentences go
    x, rate, spans = mine["ask_follow_jesus"]
    assert rate == 24000 and len(spans) == 1 and len(x) / rate > 1.5


def test_the_recorded_ask_is_as_loud_as_the_day():
    made = story("rasi")
    full = stories.for_platform(made, "meta")
    takes = fake_takes(made)
    x, rate = narration.read(full["scenes"][-1]["recorded"])
    day = build.level(takes["main"][0])
    mine = build.platform_takes(made, takes, full, Path("."), "")
    assert abs(build.level(mine["ask_follow_female"][0]) - day) < abs(build.level(x) - day) + 1e-6


def test_a_long_prayer_loses_sentences_but_keeps_the_amen_and_the_last_words():
    full = {"scenes": [{"key": "word", "show": [{"big": "a."}]}, {"key": "pray", "show": [{"big": "b."}, {"big": "c"}, {"big": "d."}, {"big": "e."}]},
                       {"key": "bless", "show": [{"big": "ఆమేన్."}]}, {"key": "ask", "show": [{"big": "f."}]}]}
    cues = {"starts": [0.25, 20.0, 80.0, 90.0], "pray": [20.0, 40.0, 60.0, 70.0]}
    assert build.fit_prayer(full, cues, 95.0, 89.8) == [(0.0, 69.9), (79.9, 95.0)]
    assert build.fit_prayer(full, cues, 95.0, 60.0) == [(0.0, 39.9), (79.9, 95.0)]


def test_captions_and_first_comments():
    made, about = stories.jesus(DAY)
    spec = build.words("jesus", DAY, made, about)
    assert all("సబ్" not in "\n".join(spec[k]) and "ఫాలో" in "\n".join(spec[k]) for k in ("facebook_description", "instagram_description"))
    assert "సబ్" in spec["comment"]
    daily = build.words("muhurta", DAY, story("muhurta"), None)
    assert "సబ్" in daily["comment"] and "సబ్" not in "\n".join(daily["facebook_description"])
