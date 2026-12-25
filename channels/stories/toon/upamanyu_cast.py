"""People, animals and places for the Upamanyu story (upamanyu_film): the boy and his mother, a cow and
calf, hermitage huts, a clay linga, Indra on Airavata, Krishna and the sage Upamanyu, and the sea of milk.
Like cast.py, every figure stands on y = 0, faces +z and is moved into place by the scene."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import family, vamsha_cast
from channels.stories.toon.cast import (
    BROWN,
    CLOTH,
    FLAT,
    FOLIAGE,
    GOLD,
    GROUND,
    HAIR,
    ORANGE,
    PINK,
    RED,
    ROCK,
    WHITE,
    YELLOW,
    about,
    beads,
    hand,
    surface,
)
from channels.stories.toon.engine import (
    F32,
    Soup,
    ball,
    bead,
    bezier,
    box,
    capsule,
    frustum,
    lathe,
    place,
    rgb,
    rock,
    rx,
    ry,
    rz,
    torus,
    tube,
    unit,
    v3,
)

SKIN_BOY = rgb(216, 154, 106)
DHOTI_BOY = rgb(244, 176, 36)
SAREE, BLOUSE_MA = rgb(226, 112, 36), rgb(146, 52, 40)
KRISHNA_BLUE = rgb(92, 142, 214)
MILK = rgb(252, 250, 242)
BRASS, CLAY = rgb(214, 160, 60), rgb(178, 98, 58)
MUD, STRAW, WOOD = rgb(198, 142, 92), rgb(214, 166, 66), rgb(122, 78, 42)
EARTH = rgb(176, 132, 84)


def moved(s: Soup, pos=(0, 0, 0), yaw: float = 0.0, scale: float = 1.0, pitch: float = 0.0) -> Soup:
    return s.moved(place(pos, yaw, scale, pitch))


# ---------------------------------------------------------------- the boy and his mother
def _boy_head(t, *, mouth, smile, sad, closed, tears, ash, milk) -> Soup:
    h = Soup()
    centre, radii = v3(0, 0.872, 0.012), (0.152, 0.150, 0.142)
    h.add(ball(centre, radii, detail=(34, 24)), SKIN_BOY)
    for sx in (-1, 1):
        h.add(ball((sx * 0.150, 0.860, -0.004), (0.022, 0.032, 0.018), detail=(10, 8)), SKIN_BOY)
        h.add(bead(v3(sx * 0.156, 0.828, 0.004), 0.010), GOLD)
    cap = h.add(ball((0, 0.928, -0.034), (0.160, 0.122, 0.154), detail=(30, 20)), HAIR)
    for i, x in enumerate(np.linspace(-0.085, 0.085, 6)):  # a short uneven fringe
        h.add(ball(surface(centre, radii, float(x), 0.968 + 0.006 * (i % 2), -0.006), (0.028, 0.018, 0.014)), HAIR, oid=cap)
    h.add(ball((0, 1.050, -0.045), (0.052, 0.046, 0.050)), HAIR, oid=cap)  # the shikha, tied up
    h.add(torus((0, 1.026, -0.045), 0.030, 0.009, n=18, k=5), rgb(236, 120, 30))
    h.add(tube(bezier((0, 1.085, -0.050), (0.02, 1.135, -0.070), (0.04, 1.125, -0.110), (0.05, 1.075, -0.120), 8),
               np.linspace(0.022, 0.006, 8), sides=8), HAIR, oid=cap)
    family._features(h, centre, radii, spread=0.058, ey=0.874, size=0.031, mouth_y=0.783, mouth_w=0.034, smile=smile,
                     sad=sad, open_=mouth * 0.8, closed=closed, t=t, skin=SKIN_BOY, blush=0.7, tears=tears)
    h.add(bead(surface(centre, radii, 0, 0.938, 0.008), 0.0090), RED, FLAT)
    if ash:  # three lines of sacred ash
        for y in (0.952, 0.966, 0.980):
            h.add(tube([surface(centre, radii, x, y - 0.006 * (x / 0.06) ** 2, 0.010) for x in np.linspace(-0.058, 0.058, 7)],
                       0.0042, sides=5), rgb(240, 240, 236), FLAT)
    if milk:
        h.add(tube([surface(centre, radii, x, 0.803 - 5.0 * x * x, 0.010) for x in np.linspace(-0.026, 0.026, 7)],
                   [0.002, 0.005, 0.0062, 0.004, 0.0062, 0.005, 0.002], sides=8), MILK, FLAT)
    return h


def boy(t: float = 0.0, left="down", right="down", *, legs="stand", walk=0.0, mouth=0.0, smile=0.7, sad=0.0,
        closed=False, tears=0.0, nod=0.0, turn=0.0, tilt=0.0, left_at=None, right_at=None, ash=False, milk=False,
        rudraksha=False, lean=0.0) -> Soup:
    """about 1.0 tall: a hermit's little son, bare chested, in a yellow dhoti, his hair tied in a shikha.
    legs "stand" or "sit" (cross-legged); walk swings them"""
    s = Soup()
    for sx in (-1, 1):
        if legs == "sit":
            hip, knee, ankle = v3(sx * 0.055, 0.105, -0.01), v3(sx * 0.215, 0.065, 0.095), v3(-sx * 0.040, 0.048, 0.165)
        else:
            stride = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
            lift, ahead = max(0.0, stride) * 0.09, stride * 0.140
            hip = v3(sx * 0.052, 0.400, 0)
            knee = v3(sx * 0.058, 0.240 + lift * 0.6, 0.012 + ahead * 0.55)
            ankle = v3(sx * 0.062, 0.070 + lift, ahead)
        oid = s.add(capsule(hip, knee, 0.052, 0.040, sides=12), DHOTI_BOY, CLOTH)
        s.add(capsule(knee, ankle, 0.034, 0.028, sides=12), SKIN_BOY, oid=oid)
        if legs == "sit":
            s.add(ball(ankle, (0.055, 0.028, 0.032), detail=(12, 8)), SKIN_BOY)
        else:
            s.add(ball(ankle + v3(0, -0.040, 0.028), (0.034, 0.026, 0.062), detail=(12, 8)), SKIN_BOY)

    u = Soup()
    if legs == "sit":
        u.add(ball((0, 0.400, -0.020), (0.165, 0.072, 0.135)), DHOTI_BOY, CLOTH)
    u.add(lathe([(0.138, 0.352), (0.128, 0.420), (0.108, 0.495), (0.100, 0.535)], scale=(1, 1, 0.80), smooth=True, sides=30),
          DHOTI_BOY, CLOTH)
    u.add(torus((0, 0.532, 0), 0.102, 0.014, squash=(1, 0.80)), ORANGE)
    u.add(box((0.030, 0.445, 0.104), (0.048, 0.150, 0.020), rz(-0.10) @ rx(-0.10)), ORANGE, CLOTH)
    u.add(lathe([(0.098, 0.522), (0.096, 0.580), (0.110, 0.648), (0.098, 0.690), (0.048, 0.708)], scale=(1, 1, 0.74),
                smooth=True, sides=30), SKIN_BOY)
    u.add(frustum((0, 0.700, 0), (0, 0.744, 0), 0.036, 0.034), SKIN_BOY)
    u.add(tube(bezier((0.085, 0.690, 0.030), (0.040, 0.640, 0.105), (-0.050, 0.570, 0.100), (-0.085, 0.535, 0.060), 14),
               0.0045, sides=5), rgb(250, 240, 214), FLAT)  # the sacred thread
    if rudraksha:
        beads(u, [v3(0.078 * a, 0.718 - 0.090 * (1 - a * a), 0.030 + 0.062 * (1 - a * a)) for a in np.linspace(-1, 1, 17)],
              0.0125, BROWN)
    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = family.CHILD_ARMS[pose]
        elbow, wrist = v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1], wrist[2])
        if pose == "eat":
            wrist = wrist + v3(0, 0.014 * math.sin(t * 5.5), 0)
        at = left_at if sx < 0 else right_at
        if at is not None:
            wrist = np.asarray(at, F32)
        shoulder = v3(sx * 0.116, 0.660, 0)
        family._limb(u, shoulder, elbow, wrist, 0.038, SKIN_BOY, SKIN_BOY)
        u.add(torus(shoulder + (elbow - shoulder) * 0.55, 0.036, 0.007, family._axis_frame(elbow - shoulder), n=18, k=5),
              rgb(150, 90, 44))
        hand(u, wrist, unit(wrist - elbow), SKIN_BOY, 0.030)
    h = _boy_head(t, mouth=mouth, smile=smile, sad=sad, closed=closed, tears=tears, ash=ash, milk=milk)
    u.extend(family._turn_head(h, 0.74, turn, nod, tilt))
    if lean:
        u = u.moved(about((0, 0.42, 0), rx(lean)))
    if legs == "sit":
        family._shift(u, (0, -0.296, -0.008))
    s.extend(u)
    return s


def mother(t: float = 0.0, left="down", right="down", **kw) -> Soup:
    """the hermit's wife in a saffron saree, about 1.55 tall"""
    kw.setdefault("outfit", "married")
    kw.setdefault("colours", (SAREE, BLOUSE_MA))
    return family.woman(t, left, right, **kw)


# ---------------------------------------------------------------- pots, bowls and the grinding stone
def bowl(at, *, milk=True, level=1.0, colour=BRASS, size: float = 1.0) -> Soup:
    """a small drinking bowl; level is how full it is"""
    s = Soup()
    at = v3(*at)
    s.add(lathe([(0.0, -0.004), (0.044, 0.002), (0.070, 0.028), (0.080, 0.058), (0.072, 0.060), (0.062, 0.036),
                 (0.0, 0.018)], at, sides=28, smooth=True), colour)
    s.add(torus(at + v3(0, 0.060, 0), 0.077, 0.006, n=30, k=6), GOLD)
    if milk and level > 0.05:
        s.add(ball(at + v3(0, 0.022 + 0.034 * level, 0), (0.052 + 0.020 * level, 0.0045, 0.052 + 0.020 * level),
                   detail=(24, 6)), MILK, FLAT)
    return s.moved(about(at, np.eye(3, dtype=F32) * size)) if size != 1.0 else s


def pot(at, colour=CLAY, k: float = 1.0) -> Soup:
    s = Soup()
    at = v3(*at)
    s.add(lathe([(0.0, 0.0), (0.11 * k, 0.015 * k), (0.165 * k, 0.11 * k), (0.135 * k, 0.215 * k), (0.072 * k, 0.262 * k),
                 (0.092 * k, 0.300 * k)], at, sides=26, smooth=True), colour)
    s.add(torus(at + v3(0, 0.302 * k, 0), 0.090 * k, 0.012 * k, n=26, k=5), colour * 0.85)
    s.add(torus(at + v3(0, 0.150 * k, 0), 0.162 * k, 0.007 * k, n=30, k=5), rgb(250, 232, 196), FLAT)
    return s


def grinder(at) -> Soup:
    """the flat grinding stone, its roller and a little heap of flour"""
    s = Soup()
    at = v3(*at)
    grey = rgb(120, 116, 118)
    s.add(box(at + v3(0, 0.035, 0), (0.46, 0.070, 0.30)), grey, ROCK)
    s.add(capsule(at + v3(-0.11, 0.105, -0.02), at + v3(0.11, 0.105, -0.02), 0.040, 0.040, sides=14), grey * 0.85, ROCK)
    rng = np.random.default_rng(4)
    oid = None
    for _ in range(26):
        p = at + v3(rng.uniform(-0.11, 0.11), 0.072 + rng.uniform(0, 0.012), 0.070 + rng.uniform(-0.045, 0.045))
        oid = s.add(ball(p, (0.030, 0.014, 0.030), detail=(8, 6)), MILK * 0.97, oid=oid)
    return s


# ---------------------------------------------------------------- the cow and her calf
def cow(t: float = 0.0, *, calf: bool = False) -> Soup:
    """about 1.3 tall at the horns, head towards +z"""
    s = Soup()
    white = rgb(242, 238, 230) if not calf else rgb(232, 190, 140)
    shade = white * 0.90
    body = s.add(ball((0, 0.66, -0.10), (0.27, 0.29, 0.50), detail=(30, 20)), white)
    s.add(ball((0, 0.92, 0.16), (0.14, 0.11, 0.15)), white, oid=body)
    for z in (0.24, -0.40):
        for sx in (-1, 1):
            oid = s.add(capsule((sx * 0.16, 0.56, z), (sx * 0.17, 0.30, z + 0.02), 0.085, 0.052), white)
            s.add(capsule((sx * 0.17, 0.30, z + 0.02), (sx * 0.17, 0.07, z + 0.01), 0.048, 0.042), white, oid=oid)
            s.add(frustum((sx * 0.17, 0.085, z + 0.012), (sx * 0.17, 0.0, z + 0.022), 0.046, 0.058, sides=12), rgb(70, 52, 40))
    look = 0.10 * math.sin(t * 0.9)
    h = Soup()
    neck = h.add(capsule((0, 0.74, 0.30), (0, 1.00, 0.52), 0.16, 0.115, sides=18), white)
    h.add(ball((0, 1.06, 0.62), (0.125, 0.150, 0.150)), white, oid=neck)
    h.add(capsule((0, 1.05, 0.66), (0, 0.95, 0.78), 0.10, 0.082, sides=18), white, oid=neck)
    h.add(ball((0, 0.935, 0.800), (0.092, 0.068, 0.062)), rgb(236, 170, 160))
    for sx in (-1, 1):
        h.add(bead(v3(sx * 0.040, 0.945, 0.862), 0.013), rgb(96, 50, 46), FLAT)
        h.add(ball((sx * 0.094, 1.092, 0.720), (0.030, 0.034, 0.020)), WHITE, FLAT)
        h.add(bead(v3(sx * 0.098, 1.090, 0.740), 0.020), rgb(34, 22, 18), FLAT)
        h.add(bead(v3(sx * 0.092, 1.102, 0.758), 0.0060), WHITE, FLAT)
        h.add(tube([v3(sx * 0.066, 1.128, 0.728), v3(sx * 0.100, 1.140, 0.720), v3(sx * 0.130, 1.126, 0.700)], 0.0075,
                   sides=6), rgb(96, 66, 46), FLAT)
        ear = ry(sx * 0.3) @ rz(sx * (0.35 + 0.08 * math.sin(t * 2.3 + sx)))
        h.add(ball((sx * 0.175, 1.105, 0.585), (0.095, 0.042, 0.050), ear), white)
        h.add(ball((sx * 0.182, 1.105, 0.610), (0.064, 0.022, 0.030), ear), rgb(240, 176, 166))
        if not calf:
            horn = bezier((sx * 0.060, 1.180, 0.600), (sx * 0.160, 1.240, 0.580), (sx * 0.170, 1.330, 0.600),
                          (sx * 0.110, 1.390, 0.630), 12)
            h.add(tube(horn, np.linspace(0.030, 0.006, 12), sides=10), rgb(196, 168, 126))
    beads(h, [v3(0.150 * math.sin(a), 0.860 - 0.085 * math.cos(a), 0.420 + 0.105 * math.cos(a)) for a in np.linspace(-1.9, 1.9, 23)],
          0.030, ORANGE)
    h.add(bead(v3(0, 0.730, 0.545), 0.040), GOLD)
    s.extend(h.moved(about((0, 0.82, 0.32), ry(look))))
    if not calf:
        pink = rgb(240, 160, 156)
        s.add(ball((0, 0.400, -0.270), (0.130, 0.095, 0.170)), pink)
        for sx in (-1, 1):
            for z in (-0.20, -0.34):
                s.add(capsule((sx * 0.060, 0.340, z), (sx * 0.064, 0.270, z), 0.024, 0.016), pink * 0.95)
    swish = 0.09 * math.sin(t * 2.6)
    tail = bezier((0, 0.82, -0.58), (0.01, 0.74, -0.70), (swish * 0.6, 0.45, -0.70), (swish, 0.22, -0.66), 14)
    s.add(tube(tail, np.linspace(0.030, 0.015, 14), sides=8), shade)
    s.add(ball(tail[-1] + v3(0, -0.050, 0), (0.038, 0.075, 0.038)), rgb(120, 84, 56))
    return moved(s, scale=0.56) if calf else s


# ---------------------------------------------------------------- places
def ground(colour=EARTH, *, size: float = 80.0, grass=None, seed: int = 3, clear: float = 1.6) -> Soup:
    """flat earth to the horizon, with tufts and pebbles beyond the middle where the action is"""
    s = Soup()
    s.add(box((0, -0.06, -size / 2 + 6), (size, 0.12, size)), colour, GROUND)
    rng = np.random.default_rng(seed)
    for n in range(240):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(clear, 7.0)
        base = v3(math.cos(a) * r, 0.0, math.sin(a) * r - 1.0)
        if base[2] > 1.6 and abs(base[0]) < 1.4:
            continue
        if grass is None or n % 6 == 0:
            size_ = rng.uniform(0.03, 0.08)
            s.add(rock(base + v3(0, size_ * 0.3, 0), (size_, size_ * 0.6, size_), rng), rgb(150, 128, 104), ROCK)
            continue
        green = grass * rng.uniform(0.85, 1.1)
        blades, faces = [], []
        for b in range(5):
            lean = v3(rng.uniform(-0.08, 0.08), rng.uniform(0.08, 0.17), rng.uniform(-0.08, 0.08))
            side = v3(0.016, 0, 0)
            blades.extend([base - side, base + side, base + lean])
            faces.append((3 * b, 3 * b + 1, 3 * b + 2))
        s.add((np.array(blades, F32), None, np.array(faces)), np.clip(green, 0, 1).astype(F32), FOLIAGE)
    return s


def tree(at, k: float = 1.0, seed: int = 1, leaf=None) -> Soup:
    s = Soup()
    rng = np.random.default_rng(seed)
    at = v3(*at)
    leaf = rgb(72, 138, 66) if leaf is None else leaf
    s.add(frustum(at, at + v3(0, 1.5 * k, 0), 0.14 * k, 0.09 * k, sides=12), WOOD, 2)
    for sx in (-1, 1):
        s.add(capsule(at + v3(0, 1.1 * k, 0), at + v3(sx * 0.5 * k, 1.8 * k, 0), 0.07 * k, 0.03 * k), WOOD, 2)
    oid = None
    for _ in range(46):
        d = unit(rng.normal(0, 1, 3).astype(F32))
        p = at + v3(0, 2.05 * k, 0) + d * v3(0.82, 0.52, 0.70) * k * rng.uniform(0.45, 1.0)
        r = rng.uniform(0.18, 0.30) * k
        oid = s.add(ball(p, (r, r * 0.82, r), detail=(12, 9)), np.clip(leaf * rng.uniform(0.85, 1.14), 0, 1).astype(F32),
                    FOLIAGE, oid=oid)
    return s


def hut(at, k: float = 1.0, seed: int = 2) -> Soup:
    """a round hermitage hut: mud walls, a thatched cone of straw, a doorway with a mango-leaf toran"""
    s = Soup()
    s.add(lathe([(0.80, 0.0), (0.78, 0.50), (0.78, 1.02)], sides=34), MUD)
    s.add(torus((0, 0.04, 0), 0.81, 0.05, n=50, k=6), rgb(150, 92, 56))
    for y, r in ((0.30, 0.79), (0.72, 0.787)):
        s.add(torus((0, y, 0), r, 0.008, n=60, k=4), rgb(236, 224, 200), FLAT)
    s.add(lathe([(1.12, 0.94), (0.86, 1.24), (0.55, 1.55), (0.22, 1.84), (0.02, 1.98)], sides=34), STRAW)
    rng = np.random.default_rng(seed)
    blades, faces = [], []
    for i in range(420):  # the straw
        h = rng.uniform(0, 1)
        y, r = np.interp(h, [0, 0.3, 0.6, 1], [0.95, 1.30, 1.60, 1.95]), np.interp(h, [0, 0.3, 0.6, 1], [1.13, 0.84, 0.54, 0.05])
        a = rng.uniform(0, 2 * math.pi)
        p = v3(math.cos(a) * r, y, math.sin(a) * r)
        down = v3(math.cos(a) * 0.09, -0.15, math.sin(a) * 0.09)
        side = v3(-math.sin(a), 0, math.cos(a)) * 0.016
        n = len(blades)
        blades.extend([p - side, p + side, p + down])
        faces.append((n, n + 1, n + 2))
    s.add((np.array(blades, F32), None, np.array(faces)), rgb(232, 188, 84), FOLIAGE)
    s.add(ball((0, 2.00, 0), (0.09, 0.11, 0.09)), CLAY)
    s.add(box((0, 0.40, 0.755), (0.40, 0.80, 0.085)), rgb(58, 34, 24))
    s.add(ball((0, 0.80, 0.755), (0.20, 0.14, 0.044)), rgb(58, 34, 24))
    for sx in (-1, 1):
        s.add(box((sx * 0.232, 0.42, 0.790), (0.060, 0.86, 0.050)), WOOD)
    for i, x in enumerate(np.linspace(-0.24, 0.24, 11)):
        y = 0.93 - 0.05 * (1 - (x / 0.24) ** 2)
        s.add(ball((x, y - 0.045, 0.815), (0.022, 0.050, 0.008), rz(0.25 * (i % 2 * 2 - 1))), rgb(70, 148, 52))
        s.add(bead(v3(x, y, 0.815), 0.016), (ORANGE, YELLOW)[i % 2])
    return moved(s, at, 0.0, k)


def linga(at=(0, 0, 0)) -> Soup:
    """a little clay linga on a platform of eight bricks, with ash lines and flowers"""
    s = Soup()
    at = v3(*at)
    brick = rgb(184, 92, 56)
    rng = np.random.default_rng(8)
    for layer in (0, 1):
        for i, (x, z) in enumerate(((-0.090, -0.070), (0.090, -0.070), (-0.090, 0.070), (0.090, 0.070))):
            off = v3(rng.uniform(-0.006, 0.006), 0, rng.uniform(-0.006, 0.006))
            s.add(box(at + v3(x, 0.035 + layer * 0.070, z) + off, (0.172, 0.066, 0.132)), brick * (1.0 - 0.10 * ((i + layer) % 2)))
    base = at + v3(0, 0.140, 0)
    s.add(lathe([(0.0, 0.0), (0.165, 0.004), (0.180, 0.040), (0.150, 0.052), (0.096, 0.044)], base, sides=34, smooth=True),
          rgb(128, 104, 96))
    s.add(box(base + v3(0.195, 0.030, 0), (0.085, 0.032, 0.060)), rgb(128, 104, 96))
    stone = rgb(104, 88, 92)
    s.add(capsule(base + v3(0, 0.030, 0), base + v3(0, 0.190, 0), 0.075, 0.075, sides=24), stone)
    for y in (0.118, 0.142, 0.166):
        arc = [base + v3(0.0765 * math.sin(a), y, 0.0765 * math.cos(a)) for a in np.linspace(-0.85, 0.85, 9)]
        s.add(tube(arc, 0.0055, sides=5), rgb(240, 240, 236), FLAT)
    s.add(bead(base + v3(0, 0.142, 0.080), 0.0135), RED, FLAT)
    for a in np.linspace(0, 2 * math.pi, 9, endpoint=False):
        p = base + v3(0.125 * math.sin(a), 0.060, 0.125 * math.cos(a))
        oid = s.add(ball(p, (0.026, 0.012, 0.026), detail=(10, 6)), (WHITE, ORANGE, PINK)[int(a * 1.45) % 3])
        s.add(bead(p + v3(0, 0.012, 0), 0.008), YELLOW, FLAT, oid=oid)
    oid = s.add(ball(base + v3(0, 0.270, 0.0), (0.040, 0.018, 0.040)), WHITE)
    s.add(bead(base + v3(0, 0.288, 0), 0.012), YELLOW, FLAT, oid=oid)
    return s


# ---------------------------------------------------------------- the gods
def vajra(at, k: float = 1.0) -> Soup:
    s = Soup()
    at = v3(*at)
    s.add(capsule(at + v3(0, -0.10, 0) * k, at + v3(0, 0.10, 0) * k, 0.022 * k, 0.022 * k), GOLD)
    for up in (-1, 1):
        s.add(ball(at + v3(0, up * 0.105, 0) * k, (0.046 * k, 0.038 * k, 0.046 * k)), GOLD)
        for sx in (-1, 0, 1):
            prong = bezier(at + v3(sx * 0.020, up * 0.12, 0) * k, at + v3(sx * 0.095, up * 0.17, 0) * k,
                           at + v3(sx * 0.090, up * 0.23, 0) * k, at + v3(sx * 0.008, up * 0.285, 0) * k, 10)
            s.add(tube(prong, np.linspace(0.016, 0.004, 10) * k, sides=8), GOLD)
    return s


def indra(t: float = 0.0, left="down", right="raise", *, mouth=0.0, nod=0.0, turn=0.0, thunder=True) -> Soup:
    """the king of the gods, tall crown, purple silk, the thunderbolt in his hand"""
    s = vamsha_cast.person(t, left, right, dhoti=rgb(116, 44, 150), sash=GOLD, crown_k=1.12, garland=True,
                           open_mouth=mouth, nod=nod, turn=turn)
    if thunder:
        sx = 1
        _, wrist = vamsha_cast.ARMS[right] if isinstance(right, str) else right
        s.extend(vajra((sx * wrist[0], wrist[1] + 0.02 + 0.012 * math.sin(t * 2.1 + sx), wrist[2] + 0.03), 0.95))
    return s


def elephant(t: float = 0.0) -> Soup:
    """Airavata, about 1.9 tall, facing +z"""
    s = Soup()
    white = rgb(232, 232, 240)
    body = s.add(ball((0, 1.02, -0.18), (0.52, 0.54, 0.74), detail=(32, 22)), white)
    for sx in (-1, 1):
        for z in (0.26, -0.62):
            step = 0.03 * math.sin(t * 2.4 + z * 5 + sx)
            oid = s.add(capsule((sx * 0.30, 0.80, z), (sx * 0.31, 0.16 + max(0.0, step), z + step), 0.170, 0.132, sides=20), white,
                        oid=body)
            for a in (-0.55, 0.0, 0.55):
                s.add(ball((sx * 0.31 + 0.11 * math.sin(a), 0.06 + max(0.0, step), z + step + 0.11 * math.cos(a)), (0.038, 0.034, 0.022)),
                      rgb(250, 236, 214), oid=oid)
    h = Soup()
    head = h.add(ball((0, 1.36, 0.58), (0.33, 0.36, 0.30), detail=(30, 20)), white)
    flap = 0.10 * math.sin(t * 2.0)
    for sx in (-1, 1):
        turn = ry(sx * (0.55 + flap))
        h.add(ball((sx * 0.40, 1.36, 0.46), (0.235, 0.300, 0.050), turn), white)
        h.add(ball((sx * 0.39, 1.35, 0.495), (0.165, 0.215, 0.024), turn), rgb(240, 172, 176))
        h.add(ball((sx * 0.165, 1.44, 0.845), (0.040, 0.034, 0.022)), WHITE, FLAT)
        h.add(bead(v3(sx * 0.165, 1.436, 0.868), 0.024), rgb(34, 22, 18), FLAT)
        h.add(bead(v3(sx * 0.158, 1.448, 0.888), 0.0075), WHITE, FLAT)
        h.add(tube([v3(sx * 0.10, 1.49, 0.855), v3(sx * 0.17, 1.51, 0.855), v3(sx * 0.23, 1.48, 0.83)], 0.010, sides=6),
              rgb(120, 110, 128), FLAT)
        tusk = bezier((sx * 0.135, 1.18, 0.80), (sx * 0.170, 0.98, 0.96), (sx * 0.190, 0.92, 1.08), (sx * 0.200, 1.02, 1.20), 12)
        h.add(tube(tusk, np.linspace(0.042, 0.008, 12), sides=10), rgb(252, 244, 220))
        h.add(torus(tusk[3], 0.046, 0.010, family._axis_frame(tusk[4] - tusk[2]), n=16, k=5), GOLD)
    sway = 0.10 * math.sin(t * 1.7)
    trunk = bezier((0, 1.28, 0.82), (0, 0.90, 1.12), (sway, 0.45, 0.92), (sway * 1.6, 0.52, 1.24), 22)
    h.add(tube(trunk, np.linspace(0.140, 0.050, 22), sides=16), white, oid=head)
    h.add(ball((0, 1.60, 0.80), (0.085, 0.110, 0.030), rx(-0.35)), GOLD)
    h.add(bead(v3(0, 1.60, 0.835), 0.030), RED)
    beads(h, [v3(0.25 * math.sin(a), 1.62 + 0.04 * math.cos(a), 0.58 + 0.25 * math.cos(a)) for a in np.linspace(-1.5, 1.5, 21)],
          0.022, GOLD)
    s.extend(h)
    s.add(ball((0, 1.45, -0.20), (0.505, 0.155, 0.520), detail=(30, 14)), RED, CLOTH)
    for z, r in ((-0.20, 0.50), ):
        s.add(torus((0, 1.425, z), r, 0.018, squash=(1.0, 1.03), n=60, k=6), GOLD)
    for sx in (-1, 1):
        s.add(box((sx * 0.515, 1.17, -0.20), (0.040, 0.42, 0.52), rz(sx * 0.12)), RED, CLOTH)
        s.add(box((sx * 0.542, 0.955, -0.20), (0.046, 0.060, 0.54), rz(sx * 0.12)), GOLD)
        for i in range(6):
            s.add(bead(v3(sx * 0.560, 0.905, -0.43 + i * 0.092), 0.024), GOLD)
    swing = 0.07 * math.sin(t * 2.2)
    tail = bezier((0, 1.16, -0.88), (0, 1.00, -1.02), (swing, 0.68, -0.98), (swing * 1.4, 0.45, -0.96), 12)
    s.add(tube(tail, np.linspace(0.038, 0.020, 12), sides=10), white)
    s.add(ball(tail[-1] + v3(0, -0.06, 0), (0.045, 0.085, 0.045)), rgb(128, 116, 130))
    return s


def krishna(t: float = 0.0, *, nod: float = 0.30, closed: bool = True) -> Soup:
    """Sri Krishna on his knees with folded hands, a peacock feather in his crown (feet hidden below y = 0)"""
    s = vamsha_cast.person(t, "fold", "fold", skin=KRISHNA_BLUE, dhoti=YELLOW, sash=ORANGE, crown_k=0.66, moustache=None,
                           garland=True, nod=nod, closed=closed)
    pivot, turn = v3(0, -0.16, 0), rx(nod)

    def on_head(x, y, z):  # a point on the head, carried along as it bows (as person() does it)
        return turn @ (v3(x, y, z) - pivot) + pivot + v3(0, 1.325, 0.018)

    stem = bezier(on_head(0.030, 0.215, 0.050), on_head(0.060, 0.320, 0.050), on_head(0.095, 0.395, 0.040),
                  on_head(0.135, 0.430, 0.030), 10)
    s.add(tube(stem, 0.008, sides=6), rgb(40, 130, 90))
    eye = stem[-1] + v3(0.008, 0.012, 0.010)
    s.add(ball(eye, (0.070, 0.092, 0.014), rz(-0.9)), rgb(36, 150, 96))
    s.add(ball(eye + v3(0, 0, 0.012), (0.046, 0.058, 0.010), rz(-0.9)), rgb(236, 190, 60), FLAT)
    s.add(ball(eye + v3(0, 0, 0.022), (0.028, 0.036, 0.008), rz(-0.9)), rgb(30, 70, 178), FLAT)
    s = s.moved(about((0, 0.62, 0), rx(0.16)))
    s = s.moved(place((0, -0.46, 0)))
    s.add(ball((0, 0.090, -0.010), (0.300, 0.115, 0.270)), YELLOW, CLOTH)
    for sx in (-1, 1):
        s.add(capsule((sx * 0.11, 0.100, -0.02), (sx * 0.17, 0.075, 0.24), 0.095, 0.075), YELLOW, CLOTH)
    return s


def sage_upamanyu(t: float = 0.0, *, closed: bool = False) -> Soup:
    """the grown sage, cross-legged with his hand raised in blessing"""
    s = vamsha_cast.rishi(t, left="down", right="bless", closed=closed, nod=0.10)
    s = s.moved(place((0, -0.40, 0)))
    saffron = vamsha_cast.SAFFRON
    for sx in (-1, 1):
        oid = s.add(capsule((sx * 0.12, 0.17, -0.02), (sx * 0.46, 0.12, 0.15), 0.125, 0.090), saffron, CLOTH)
        s.add(capsule((sx * 0.46, 0.12, 0.15), (-sx * 0.10, 0.105 + 0.015 * (sx > 0), 0.34), 0.085, 0.055), saffron, CLOTH, oid=oid)
        s.add(ball((-sx * 0.18, 0.100, 0.355), (0.095, 0.040, 0.058), ry(sx * 0.3)), vamsha_cast.FAIR)
    s.add(ball((0, 0.170, -0.02), (0.230, 0.140, 0.195)), saffron, CLOTH)
    return s


def dais(at=(0, 0, 0), k: float = 1.0) -> Soup:
    """a flat rock to sit on, with a deer-skin mat"""
    s = Soup()
    rng = np.random.default_rng(31)
    s.add(rock((0, 0.10, 0), (0.78, 0.26, 0.56), rng, rough=0.10, levels=2), rgb(150, 136, 128), ROCK)
    s.add(ball((0, 0.340, 0.02), (0.56, 0.035, 0.40), detail=(30, 8)), rgb(196, 140, 74), CLOTH)
    return moved(s, at, 0.0, k)


def lotus_float(at, k: float = 1.0, colour=PINK) -> Soup:
    return vamsha_cast.lotus(at, k, colour)


def milk_sea(t: float, *, level: float = -0.04, near: float = 1.0, swell: float = 1.0) -> Soup:
    """a sea of milk with rolling waves; near is where its front edge is"""
    s = Soup()
    xs = np.concatenate([np.linspace(-60, -8, 24)[:-1], np.linspace(-8, 8, 121), np.linspace(8, 60, 24)[1:]])
    zs = np.concatenate([np.linspace(-100, -20, 30)[:-1], np.linspace(-20, -6, 40)[:-1], np.linspace(-6, near, 70)])
    gx, gz = np.meshgrid(xs, zs)
    away = np.clip((near - gz) / 3.0, 0, 1)
    wave = (np.sin(gx * 1.7 + t * 2.0) * np.sin(gz * 1.5 + t * 1.5) + 0.7 * np.sin(gx * 0.6 - gz * 1.0 + t * 1.2))
    gy = level + wave * (0.010 + 0.055 * away) * swell
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(F32)
    cols = len(xs)
    i = (np.arange(len(zs) - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    low = np.clip((0.6 - wave.reshape(-1)) / 1.6, 0, 1)[:, None]
    colour = rgb(255, 250, 232) * (1 - low) + rgb(176, 184, 226) * low
    s.add((pts, None, faces), np.clip(colour, 0, 1).astype(F32), 5)
    x = np.linspace(-6, 6, 110, dtype=F32)
    for k, back in enumerate((0.12, 1.15, 2.5, 4.2)):
        roll = 0.14 * math.sin(t * 1.6 + k * 1.9)
        z = near - back + roll + 0.06 * np.sin(x * 4.1 + t * 1.8 + k)
        path = np.stack([x, level + 0.030 + 0.022 * np.sin(x * 2.3 + t * 2.4 + k), z], -1).astype(F32)
        radii = (0.030 + 0.018 * k / 3) * (0.55 + 0.45 * np.sin(x * 3.7 + t * 2.1 + k * 2.0))
        s.add(tube(path, np.clip(radii, 0.004, None), sides=8), WHITE, FLAT)
    return s


def drops(t: float, centre, n: int = 60, spread: float = 1.6, high: float = 1.6, seed: int = 5) -> Soup:
    """milk leaping up out of the sea"""
    s = Soup()
    rng = np.random.default_rng(seed)
    c = v3(*centre)
    for i in range(n):
        phase, sx, sz = rng.uniform(0, 1), rng.uniform(-spread, spread), rng.uniform(-spread * 0.7, spread * 0.4)
        k = (t * 0.55 + phase) % 1.0
        y = high * rng.uniform(0.35, 1.0) * 4 * k * (1 - k)
        r = rng.uniform(0.012, 0.030)
        s.add(ball(c + v3(sx + 0.12 * k, y, sz), (r * 0.8, r * 1.2, r * 0.8), detail=(8, 6)), WHITE, FLAT)
    return s


def embers(t: float, grow: float, n: int = 170, seed: int = 13, spread: float = 2.6) -> Soup:
    """sparks of the penance heat rising all around"""
    s = Soup()
    rng = np.random.default_rng(seed)
    for i in range(int(n * min(1.0, max(0.0, grow)))):
        a, r, phase = rng.uniform(0, 2 * math.pi), rng.uniform(0.35, spread), rng.uniform(0, 1)
        k = (t * rng.uniform(0.35, 0.7) + phase) % 1.0
        x, z = math.cos(a + t * 0.6) * r * (1 - 0.3 * k), math.sin(a + t * 0.6) * r * 0.6
        size = 0.026 * (1 - k) + 0.006
        colour = (rgb(255, 214, 80), rgb(255, 140, 40), rgb(255, 92, 30))[i % 3]
        s.add(ball((x, 0.05 + k * 2.6, z), (size, size * 1.5, size), detail=(7, 5)), colour, FLAT)
    return s


def rings(at, t: float, colour, n: int = 3, r0: float = 0.35, r1: float = 1.5, thick: float = 0.016) -> Soup:
    """waves of power spreading out from a point along the ground"""
    s = Soup()
    at = v3(*at)
    for i in range(n):
        k = (t * 0.55 + i / n) % 1.0
        s.add(torus(at, r0 + (r1 - r0) * k, thick * (1 - k) + 0.002, n=72, k=5), colour, FLAT)
    return s
