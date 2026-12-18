import re
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import pytest

from mahanavi.content import rashi_business_seo as biz
from mahanavi.content import rashi_love_seo as seo
from mahanavi.panchang import good_time as gt
from mahanavi.scripts import post_rashi_love_short as post

IST = ZoneInfo("Asia/Kolkata")
DAY = date(2026, 12, 19)


def win(label, h1, m1, h2, m2):
    return gt.Window(label, datetime(2026, 12, 19, h1, m1, tzinfo=IST), datetime(2026, 12, 19, h2, m2, tzinfo=IST))


def test_twelve_slots_three_minutes_apart_inside_a_long_abhijit_piece():
    name, w, times = post.abhijit_slots([("channel panchang", [win("Amrit Kaal", 6, 40, 8, 0), win("Abhijit Muhurtham", 11, 50, 12, 34)])])
    assert w.label == "Abhijit Muhurtham" and len(times) == 12
    assert times[0] == datetime(2026, 12, 19, 11, 53, tzinfo=IST)                       # 3 minutes after it opens
    assert all(b - a == timedelta(minutes=3) for a, b in zip(times, times[1:]))
    assert times[-1] <= w.end - gt.TAIL and times[0] >= w.start + gt.SETTLE


def test_a_short_piece_shrinks_the_gap_instead_of_leaving_the_window():
    _n, w, times = post.abhijit_slots([("x", [win("Abhijit Muhurtham", 11, 50, 12, 12)])])        # 22 minutes: 3 + 17 usable
    assert times[-1] <= w.end - gt.TAIL and times == sorted(times)
    assert (times[1] - times[0]) < timedelta(minutes=3)


def test_no_abhijit_window_gives_none_and_amrit_is_not_used():
    assert post.abhijit_slots([("x", [win("Amrit Kaal", 6, 40, 8, 0)]), ("y", [])]) is None


def test_the_next_source_is_tried_when_the_first_has_no_abhijit():
    got = post.abhijit_slots([("channel panchang", []), ("local ephemeris", [win("Abhijit Muhurtham", 11, 50, 12, 34)])])
    assert got and got[0] == "local ephemeris"


def test_parse_rashis():
    assert post.parse_rashis("") == list(range(12))
    assert post.parse_rashis("3, 0,3") == [3, 0]
    with pytest.raises(SystemExit):
        post.parse_rashis("12")


def test_plan_prints_the_twelve_times_and_uploads_nothing(monkeypatch, capsys):
    monkeypatch.setattr(post.gt, "sources", lambda day, settings, say=print: [("channel panchang", [win("Abhijit Muhurtham", 11, 50, 12, 34)])])
    monkeypatch.setattr(post, "YouTubeShortsUploader", lambda *a, **k: (_ for _ in ()).throw(AssertionError("the plan must not touch YouTube")))
    assert post.main(["--plan", "--date", "2026-12-19"]) == 0
    out = capsys.readouterr().out
    assert "11:53 AM" in out and "Meena" in out and out.count(" in Love 2027") == 12


def test_plan_fails_cleanly_when_the_day_has_no_abhijit(monkeypatch, capsys):
    monkeypatch.setattr(post.gt, "sources", lambda day, settings, say=print: [("channel panchang", [])])
    assert post.main(["--plan", "--date", "2026-12-19"]) == 1


def test_descriptions_are_clean_and_not_the_business_or_yearly_text():
    for r in range(12):
        s = seo.build_seo(r)
        text = s.title + s.description
        assert "http" not in text and "\u2014" not in text and "\u2013" not in text
        assert len(s.description) < 4500 and len(s.title) + len(" | Mahanavi Spirituals") <= 100
        assert not any(n in s.title for n in biz.needles(r))                           # never mistaken for the business Short of the same rashi
        assert "tomorrow" not in s.description.lower() and "రేపు" not in s.description
        en = seo.localizations(r)["en"]
        assert seo.ENGLISH[r] in en["title"] and len(en["title"]) <= 100
    assert len({seo.build_seo(r).description for r in range(12)}) == 12


def test_the_workflow_is_dispatch_only_and_plans_do_not_upload():
    wf = open(".github/workflows/post-rashi-love.yml", encoding="utf-8").read()
    assert "schedule:" not in wf and "workflow_dispatch" in wf and "post_rashi_love_short" in wf
    assert re.search(r"plan:\n(?:.*\n)*?\s+default: false", wf)


def test_the_render_calls_exist_on_the_modules_the_poster_uses():
    from mahanavi.video import rashi_business_anim as engine
    from mahanavi.video import rashi_love_anim as anim
    assert callable(engine.render) and callable(engine.thumbnail) and issubclass(anim.LoveScene, object)
    src = open("src/mahanavi/scripts/post_rashi_love_short.py", encoding="utf-8").read()
    assert "engine.render(" in src and "engine.thumbnail(" in src and "anim.render(" not in src
