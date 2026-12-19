"""Four text-only rashi card Shorts (careful months, Ashtama Shani, powerful rashis, Guru transit): SAMPLES for the owner's review. Keeps the sky honest and the text clean."""
import datetime as dt

import pytest

from mahanavi.content import rashi_monthly as rm
from mahanavi.content import rashi_topics as T
from mahanavi.content.branding import BRAND_TITLE_SUFFIX
from mahanavi.video import rashi_text_card as C

BAD = ("వద్దు", "కూడదు", "మానండి")


@pytest.fixture(scope="module", params=sorted(T.ALL))
def topic(request):
    return T.ALL[request.param]()


def test_twelve_rows_clean_text_and_limits(topic):
    assert len(topic.rows) == 12 and len(topic.facts) == 3 and len(topic.foot) == 2
    seo = T.build_seo(topic)
    text = "\n".join([T.review_sheet(topic), seo.title, seo.full_caption(), topic.title_en])
    assert "http" not in text and "\u2014" not in text and "\u2013" not in text
    assert not any(b in text for b in BAD) and "Claude" not in text
    assert len(seo.title) + len(BRAND_TITLE_SUFFIX) <= 100 and len(topic.title_en) <= 100
    assert len(seo.full_caption()) < 4400 and seo.hashtags[0] == "#Shorts" and len(seo.hashtags) <= 15
    assert all(a and b for a, b in topic.rows)


def test_cards_have_no_stars_and_text_stays_clear_of_the_right_margin(topic):
    img = C.text_layer(topic, topic.theme)
    assert img.size == (C.CW, C.CH)
    assert img.getchannel("A").crop((1042, 460, 1080, 1100)).getbbox() is None
    assert "★" not in T.review_sheet(topic)


def test_guru_dates_match_the_research():
    ing = {(t.date(), f, to) for t, f, to in T.guru_sky()}
    assert (dt.date(2027, 1, 25), 4, 3) in ing and (dt.date(2027, 6, 26), 3, 4) in ing and (dt.date(2027, 11, 26), 4, 5) in ing


def test_ashtama_moves_with_saturn():
    rows = {k: tuple(x.strip() for x in v.split("|")) for k, v in T.ashtama().rows}      # (now, from 3 June)
    assert rows["సింహం"] == ("అష్టమ శని", "ఊరట")
    assert rows["కన్య"][1] == "అష్టమ శని" and rows["మకరం"][1] == "అర్ధాష్టమ శని"
    assert rows["ధనుస్సు"][0] == "అర్ధాష్టమ శని" and rows["కుంభం"][0] == "ఏలినాటి ముగింపు"


def test_shakti_is_a_ranking_of_all_twelve():
    labels = [a for a, _ in T.shakti().rows]
    assert [int(x.split(".")[0]) for x in labels] == list(range(1, 13))
    assert len({x.split(". ")[1] for x in labels}) == 12


def test_careful_names_two_months_for_every_rashi():
    for _a, b in T.careful().rows:
        months = b.split("|")[0].split(", ")
        assert len(months) == 2 and all(m in T.MONTH_TE for m in months)


def test_guru_rows_follow_the_house_of_guru_in_karkataka():
    rows = T.guru().rows
    for r in range(12):
        good = (3 - r) % 12 + 1 in rm.GOOD["jup"]
        assert rows[r][1].startswith("శుభం:" if good else "మిశ్రమం:")


def test_people_are_the_6th_and_8th_rashi():
    rows = {k: tuple(x.strip() for x in v.split("|")) for k, v in T.people().rows}
    assert rows["మేషం"] == ("కన్య", "వృశ్చికం") and rows["మీనం"] == ("సింహం", "తుల") and rows["సింహం"] == ("మకరం", "మీనం")
    assert all(a != b and a != k and b != k for k, (a, b) in rows.items())
    assert len(T.people().title) + len(" | Mahanavi Spirituals") <= 100


def test_video_scene_uses_the_topic_theme_and_gold_is_readable():
    """the video used to get the engine default (emerald) instead of the topic's colours; the render now passes the topic theme"""
    import inspect

    from mahanavi.video import rashi_business_one as one
    from mahanavi.video import rashi_text_card as card

    assert "RT.ALL[topic]().theme" in inspect.getsource(card.render)
    g = one.THEMES["gold"]
    assert g["mid"][0] > 200 and g["mid"][1] > 150 and g["mid"][2] < 80          # a real gold, not brown or yellow
    lum = lambda c: 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]                # noqa: E731
    assert lum(g["bot"]) > 5 * lum(g["body"]) and lum(g["mid"]) > 5 * lum(g["body"])      # dark brown text stays readable on the whole sky
    t = T.people()
    assert t.theme == "gold" and t.big and not t.foot_on_card
    m = card.metrics(t)
    assert m["y0"] + 12 * m["rh"] + 20 <= m["cta"]                                # the rows end above the subscribe lines
    assert m["text"] > card.SMALL["text"] and m["name"] > card.SMALL["name"]


def test_people_third_line_is_the_owners_wording():
    """owner 2026-12-19 20:25 IST dictated this line; the wheel card draws the same text"""
    assert T.people().facts[2] == "జాగ్రత్త అంటే దూరం చేసుకోవడం కాదు, అర్థం చేసుకుని తెలివిగా మసులుకోవడం"
    assert T.people().facts[1] == "పెళ్లి పొంతనలో దీన్ని షడష్టకం అంటారు"
    assert "తెలివిగా మసులుకోవడం" in T.build_seo(T.people()).description


def test_people_title_is_the_owners_wording_and_in_the_description():
    """owner 2026-12-19 20:34 IST: 'Jeevitham lo meeru ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి?' as the title, and the words in the description"""
    t = T.people()
    assert t.title == "జీవితంలో మీరు ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి? | Rashi Compatibility"
    assert " ".join(t.head).replace("  ", " ").startswith("జీవితంలో మీరు ఏ రాశి వారితో")
    cap = T.build_seo(t).full_caption()
    assert cap.count("జీవితంలో మీరు ఏ రాశి వారితో జాగ్రత్తగా ఉండాలి?") >= 2        # the opening line and the first question
    assert len(t.title) + len(" | Mahanavi Spirituals") <= 100
