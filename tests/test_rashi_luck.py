"""The 12 luck door Shorts (2027, what each rashi can do for good luck): texts, titles, tags, card, symbols, motion, poster plan, workflow."""
from __future__ import annotations

from datetime import date
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import yaml

from mahanavi.content import rashi_luck as RL
from mahanavi.content.branding import brand_tags, brand_title
from mahanavi.scripts import post_rashi_luck_short as p
from mahanavi.video import rashi_luck_card as card
from mahanavi.video import rashi_symbols as sym

IST = ZoneInfo("Asia/Kolkata")
BAD = ("వద్దు", "కూడదు", "మానండి")
ROOT = Path(__file__).resolve().parents[1]


def all_text(r: int) -> str:
    s = RL.build_seo(r)
    return s.title + s.description + " ".join(s.hashtags) + " ".join(s.extra_tags) + "".join(v for _, v in RL.build(r)["rows"]) + RL.FOOT


def test_every_title_has_adrushtam_and_the_twelve_differ():
    titles = [RL.seo_title(r) for r in range(12)]
    assert all("అదృష్టం" in t and "2027" in t for t in titles)
    assert len(set(t.split(" | ")[0] for t in titles)) == 12
    for r, t in enumerate(titles):
        assert len(brand_title(t)) <= 100, (r, len(brand_title(t)))
        assert t.endswith(f"| {RL.TRANSLIT[r]} Luck 2027") and RL.needle(r) in t
    assert len({RL.needle(r) for r in range(12)}) == 12


def test_text_is_warm_clean_and_link_free():
    for r in range(12):
        t = all_text(r)
        assert not any(b in t for b in BAD)
        assert "—" not in t and "–" not in t and "http" not in t and "Claude" not in t and "AI " not in t
        s = RL.build_seo(r)
        assert s.description.startswith(s.title + " | Mahanavi Spirituals")
        assert len(s.full_caption()) < 4500


def test_description_carries_the_five_points_and_search_words():
    for r in range(12):
        d, s = RL.build(r), RL.build_seo(r)
        for label, value in d["rows"]:
            assert f"• {label}: {value}" in s.description
        for w in ("అదృష్ట రంగు", "అదృష్ట సంఖ్య", "రాశి ఫలాలు", "Search:", "rasi phalalu 2027 telugu", "lucky months 2027", "కష్టపడేవారిని మాత్రమే వరిస్తుంది"):
            assert w in s.description, (r, w)


def test_tags_include_the_search_words_and_fit():
    for r in range(12):
        s = RL.build_seo(r)
        tags = brand_tags([h.lstrip("#") for h in s.hashtags] + s.extra_tags)
        assert sum(len(t) + (2 if " " in t else 0) + 1 for t in tags) <= 500
        assert len(tags) >= 20 and "అదృష్ట రంగు" in tags and f"{RL.TRANSLIT[r]} luck 2027" in tags


def test_uploader_passes_the_extra_tags():
    src = (ROOT / "src/mahanavi/publishers/youtube_shorts_uploader.py").read_text(encoding="utf-8")
    assert 'getattr(seo, "extra_tags"' in src


def test_card_wording_follows_the_owners_text():
    d = RL.build(6)
    assert RL.CARD_LINES == ("2027 లో అదృష్టం", "తలుపు తట్టాలంటే", "ఏమి చేయాలో", "తెలుసుకోండి")
    assert [a for a, _ in d["rows"]] == ["పూజించవలసిన దైవం, రోజు", "ఈ అలవాట్లకు దగ్గరగా ఉండండి", "కలిసివచ్చే నెలలు", "కుదిరినప్పుడు చేయవలసిన దానం", "కలిసివచ్చే రంగు, సంఖ్య"]
    assert d["rows"][0][1] == "మహాలక్ష్మి అమ్మవారు, శుక్రవారం" and RL.FOOT == "అదృష్టం కష్టపడేవారిని మాత్రమే వరిస్తుంది, బద్ధకస్తులను, నిర్లక్ష్యంగా ఉండేవారిని కాదు"


def test_text_stays_clear_of_the_buttons_and_the_bottom_bar():
    for r in range(12):
        card.layers(r)
        assert card.layers(r)["bottom"] <= 1650, (r, card.layers(r)["bottom"])


def test_each_rashi_has_its_own_symbol_watermark():
    masks = [sym.mask(r, 120) for r in range(12)]
    assert all(m.max() > 0.9 and 0.04 < m.mean() < 0.45 for m in masks)
    assert len({m.round(1).tobytes() for m in masks}) == 12


def test_cover_frame_equals_the_card_and_the_video_moves():
    L = card.layers(6)
    f0, f1 = card.frame(L, 0.0), card.frame(L, 2.5)
    assert np.array_equal(np.asarray(card.card(6)), f0)
    assert not np.array_equal(f0, f1) and np.abs(f0.astype(int) - f1.astype(int)).mean() > 0.3
    assert np.array_equal(card.frame(L, 1.3), card.frame(L, 1.3))
    ta = L["ta"][..., 0] >= 1.0                                                       # the text itself never moves
    assert np.array_equal(f0[ta], f1[ta])


def test_the_door_is_golden_and_music_only():
    src = (ROOT / "src/mahanavi/video/rashi_luck_card.py").read_text(encoding="utf-8")
    assert "alert_short_music_path" in src and "_mix([]" in src


def test_plan_is_twelve_distinct_minutes_between_8_and_9_30_at_least_3_apart():
    times = p.schedule(date(2026, 12, 21), IST)
    assert sorted(times) == list(range(12))
    ts = sorted(times.values())
    assert ts[0].hour == 8 and ts[0].minute >= 2 and (ts[-1].hour, ts[-1].minute) <= (9, 28)
    assert all((b - a).total_seconds() >= 180 for a, b in zip(ts, ts[1:]))
    assert times == p.schedule(date(2026, 12, 21), IST)


def test_workflow_is_dispatch_only_and_runs_the_luck_poster():
    wf = yaml.safe_load((ROOT / ".github/workflows/post-rashi-luck.yml").read_text(encoding="utf-8"))
    on = wf.get("on", wf.get(True))
    assert list(on) == ["workflow_dispatch"] and {"date", "plan", "public", "only", "sync", "check"} <= set(on["workflow_dispatch"]["inputs"])
    text = (ROOT / ".github/workflows/post-rashi-luck.yml").read_text(encoding="utf-8")
    assert "post_rashi_luck_short" in text and "post_rashi_percent_short" not in text


def test_poster_entry_points():
    assert callable(p.main) and callable(p.sync) and callable(card.render) and callable(card.thumbnail)
    assert p.parse_only("1, 5,12") == [0, 4, 11]
