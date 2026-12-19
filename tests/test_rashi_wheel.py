"""The solar system version of the Ashtama/Shadashtaka Short (sample, gold theme)."""
from __future__ import annotations

import numpy as np
from PIL import ImageDraw, Image

from mahanavi.content import rashi_topics as T
from mahanavi.video import rashi_wheel_card as W
from mahanavi.video.rashi_month_short import tf


def test_six_and_eight_match_the_table_card():
    rows = {k: tuple(x.strip() for x in v.split("|")) for k, v in T.people().rows}
    for i in range(12):
        s, e = W.six_eight(i)
        assert rows[W.name(i)] == (W.name(s), W.name(e))
    assert W.six_eight(0) == (5, 7) and W.six_eight(11) == (4, 6)


def test_names_stay_inside_the_safe_area():
    d = ImageDraw.Draw(Image.new("RGB", (4, 4)))
    for i in range(12):
        w = d.textlength(W.name(i), font=tf(42, "Black"))
        x, y = W.label_box(i, w, 44)
        left, right = x - w / 2 - 22, x + w / 2 + 22                    # with the badge around it
        assert left >= 30 and right <= 1000, (W.name(i), left, right)
        if y > 1000:
            assert right <= 940, (W.name(i), right)                     # the Shorts buttons start on the right below this height (earlier accepted cards ran to x 1035 above it)
        assert 432 <= y - 38 and y + 38 <= 1150                         # between the three fact lines and the caption block


def test_captions_are_clean_and_gentle():
    for i in range(12):
        s, e = W.six_eight(i)
        text = " ".join((W.name(i), W.tho(W.name(s)), W.tho(W.name(e))))
        assert not any(c in text for c in "\u2014\u2013") and "http" not in text
        assert not any(b in text for b in ("వద్దు", "కూడదు", "మానండి"))


def test_the_wheel_renders_and_moves():
    sc = W.WheelScene()
    a, b = sc.frame_arr(0.2), sc.frame_arr(W.THUMB_T)
    assert a.shape == (1280, 720, 3) and a.dtype == np.uint8
    assert np.abs(a.astype(int) - b.astype(int)).sum() > 0
    assert W.T0 + 12 * W.STEP <= W.SECONDS and W.SECONDS <= 60           # every rashi gets its turn inside one Short
    assert sc.step_at(0.1)[0] == -1 and sc.step_at(W.SECONDS)[0] == 11


def test_nine_grahas_on_nine_rings():
    """the Sun in the middle, eight grahas on eight orbits, the rashi belt the ninth ring"""
    assert len(W.GRAHAS) == 8 and len(W.RINGS) == 8 and max(W.RINGS) + 12 < W.R_NODE
    names = [g[0] for g in W.GRAHAS]
    assert len(set(names)) == 8 and "రాహువు" in names and "కేతువు" in names
    rahu, ketu = W.GRAHAS[6], W.GRAHAS[7]
    assert rahu[1] < 0 and ketu[1] == rahu[1] and abs((ketu[4] - rahu[4]) - 3.14159) < 1e-3       # always backwards, always opposite each other
    assert all(g[1] == int(g[1]) for g in W.GRAHAS)                                              # whole turns, so the video loops cleanly
