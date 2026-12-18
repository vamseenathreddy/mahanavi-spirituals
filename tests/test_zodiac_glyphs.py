"""Each rashi card opens with its OWN sign made of stars (owner review 2026-12-18: all twelve cards were showing the ram's horns)."""
import math
import random

import pytest

from mahanavi.video import rashi_business_anim as A
from mahanavi.video import zodiac_glyphs as Z


def test_every_rashi_has_a_sign():
    assert Z.RASHI_SIGNS == frozenset(range(1, 12))
    for r in list(Z.RASHI_SIGNS) + [Z.SATURN]:
        st = Z.strokes(r)
        assert st and all(len(s) >= 2 for s in st)
        assert all(math.isfinite(x) and math.isfinite(y) for s in st for x, y in s)


@pytest.mark.parametrize("r", list(range(1, 12)) + [Z.SATURN])
def test_sign_fits_the_free_space(r):
    st = Z.strokes(r)
    xs = [x for s in st for x, _ in s]
    ys = [y for s in st for _, y in s]
    assert max(xs) - min(xs) <= Z.BOX_W + 0.5 and max(ys) - min(ys) <= Z.BOX_H + 0.5       # never wider than the gap between months and phrases
    assert max(xs) - min(xs) >= 0.85 * Z.BOX_W or max(ys) - min(ys) >= 0.85 * Z.BOX_H      # and big: it fills the box in at least one direction
    assert abs(max(xs) + min(xs)) < 1.0 and abs(max(ys) + min(ys)) < 1.0                    # centred on the box


def test_mesha_keeps_its_original_horns():
    """the approved Mesha video must not change: same points, to the pixel, as when the Short was first posted"""
    g = A._glyph(38, random.Random(7), A.GX, A.GY, A.GSX, A.GSY, 0)
    assert len(g) == 38
    for got, want in ((g[0], (358.9805731879832, 688.15956216734, 0)), (g[1], (359.5611724399945, 659.0882888620811, 0)),
                      (g[18], (394.2529607766473, 581.1027087443736, 1)), (g[-1], (362.1239314645662, 997.8219018325116, 2))):
        assert got[2] == want[2] and got[0] == pytest.approx(want[0]) and got[1] == pytest.approx(want[1])
    assert A._glyph(38, random.Random(7), A.GX, A.GY, A.GSX, A.GSY) == g                   # the default is Mesha


def test_other_rashis_get_their_own_shape():
    shapes = {}
    for r in range(12):
        g = A._glyph(38, random.Random(7 + r), A.GX, A.GY, A.GSX, A.GSY, r)
        assert len(g) == 38
        shapes[r] = tuple((round(x), round(y)) for x, y, _ in g)
        lo, hi = (190, 535) if r == 0 else (205, 520)                                       # Mesha's horns are the widest sign; month names end near x=205
        for x, y, _sid in g:                                                                # inside the free column (jitter is at most 4 px)
            assert lo <= x <= hi and 540 <= y <= 1030
    assert len(set(shapes.values())) == 12                                                  # twelve different signs, not one repeated


def test_signs_are_drawn_in_path_order_with_stroke_ids():
    for r in range(1, 12):
        g = A._glyph(36, random.Random(3), A.GX, A.GY, A.GSX, A.GSY, r)
        sids = [s for _x, _y, s in g]
        assert sids == sorted(sids) and sids[0] == 0                                        # strokes are visited one after the other
        assert max(sids) < len(Z.strokes(r))


def test_scene_uses_the_rashi_sign():
    sc0, sc1 = A.Scene(0), A.Scene(1)
    assert sc0.stars[0]["p0"] != sc1.stars[0]["p0"]
    home = {r: {(round(st["p0"][0]), round(st["p0"][1])) for st in A.Scene(r).stars} for r in (1, 7, 11)}
    assert not (home[1] & home[7]) or home[1] != home[7]
    assert len(A.Scene(11).stars) == sum(m["stars"] for m in A.Scene(11).c["months"])
