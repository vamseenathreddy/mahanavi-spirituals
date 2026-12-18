"""The ruling planet turning slowly behind the 2027 business Shorts (owner 2026-12-18: "yes" to a planet background after the Shani sample).
It is decoration, so these tests keep it that: the planet is the lord printed on the card, it turns smoothly, it never paints over the Telugu and every line
stays readable over it, Mesha stays exactly as it was posted, it can be switched off, and a planet that fails never costs a post."""
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from mahanavi.content import rashi_business as rb
from mahanavi.video import planet_bg as PB
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_planet as BP
from mahanavi.video.rashi_year_short import CH, CW

# the classical rulers of the twelve rashis; the card prints the lord, so the planet behind it has to be that same body
RULER = ["mars", "venus", "mercury", "moon", "sun", "mercury", "venus", "mars", "jupiter", "saturn", "saturn", "jupiter"]
SAMPLE = {"venus": 1, "mercury": 2, "moon": 3, "sun": 4, "mars": 7, "jupiter": 8, "saturn": 9}      # one rashi for each of the seven bodies
SRC = Path(__file__).resolve().parents[1] / "src"


@pytest.fixture(scope="module")
def scenes():
    return {kind: BP.PlanetScene(r) for kind, r in SAMPLE.items()}


def _lum(rgb):
    c = rgb.astype(np.float32) / 255.0
    c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def _behind(sc, t):
    """what is painted behind the letters at time t: the card background with the planet (and the shield that fades it a little under the text)"""
    layer = sc.planet.render(t)
    x0, y0, x1, y1 = sc.planet.box
    bg = sc.bg[y0:y1, x0:x1].astype(np.float32)
    layer = layer * (1.0 - 0.70 * sc.shield[y0:y1, x0:x1, None])
    return bg * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0


# ---------------------------------------------------------------- which planet, for which rashi

def test_the_planet_is_the_lord_printed_on_the_card():
    assert [BP.kind_for(r) for r in range(12)] == RULER
    for r in range(12):
        assert rb.one(r)["lord"] == rb.LORD[r]                                        # the words on the card ...
        assert BP.LORD_KIND[rb.LORD[r]] == RULER[r] and RULER[r] in PB.KINDS         # ... and the body drawn behind them agree
    assert set(BP.LORD_KIND.values()) == set(PB.KINDS) == set(SAMPLE)                # all seven bodies exist and each one is used
    assert all(RULER[r] == k for k, r in SAMPLE.items())


def test_mesha_keeps_the_plain_card_and_the_rest_get_a_planet():
    assert BP.PLANET_FROM == 1
    assert BP.scene_class(0) is A.Scene                                                # posted on 18 Dec without a planet: never changes
    assert all(BP.scene_class(r) is BP.PlanetScene for r in range(1, 12))
    assert type(A._make_scene(0, one.THEME)) is A.Scene


def test_the_planet_can_be_switched_off(monkeypatch):
    monkeypatch.setenv("MAHANAVI_RASHI_PLANET", "0")
    assert not BP.enabled() and all(BP.scene_class(r) is A.Scene for r in range(12))
    monkeypatch.setenv("MAHANAVI_RASHI_PLANET", "1")
    assert BP.enabled() and BP.scene_class(5) is BP.PlanetScene
    monkeypatch.delenv("MAHANAVI_RASHI_PLANET")
    assert BP.enabled()
    monkeypatch.setattr(BP, "PLANET_BACKGROUND", False)
    assert not BP.enabled() and all(BP.scene_class(r) is A.Scene for r in range(12))


def test_a_planet_that_fails_never_costs_the_post(monkeypatch, capsys):
    def boom(*_a, **_k):
        raise RuntimeError("no planet today")
    monkeypatch.setattr(BP.PlanetScene, "__init__", boom)                             # it cannot be built ...
    sc = A._make_scene(1, one.THEME)
    assert type(sc) is A.Scene and sc.c["lord"] == rb.LORD[1]                         # ... so the plain card is filmed instead
    assert "WARNING: the planet background failed" in capsys.readouterr().err
    monkeypatch.undo()
    monkeypatch.setattr(BP, "scene_class", boom)                                      # or its module cannot even choose a class
    assert type(A._make_scene(1, one.THEME)) is A.Scene
    assert "WARNING: the planet background is unavailable" in capsys.readouterr().err


def test_an_explicit_class_wins_over_the_switches(monkeypatch):
    monkeypatch.setenv("MAHANAVI_RASHI_PLANET", "0")
    assert type(A._make_scene(0, one.THEME, cls=A.Scene)) is A.Scene
    assert A.Scene.__dict__.get("_backdrop") is not None                              # the plain card has the (empty) hook, the planet fills it


# ---------------------------------------------------------------- the picture

def test_the_globe_fits_inside_the_frame():
    assert BP.LOOK["moons"] is False                                                   # moons would cross the star grid
    assert BP.LOOK["cx"] + BP.LOOK["radius"] <= CW and BP.LOOK["cx"] - BP.LOOK["radius"] >= 0
    assert BP.LOOK["cy"] + BP.LOOK["radius"] <= CH and BP.LOOK["cy"] - BP.LOOK["radius"] >= 0


@pytest.mark.parametrize("kind", sorted(SAMPLE))
def test_layer_is_a_premultiplied_rgba_with_a_solid_globe(scenes, kind):
    p = scenes[kind].planet
    x0, y0, x1, y1 = p.box
    assert 0 <= x0 < x1 <= A.W and 0 <= y0 < y1 <= A.H
    for t in (0.0, 6.0, 13.0):
        layer = p.render(t)
        assert layer.dtype == np.float32 and layer.shape == (y1 - y0, x1 - x0, 4) and np.isfinite(layer).all()
        assert 0.0 <= float(layer.min()) and float(layer[..., 3].max()) <= 1.0 + 1e-6
        assert (layer[..., :3] <= layer[..., 3:4] + 1e-3).all()                       # premultiplied: colour never exceeds alpha
        assert layer[int(p.cy) - y0, int(p.cx) - x0, 3] >= 0.8                       # the globe is really there


@pytest.mark.parametrize("kind", sorted(SAMPLE))
def test_every_planet_turns_smoothly_and_slowly(scenes, kind):
    sc = scenes[kind]
    p = sc.planet
    prev, steps = p.render(0.0), []
    for k in range(1, 49):                                                            # two seconds at 24 fps
        cur = p.render(k / 24.0)
        steps.append(float(np.abs(cur - prev).mean()))
        prev = cur
    steps = np.array(steps)
    assert steps.min() > 0 and steps.max() < 1.5 * np.median(steps)                  # steady motion: no pops or jumps
    assert np.median(steps) * 255 < 0.5                                               # and slow: well under one grey level a frame
    disc = p.render(0.0)[..., 3] > 0.9

    def grey(t):
        layer = p.render(t)
        return (layer[..., :3] * layer[..., 3:4]).mean(-1)
    assert np.abs(grey(1.0) - grey(0.0))[disc].mean() * 255 > 2.0                     # the surface visibly moves within a second ...
    assert np.abs(grey(sc.seconds - 0.2) - grey(0.0))[disc].mean() * 255 > 4.0        # ... and has travelled a long way by the end


def test_venus_turns_backwards_and_the_others_forwards(scenes):
    assert {k: (s.planet.spin > 0) for k, s in scenes.items()} == {k: (k != "venus") for k in SAMPLE}


@pytest.mark.parametrize("kind", sorted(SAMPLE))
def test_backdrop_never_touches_the_letters(scenes, kind):
    sc = scenes[kind]
    x0, y0, x1, y1 = sc.planet.box
    before = sc.static.copy()
    arr = before.copy()
    sc._backdrop(arr, 6.0)
    solid = sc.ta[y0:y1, x0:x1] >= 0.999
    assert solid.sum() > 500
    assert (arr[y0:y1, x0:x1][solid] == before[y0:y1, x0:x1][solid]).all()           # pixels fully covered by a letter are byte-identical
    assert np.abs(arr.astype(int) - before.astype(int)).max() > 40                    # but the planet does show in the open space
    assert (arr[:y0] == before[:y0]).all() and (arr[y1:] == before[y1:]).all()        # and nothing outside its box changes


@pytest.mark.parametrize("kind", sorted(SAMPLE))
def test_the_telugu_stays_readable_over_every_planet(scenes, kind):
    sc = scenes[kind]
    x0, y0, x1, y1 = sc.planet.box
    text_col = sc.static[y0:y1, x0:x1]
    worst_min, worst_p1, covered = 99.0, 99.0, 0
    for t in (0.0, 3.0, 6.9, 10.0, sc.seconds - 0.1):
        behind = _behind(sc, t)
        over = (sc.ta[y0:y1, x0:x1] >= 0.98) & (sc.planet.render(t)[..., 3] > 0.03)   # letter pixels that really sit on the planet
        hi, lo = np.maximum(_lum(text_col), _lum(behind)), np.minimum(_lum(text_col), _lum(behind))
        ratio = ((hi + 0.05) / (lo + 0.05))[over]
        worst_min, worst_p1, covered = min(worst_min, float(ratio.min())), min(worst_p1, float(np.percentile(ratio, 1))), max(covered, int(over.sum()))
    assert covered > 500                                                              # there really is lettering over the planet in this card
    assert worst_min >= 3.0 and worst_p1 >= 4.5, (kind, worst_min, worst_p1)


@pytest.mark.parametrize("kind", sorted(SAMPLE))
def test_no_twinkle_or_dust_in_front_of_the_planet(scenes, kind):
    sc = scenes[kind]
    x0, y0, _x1, _y1 = sc.planet.box
    a0 = sc.planet.render(0.0)[..., 3]
    for s in list(sc.twk) + list(sc.dust):
        xi, yi = int(s[0]) - x0, int(s[1]) - y0
        assert not (0 <= yi < a0.shape[0] and 0 <= xi < a0.shape[1] and a0[yi, xi] > 0.10)


def test_the_planet_changes_the_picture_and_nothing_else(scenes):
    plain, planet = A.Scene(SAMPLE["venus"]), scenes["venus"]
    assert planet.seconds == plain.seconds and planet.order == plain.order and planet.row_land == plain.row_land
    assert len(planet.stars) == len(plain.stars) and planet.sfx == plain.sfx          # same timing, same stars, same sound cues
    assert (planet.static == plain.static).all()                                       # the text card is the very same picture
    x0, y0, x1, y1 = planet.planet.box
    for t in (1.0, 6.0, planet.seconds - 0.1):
        a, b = planet.frame_arr(t).astype(int), plain.frame_arr(t).astype(int)
        outside = np.ones(a.shape[:2], bool)
        outside[y0:y1, x0:x1] = False
        assert (a[outside] == b[outside]).all()                                  # outside the planet's box: identical


def test_the_planet_is_cheap_enough_to_film(scenes):
    sc = scenes["saturn"]                                                              # the heaviest one (rings)
    t0 = time.perf_counter()
    for k in range(12):
        sc._backdrop(sc.static.copy(), k / 24.0)
    assert (time.perf_counter() - t0) / 12 < 0.35                                      # about 50 ms here; 330 frames stay well under two minutes


# ---------------------------------------------------------------- the files that leave the machine

@pytest.fixture(scope="module")
def thumbs(tmp_path_factory):
    d = tmp_path_factory.mktemp("planet_thumbs")
    got = {"planet": A.thumbnail(1, d / "planet.png"),                                 # the way the poster calls it
           "plain": A.thumbnail(1, d / "plain.png", cls=A.Scene)}
    env = dict(os.environ, PYTHONPATH=str(SRC) + os.pathsep + os.environ.get("PYTHONPATH", ""))
    run = subprocess.run([sys.executable, "-m", "mahanavi.video.rashi_business_anim", "--rashi", "1", "--thumb", str(d / "cli.png")],
                         env=env, cwd=d, capture_output=True, text=True, timeout=300)
    assert run.returncode == 0, run.stderr[-800:]
    assert "Planet background: venus" in run.stdout
    got["cli"] = d / "cli.png"
    return {k: np.asarray(Image.open(v).convert("RGB")).astype(int) for k, v in got.items()}


def test_the_planet_is_in_the_thumbnail_and_only_there(thumbs):
    a, b = thumbs["planet"], thumbs["plain"]
    assert a.shape == (1920, 1080, 3)
    p = PB.Planet("venus", scale=1.0, frame_wh=(1080, 1920), duration=13.75, **BP.LOOK)
    x0, y0, x1, y1 = p.box
    diff = np.abs(a - b).max(-1)
    outside = np.ones(diff.shape, bool)
    outside[y0:y1, x0:x1] = False
    assert outside.sum() > 1_000_000 and diff[outside].max() == 0                      # nothing outside the planet's box
    win = (slice(372, 388), slice(892, 908))                                           # a text-free spot inside the globe (card px)
    assert diff[win].mean() > 15                                                       # golden globe on the teal card


def test_the_command_line_makes_the_same_thumbnail_as_the_poster(thumbs):
    """`python -m` loads the module as __main__; the planet scene imports it by name and used to patch and subclass the other copy,
    so the 1080-wide thumbnail came out with the month rows and the planet at video size"""
    assert (thumbs["cli"] == thumbs["planet"]).all()


def test_render_hands_the_planet_scene_to_the_encoder(scenes, tmp_path):
    got = A.render(1, tmp_path / "a.mp4", still_t=6.0, still=tmp_path / "a.png")      # the same entry the poster uses, as a still
    still = np.asarray(Image.open(got).convert("RGB"))
    assert (still == np.asarray(scenes["venus"].frame(6.0).convert("RGB"))).all()
    plain = np.asarray(A.Scene(1).frame(6.0).convert("RGB"))
    assert np.abs(still.astype(int) - plain.astype(int)).max() > 40                    # and it is not the plain card


def test_the_command_line_can_force_the_planet_on_or_off(tmp_path):
    off = tmp_path / "off.png"
    A.main(["--rashi", "1", "--frame", "6", "--still", str(off), "--no-planet"])
    assert (np.asarray(Image.open(off).convert("RGB")) == np.asarray(A.Scene(1).frame(6.0).convert("RGB"))).all()
    on = tmp_path / "on.png"
    A.main(["--rashi", "0", "--frame", "6", "--still", str(on), "--planet"])             # Mesha with Mars, only when asked for
    mars = BP.PlanetScene(0)
    assert mars.kind == "mars"
    assert (np.asarray(Image.open(on).convert("RGB")) == np.asarray(mars.frame(6.0).convert("RGB"))).all()
    assert np.abs(np.asarray(mars.frame(6.0).convert("RGB")).astype(int) - np.asarray(A.Scene(0).frame(6.0).convert("RGB")).astype(int)).max() > 40
