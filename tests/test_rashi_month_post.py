from mahanavi.content import rashi_monthly as rm
from mahanavi.scripts import post_rashi_month_short as m


def test_every_card_has_a_unique_short_title():
    for y, mo, sd, _f, _l, rahu in m.MONTHS:
        d = rm.build(y, mo, sd)
        titles = [m.labels(k, i, d)[1] for k, i in m.items(d, rahu)]
        assert len(set(titles)) == len(titles) and all(len(t) <= 100 for t in titles)
        assert len(titles) >= 14
        seo = m.build_seo("rashi", 0, d)
        assert "http" not in seo.description and seo.hashtags[0] == "#Shorts"


def test_december_runs_before_january_and_rahu_only_in_december():
    d = rm.build(2026, 12, 7)
    assert ("rahu", 0) in m.items(d, True) and ("rahu", 0) not in m.items(rm.build(2027, 1, 1), False)
    assert m.MONTHS[0][3] < m.MONTHS[1][3]
