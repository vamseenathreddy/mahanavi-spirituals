"""The nakshatra strength Short: all 27 stars, spelled as the daily content spells them, readable and clear of the Shorts buttons."""
from __future__ import annotations

from mahanavi.content import nakshatra_table as T
from mahanavi.content import rashi_daily
from mahanavi.video import nakshatra_table as V
from mahanavi.video import rashi_2027_table as R


def test_all_27_stars_on_three_pages():
    assert [r[0] for r in T.ROWS] == list(rashi_daily.NAKSHATRAS)
    assert [len(p) for p in T.pages()] == [9, 9, 9]
    lines = T.mantra_lines()
    assert len(lines) == 27 and all("ఓం " in x for x in lines)
    everything = " ".join([T.TITLE, T.TITLE_EN, T.HEAD, T.ASK, T.CTA] + lines + [" ".join(r) for r in T.ROWS])
    assert "\u2014" not in everything and "\u2013" not in everything


def test_columns_stay_left_of_the_buttons_without_touching():
    col = V.columns()
    size = col["size"]
    name = max(max(R.text_width(r[0], size + 4), R.text_width(r[1], V.DEITY_SIZE, 700)) for r in T.ROWS)
    good = max(R.text_width(r[2], size, 800) for r in T.ROWS)
    grow = max(R.text_width(r[3], size, 800) for r in T.ROWS)
    assert size >= 50
    assert V.NAME_X + 4 + name < col["good"] - good / 2
    assert col["good"] + good / 2 < col["grow"] - grow / 2
    assert col["grow"] + grow / 2 <= V.RIGHT


def test_deity_sits_under_the_name_inside_the_row():
    size = V.columns()["size"]
    for row in T.ROWS:
        name = R.font(size + 4, 900).getbbox(row[0], anchor="lm")
        deity = R.font(V.DEITY_SIZE, 700).getbbox(row[1], anchor="lm")
        assert V.NAME_DY + name[1] >= 0, row[0]
        assert V.NAME_DY + name[3] < V.DEITY_DY + deity[1], row[0]
        assert V.DEITY_DY + deity[3] <= V.ROW_H, row[0]


def test_loop_opens_and_closes_on_the_first_page():
    assert V.page_mix(0.0) == (0, 1, 0.0)
    assert V.page_mix(V.PAGE_S) == (1, 2, 0.0)
    leaving, arriving, f = V.page_mix(V.SECONDS - 0.001)
    assert (leaving, arriving) == (2, 0) and f > 0.99
