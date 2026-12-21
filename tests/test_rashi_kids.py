"""Children's 2027 rashi Shorts: content rules, SEO limits, the 07:36 to 07:58 schedule and the card fit."""
from __future__ import annotations

from datetime import date
from zoneinfo import ZoneInfo

from mahanavi.content import rashi_kids as K
from mahanavi.scripts import post_rashi_kids_short as P
from mahanavi.video import rashi_kids_card as C

BANNED = ("వద్దు", "కూడదు", "మానండి", "\u2014", "\u2013")


def test_all_twelve_rashis_have_four_texts() -> None:
    assert sorted(K.KIDS) == list(range(12))
    for r in range(12):
        assert len(K.rows(r)) == 5
        assert all(len(x) > 20 for x in K.KIDS[r])


def test_wording_is_warm_and_has_no_dashes() -> None:
    for r in range(12):
        blob = " ".join(t for _, t in K.rows(r)) + K.seo_title(r) + K.build_seo(r).description + " ".join(K.FOOT_LINES) + K.NOTE
        assert not any(b in blob for b in BANNED), (r, [b for b in BANNED if b in blob])


def test_titles_and_descriptions_fit_youtube() -> None:
    titles = set()
    for r in range(12):
        t = K.seo_title(r)
        assert len(t) + 21 <= 100 and K.needle(r) in t and t.isascii() is False
        assert len(K.build_seo(r).description) < 4500
        titles.add(t)
    assert len(titles) == 12


def test_schedule_is_0736_to_0758_every_two_minutes() -> None:
    plan = P.schedule(date(2026, 12, 22), ZoneInfo("Asia/Kolkata"))
    times = sorted(plan.values())
    assert sorted(plan) == list(range(12))
    assert [f"{t:%H:%M}" for t in times] == [f"07:{36 + 2 * i}" for i in range(12)]
    assert plan == P.schedule(date(2026, 12, 22), ZoneInfo("Asia/Kolkata"))


def test_card_text_stays_above_the_app_area() -> None:
    for r in (0, 5, 8):
        C.layers(r)
        assert C.layers.size >= 40
        assert C.layers(r)["bottom"] <= 1700
