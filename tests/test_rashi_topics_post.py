"""The poster of the four rashi card Shorts: times, topics, SEO, workflow."""
from __future__ import annotations

from datetime import date
from zoneinfo import ZoneInfo

import pytest
import yaml

from mahanavi.content import rashi_topics as rt
from mahanavi.scripts import post_rashi_topics_short as p

IST = ZoneInfo("Asia/Kolkata")


def test_go_live_is_three_minutes_apart_from_eight():
    t = p.go_live(date(2026, 12, 19), "08:00", IST)
    assert [f"{t[k]:%H:%M}" for k in p.ORDER] == ["08:00", "08:03", "08:06", "08:09"]
    assert p.utc_stamp(t["careful"]) == "2026-12-19T02:30:00.000Z"


def test_topics_parse_and_reject_unknown():
    assert p.parse_topics("") == p.ORDER
    assert p.parse_topics("guru, ashtama") == ["ashtama", "guru"]
    with pytest.raises(SystemExit):
        p.parse_topics("love")


def test_every_topic_has_a_needle_that_matches_its_title():
    for k in p.ORDER:
        assert p.NEEDLE[k] in rt.ALL[k]().title


def test_seo_is_rich_and_clean():
    for k in p.ORDER:
        t = rt.ALL[k]()
        seo = rt.build_seo(t)
        cap = seo.full_caption()
        assert len(seo.title) + len(" | Mahanavi Spirituals") <= 100
        assert 2000 < len(cap) < 4400
        assert "http" not in cap and "\u2014" not in cap and "\u2013" not in cap
        assert "తరచూ అడిగే ప్రశ్నలు" in cap and "Rashis covered:" in cap
        assert len([h for h in seo.hashtags if h.startswith("#")]) <= 15
        assert all(f"{r}" for r in t.faq) and len(t.faq) >= 3
        for i in range(12):
            assert t.rows[i][0].split(". ")[-1] in cap       # every rashi is named in the description


def test_ashtama_goes_to_the_shani_playlist_and_the_rest_to_2027():
    assert p.playlist_for("ashtama")[0] != p.playlist_for("guru")[0] == p.playlist_for("careful")[0] == p.playlist_for("shakti")[0]


def test_workflow_inputs():
    d = yaml.safe_load(open(".github/workflows/post-rashi-topics.yml", encoding="utf-8"))
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"date", "at", "plan", "public", "topics", "sync", "check"}
    assert "schedule" not in d[True]
