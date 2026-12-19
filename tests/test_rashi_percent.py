"""The 12 percentage Shorts (2027 love, money, health out of 100): scores, texts, card, poster plan, workflow."""
from __future__ import annotations

import re
from datetime import date
from zoneinfo import ZoneInfo

import numpy as np
import yaml

from mahanavi.content import rashi_percent as rp
from mahanavi.scripts import post_rashi_percent_short as p
from mahanavi.scripts import post_rashi_topics_short as topics_poster
from mahanavi.video import rashi_percent_card as card

IST = ZoneInfo("Asia/Kolkata")
BAD = ("వద్దు", "కూడదు", "మానండి")


def test_percentages_cover_the_range_and_every_rashi():
    pc = rp.percents()
    for a in rp.AREAS:
        assert len(pc[a]) == 12 and all(rp.LO <= v <= rp.HI for v in pc[a])
        assert min(pc[a]) == rp.LO and max(pc[a]) == rp.HI            # the twelve are spread over the whole range
    assert len({tuple(pc[a][r] for a in rp.AREAS) for r in range(12)}) == 12   # no two rashis get the same three numbers


def test_best_months_are_two_distinct_calendar_months():
    for r in range(12):
        m = rp.best_months(r)
        assert len(m) == 2 and m == sorted(m) and all(1 <= x <= 12 for x in m)


def test_scores_are_deterministic():
    assert rp.percents() == rp.percents(rp.YEAR)


def test_titles_fit_and_carry_the_numbers():
    for r in range(12):
        d = rp.build(r)
        t = rp.seo_title(r)
        assert len(t) + len(" | Mahanavi Spirituals") <= 100
        assert all(f"{x['te']} {x['pct']}%" in t for x in d["rows"])
        assert t.startswith(rp.needle(r))
        assert len(rp.title_en(r)) <= 100


def test_needles_are_unique_and_do_not_match_other_series():
    from mahanavi.content import rashi_love_seo as love

    needles = [rp.needle(r) for r in range(12)]
    assert len(set(needles)) == 12
    for r in range(12):
        assert not any(n in rp.seo_title(r) for i, n in enumerate(needles) if i != r)
        assert not any(n in love.title(r) for n in needles)


def test_texts_are_clean_gentle_and_link_free():
    for r in range(12):
        seo = rp.build_seo(r)
        text = seo.title + seo.description + "".join(seo.hashtags) + rp.english_block(r) + rp.review_sheet()
        assert "—" not in text and "–" not in text
        assert not any(b in text for b in BAD)
        assert not re.search(r"https?://|www\.", text)
        assert not re.search(r"\bAI\b|Claude|artificial", text)
        assert len(seo.full_caption()) < 4500
        assert len([h for h in seo.hashtags]) <= 15
        assert "personal horoscope" in rp.english_block(r) and "వ్యక్తిగత జాతకం కాదు" in seo.description


def test_card_text_is_gentle():
    for r in range(12):
        d = rp.build(r)
        for x in d["rows"]:
            assert x["level"] and x["tip"] and not any(b in x["level"] + x["tip"] for b in BAD)
        assert not any(b in d["foot"] for b in BAD)


def test_plan_is_twelve_random_minutes_between_nine_and_ten():
    t = p.schedule(date(2026, 12, 20), IST)
    assert sorted(t) == list(range(12))
    times = sorted(t.values())
    assert all(x.hour == 9 and 1 <= x.minute <= 59 for x in times)
    assert len({x.minute for x in times}) == 12
    assert all((b - a).total_seconds() >= 120 for a, b in zip(times, times[1:]))
    assert p.schedule(date(2026, 12, 20), IST) == t                              # the approved plan is the one that runs
    assert p.schedule(date(2026, 12, 21), IST) != t                              # another day, another plan
    assert p.schedule(date(2026, 12, 20), IST, seed="x") != t


def test_plan_shuffles_the_rashi_order():
    for d in (date(2026, 12, 20), date(2026, 12, 21), date(2026, 12, 22)):
        t = p.schedule(d, IST)
        assert [r for r, _ in sorted(t.items(), key=lambda kv: kv[1])] != list(range(12))


def test_go_live_stamp_is_utc():
    t = p.schedule(date(2026, 12, 20), IST)
    s = topics_poster.utc_stamp(t[0])
    assert s.startswith("2026-12-20T0") and s.endswith(".000Z") and s[11:13] in ("03", "04")     # 09:01 to 09:59 IST = 03:31 to 04:29 UTC


def test_parse_only():
    assert p.parse_only("") == list(range(12))
    assert p.parse_only("12, 1,1") == [0, 11]


def test_workflow_is_dispatch_only_with_the_right_inputs():
    d = yaml.safe_load(open(".github/workflows/post-rashi-percent.yml", encoding="utf-8"))
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"date", "plan", "public", "only", "sync", "check"} and "schedule" not in d[True]
    run = [s for s in d["jobs"]["post-rashi-percent"]["steps"] if s.get("name", "").startswith("Render")][0]["run"]
    assert "post_rashi_percent_short" in run and "--only" in run and d["concurrency"]["group"] == "post-rashi-percent"
    assert d["jobs"]["post-rashi-percent"]["timeout-minutes"] >= 90


def test_card_is_blue_without_stars_and_clear_of_the_buttons():
    assert card.THEME == "blue" and card.BAR_X1 <= 940
    for r in range(12):
        main, late = card.static_layer(rp.build(r))
        for img in (main, late):
            a = np.asarray(img)[..., 3]
            assert a[1000:, 941:].max() == 0                                        # nothing in the right buttons zone below y 1000


def test_bars_fill_in_order_and_numbers_reach_the_percentages():
    s = card.PercentScene(7)
    pr = [s.progress(i, 3.0) for i in range(3)]
    assert pr[0] >= pr[1] >= pr[2] and s.progress(0, 0.0) == 0.0 and s.progress(2, 6.0) == 1.0
    f0, f1 = s.frame_arr(0.2), s.frame_arr(5.0)
    assert f0.shape == f1.shape and f0.dtype == np.uint8 and not np.array_equal(f0, f1)


def test_no_planet_at_the_bottom():
    """owner 2026-12-19 22:26: remove the planets at the bottom"""
    for r in (0, 9):
        s = card.PercentScene(r)
        assert not hasattr(s, "planet") and "ruler" not in s.d
        fr = s.frame_arr(5.0)
        a = round(1640 * s.sc)
        assert np.array_equal(fr[a:], s.static[a:])                                  # below the notes the card is only the background


def test_bars_are_glass_and_stay_inside_the_tube():
    s = card.PercentScene(0)
    tube = round((card.BAR_X1 - card.BAR_X0 - 2 * card.FILL_IN) * s.sc)
    assert s.max_w == tube
    for i in range(3):
        for k in range(0, 111):
            w = s.bar_w(i, k / 10)
            assert 0 <= w <= s.max_w
        full = round(s.max_w * s.d["rows"][i]["pct"] / 100)
        assert s.bar_w(i, 20.0) == full and s.bar_w(i, 0.0) == 0                        # ends exactly on the percentage
    fr = s.frame_arr(6.0)
    x = s.x0 + round(s.bar_w(0, 6.0) * 0.5)
    y0, h = s.y0[0], s.h
    top = fr[y0 + round(0.18 * h): y0 + round(0.34 * h), x - 20: x + 20].astype(int).mean()
    low = fr[y0 + round(0.62 * h): y0 + round(0.78 * h), x - 20: x + 20].astype(int).mean()
    assert top > low + 12                                                          # a gloss strip on top, deeper colour below


def test_bar_springs_a_little_and_settles():
    assert card.bounce(0) == 0 and abs(card.bounce(1) - 1) < 1e-9
    peak = max(card.bounce(k / 200) for k in range(201))
    assert 1.01 < peak < 1.06                                                      # a small overshoot, never a big one
    assert card.settle(1) == 1 and card.settle(0) == 0 and all(card.settle(k / 50) <= 1 for k in range(51))


def test_card_wording_has_no_shatalu_and_asks_100_percent():
    """owner 2026-12-19 22:24: no 'శాతాలు' on the card, '100%కి ఎంత?' under the heading, the foot line big"""
    assert rp.CARD_HEAD == "ప్రేమ, డబ్బు, ఆరోగ్యం" and rp.CARD_ASK == "100%కి ఎంత?"
    for r in range(12):
        d = rp.build(r)
        text = rp.CARD_HEAD + rp.CARD_ASK + d["foot"] + "".join(x["level"] + x["te"] for x in d["rows"])
        assert "శాతాలు" not in text and "శాతం" not in text
    assert rp.FOOT == "ప్రయత్నమే అసలు బలం"
    img = card.static_layer(rp.build(0))[1]                                      # the late layer holds the best months and the foot line
    a = np.asarray(img)[..., 3]
    rows = np.where(a[1340:1460].max(axis=1) > 0)[0]
    assert rows.size and rows.max() - rows.min() >= 70                           # the foot line is tall (large type), not the old small line
    assert a[1000:, 941:].max() == 0
