"""The twelve rashi symbols (and Saturn) as star-lines, for the animated cards.

Every card opens with its own symbol formed from the stars of its ratings; the stars then fly out to their rows. Mesha keeps the
original hand-made horns in rashi_business_anim (so the approved Mesha video does not change); the other eleven live here.

strokes(rashi) gives a list of strokes, each a list of (x, y) offsets in canvas px from the centre of the symbol box, y down.
Every symbol is fitted (uniformly, so round things stay round) inside BOX_W x BOX_H, the free space between the month names and
the phrases (owner 2026-12-18: the symbol sits there, big, clear of the text and of the Shorts buttons)."""
from __future__ import annotations

import functools
import math

BOX_W, BOX_H = 300.0, 430.0          # canvas px; month names end near x=205 and the phrases start at x=540, the box is centred on x=362
SATURN = 12                           # extra symbol for the Shani card (index after the twelve rashis)

Pt = tuple[float, float]


def _arc(cx: float, cy: float, rx: float, ry: float, a0: float, a1: float, n: int | None = None) -> list[Pt]:
    """points on an ellipse arc, angles in degrees measured clockwise on screen from the +x axis (y is down)"""
    n = n or max(6, int(abs(a1 - a0) / 7))
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def _bez(p0: Pt, p1: Pt, p2: Pt, p3: Pt, n: int = 16) -> list[Pt]:
    out = []
    for k in range(n + 1):
        t = k / n
        u = 1 - t
        out.append((u ** 3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t ** 3 * p3[0],
                    u ** 3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def _spline(pts: list[Pt], per: int = 8) -> list[Pt]:
    """smooth open curve through the points (Catmull-Rom)"""
    p = [pts[0]] + list(pts) + [pts[-1]]
    out: list[Pt] = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for k in range(per):
            t = k / per
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def _mirror(st: list[Pt]) -> list[Pt]:
    return [(-x, y) for x, y in st]


def _half_turn(st: list[Pt]) -> list[Pt]:
    return [(-x, -y) for x, y in st]


def _taurus() -> list[list[Pt]]:
    left = _spline([(-0.97, -0.97), (-0.74, -0.86), (-0.52, -0.58), (-0.34, -0.36), (-0.14, -0.26), (0.0, -0.24)], 8)
    horns = left + [(-x, y) for x, y in reversed(left[:-1])]          # one cup-shaped curve, tip to tip, resting on top of the ring
    return [_arc(0.0, 0.35, 0.58, 0.58, 90, 450, 40), horns]


def _gemini() -> list[list[Pt]]:
    top = _bez((-1.0, -0.97), (-0.40, -0.80), (0.40, -0.80), (1.0, -0.97))
    bot = _bez((-1.0, 0.97), (-0.40, 0.80), (0.40, 0.80), (1.0, 0.97))
    return [top, [(-0.43, -0.86), (-0.43, 0.86)], [(0.43, -0.86), (0.43, 0.86)], bot]


def _cancer() -> list[list[Pt]]:
    bar = _bez((1.0, -0.64), (0.60, -0.84), (0.05, -0.86), (-0.42, -0.66))
    ring = _arc(-0.50, -0.27, 0.36, 0.36, -70, 290, 30)
    return [bar, ring, _half_turn(bar), _half_turn(ring)]


def _leo() -> list[list[Pt]]:
    ring = _arc(-0.46, 0.24, 0.29, 0.29, -20, 340, 26)
    tail = _spline([(-0.22, 0.04), (-0.16, -0.42), (0.04, -0.88), (0.38, -0.98), (0.74, -0.74), (0.70, -0.12),
                    (0.46, 0.52), (0.34, 0.92), (0.58, 0.92), (0.84, 0.74)], 8)
    return [ring, tail]


def _virgo() -> list[list[Pt]]:
    a1 = _arc(-0.41, -0.66, 0.26, 0.30, 180, 360, 12)
    a2 = _arc(0.115, -0.66, 0.265, 0.30, 180, 360, 12)
    serif = _bez((-0.92, -0.98), (-0.78, -0.92), (-0.70, -0.82), (-0.67, -0.66), 8)
    left = [(-0.67, -0.66), (-0.67, 0.56)]
    mid = [(-0.15, -0.66), (-0.15, 0.56)]
    tail = _spline([(0.38, -0.66), (0.38, -0.25), (0.64, -0.05), (0.86, 0.22), (0.74, 0.64), (0.36, 0.92), (0.02, 0.88)], 9)
    return [serif, left, a1, mid, a2, tail]


def _libra() -> list[list[Pt]]:
    dome = [(-1.0, 0.22), (-0.50, 0.22), (-0.50, -0.12)] + _arc(0.0, -0.12, 0.50, 0.66, 180, 360, 24) + [(0.50, -0.12), (0.50, 0.22), (1.0, 0.22)]
    return [dome, [(-1.0, 0.80), (1.0, 0.80)]]


def _scorpio() -> list[list[Pt]]:
    a1 = _arc(-0.46, -0.66, 0.29, 0.30, 180, 360, 12)
    a2 = _arc(0.085, -0.66, 0.26, 0.30, 180, 360, 12)
    serif = _bez((-0.94, -0.98), (-0.80, -0.92), (-0.76, -0.82), (-0.75, -0.66), 8)
    left = [(-0.75, -0.66), (-0.75, 0.78)]
    mid = [(-0.17, -0.66), (-0.17, 0.78)]
    tail = _spline([(0.345, -0.66), (0.345, 0.30), (0.42, 0.62), (0.62, 0.70), (0.86, 0.72)], 9)
    head = [(0.72, 0.52), (0.98, 0.72), (0.72, 0.92)]
    return [serif, left, a1, mid, a2, tail, head]


def _sagittarius() -> list[list[Pt]]:
    return [[(-0.95, 0.95), (0.95, -0.95)], [(0.02, -0.92), (0.92, -0.92), (0.92, -0.02)], [(-0.80, -0.17), (0.17, 0.80)]]


def _capricorn() -> list[list[Pt]]:
    hook = _spline([(-0.95, -0.92), (-0.67, -0.73), (-0.48, -0.42), (-0.45, 0.20)], 8)
    long = _spline([(-0.16, -0.95), (-0.03, -0.70), (0.06, -0.24), (0.10, 0.24), (-0.02, 0.62), (-0.38, 0.96)], 8)
    return [hook, long, _arc(0.56, 0.27, 0.36, 0.36, 0, 360, 28)]


def _aquarius() -> list[list[Pt]]:
    pts = [(-1.0, 0.10), (-0.70, -0.14), (-0.42, 0.04), (-0.14, -0.18), (0.14, 0.02), (0.42, -0.16), (0.70, 0.06), (1.0, 0.20)]
    w = _spline(pts, 8)
    return [w, [(x, y + 0.50) for x, y in w]]


def _pisces() -> list[list[Pt]]:
    def quad(p0: Pt, p1: Pt, p2: Pt, n: int = 16) -> list[Pt]:
        return [((1 - k / n) ** 2 * p0[0] + 2 * (1 - k / n) * (k / n) * p1[0] + (k / n) ** 2 * p2[0],
                 (1 - k / n) ** 2 * p0[1] + 2 * (1 - k / n) * (k / n) * p1[1] + (k / n) ** 2 * p2[1]) for k in range(n + 1)]
    left = quad((-0.73, -1.0), (0.25, 0.0), (-0.73, 1.0))
    return [left, [(-0.82, 0.0), (0.82, 0.0)], _mirror(left)]


def _saturn() -> list[list[Pt]]:
    """h-shaped Saturn sign: a tall stem with a small cross at the top, and a shoulder that sweeps right and curls down to a hook"""
    cross_h = [(-0.64, -0.67), (-0.08, -0.67)]
    stem = [(-0.36, -1.0), (-0.36, 1.0)]
    body = _spline([(-0.34, 0.02), (-0.09, -0.14), (0.14, -0.18), (0.40, -0.09), (0.58, 0.12), (0.63, 0.42), (0.53, 0.67), (0.35, 0.88), (0.26, 0.98)], 8)
    return [cross_h, stem, body]


_BUILD = {1: _taurus, 2: _gemini, 3: _cancer, 4: _leo, 5: _virgo, 6: _libra, 7: _scorpio, 8: _sagittarius, 9: _capricorn,
          10: _aquarius, 11: _pisces, SATURN: _saturn}


RASHI_SIGNS = frozenset(range(1, 12))     # rashis drawn here (Mesha, index 0, keeps its original horns in rashi_business_anim)
DRAWN = RASHI_SIGNS | {SATURN}            # every sign this module can draw


@functools.lru_cache(maxsize=None)
def strokes(rashi: int, box_w: float = BOX_W, box_h: float = BOX_H) -> tuple[tuple[Pt, ...], ...]:
    """the symbol for rashi 1..11 (or SATURN) as strokes in canvas px around the box centre, uniformly fitted into box_w x box_h"""
    raw = _BUILD[rashi]()
    xs = [x for st in raw for x, _ in st]
    ys = [y for st in raw for _, y in st]
    k = min(box_w / (max(xs) - min(xs)), box_h / (max(ys) - min(ys)))
    mx, my = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2
    return tuple(tuple(((x - mx) * k, (y - my) * k) for x, y in st) for st in raw)
