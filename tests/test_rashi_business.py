from mahanavi.content import rashi_business as rb

BAD = ("వద్దు", "కూడదు", "మానండి")


def test_all_rashis():
    for r in range(12):
        d = rb.build(r)
        assert d["business"] and d["good"].count(",") >= 1 and d["care"] and d["tip"]
        assert not any(b in d["tip"] for b in BAD)


def test_card_renders(tmp_path):
    from mahanavi.video import rashi_business_short as V
    V.render(tmp_path / "a.mp4", still=tmp_path / "a.png")
    assert (tmp_path / "a.png").exists()
