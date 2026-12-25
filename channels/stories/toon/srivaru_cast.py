"""Sri Venkateswara of Tirumala and the things of his temple, as toon figures."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import cast
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon.engine import Soup, ball, bead, box, capsule, disc, frustum, lathe, rgb, rx, ry, rz, torus, tube, v3

STONE_DARK = rgb(56, 50, 66)
GOLD, RED, WHITE = cast.GOLD, cast.RED, cast.WHITE
BRIGHT = rgb(255, 214, 90)
PITAMBARA = rgb(250, 196, 40)
LEAF = rgb(46, 128, 62)
CLAY, CLAY_DARK = rgb(184, 100, 62), rgb(130, 68, 42)
COPPER = rgb(206, 116, 66)
CHIN = v3(0.0, 1.628, 0.168)  # where the camphor sits


def _garland(s: Soup, top_y: float, low_y: float, wide: float, z: float, colours, r: float = 0.040, n: int = 46) -> None:
    group = [None] * len(colours)
    for i, a in enumerate(np.linspace(-1, 1, n)):
        drop = 1 - abs(a) ** 2.2
        p = v3(wide * math.copysign(abs(a) ** 0.75, a), top_y - (top_y - low_y) * drop, z + 0.05 * drop)
        k = (i // 3) % len(colours)
        group[k] = s.add(bead(p, r), colours[k], oid=group[k])


def chakra(at, k: float = 1.0, spin: float = 0.0) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    s.add(torus(at, 0.125 * k, 0.026 * k, rx(math.pi / 2), n=40, k=8), GOLD)
    s.add(disc(at, 0.110 * k, 0.110 * k), BRIGHT)
    s.add(ball(at, (0.035 * k, 0.035 * k, 0.03 * k)), RED)
    for i in range(12):
        a = i * math.tau / 12 + spin
        out = v3(math.cos(a), math.sin(a), 0)
        s.add(tube([at + out * 0.03 * k, at + out * 0.12 * k], 0.008 * k, sides=5), GOLD)
        s.add(frustum(at + out * 0.14 * k, at + out * 0.20 * k, 0.020 * k, 0.001, sides=8), BRIGHT)
    return s


def shankha(at, k: float = 1.0) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    s.add(ball(at, (0.085 * k, 0.125 * k, 0.07 * k), rz(-0.35)), WHITE)
    s.add(frustum(at + v3(-0.035, -0.09, 0) * k, at + v3(-0.085, -0.21, 0) * k, 0.045 * k, 0.006, sides=10), WHITE)
    for dx, dy, r in ((0.02, 0.09, 0.055), (0.045, 0.145, 0.036), (0.062, 0.183, 0.020)):
        s.add(ball(at + v3(dx, dy, 0) * k, (r * k, r * 0.7 * k, r * k), rz(-0.35)), WHITE)
    s.add(torus(at + v3(0, -0.02, 0) * k, 0.080 * k, 0.012 * k, rz(-0.35), n=24, k=5, squash=(1, 0.8)), GOLD)
    return s


def kireetam(at, k: float = 1.0) -> Soup:
    """the tall jewelled crown"""
    s = Soup()
    x, y, z = at
    prof = [(0.205, 0.0), (0.220, 0.06), (0.180, 0.075), (0.190, 0.17), (0.150, 0.19), (0.160, 0.29), (0.118, 0.31),
            (0.126, 0.40), (0.080, 0.43), (0.090, 0.49), (0.040, 0.53), (0.0, 0.60)]
    s.add(lathe([(r * k, h * k) for r, h in prof], (x, y, z), sides=32, scale=(1, 1, 0.8), smooth=False), GOLD)
    for h, r, size, n in ((0.035, 0.220, 0.028, 13), (0.125, 0.192, 0.024, 11), (0.240, 0.162, 0.022, 9), (0.355, 0.128, 0.019, 7)):
        for i in range(n):
            a = math.pi / 2 + (i - n // 2) * 0.30 * 9 / n
            p = v3(x + math.cos(a) * r * k, y + h * k, z + math.sin(a) * r * 0.8 * k)
            s.add(bead(p, size * k), (RED, rgb(40, 170, 110), WHITE)[i % 3])
    s.add(ball((x, y + 0.12 * k, z + 0.165 * k), (0.045 * k, 0.065 * k, 0.02 * k)), rgb(30, 160, 100))
    s.add(bead(v3(x, y + 0.63 * k, z), 0.035 * k), RED)
    return s


def venkateswara(t: float = 0.0, *, camphor: float = 1.0, drop: float = 0.0, flowers: bool = True) -> Soup:
    """standing on his lotus, facing +z, about 2.6 to the top of the crown. camphor 0..1 is the white on the chin,
    drop 0..1 the little red mark of the story of Anantalwar"""
    s = Soup()
    skin = STONE_DARK
    s.extend(vc.lotus((0, -0.02, 0), 0.95, rgb(236, 110, 140)))
    for sx in (-1, 1):
        oid = s.add(capsule((sx * 0.125, 0.86, 0), (sx * 0.110, 0.55, 0.01), 0.125, 0.090), PITAMBARA, cast.CLOTH)
        s.add(capsule((sx * 0.110, 0.55, 0.01), (sx * 0.105, 0.28, 0.01), 0.088, 0.062), PITAMBARA, cast.CLOTH, oid=oid)
        s.add(ball((sx * 0.105, 0.235, 0.075), (0.068, 0.045, 0.125)), skin)
        s.add(torus((sx * 0.105, 0.285, 0.005), 0.068, 0.020, n=20, k=6), GOLD)
    s.add(tube([v3(0, 0.86, 0.11), v3(0, 0.55, 0.125), v3(0, 0.32, 0.12)], [0.060, 0.075, 0.105], sides=10, flat_axis=(0, 0, 1),
               flat=0.3), rgb(240, 150, 30), cast.CLOTH)
    s.add(lathe([(0.235, 0.80), (0.215, 0.90), (0.180, 0.99)], scale=(1, 1, 0.75), smooth=True), PITAMBARA, cast.CLOTH)
    for y, r in ((0.985, 0.182), (0.935, 0.200)):
        s.add(torus((0, y, 0), r, 0.026, squash=(1, 0.76)), GOLD)
    s.add(ball((0, 0.955, 0.155), (0.055, 0.055, 0.03)), RED)
    s.add(lathe([(0.175, 0.98), (0.185, 1.10), (0.235, 1.27), (0.255, 1.38), (0.205, 1.45), (0.080, 1.49)], scale=(1, 1, 0.66),
                smooth=True), skin)
    s.add(frustum((0, 1.47, 0), (0, 1.56, 0), 0.085, 0.085), skin)
    for spread, top, low, r in ((0.12, 1.46, 1.34, 0.022), (0.17, 1.46, 1.18, 0.018), (0.20, 1.46, 1.04, 0.015)):
        cast.beads(s, [v3(spread * a, top - (top - low) * (1 - a * a), 0.12 + 0.075 * (1 - a * a))
                       for a in np.linspace(-1, 1, 27)], r, GOLD)
    s.add(disc((-0.115, 1.29, 0.185), 0.040, 0.048), BRIGHT)  # Lakshmi on his chest
    s.add(bead(v3(-0.115, 1.29, 0.195), 0.018), RED)
    # arms: the upper pair with discus and conch, one hand giving and one at the hip
    for sx in (-1, 1):
        cast.arm(s, (sx * 0.235, 1.40, -0.06), (sx * 0.47, 1.38, -0.06), (sx * 0.52, 1.63, 0.0), skin, 0.062)
        s.add(torus((sx * 0.31, 1.40, -0.06), 0.075, 0.022, rz(math.pi / 2), n=20, k=6), GOLD)
    cast.arm(s, (-0.245, 1.34, 0.02), (-0.41, 1.08, 0.08), (-0.34, 0.86, 0.24), skin, 0.066)
    s.add(disc((-0.335, 0.78, 0.29), 0.030, 0.038), rgb(216, 150, 120))
    cast.arm(s, (0.245, 1.34, 0.02), (0.45, 1.10, 0.02), (0.235, 0.97, 0.19), skin, 0.066)
    s.extend(chakra((-0.56, 1.86, 0.03), 1.0, t * 0.6))
    s.extend(shankha((0.55, 1.84, 0.03), 1.0))
    for sx in (-1, 1):
        s.add(ball((sx * 0.245, 1.46, -0.01), (0.085, 0.05, 0.075)), GOLD)
    if flowers:
        _garland(s, 1.50, 0.36, 0.33, 0.20, (WHITE, rgb(236, 60, 80), LEAF, rgb(252, 170, 30)), 0.047, 66)
        _garland(s, 1.50, 0.80, 0.24, 0.215, (LEAF, WHITE), 0.033, 40)
    # the face
    centre, radii = v3(0, 1.73, 0.01), v3(0.175, 0.185, 0.165)
    s.add(ball(centre, radii, detail=(36, 26)), skin)
    cast.face(s, centre, radii, 0.075, 1.715, 0.029, mouth_y=1.652, mouth_w=0.034, brows=False)
    s.add(ball(cast.surface(centre, radii, 0, 1.690, 0.008), (0.022, 0.038, 0.026)), skin)
    for sx in (-1, 1):  # the broad white namam
        band = [cast.surface(centre, radii, sx * x, y, 0.016) for x, y in ((0.010, 1.718), (0.030, 1.755), (0.052, 1.81), (0.064, 1.875))]
        s.add(tube(band, [0.014, 0.027, 0.033, 0.030], sides=10), WHITE, cast.FLAT)
    s.add(tube([cast.surface(centre, radii, 0, y, 0.022) for y in (1.722, 1.78, 1.875)], [0.006, 0.010, 0.010], sides=8),
          RED, cast.FLAT)
    for sx in (-1, 1):
        s.add(torus((sx * 0.190, 1.665, 0.02), 0.038, 0.015, rx(math.pi / 2), n=18, k=6), GOLD)
        s.add(bead(v3(sx * 0.192, 1.612, 0.025), 0.022), RED)
    if camphor > 0.02:
        s.add(ball(cast.surface(centre, radii, 0, 1.585, 0.008), (0.024 * camphor, 0.022 * camphor, 0.012)), WHITE, cast.FLAT)
    if drop > 0.02:
        s.add(ball(cast.surface(centre, radii, 0, 1.590, 0.018), (0.013, 0.012 + 0.012 * drop, 0.007)), rgb(196, 20, 30), cast.FLAT)
    s.extend(kireetam((0, 1.845, -0.02)))
    return s


def prabhavali(t: float = 0.0) -> Soup:
    """the golden arch behind him"""
    s = Soup()
    for r, thick in ((1.02, 0.050), (1.16, 0.022)):
        s.add(torus((0, 1.55, -0.30), r, thick, rx(math.pi / 2), arc=math.pi * 1.16, start=-math.pi * 0.08, n=80, k=8), GOLD)
        for sx in (-1, 1):
            s.add(frustum((sx * r * 0.97, 0.05, -0.30), (sx * r * 0.97, 1.30, -0.30), thick * 1.2, thick, sides=12), GOLD)
    for i in range(23):
        a = i / 22 * math.pi
        p = v3(math.cos(a) * 1.09, 1.55 + math.sin(a) * 1.09, -0.28)
        s.add(bead(p, 0.040 + 0.006 * math.sin(t * 3 + i)), RED if i % 2 else BRIGHT)
        s.add(frustum(p * 1 + v3(math.cos(a), math.sin(a), 0) * 0.09, p + v3(math.cos(a), math.sin(a), 0) * 0.22, 0.035, 0.002, sides=8), GOLD)
    return s


def door_frame() -> Soup:
    """the stone front of the sanctum, open in the middle"""
    s = Soup()
    stone = rgb(150, 122, 100)
    for sx in (-1, 1):
        s.add(box((sx * 1.55, 1.6, 0), (1.0, 3.2, 0.3)), stone)
        for y in (0.35, 1.4, 2.45):
            s.add(box((sx * 1.55, y, 0.17), (0.72, 0.10, 0.05)), GOLD)
        s.add(frustum((sx * 1.08, 0, 0.18), (sx * 1.08, 2.9, 0.18), 0.09, 0.075), GOLD)
    s.add(box((0, 3.45, 0), (4.2, 0.8, 0.34)), stone)
    s.add(box((0, 3.07, 0.19), (2.3, 0.10, 0.06)), GOLD)
    for i in range(9):
        s.add(bead(v3((i - 4) * 0.25, 3.40, 0.2), 0.065), GOLD)
    return s


def door_leaf(side: int, turn: float) -> Soup:
    """one golden door, hinged at the outside; turn 0 closed to 1 open"""
    s = Soup()
    hinge = v3(side * 1.02, 0, 0.05)
    s.add(box((side * 0.51, 1.45, 0.05), (1.0, 2.9, 0.09)), rgb(214, 150, 44))
    for row in range(5):
        for col in range(2):
            x, y = side * (0.27 + col * 0.48), 0.34 + row * 0.56
            s.add(box((x, y, 0.11), (0.38, 0.44, 0.03)), GOLD)
            s.add(bead(v3(x, y, 0.15), 0.055), BRIGHT)
    return s.moved(cast.about(hinge, ry(side * 1.75 * turn)))


def crowbar(a, b) -> Soup:
    s = Soup()
    a, b = np.asarray(a, np.float32), np.asarray(b, np.float32)
    s.add(capsule(a, b, 0.024, 0.024, sides=10), rgb(96, 100, 112))
    d = (b - a) / (np.linalg.norm(b - a) or 1.0)
    s.add(frustum(b, b + d * 0.10, 0.032, 0.004, sides=10), rgb(140, 146, 160))
    return s


def basket(at, k: float = 1.0) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    s.add(lathe([(0.0, 0.0), (0.13 * k, 0.0), (0.20 * k, 0.11 * k), (0.21 * k, 0.13 * k)], at, sides=20), rgb(196, 150, 80))
    s.add(torus(at + v3(0, 0.125 * k, 0), 0.205 * k, 0.018 * k, n=28, k=6), rgb(150, 110, 56))
    s.add(ball(at + v3(0, 0.12 * k, 0), (0.17 * k, 0.09 * k, 0.17 * k)), rgb(140, 96, 62), cast.GROUND)
    return s


def clay_flower(at, k: float = 1.0, colour=CLAY) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    for i in range(6):
        a = i * math.tau / 6
        s.add(ball(at + v3(math.cos(a) * 0.052 * k, 0.012 * k, math.sin(a) * 0.052 * k), (0.045 * k, 0.016 * k, 0.028 * k), ry(-a)), colour)
    s.add(bead(at + v3(0, 0.030 * k, 0), 0.026 * k), CLAY_DARK if colour is CLAY else RED)
    return s


def odu(at, k: float = 1.0) -> Soup:
    """the broken half of a new clay pot, with curd rice in it"""
    s = Soup()
    at = np.asarray(at, np.float32)
    s.add(lathe([(0.0, 0.0), (0.17 * k, 0.015 * k), (0.29 * k, 0.09 * k), (0.34 * k, 0.19 * k), (0.31 * k, 0.19 * k),
                 (0.26 * k, 0.10 * k), (0.0, 0.05 * k)], at, sides=28), CLAY)
    for i in (0, 1, 2, 5, 9, 10, 14):  # the ragged edge
        a = i * math.tau / 16
        s.add(ball(at + v3(math.cos(a) * 0.325 * k, 0.20 * k, math.sin(a) * 0.325 * k), (0.05 * k, 0.045 * k, 0.025 * k), ry(-a)), CLAY)
    s.add(ball(at + v3(0, 0.125 * k, 0), (0.25 * k, 0.12 * k, 0.25 * k), detail=(24, 16)), rgb(250, 248, 238))
    rng = np.random.default_rng(4)
    for _ in range(26):
        a, r = rng.uniform(0, math.tau), rng.uniform(0, 0.19)
        s.add(bead(at + v3(math.cos(a) * r * k, (0.235 - r * 0.45) * k, math.sin(a) * r * k), 0.014 * k),
              rgb(60, 130, 60) if rng.uniform() < 0.3 else rgb(255, 255, 250))
    return s


def pot(at, k: float = 1.0, spin: float = 0.0, high: float = 1.0) -> Soup:
    s = Soup()
    x, y, z = at
    prof = [(0.0, 0.0), (0.12, 0.0), (0.19, 0.08), (0.20, 0.17), (0.13, 0.27), (0.09, 0.30), (0.12, 0.35)]
    s.add(lathe([(r * k, h * k * high) for r, h in prof], (x, y, z), sides=28, smooth=True), CLAY)
    for h, r in ((0.10, 0.198), (0.19, 0.198)):
        s.add(torus((x, y + h * k * high, z), r * k, 0.006 * k, n=32, k=5), CLAY_DARK)
    s.add(bead(v3(x + math.cos(spin) * 0.205 * k, y + 0.14 * k * high, z + math.sin(spin) * 0.205 * k), 0.016 * k), CLAY_DARK)
    return s


def wheel(at, spin: float) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(lathe([(0.0, 0.0), (0.42, 0.0), (0.42, 0.07), (0.0, 0.07)], (x, y, z), sides=40), rgb(132, 92, 58))
    for i in range(6):
        a = spin + i * math.tau / 6
        s.add(bead(v3(x + math.cos(a) * 0.34, y + 0.08, z + math.sin(a) * 0.34), 0.030), rgb(96, 64, 40))
    return s


def tambura(at) -> Soup:
    s = Soup()
    at = np.asarray(at, np.float32)
    wood = rgb(150, 86, 40)
    s.add(ball(at, (0.13, 0.14, 0.10)), wood)
    s.add(capsule(at + v3(0, 0.08, 0.01), at + v3(0.06, 0.92, 0.0), 0.030, 0.022, sides=10), wood)
    s.add(disc(at + v3(0, 0, 0.102), 0.085, 0.092), rgb(230, 190, 120))
    for dx in (-0.018, 0.0, 0.018):
        s.add(tube([at + v3(dx, -0.07, 0.115), at + v3(0.06 + dx * 0.5, 0.90, 0.035)], 0.003, sides=4), WHITE, cast.FLAT)
    return s


def plates(at, n: int = 7) -> Soup:
    """copper plates written with songs"""
    s = Soup()
    x, y, z = at
    for i in range(n):
        yaw = ry(0.09 * math.sin(i * 2.4))
        yy = y + i * 0.055
        s.add(box((x, yy, z), (0.78, 0.035, 0.30), yaw), COPPER)
        for k in (-1, 0, 1):
            s.add(box((x, yy, z + 0.155 + 0.002), (0.62, 0.004, 0.004), yaw), rgb(96, 44, 24), cast.FLAT)
    top = y + n * 0.055
    s.add(box((x, top, z), (0.80, 0.02, 0.32)), COPPER)
    for row in range(5):
        for i in range(14):
            s.add(box((x - 0.33 + i * 0.05, top + 0.012, z - 0.10 + row * 0.05), (0.030, 0.004, 0.010)), rgb(96, 44, 24), cast.FLAT)
    s.add(torus((x - 0.30, top - n * 0.0275, z), 0.065, 0.014, rx(math.pi / 2), n=20, k=6), rgb(160, 90, 50))
    return s


def gopuram(x: float = 0.0, z: float = 0.0, k: float = 1.0) -> Soup:
    """a tiered temple tower with its row of golden pots"""
    s = Soup()
    y, wide = 0.0, 3.0 * k
    s.add(box((x, 0.55 * k, z), (3.3 * k, 1.1 * k, 1.3 * k)), rgb(226, 196, 150))
    s.add(box((x, 0.42 * k, z + 0.66 * k), (0.75 * k, 0.84 * k, 0.05)), rgb(90, 46, 34), cast.FLAT)
    y = 1.1 * k
    for tier in range(5):
        high = (0.52 - tier * 0.045) * k
        wide = (2.9 - tier * 0.43) * k
        s.add(box((x, y + high / 2, z), (wide, high, wide * 0.36)), rgb(240, 224, 190) if tier % 2 else rgb(230, 206, 160))
        s.add(box((x, y + high, z), (wide * 1.09, 0.07 * k, wide * 0.42)), GOLD)
        n = 7 - tier
        for i in range(n):
            px = x + (i - (n - 1) / 2) * wide * 0.82 / max(n - 1, 1)
            s.add(box((px, y + high * 0.45, z + wide * 0.19), (0.12 * k, high * 0.55, 0.04)), rgb(150, 70, 50), cast.FLAT)
        y += high
    s.add(lathe([(0.0, 0.0), (0.52 * k, 0.0), (0.45 * k, 0.28 * k), (0.0, 0.42 * k)], (x, y, z), sides=24, scale=(1.5, 1, 0.7), smooth=True), GOLD)
    for i in range(7):
        px = x + (i - 3) * 0.19 * k
        s.add(lathe([(0.0, 0.0), (0.04 * k, 0.02 * k), (0.06 * k, 0.09 * k), (0.02 * k, 0.14 * k), (0.035 * k, 0.18 * k), (0.0, 0.30 * k)],
                    (px, y + 0.38 * k, z), sides=14), BRIGHT)
    return s


def seven_hills(z: float = -16.0) -> Soup:
    """seven peaks, like the hoods of Adisesha"""
    s = Soup()
    for i, (x, high, far) in enumerate(((-9.6, 2.6, 1.6), (-6.4, 3.5, 0.6), (-3.2, 4.2, 0.0), (0.0, 5.0, -0.8), (3.2, 4.3, 0.0),
                                        (6.4, 3.4, 0.6), (9.6, 2.7, 1.6))):
        colour = rgb(64, 110, 86) * (0.92 + 0.05 * (i % 3))
        s.add(ball((x, -0.6, z + far - 1.2), (2.5, high, 2.2), detail=(36, 22)), colour, cast.ROCK)
    return s
