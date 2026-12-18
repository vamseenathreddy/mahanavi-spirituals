"""Shani (Saturn) 2027 transit Short: a SAMPLE for the owner's review. These tests keep the astrology honest and the text clean; nothing posts."""
import re

import pytest
from PIL import Image, ImageDraw

from mahanavi.content import rashi_monthly as rm
from mahanavi.content import rashi_shani as S
from mahanavi.content.branding import BRAND_TITLE_SUFFIX
from mahanavi.content.links import strip_links
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_shani_anim as SA
from mahanavi.video import zodiac_glyphs as Z
from mahanavi.video.rashi_month_short import tf

BAD = ("వద్దు", "కూడదు", "మానండి")


def _all_text() -> str:
    seo, loc = S.build_seo(), S.localizations()["en"]
    return "\n".join([S.review_sheet(), seo.title, seo.full_caption(), loc["title"], loc["description"]])


def test_houses_of_saturn_in_mesha():
    """Saturn in Mesha, counted from each Moon sign Mesha..Meena (same helper the monthly Rashi Phalalu use)"""
    assert [S.house_of(r) for r in range(12)] == [1, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2]
    assert S.house_of(0) == rm.house({"sat": 0}, "sat", 0)


def test_stars_follow_the_classical_houses():
    rows = S.build()["months"]
    assert len(rows) == 12 and [r["rashi"] for r in rows] == list(range(12))
    for r in rows:
        assert 1 <= r["stars"] <= 5 and r["phrase"] and r["name"]
        if r["house"] in rm.GOOD["sat"]:                                  # Saturn in the 3rd, 6th, 11th is the favourable set
            assert r["stars"] >= 4
        if r["house"] in rm.SAT_SPECIAL:                                  # Sade Sati (12, 1, 2), Ashtama (8), Ardhashtama (4)
            assert r["stars"] <= 2
    by = {r["rashi"]: r for r in rows}
    assert by[2]["stars"] == 5 and by[2]["house"] == 11                   # Mithuna: Saturn in the 11th, the best, so it lands last
    assert by[0]["house"] == 1 and by[1]["house"] == 12 and by[11]["house"] == 2     # the three Sade Sati phases: Mesha, Vrushabha, Meena
    assert by[5]["house"] == 8 and by[9]["house"] == 4 and by[10]["house"] == 3      # Ashtama: Kanya, Ardhashtama: Makara, relief: Kumbha
    assert S.build()["best"] == 2 and len({r["score"] for r in rows}) == 12           # a strict order for the countdown


def test_text_is_clean_and_warm():
    text = _all_text()
    for ch in ("\u2014", "\u2013"):                                       # no em dash, no en dash
        assert ch not in text
    assert not re.search(r"\b(claude|anthropic|gpt|chatgpt|ai)\b", text, re.I)
    for r in S.build()["months"]:
        assert not any(b in r["phrase"] for b in BAD), r
    assert "రేపటి" not in text and "tomorrow" not in text.lower() and "daily" not in text.lower()
    assert strip_links(S.build_seo().description) == S.build_seo().description and "http" not in text and "www." not in text


def test_lines_fit_the_free_space_of_the_card():
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for r in S.build()["months"]:                                         # phrases end left of x=963 like the longest business line
        assert d.textlength(r["phrase"], font=tf(27, "Medium")) <= 423, r["phrase"]
    for t in S.FACTS + S.REMEDY + [S.MANTRA]:
        assert d.textlength(t, font=tf(29, "Medium")) <= 1080 - 140, t


def test_title_and_description_limits():
    seo, loc = S.build_seo(), S.localizations()["en"]
    assert len(seo.title) <= 100 - len(BRAND_TITLE_SUFFIX) and len(loc["title"]) <= 100 - len(BRAND_TITLE_SUFFIX)
    assert len(seo.full_caption()) < 4500 and len(loc["description"]) < 4500
    assert seo.hashtags[0] == "#Shorts" and "2027" in seo.title and "శని" in seo.title
    cap = seo.description
    for r in S.build()["months"]:                                         # every row of the card is in the description, with its rating
        assert f"{r['name']} {'★' * r['stars']}{'☆' * (5 - r['stars'])}: {r['phrase']}" in cap
    assert "జూన్ 3, 2027" in cap and "అక్టోబర్ 20" in cap and "3 June 2027" in cap and "23 February 2028" in cap and "20 October" in cap


def test_sky_dates_in_the_module_notes_are_the_checked_ones():
    """the dates were computed with Swiss Ephemeris (Lahiri) on 2026-12-18; if the code changes them this reminds you to re-check the panchang"""
    import datetime as dt

    import swisseph as swe
    swe.set_sid_mode(swe.SIDM_LAHIRI)

    def saturn_sign(day: dt.date) -> int:
        jd = swe.julday(day.year, day.month, day.day, 12.0)             # noon UT, so IST evening; ingress days are at 05:28 and 07:12 IST
        return int(swe.calc_ut(jd, swe.SATURN, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] // 30)

    assert saturn_sign(dt.date(2027, 6, 2)) == 11 and saturn_sign(S.ENTRY) == 0           # Meena the day before, Mesha from 3 June
    assert saturn_sign(S.LAST_DAY) == 0 and saturn_sign(dt.date(2027, 10, 20)) == 11      # back in Meena on 20 October
    assert saturn_sign(dt.date(2028, 2, 22)) == 11 and saturn_sign(dt.date(2028, 2, 24)) == 0


def test_scene_uses_the_saturn_sign_and_the_twelve_rows(tmp_path):
    sc = SA.ShaniScene(SA.SEED)
    assert len(sc.stars) == sum(r["stars"] for r in S.build()["months"]) == 32
    assert sc.SIGN == Z.SATURN and sc.order[-1] == 2 and sc.best == 2                     # Mithuna lands last
    early, late = sc.frame(1.0), sc.frame(sc.seconds - 0.05)
    assert early.size == late.size == (720, 1280) and early.tobytes() != late.tobytes()
    assert 13 <= sc.seconds <= 14.5
    SA.thumbnail(tmp_path / "t.jpg")
    assert Image.open(tmp_path / "t.jpg").size == (1080, 1920)
    # the business Short is untouched by the hooks: Mesha still builds its own card and sign
    assert A.Scene(0).SIGN is None and len(A.Scene(0).stars) == sum(m["stars"] for m in A.Scene(0).c["months"])


@pytest.mark.parametrize("theme", ["emerald", "maroon"])
def test_card_renders_in_both_themes(theme):
    from mahanavi.video import rashi_shani_card as C
    img = C.card(theme=theme)
    assert img.size == (720, 1280)
