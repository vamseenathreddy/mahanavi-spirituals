from mahanavi.content import rashi_love_seo as s


def test_twelve_distinct_titles_within_the_limit():
    ts = [s.title(r) for r in range(12)]
    assert len(set(ts)) == 12 and len(set(s.TELUGU)) == 12
    assert all(len(t) <= 100 for t in ts)


def test_titles_have_english_name_year_and_brand_and_no_dashes():
    for r in range(12):
        t = s.title(r)
        assert s.ENGLISH[r] in t and "2027" in t and t.endswith(s.BRAND)
        assert "\u2014" not in t and "\u2013" not in t
