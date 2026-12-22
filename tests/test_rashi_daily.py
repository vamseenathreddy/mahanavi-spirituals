import datetime as dt

from PIL import Image, ImageDraw

from mahanavi.content import rashi_daily as D
from mahanavi.video import rashi_daily_card as C
from mahanavi.video.rashi_kids_card import _wrap
from mahanavi.video.rashi_month_short import tf

BANNED = ("వద్దు", "కూడదు", "మానండి", "\u2014", "\u2013")


def test_every_house_has_three_clean_wordings():
    assert sorted(D.TEXTS) == list(range(1, 13))
    for house, variants in D.TEXTS.items():
        assert len(variants) == 3
        for t in variants:
            assert not any(b in t for b in BANNED), (house, t)


def test_every_wording_fits_three_lines_at_the_smallest_size():
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for variants in D.TEXTS.values():
        for t in variants:
            assert len(_wrap(probe, t, tf(30), C.TXT_W)) <= 3, t


def test_daily_rows_and_variation():
    d = dt.date(2026, 12, 23)
    rows = D.rows(d)
    assert [r for r, _, _ in rows] == list(range(12))
    assert D.weekday(d) == "బుధవారం" and D.date_line(d) == "23 డిసెంబర్ 2026"
    texts = {D.text(0, d + dt.timedelta(days=i)) for i in range(30)}
    assert len(texts) > 6                                           # the Moon moves, so the same rashi reads differently


def test_seo_limits():
    for i in range(60):
        day = dt.date(2026, 12, 23) + dt.timedelta(days=i)
        s = D.build_seo(day)
        assert len(s.title) <= 100 and len(s.description.encode()) < 5000, (day, len(s.title), len(s.description.encode()))
        assert D.needle(day) in s.title
        assert len(D.title_en(day)) <= 100
        assert not any(b in s.description for b in BANNED)
        assert sum(len(t) + 1 for t in s.extra_tags) < 450


def test_card_renders_with_all_boxes():
    L = C.layers(dt.date(2026, 12, 23))
    assert len(L["boxes"]) == 12 and L["S"] >= 30
    assert max(b["bot"] for b in L["boxes"]) <= 1660
