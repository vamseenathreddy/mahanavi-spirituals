"""Sade Sati duration Short: a SAMPLE for the owner's review. These tests keep the dates honest and the text clean; nothing posts."""
import datetime as dt

from mahanavi.content import rashi_sadesati as S
from mahanavi.content.branding import BRAND_TITLE_SUFFIX
from mahanavi.video import rashi_sadesati_card as C

BAD = ("వద్దు", "కూడదు", "మానండి")


def _text() -> str:
    seo, loc = S.build_seo(), S.localizations()["en"]
    return "\n".join([S.review_sheet(), seo.title, seo.full_caption(), loc["title"], loc["description"]])


def test_saturn_dates_agree_with_the_sample_and_the_research_doc():
    got = {(t.date(), f, to) for t, f, to in S.ingresses()}
    for d, f, to in [(dt.date(2025, 3, 29), 10, 11), (dt.date(2027, 6, 3), 11, 0), (dt.date(2027, 10, 20), 0, 11), (dt.date(2028, 2, 23), 11, 0)]:
        assert (d, f, to) in got


def test_periods_join_a_retrograde_return_and_never_end_early():
    ends = {r: S.period(r, S.TODAY) for r in range(12)}
    assert ends[10][1].date() == dt.date(2028, 2, 23)            # Kumbha: relief on 3 Jun 2027, Saturn is back in Meena on 20 Oct, so it ends for good in Feb 2028
    assert ends[11][1].date() == dt.date(2030, 4, 17)            # Meena
    assert ends[0][0].date() == dt.date(2025, 3, 29) and ends[0][1].date() == dt.date(2032, 5, 31)
    assert ends[1][0].date() == dt.date(2027, 6, 3)              # Vrushabha starts with the first entry into Mesha
    assert ends[4][1].date() == dt.date(2041, 9, 26)             # Simha: Saturn leaves Kanya on 28 Jan 2041, returns 6 Feb, leaves for good on 26 Sep 2041
    for r, (s, e) in ends.items():
        assert 6.5 < (e - s).days / 365.25 < 9.5, r              # about seven and a half years


def test_twelve_rows_and_the_current_three():
    d = S.build()
    assert [r["rashi"] for r in d["months"]] == list(range(12))
    assert [r["rashi"] for r in d["months"] if r["now"]] == [0, 10, 11]
    assert d["months"][11]["stars"] == 1 and d["months"][d["best"]]["rashi"] == 9
    assert all(1 <= r["stars"] <= 5 for r in d["months"]) and len({r["score"] for r in d["months"]}) == 12


def test_text_is_clean_and_warm():
    t = _text()
    assert "http" not in t and "\u2014" not in t and "\u2013" not in t
    assert not any(b in t for b in BAD)
    assert "AI" not in S.build_seo().description.split() and "Claude" not in t


def test_title_and_description_limits():
    seo = S.build_seo()
    assert len(seo.title) + len(BRAND_TITLE_SUFFIX) <= 100
    assert len(seo.full_caption()) < 4500 and len(S.localizations()["en"]["title"]) <= 100


def test_card_text_fits_the_frame():
    img = C.text_layer(rows=True, theme="blue", stars=False)
    assert img.size == (C.CW, C.CH)
    box = img.getchannel("A").crop((1042, 460, 1080, 1100)).getbbox()          # nothing in the right margin of the rows
    assert box is None


def test_seo_for_search_and_the_upload_limits():
    seo = S.build_seo()
    assert seo.description.startswith("ఏలినాటి శని ఎప్పటివరకు?")                        # the search question is the first thing a viewer sees
    assert seo.hashtags[0] == "#Shorts" and seo.hashtags[1:3] == ["#ఏలినాటిశని", "#SadeSati"]      # YouTube shows the first three above the title
    assert len(seo.hashtags) <= 15 and len(set(seo.hashtags)) == len(seo.hashtags)
    assert len(seo.full_caption()) < 4500 and "తరచూ అడిగే ప్రశ్నలు" in seo.description
    assert all(k in seo.description for k in ("ఏలినాటి శని ఎప్పుడు ముగుస్తుంది", "sade sati end date", "sade sati 2028"))
    assert len(S.localizations()["en"]["description"]) < 4500


def test_poster_matches_the_title_and_the_workflow_is_dispatch_only():
    from mahanavi.scripts import post_sadesati_short as P
    assert P.NEEDLE in S.TITLE_YT                                              # the duplicate guard recognises our own title
    wf = open(".github/workflows/post-sadesati.yml", encoding="utf-8").read()
    assert "schedule:" not in wf and "workflow_dispatch" in wf and "post_sadesati_short" in wf
