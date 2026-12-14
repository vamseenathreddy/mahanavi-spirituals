import re
import pytest
from mahanavi.content import rashi_year as ry
from mahanavi.scripts import post_rashi_year_short as P

BAD = ("వద్దు", "కూడదు", "చేయకండి", "మానండి")


@pytest.mark.parametrize("r", range(12))
def test_each_rashi(r):
    d = ry.build(r)
    assert len(d["months"]) == 12
    for m in d["months"]:
        assert 1 <= m["stars"] <= 5
        assert not any(b in m["phrase"] for b in BAD)
    seo = P.build_seo(r)
    assert len(seo.title) <= 100
    assert "http" not in seo.description


def test_cycle_wraps():
    from datetime import date, timedelta
    d0 = P.SERIES_START
    assert P.rashi_for(d0) == 0 and P.rashi_for(d0 + timedelta(days=12)) == 0 and P.rashi_for(d0 + timedelta(days=5)) == 5


def test_card_renders(tmp_path):
    from mahanavi.video import rashi_year_short as V
    V.render(0, str(tmp_path / "a.mp4"), still=str(tmp_path / "a.png"))
    assert (tmp_path / "a.png").exists()
