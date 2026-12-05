from mahanavi.content import rashi_monthly as rm


def test_december_2026_picks_and_rahu():
    d = rm.build(2026, 12, 7)
    assert len(d["cards"]) == 12 and len(d["best5"]) == 5 and len(d["worst3"]) == 3
    assert not set(d["best5"]) & set(d["worst3"])
    assert d["best5"][0] == 6                       # Tula is the clear best in Dec 2026
    assert d["signs"]["rahu"] == 9 and d["signs"]["ketu"] == 3   # Rahu in Makara, Ketu in Karka
    assert all(len(c["rows"]) == 4 and c["reason"] and c["mantra"] for c in d["cards"])
