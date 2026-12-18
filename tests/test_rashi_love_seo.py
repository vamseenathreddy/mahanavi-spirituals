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


def test_the_two_best_love_rashis_get_the_wonderful_love_title():
    from mahanavi.content import rashi_love as rl
    stat = []
    for r in range(12):
        ms = rl.build(r)["months"]
        stat.append((-sum(m["stars"] for m in ms) / 12, -sum(m["stars"] == 5 for m in ms), r))
    assert tuple(sorted(r for *_x, r in sorted(stat)[:2])) == s.BEST
    for r in s.BEST:
        assert "అద్భుతమైన ప్రేమ జీవితం" in s.title(r) and len(s.title(r)) <= 100


def test_the_two_weakest_love_rashis_get_the_gentle_caution_title():
    from mahanavi.content import rashi_love as rl
    stat = []
    for r in range(12):
        ms = rl.build(r)["months"]
        stat.append((sum(m["stars"] for m in ms) / 12, sum(m["score"] for m in ms), r))
    assert tuple(sorted(r for *_x, r in sorted(stat)[:2])) == s.CAUTION
    for r in s.CAUTION:
        assert "ప్రేమ వ్యవహారాలలో జాగ్రత్త" in s.title(r) and len(s.title(r)) <= 100 and "2027" in s.title(r)


def test_the_two_middle_love_rashis_get_the_step_carefully_title():
    from mahanavi.content import rashi_love as rl
    stat = []
    for r in range(12):
        ms = rl.build(r)["months"]
        stat.append((-sum(m["stars"] for m in ms) / 12, -sum(m["score"] for m in ms), r))
    assert tuple(sorted(r for *_x, r in sorted(stat)[5:7])) == s.MIDDLE
    assert not set(s.MIDDLE) & (set(s.BEST) | set(s.CAUTION))
    for r in s.MIDDLE:
        assert "ప్రేమ మధ్యస్థంగా ఉంది" in s.title(r) and len(s.title(r)) <= 100


def test_every_title_has_the_words_prema_and_love():
    for r in range(12):
        t = s.title(r)
        assert "ప్రేమ" in t and "Love" in t, t
