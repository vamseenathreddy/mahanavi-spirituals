"""The slowly turning Saturn behind the Shani Short (owner 2026-12-18: "show that planet, how it rotates slowly").
These tests keep it a background: it turns, it stays smooth, it never paints over the Telugu, and the business Short is untouched by the hook."""
import time

import numpy as np
import pytest
from PIL import Image

from mahanavi.video import planet_bg as PB
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_shani_anim as SA


@pytest.fixture(scope="module")
def scene():
    return SA.ShaniScene(SA.SEED)


def _plain(**kw) -> PB.Saturn:
    base = dict(SA.PLANET)
    base.update(kw)
    return PB.Saturn(scale=A.SC, frame_wh=(A.W, A.H), duration=13.75, **base)


def test_layer_is_a_premultiplied_rgba_inside_the_frame(scene):
    p = scene.planet
    x0, y0, x1, y1 = p.box
    assert 0 <= x0 < x1 <= A.W and 0 <= y0 < y1 <= A.H
    layer = p.render(3.0)
    assert layer.dtype == np.float32 and layer.shape == (y1 - y0, x1 - x0, 4)
    assert 0.0 <= float(layer.min()) and float(layer[..., 3].max()) <= 1.0 + 1e-6
    assert (layer[..., :3] <= layer[..., 3:4] + 1e-3).all()                      # premultiplied: colour never exceeds alpha
    cx, cy = int(SA.PLANET["cx"] * A.SC) - x0, int(SA.PLANET["cy"] * A.SC) - y0
    assert layer[cy, cx, 3] >= 0.8                                                # the globe is really there, solid enough to see


def test_the_surface_turns_while_the_rings_stay_put():
    p = _plain(moons=False)
    still = _plain(moons=False)
    still.roll_from = still.roll_to = p.roll_from = p.roll_to = -14.0                # freeze the slow roll so only the rotation differs
    a, b = p.render(0.0), p.render(6.0)
    diff = np.abs(b - a).max(-1)
    x0, y0, _x1, _y1 = p.box
    cx, cy, r = p.cx - x0, p.cy - y0, p.R
    yy, xx = np.mgrid[0:diff.shape[0], 0:diff.shape[1]]
    rr = np.hypot(xx - cx, yy - cy)
    inside = rr < 0.9 * r
    assert diff[inside].mean() > 0.02                                                # the cloud bands and storms have moved
    assert diff[rr > 1.12 * r].max() < 1e-5                                          # rings, glow and shadows are exactly where they were


def test_rotation_is_smooth_from_frame_to_frame(scene):
    p = scene.planet
    prev = p.render(0.0)
    steps = []
    for k in range(1, 49):                                                           # two seconds at 24 fps
        cur = p.render(k / 24.0)
        steps.append(float(np.abs(cur - prev).mean()))
        prev = cur
    steps = np.array(steps)
    assert steps.min() > 0 and steps.max() < 2.5 * np.median(steps)                  # steady motion, no pops or jumps
    assert np.median(steps) * 255 < 1.0                                              # and slow: under one grey level a frame on average


def test_the_equator_turns_faster_than_the_poles():
    p = _plain()
    assert p.diff.min() >= 1.0 - 1e-6 and abs(float(p.diff.max()) - 1.45) < 0.02


def test_moons_are_optional():
    assert _plain(moons=False).moons == [] and len(_plain(moons=True).moons) == 2
    assert SA.PLANET["moons"] is False                                               # none on the Shani Short: they would cross the star grid
    assert _plain(moons=False).render(2.0).shape[-1] == 4


def test_backdrop_never_touches_the_letters(scene):
    x0, y0, x1, y1 = scene.planet.box
    before = scene.static.copy()
    arr = before.copy()
    scene._backdrop(arr, 6.0)
    ta = scene.ta[y0:y1, x0:x1]
    solid = ta >= 0.999
    assert solid.sum() > 500
    assert (arr[y0:y1, x0:x1][solid] == before[y0:y1, x0:x1][solid]).all()           # pixels fully covered by a letter are byte-identical
    assert np.abs(arr.astype(int) - before.astype(int)).max() > 40                    # but the planet does show up in the open space
    assert (arr[:y0] == before[:y0]).all() and (arr[y1:] == before[y1:]).all()        # and nothing outside its box changes


def test_the_planet_is_in_the_finished_thumbnail(tmp_path):
    out = SA.thumbnail(tmp_path / "t.jpg")
    thumb = np.asarray(Image.open(out).convert("RGB")).astype(int)
    bg = np.asarray(one.background(one.THEME).convert("RGB").resize((1080, 1920))).astype(int)
    win = (slice(342, 358), slice(992, 1008))                                         # a text-free spot inside the globe (card px)
    assert np.abs(thumb[win] - bg[win]).mean() > 15                                        # brown globe on a teal background


def test_no_twinkle_or_dust_in_front_of_the_planet(scene):
    x0, y0, _x1, _y1 = scene.planet.box
    a0 = scene.planet.render(0.0)[..., 3]
    for s in list(scene.twk) + list(scene.dust):
        xi, yi = int(s[0]) - x0, int(s[1]) - y0
        assert not (0 <= yi < a0.shape[0] and 0 <= xi < a0.shape[1] and a0[yi, xi] > 0.10)


def test_the_planet_is_cheap_enough_to_film(scene):
    t0 = time.perf_counter()
    for k in range(12):
        arr = scene.static.copy()
        scene._backdrop(arr, k / 24.0)
    assert (time.perf_counter() - t0) / 12 < 0.35                                     # about 50 ms here; 330 frames stay well under two minutes


def test_the_business_short_ignores_the_hook():
    sc = A.Scene(0)
    arr = sc.static.copy()
    before = arr.copy()
    sc._backdrop(arr, 3.0)
    assert (arr == before).all()
