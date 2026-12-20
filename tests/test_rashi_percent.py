"""The 12 percentage Shorts (2027 love, money, health out of 100): scores, texts, card, poster plan, workflow."""
from __future__ import annotations

import re
import shutil
import subprocess
from datetime import date
from zoneinfo import ZoneInfo

import numpy as np
import pytest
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
    assert set(d[True]["workflow_dispatch"]["inputs"]) == {"date", "hour", "publish_now", "plan", "public", "only", "sync", "check"} and "schedule" not in d[True]
    run = [s for s in d["jobs"]["post-rashi-percent"]["steps"] if s.get("name", "").startswith("Render")][0]["run"]
    assert "post_rashi_percent_short" in run and "--only" in run and d["concurrency"]["group"] == "post-rashi-percent"
    assert d["jobs"]["post-rashi-percent"]["timeout-minutes"] >= 90


def _all_patches(L: dict):
    for k, v in L.items():
        for it in (v if isinstance(v, list) else [v]):
            yield k, it


def test_card_is_space_and_clear_of_the_buttons():
    assert card.BACKGROUND == "space" and card.BAR_X1 <= 940 and card.RIGHT_ZONE_X == 940
    for r in range(12):
        for name, (x, y, img) in _all_patches(card.layers(rp.build(r))):
            a = np.asarray(img)[..., 3]
            ys, xs = np.mgrid[0:a.shape[0], 0:a.shape[1]]
            zone = (xs + x > card.RIGHT_ZONE_X) & (ys + y >= card.RIGHT_ZONE_Y)
            assert a[zone].max(initial=0) == 0, name                                  # nothing readable in the right buttons zone below y 1000


def test_music_only_no_sound_effects(monkeypatch):
    """owner 2026-12-19 22:37: 'Don't add other sounds'"""
    assert card.PercentScene.sfx == []
    seen = {}

    def fake_mix(events, music, seconds, sfx=False):
        seen.update(events=list(events), sfx=sfx, seconds=seconds)
        raise RuntimeError("stop here")

    monkeypatch.setattr(card.A, "_mix", fake_mix)
    with pytest.raises(RuntimeError):
        card.render(0, __import__("pathlib").Path("/tmp/never.mp4"))
    assert seen["events"] == [] and seen["sfx"] is False and seen["seconds"] == card.SECONDS


def test_bars_land_on_consecutive_beats_of_the_music():
    assert list(card.BEATS) == sorted(card.BEATS) and len(set(card.BEATS)) == len(card.BEATS)
    assert all(d in card.BEATS for d in card.DONE) and list(card.DONE) == sorted(card.DONE)
    i = card.BEATS.index(card.DONE[0])
    assert list(card.DONE) == list(card.BEATS[i:i + 3])                                 # three beats in a row
    for k in range(3):
        assert card.START[k] == pytest.approx(card.DONE[k] - card.T_CROSS)
        assert card.START[k] > card.LAND[k]                                              # the block is in place before its bar starts
    assert card.LAND == tuple(sorted(card.LAND)) and card.T_MONTHS in card.BEATS and card.T_FOOT in card.BEATS
    assert all(w in card.BEATS for w in card.WAVES) and card.WAVES == (3.878, 8.203)
    assert card.T_MONTHS > card.DONE[-1] and card.T_FOOT > card.T_MONTHS and card.T_FOOT < card.SECONDS - 3


@pytest.mark.skipif(shutil.which("ffmpeg") is None, reason="ffmpeg is needed to decode the music")
def test_beats_match_the_attacks_of_the_real_mix():
    """BEATS were measured on the 11 s mix of the Mahanavi bed; this fails if the music file or its looping changes"""
    from mahanavi.config import get_settings

    bed = card.A._music(get_settings().alert_short_music_path, card.SECONDS).mean(axis=1)           # noqa: SLF001
    found = card.beats_in(bed, card.A.SR)
    near = [min(abs(f - b) for f in found) for b in card.BEATS]
    assert all(n <= 0.045 for n in near), list(zip(card.BEATS, near))
    for b in card.DONE:                                                                  # the three landings are exact
        assert min(abs(f - b) for f in found) <= 0.03


def test_spring_starts_gently_overshoots_a_little_and_settles():
    assert card.spring(0) == 0 and card.spring(1.0) == pytest.approx(1.0, abs=1e-9)
    assert card.spring(0.02) < 0.01                                                      # no jump at the start
    peak = max(card.spring(k / 200) for k in range(0, 601))
    assert 1.03 < peak < 1.07
    assert card.spring(card.X_END) == 1.0 and card.spring(9) == 1.0 and all(abs(card.spring(2.7 + k / 100) - 1) < 0.01 for k in range(0, 10))
    assert max(card.spring(k / 100, 0.8) for k in range(0, 300)) < 1.03 and card.spring(1.0, 0.8) == pytest.approx(1.0, abs=1e-9)
    assert card.spring(3.5, 0.8) == 1.0 and card.spring(3.5, 0.75) == 1.0


def test_number_pop_slams_on_the_beat_and_settles():
    assert card.pop(-1) == 1.0 and card.pop(-0.05) == 1.0
    assert 1.25 < card.pop(0.0) < 1.32 and card.pop(0.0) == max(card.pop(k / 1000) for k in range(-50, 600))
    assert card.pop(0.16) < 1.0                                                          # a small undershoot
    assert abs(card.pop(1.5) - 1.0) < 0.005


def test_beat_pulse_peaks_on_a_beat_and_fades():
    s = card.PercentScene(0)
    assert s.beat_pulse(card.BEATS[3]) == pytest.approx(1.0) and s.beat_pulse(card.BEATS[3] + 0.6) < 0.06
    assert s.beat_pulse(0.2) == 0.0


def test_numbers_follow_the_bar_exactly():
    s = card.PercentScene(7)
    for i in range(3):
        pct = s.d["rows"][i]["pct"]
        for t in np.arange(0.0, 4.0, 0.05):
            val = round(pct * s.progress(i, t))
            assert 0 <= val <= pct
            assert abs(val / pct - min(1.0, s.bar_w(i, t) / (s.max_w * pct / 100))) < 0.02 or s.bar_w(i, t) == s.max_w      # the bar is the number
        assert round(pct * s.progress(i, card.DONE[i])) == pct and round(pct * s.progress(i, card.DONE[i] - 0.1)) < pct
        assert s.progress(i, 0.0) == 0.0 and s.progress(i, 9.0) == 1.0


def test_bars_stay_inside_the_glass_and_end_on_the_percentage():
    s = card.PercentScene(0)
    assert s.max_w == round((card.BAR_X1 - card.BAR_X0 - 2 * card.FILL_IN) * s.sc)
    for i in range(3):
        for k in range(0, 111):
            assert 0 <= s.bar_w(i, k / 10) <= s.max_w
        assert s.bar_w(i, 20.0) == round(s.max_w * s.d["rows"][i]["pct"] / 100) and s.bar_w(i, 0.0) == 0


def test_bars_are_glossy_glass():
    s = card.PercentScene(0)
    fr = s.frame_arr(6.0, still=True)
    x = s.x0 + round(s.bar_w(0, 6.0) * 0.5)
    y0, h = s.y0[0], s.h
    top = fr[y0 + round(0.18 * h): y0 + round(0.34 * h), x - 20: x + 20].astype(int).mean()
    low = fr[y0 + round(0.62 * h): y0 + round(0.78 * h), x - 20: x + 20].astype(int).mean()
    assert top > low + 12                                                          # a gloss strip on top, deeper colour below


def test_frames_are_reproducible():
    s = card.PercentScene(3)
    for t in (0.3, 1.6, 2.05, 3.4, 8.4):
        assert np.array_equal(s.frame_arr(t), s.frame_arr(t))
    assert not np.array_equal(s.frame_arr(2.0), s.frame_arr(2.1))


def test_the_level_word_appears_only_after_the_bar_has_landed():
    s = card.PercentScene(7)
    s.comets, s.twinkle = [], []
    for i in range(3):
        x, y, p = s.level[i]
        h, w = p.shape[:2]
        before = np.abs(s.frame_arr(card.DONE[i] - 0.2).astype(int) - s.static.astype(int))[y:y + h, x:x + w].max()
        after = np.abs(s.frame_arr(card.DONE[i] + 0.6).astype(int) - s.static.astype(int))[y:y + h, x:x + w].max()
        assert before < 110 < 150 < after, (i, before, after)


def test_blocks_slide_in_on_the_beat_and_the_first_frame_already_has_the_heading():
    s = card.PercentScene(0)
    s.comets, s.twinkle = [], []
    f0 = s.frame_arr(0.0)
    assert np.abs(f0.astype(int) - s.static.astype(int))[round(300 * s.sc):round(1250 * s.sc)].max() < 90          # no block yet, only drifting lights
    x, y, p = s.label[0]
    late = np.abs(s.frame_arr(card.LAND[0] + 0.3).astype(int) - s.static.astype(int))[y:y + p.shape[0], x:x + p.shape[1]].max()
    assert late > 150                                                                # the label is there once it has landed


def test_no_planet_at_the_bottom():
    """owner 2026-12-19 22:26: remove the planets at the bottom"""
    for r in (0, 9):
        s = card.PercentScene(r)
        assert not hasattr(s, "planet") and "ruler" not in s.d
        s.comets, s.twinkle = [], []
        a = round(1640 * s.sc)
        assert np.abs(s.frame_arr(5.0).astype(int)[a:] - s.static.astype(int)[a:]).mean() < 3.0          # below the notes: only the soft drifting lights


def test_card_wording_has_no_shatalu_and_asks_100_percent():
    """owner 2026-12-19 22:24: no 'శాతాలు' on the card, '100%కి ఎంత?' under the heading, the foot line big"""
    assert rp.CARD_HEAD == "ప్రేమ, డబ్బు, ఆరోగ్యం" and rp.CARD_ASK == "100%కి ఎంత?"
    for r in range(12):
        d = rp.build(r)
        text = rp.CARD_HEAD + rp.CARD_ASK + d["foot"] + "".join(x["level"] + x["te"] for x in d["rows"])
        assert "శాతాలు" not in text and "శాతం" not in text
    assert rp.FOOT == "ప్రయత్నమే అసలు బలం"
    a = np.asarray(card.layers(rp.build(0))["foot"][2])[..., 3]
    rows = np.where(a.max(axis=1) > 0)[0]
    assert rows.size and rows.max() - rows.min() >= 70                               # the foot line is tall (large type), not the old small line


def test_the_strongest_area_gets_the_biggest_landing():
    for r in range(12):
        s = card.PercentScene(r)
        pcts = [x["pct"] for x in s.d["rows"]]
        assert pcts[s.best] == max(pcts) and s.best == pcts.index(max(pcts))
        s.frame_arr(card.DONE[s.best] + 0.05)                                          # renders without trouble at the biggest moment


def test_space_background_is_dark_with_galaxies_and_comets_that_move_slowly():
    card.STATIC = False
    try:
        s = card.PercentScene(0)
    finally:
        card.STATIC = True
    assert s.static[:, :, :].mean() < 60                                              # black space, text stays readable
    assert len(card.COMETS) >= 3 and all(c[2] <= 80 for c in card.COMETS)            # slow motion: at most 80 card units a second
    f1, f2 = s.frame_arr(5.0), s.frame_arr(5.2)
    assert not np.array_equal(f1, f2)
    a, b = s.comets[0], s.comets[0]
    assert abs(a[2] * 0.2) < 15 and a[4].max() > 0.9                                   # a bright head and a long tail: moves under 15 px in 0.2 s
    assert s.comets[0][4].shape[1] > 250 * s.sc                                       # the tail is long


def test_static_card_has_no_comets_and_the_thumbnail_equals_the_video_frame():
    assert card.STATIC is True
    s = card.PercentScene(7)
    assert s.comets == [] and s.twinkle == []
    a = s.frame_arr(card.THUMB_T, still=True)
    assert np.array_equal(a, s.frame_arr(card.THUMB_T, still=True))
    assert "96%" in "".join(r["pct"] and f"{r['pct']}%" for r in s.d["rows"])


def test_publish_now_spaces_the_rest_two_to_four_minutes_apart():
    from datetime import datetime, timezone

    calls, listed = [], {}

    class Vids:
        def list(self, part, id):
            return type("R", (), {"execute": lambda s: {"items": [{"id": i, "status": {"privacyStatus": "private", "publishAt": "2026-12-20T11:00:00Z", "selfDeclaredMadeForKids": False}} for i in id.split(",")]}})()

        def update(self, part, body):
            calls.append(body)
            return type("R", (), {"execute": lambda s: {}})()

    yt = type("Y", (), {"videos": lambda s: Vids()})()
    up = type("U", (), {"_build_service": lambda s: yt})
    settings = type("S", (), {"timezone": "Asia/Kolkata"})()
    orig = p.YouTubeShortsUploader
    p.YouTubeShortsUploader = lambda st: up()
    try:
        assert p.publish_now(settings, "a,b,c,d", now=datetime(2026, 12, 20, 8, 30, tzinfo=timezone.utc)) == 0
    finally:
        p.YouTubeShortsUploader = orig
    assert calls[0]["status"]["privacyStatus"] == "public" and "publishAt" not in calls[0]["status"]
    ts = [datetime.strptime(c["status"]["publishAt"], "%Y-%m-%dT%H:%M:%SZ") for c in calls[1:]]
    assert all(c["status"]["privacyStatus"] == "private" for c in calls[1:])
    gaps = [(b - a).total_seconds() / 60 for a, b in zip([datetime(2026, 12, 20, 8, 30)] + ts, ts)]
    assert all(2 <= g <= 4.01 for g in gaps)
