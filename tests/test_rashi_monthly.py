from mahanavi.content import rashi_monthly as rm


def test_december_2026_picks_and_rahu():
    d = rm.build(2026, 12, 7)
    assert len(d["cards"]) == 12 and d["best5"] and d["worst3"]
    assert all(d["cards"][r]["score"] >= 0 for r in d["best5"]) and all(d["cards"][r]["score"] <= -5.5 for r in d["worst3"])
    assert not set(d["best5"]) & set(d["worst3"])
    assert d["best5"][0] == 6                       # Tula is the clear best in Dec 2026
    assert d["signs"]["rahu"] == 9 and d["signs"]["ketu"] == 3   # Rahu in Makara, Ketu in Karka
    assert all(len(c["rows"]) == 4 and c["reason"] and c["mantra"] for c in d["cards"])
