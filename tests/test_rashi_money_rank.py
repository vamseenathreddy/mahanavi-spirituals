"""The money ranking Short (2027, twelve rashis ranked by money): texts, ranking, card, poster plan, workflow."""
from __future__ import annotations

import re
from pathlib import Path

import numpy as np
import yaml

from mahanavi.content import rashi_money_rank as mr
from mahanavi.content.branding import brand_title
from mahanavi.scripts import post_rashi_money_rank_short as p
from mahanavi.video import rashi_money_rank_card as card

ROOT = Path(__file__).resolve().parents[1]
BAD = ("వద్దు", "కూడదు", "మానండి")


def test_title_has_english_and_fits():
    assert "Money Rashi 2027" in mr.HEADLINE and mr.NEEDLE in mr.HEADLINE
    assert len(brand_title(mr.HEADLINE)) <= 100


def test_ranking_is_twelve_rashis_best_first():
    rk = mr.ranking()
    assert sorted(x["r"] for x in rk) == list(range(12))
    pcts = [x["pct"] for x in rk]
    assert pcts == sorted(pcts, reverse=True) and pcts[0] == 96 and pcts[-1] == 58
    assert all(len(x["months"]) == 2 and all(1 <= m <= 12 for m in x["months"]) for x in rk)


def test_text_is_warm_clean_and_link_free():
    s = mr.build_seo()
    t = s.title + s.description + " ".join(s.hashtags) + " ".join(s.extra_tags)
    assert not any(b in t for b in BAD)
    assert "\u2014" not in t and "\u2013" not in t
    assert not re.search(r"https?://|www\.", t)
    assert "Claude" not in t and "AI" not in re.findall(r"\b[A-Z]{2}\b", t)
    assert len(s.description) < 4500 and len(s.hashtags) == 7
    assert s.description.startswith(mr.HEADLINE + " | Mahanavi Spirituals")
    assert mr.NOTE_TE in s.description and "జాతకం కాదు" in s.description


def test_card_text_stays_clear_of_the_buttons_and_above_the_app_bar():
    L = card.layers()
    assert L["bottom"] <= 1650
    fg = L["fg"]
    k = card.W / 1080
    right = fg[int(470 * k):int(1650 * k), int(945 * k):, 3]
    assert right.max() < 90, "only a faint glow may reach the buttons on the right, never text or plates"


def test_cover_is_frame_zero_and_the_video_moves():
    L = card.layers()
    f0, f1 = card.frame(L, 0.0), card.frame(L, 3.0)
    assert f0.shape == (card.H, card.W, 3) and not np.array_equal(f0, f1)
    assert np.array_equal(np.asarray(card.card()), f0)


def test_plan_prints_the_golive_time(capsys):
    assert p.main(["--plan"]) == 0
    assert "Tue 22 Dec 06:34 AM IST" in capsys.readouterr().out


def test_workflow_is_dispatch_only_with_the_right_inputs():
    wf = yaml.safe_load((ROOT / ".github" / "workflows" / "post-rashi-money-rank.yml").read_text(encoding="utf-8"))
    on = wf.get("on") or wf.get(True)
    assert set(on) == {"workflow_dispatch"}
    assert set(on["workflow_dispatch"]["inputs"]) == {"at", "plan", "public", "reschedule", "check"}
