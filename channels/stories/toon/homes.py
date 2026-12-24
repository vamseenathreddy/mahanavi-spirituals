"""The places and things of the Nanna story: the house front, a village road, the loading yard, the one room
where they eat and sleep, the chappal shop and the graduation hall. Sets stand on y = 0."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import BROWN, CLOTH, FLAT, FOLIAGE, ROCK, about
from channels.stories.toon.engine import F32, Soup, ball, bead, bezier, box, capsule, frustum, lathe, place, rgb, rock, rx, ry, rz, torus, tube, v3
from channels.stories.toon.family import slipper

GROUND, BARK = 9, 2
CREAM, OXIDE, TEAK = rgb(246, 218, 156), rgb(168, 72, 48), rgb(40, 112, 128)
STEEL, STEEL_DARK = rgb(206, 212, 222), rgb(150, 158, 170)
TILE = (rgb(198, 92, 52), rgb(178, 76, 44), rgb(214, 110, 62))
LEAF = (rgb(72, 140, 62), rgb(96, 160, 66), rgb(54, 116, 60))
WHITE = rgb(252, 250, 244)


def ground(a, b, *, xs=(-16.0, 16.0), zs=(-24.0, 8.0), y: float = 0.0, seed: int = 1, mat: int = GROUND, n: int = 96) -> Soup:
    """a flat floor with soft patches of two colours"""
    rng = np.random.default_rng(seed)
    gx, gz = np.meshgrid(np.linspace(*xs, n), np.linspace(*zs, n))
    gy = np.full(gx.shape, y) + rng.uniform(-0.006, 0.0, gx.shape)
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(F32)
    i = (np.arange(n - 1)[:, None] * n + np.arange(n - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + n, i + n + 1], -1), np.stack([i, i + n + 1, i + 1], -1)])
    k = np.clip(0.5 + np.sin(pts[:, 0] * 1.3 + 0.7) * np.sin(pts[:, 2] * 1.1) + 0.4 * np.sin(pts[:, 0] * 3.1 + pts[:, 2] * 2.3), 0, 1)
    colour = (np.asarray(a, F32) * (1 - k)[:, None] + np.asarray(b, F32) * k[:, None]).astype(F32)
    s = Soup()
    s.add((pts, None, faces), colour, mat)
    return s


def tufts(rng, spots, colour_pick=LEAF, high=(0.07, 0.17)) -> Soup:
    s = Soup()
    for n, (x, z) in enumerate(spots):
        base = v3(x, 0, z)
        blades, faces = [], []
        for b in range(6):
            lean = v3(rng.uniform(-0.09, 0.09), rng.uniform(*high), rng.uniform(-0.09, 0.09))
            side = v3(0.016, 0, rng.uniform(-0.016, 0.016))
            blades.extend([base - side, base + side, base + lean])
            faces.append((3 * b, 3 * b + 1, 3 * b + 2))
        s.add((np.array(blades, F32), None, np.array(faces)), colour_pick[n % len(colour_pick)], FOLIAGE)
    return s


def palm(x: float, z: float, h: float = 3.4, lean: float = 0.25, seed: int = 3) -> Soup:
    """a toddy palm: a ringed trunk and a crown of fans"""
    rng = np.random.default_rng(seed)
    s = Soup()
    path = bezier((x, 0, z), (x + lean * 0.2, h * 0.35, z), (x + lean * 0.7, h * 0.7, z), (x + lean, h, z), 16)
    s.add(tube(path, np.linspace(0.13, 0.08, 16), sides=10), rgb(128, 96, 70), BARK)
    for i in range(2, 15, 2):
        s.add(torus(path[i], 0.125 - 0.003 * i, 0.012, n=18, k=5), rgb(100, 72, 52))
    top = path[-1]
    for k in range(11):
        a = k * math.tau / 11 + rng.uniform(-0.2, 0.2)
        reach = rng.uniform(0.75, 1.05)
        mid = top + v3(math.cos(a) * reach * 0.55, rng.uniform(0.18, 0.42), math.sin(a) * reach * 0.55)
        end = top + v3(math.cos(a) * reach, rng.uniform(-0.35, 0.05), math.sin(a) * reach)
        s.add(tube(bezier(top, mid, mid, end, 10), 0.20 * np.sin(np.linspace(0.12, math.pi - 0.05, 10)) + 0.004, sides=8,
                   flat_axis=(0, 1, 0), flat=0.10), LEAF[k % 3], FOLIAGE)
    for k in range(4):
        a = k * math.tau / 4 + 0.4
        s.add(ball(top + v3(math.cos(a) * 0.12, -0.14, math.sin(a) * 0.12), 0.085), rgb(92, 70, 40))
    return s


def bush(x, z, size, seed=5) -> Soup:
    rng = np.random.default_rng(seed)
    s = Soup()
    group = None
    for _ in range(16):
        off = v3(rng.uniform(-1, 1) * size, rng.uniform(0.0, 0.9) * size, rng.uniform(-0.7, 0.7) * size)
        group = s.add(ball(v3(x, size * 0.35, z) + off, size * rng.uniform(0.35, 0.55), detail=(12, 8)), LEAF[int(rng.integers(3))],
                      FOLIAGE, oid=group)
    return s


def hills(z: float = -30.0, seed: int = 8, colour=(120, 150, 130)) -> Soup:
    rng = np.random.default_rng(seed)
    s = Soup()
    for i in range(9):
        x = -28 + i * 7 + rng.uniform(-2, 2)
        r = v3(rng.uniform(4.5, 7), rng.uniform(1.8, 3.6), 3)
        s.add(ball((x, -0.5, z - rng.uniform(0, 4)), r, detail=(28, 14)), rgb(*colour) * rng.uniform(0.9, 1.08), ROCK)
    return s


def muggu(at, size: float = 1.0) -> Soup:
    """a rice-flour rangoli on the ground"""
    s = Soup()
    at = np.asarray(at, F32) + v3(0, 0.008, 0)
    ink = rgb(252, 250, 240)
    for r, k in ((0.46, 0.008), (0.30, 0.006), (0.10, 0.006)):
        s.add(torus(at, r * size, k * size, n=80, k=4), ink, FLAT)
    for i in range(8):
        a = i * math.tau / 8
        tip = at + v3(math.cos(a) * 0.44 * size, 0, math.sin(a) * 0.44 * size)
        for side in (-1, 1):
            mid = at + v3(math.cos(a + side * 0.38) * 0.36 * size, 0, math.sin(a + side * 0.38) * 0.36 * size)
            s.add(tube(bezier(at + v3(math.cos(a) * 0.11 * size, 0, math.sin(a) * 0.11 * size), mid, mid, tip, 12), 0.0055 * size, sides=4),
                  ink, FLAT)
        s.add(ball(at + v3(math.cos(a + math.pi / 8) * 0.38 * size, 0.002, math.sin(a + math.pi / 8) * 0.38 * size),
                   (0.024 * size, 0.004, 0.024 * size), detail=(10, 6)), (rgb(226, 40, 60), rgb(250, 186, 40))[i % 2], FLAT)
    return s


def tulsi(at) -> Soup:
    s = Soup()
    x, _, z = at
    s.add(box((x, 0.070, z), (0.40, 0.14, 0.40)), OXIDE)
    s.add(box((x, 0.355, z), (0.30, 0.44, 0.30)), rgb(246, 188, 46))
    for y in (0.17, 0.54):
        s.add(box((x, y, z), (0.335, 0.045, 0.335)), OXIDE)
    s.add(box((x, 0.610, z), (0.40, 0.09, 0.40)), rgb(246, 188, 46))
    s.add(box((x, 0.34, z + 0.152), (0.12, 0.15, 0.012)), rgb(96, 40, 30), FLAT)
    s.add(ball((x, 0.335, z + 0.166), (0.018, 0.028, 0.008)), rgb(255, 196, 70), FLAT)
    for dx in (-0.075, 0.075):
        s.add(bead(v3(x + dx, 0.51, z + 0.155), 0.022), rgb(226, 40, 50))
    rng = np.random.default_rng(14)
    stem = s.add(capsule((x, 0.65, z), (x, 0.82, z), 0.012, 0.008), BROWN)
    group = None
    for _ in range(70):
        a, r = rng.uniform(0, math.tau), rng.uniform(0.0, 0.15)
        p = v3(x + math.cos(a) * r, 0.73 + rng.uniform(0, 0.20) * (1 - r * 3), z + math.sin(a) * r)
        group = s.add(ball(p, (0.034, 0.018, 0.026), ry(a) @ rz(rng.uniform(-0.6, 0.6)), detail=(8, 6)), LEAF[int(rng.integers(3))],
                      FOLIAGE, oid=group)
    del stem
    return s


def house(*, lit: bool = False) -> Soup:
    """the front of a small village house: door, two windows, tiled roof and the raised step (arugu).
    lit: a lamp is burning inside"""
    s = Soup()
    z = -1.40
    inside = rgb(255, 190, 100) if lit else rgb(86, 56, 42)
    for x0, x1 in ((-2.45, -0.56), (0.56, 2.45)):
        s.add(box(((x0 + x1) / 2, 1.18, z - 0.08), (x1 - x0, 2.36, 0.16)), CREAM, 5)
    s.add(box((0, 2.18, z - 0.08), (1.14, 0.36, 0.16)), CREAM, 5)
    for x in (-1.51, 1.51):
        s.add(box((x, 0.29, z + 0.012), (1.90, 0.58, 0.03)), OXIDE, 5)
    s.add(box((0, 1.0, z - 0.30), (1.12, 2.02, 0.04)), inside, FLAT if lit else 0)
    if lit:  # a warm room behind the door
        s.add(box((0.26, 1.30, z - 0.27), (0.30, 0.36, 0.02)), rgb(196, 110, 60), FLAT)
        s.add(box((0.26, 1.30, z - 0.255), (0.22, 0.27, 0.02)), rgb(250, 214, 150), FLAT)
    for x in (-0.585, 0.585):
        s.add(box((x, 1.01, z + 0.02), (0.09, 2.02, 0.12)), TEAK, BARK)
    s.add(box((0, 2.045, z + 0.02), (1.30, 0.09, 0.12)), TEAK, BARK)
    for sx in (-1, 1):  # the two leaves stand open
        leaf = Soup()
        leaf.add(box((0, 0, 0), (0.46, 1.94, 0.05)), TEAK * 1.12, BARK)
        for y in (-0.55, 0.05, 0.62):
            leaf.add(box((0, y, 0.030), (0.32, 0.40, 0.012)), TEAK * 0.92, BARK)
        leaf.add(bead(v3(-sx * 0.17, 0.0, 0.05), 0.026), rgb(240, 190, 70))
        s.extend(leaf.moved(place((sx * 0.70, 0.99, z - 0.14), sx * -1.20)))
    s.add(tube(bezier((-0.54, 2.02, z + 0.08), (-0.2, 1.80, z + 0.09), (0.2, 1.80, z + 0.09), (0.54, 2.02, z + 0.08), 24), 0.012, sides=6),
          rgb(60, 130, 60))
    for i, u in enumerate(np.linspace(0.04, 0.96, 13)):  # a mango-leaf toran
        x = -0.54 + 1.08 * u
        y = 2.02 - 0.66 * u * (1 - u)
        s.add(ball((x, y - 0.070, z + 0.09), (0.028, 0.072, 0.008), rz(0.15 * math.sin(i * 2.1))), LEAF[i % 2], FOLIAGE)
        if i % 3 == 1:
            s.add(bead(v3(x, y - 0.012, z + 0.10), 0.030), rgb(250, 170, 30))
    for x in (-1.55, 1.55):
        s.add(box((x, 1.36, z + 0.005), (0.62, 0.66, 0.02)), rgb(255, 196, 108) if lit else rgb(64, 48, 40), FLAT if lit else 0)
        for dx, dy, w, h in ((0, 0.36, 0.76, 0.08), (0, -0.36, 0.76, 0.08), (-0.34, 0, 0.08, 0.66), (0.34, 0, 0.08, 0.66)):
            s.add(box((x + dx, 1.36 + dy, z + 0.04), (w, h, 0.09)), TEAK, BARK)
        for dx in (-0.13, 0.0, 0.13):
            s.add(frustum((x + dx, 1.03, z + 0.05), (x + dx, 1.69, z + 0.05), 0.012, 0.012, sides=8), rgb(52, 46, 48))
    # the tiled roof, sloping towards us
    slope = rx(0.42)
    centre = v3(0, 2.50, z + 0.02)
    s.add(box(centre, (5.20, 0.07, 0.86), slope), TILE[1])
    for i, x in enumerate(np.linspace(-2.54, 2.54, 27)):
        a = centre + slope @ v3(x, 0.050, -0.42)
        b = centre + slope @ v3(x, 0.050, 0.45)
        s.add(tube([a, (a + b) / 2, b], 0.062, sides=8), TILE[i % 3])
    s.add(box((0, 2.30, z + 0.30), (5.22, 0.07, 0.07)), TEAK * 0.8, BARK)
    s.add(tube([v3(-2.6, 2.70, z - 0.36), v3(0, 2.71, z - 0.36), v3(2.6, 2.70, z - 0.36)], 0.085, sides=10), TILE[0])
    # the raised step
    s.add(box((0, 0.180, -1.05), (3.05, 0.36, 0.54)), OXIDE, 5)
    s.add(box((0, 0.345, -0.778), (3.06, 0.030, 0.012)), WHITE, FLAT)
    s.add(box((0, 0.075, -0.70), (1.25, 0.15, 0.22)), OXIDE * 0.92, 5)
    s.add(box((0, 0.141, -0.588), (1.26, 0.020, 0.010)), WHITE, FLAT)
    return s


def home_set(*, lit: bool = False) -> Soup:
    rng = np.random.default_rng(21)
    s = Soup()
    s.extend(ground(rgb(198, 160, 118), rgb(180, 140, 100), seed=2))
    s.extend(house(lit=lit))
    s.extend(tulsi((1.62, 0, -0.48)))
    s.extend(muggu((0.0, 0, -0.10), 0.95))
    s.extend(palm(-3.3, -2.4, 3.6, 0.35, seed=3))
    s.extend(palm(3.6, -3.4, 4.1, -0.30, seed=4))
    for x, z, k in ((-2.85, -1.15, 0.30), (2.75, -1.30, 0.26), (-3.6, -0.6, 0.22)):
        s.extend(bush(x, z, k, seed=int(abs(x) * 10)))
    spots = [(rng.uniform(-5, 5), rng.uniform(-1.3, 2.6)) for _ in range(90)]
    s.extend(tufts(rng, [(x, z) for x, z in spots if not (-1.9 < x < -0.2 and z < 0.7)], high=(0.04, 0.10)))
    for _ in range(26):
        x, zz = rng.uniform(-4, 4), rng.uniform(-0.9, 2.4)
        if abs(x) < 1.4:
            continue
        r = rng.uniform(0.025, 0.07)
        s.add(rock((x, r * 0.5, zz), (r, r * 0.7, r), rng), rgb(160, 140, 122), ROCK)
    return s


def road_set(*, seed: int = 31) -> Soup:
    rng = np.random.default_rng(seed)
    s = Soup()
    s.extend(ground(rgb(150, 160, 86), rgb(174, 150, 92), seed=seed))
    s.add(box((0, 0.002, 0.10), (34.0, 0.008, 1.70)), rgb(186, 148, 108), GROUND)
    for dz in (-0.34, 0.44):
        s.add(box((0, 0.008, 0.10 + dz), (34.0, 0.004, 0.20)), rgb(166, 128, 92), GROUND)
    spots = []
    for _ in range(420):
        x, z = rng.uniform(-9, 9), rng.uniform(-9, 2.6)
        if -0.85 < z < 1.05:
            continue
        spots.append((x, z))
    s.extend(tufts(rng, spots))
    for i, (x, z, h, lean) in enumerate(((-3.2, -3.0, 3.7, 0.3), (2.7, -4.2, 4.3, -0.35), (-6.5, -7.5, 4.0, 0.2), (5.8, -8.5, 3.8, 0.25),
                                        (0.9, -11.0, 4.4, -0.2), (-10.5, -13.0, 4.2, 0.3), (9.5, -14.0, 3.9, -0.25))):
        s.extend(palm(x, z, h, lean, seed=10 + i))
    for x, z, k in ((-2.3, -2.2, 0.36), (3.5, -2.6, 0.42), (-4.8, -4.0, 0.55), (1.6, -5.4, 0.45), (7.0, -5.0, 0.6)):
        s.extend(bush(x, z, k, seed=int(abs(x * 7))))
    for x, z in ((-7.5, -16.0), (-3.6, -18.5), (6.2, -17.0)):  # houses far away
        s.add(box((x, 0.7, z), (2.2, 1.4, 1.4)), CREAM * 0.96, 5)
        s.add(box((x, 1.62, z + 0.30), (2.6, 0.12, 1.1), rx(0.45)), TILE[1])
        s.add(box((x, 1.62, z - 0.30), (2.6, 0.12, 1.1), rx(-0.45)), TILE[0])
        s.add(box((x - 0.4, 0.45, z + 0.71), (0.45, 0.9, 0.02)), rgb(92, 60, 44))
    for x in (-5.0, -2.5, 4.4):  # fence posts
        s.add(capsule((x, 0, -1.35), (x, 0.55, -1.35), 0.040, 0.034), BROWN, BARK)
    s.add(tube([v3(-5.0, 0.42, -1.35), v3(-3.75, 0.38, -1.35), v3(-2.5, 0.42, -1.35)], 0.010, sides=5), rgb(110, 90, 70))
    s.extend(hills(-30.0, seed=8))
    return s


def sack(at, yaw: float = 0.0, size: float = 1.0, tint: float = 1.0) -> Soup:
    """a full gunny sack with its mouth tied"""
    s = Soup()
    jute = rgb(190, 152, 100) * tint
    oid = s.add(ball((0, 0, 0), (0.270, 0.190, 0.210), detail=(30, 20)), jute, CLOTH)
    s.add(ball((0.015, -0.030, 0), (0.250, 0.165, 0.222), detail=(24, 16)), jute, CLOTH, oid=oid)
    s.add(frustum((0.235, 0.035, 0), (0.345, 0.095, 0), 0.072, 0.098, sides=12), jute * 0.94, CLOTH)
    s.add(torus((0.262, 0.050, 0), 0.074, 0.016, rz(-1.08), n=22, k=6), rgb(122, 86, 52))
    for dx in (-0.09, 0.03):
        s.add(torus((dx, 0, 0), 0.188 + 0.004, 0.006, rz(math.pi / 2), n=40, k=5, squash=(1, 1.10)), rgb(150, 70, 50))
    return s.moved(place(at, yaw, size))


def yard_set() -> Soup:
    rng = np.random.default_rng(41)
    s = Soup()
    s.extend(ground(rgb(204, 168, 122), rgb(188, 150, 108), seed=5))
    s.add(box((-0.3, 1.35, -3.4), (9.0, 2.7, 0.2)), rgb(214, 190, 160), 5)  # the godown wall
    s.add(box((-0.3, 0.30, -3.28), (9.02, 0.60, 0.04)), rgb(150, 100, 74), 5)
    s.add(box((1.35, 1.05, -3.28), (1.35, 2.1, 0.04)), rgb(74, 92, 110))
    for i in range(9):
        s.add(box((1.35, 0.14 + i * 0.23, -3.24), (1.35, 0.025, 0.02)), rgb(52, 66, 82))
    for i, x in enumerate(np.linspace(-4.7, 4.1, 24)):  # a tin roof edge
        s.add(box((x, 2.78, -3.05), (0.36, 0.06, 0.80), rx(0.35)), (STEEL_DARK, STEEL * 0.86)[i % 2])
    for stack_x, stack_z, rows in ((-1.75, -2.55, 4), (-0.55, -2.75, 3), (2.75, -2.55, 3)):
        for row in range(rows):
            for k in range(rows - row):
                x = stack_x + (k - (rows - row - 1) / 2) * 0.50 + rng.uniform(-0.03, 0.03)
                s.extend(sack((x, 0.165 + row * 0.30, stack_z + rng.uniform(-0.05, 0.05)), rng.uniform(-0.15, 0.15), 1.0,
                              rng.uniform(0.92, 1.06)))
    cart = Soup()  # a bullock cart without its bullocks
    cart.add(box((0, 0.55, 0), (1.30, 0.10, 0.70)), rgb(150, 100, 60), BARK)
    for dz in (-0.34, 0.34):
        cart.add(box((0, 0.66, dz), (1.30, 0.14, 0.04)), rgb(170, 116, 70), BARK)
        cart.add(torus((-0.10, 0.34, dz * 1.18), 0.33, 0.035, rx(math.pi / 2), n=40, k=8), rgb(92, 62, 42))
        for i in range(8):
            a = i * math.pi / 4
            cart.add(tube([v3(-0.10, 0.34, dz * 1.18), v3(-0.10 + math.cos(a) * 0.31, 0.34 + math.sin(a) * 0.31, dz * 1.18)], 0.016, sides=5),
                     rgb(150, 100, 60))
    cart.add(tube([v3(0.65, 0.55, 0), v3(1.35, 0.42, 0)], 0.035, sides=8), rgb(150, 100, 60))
    s.extend(cart.moved(place((-2.55, 0, -0.95), 0.55)))
    s.extend(palm(4.4, -5.0, 4.4, -0.4, seed=19))
    for _ in range(40):
        x, z = rng.uniform(-3.5, 3.5), rng.uniform(-1.8, 2.2)
        if abs(x) < 1.3 and z > -0.6:
            continue
        r = rng.uniform(0.02, 0.055)
        s.add(rock((x, r * 0.5, z), (r, r * 0.7, r), rng), rgb(166, 140, 116), ROCK)
    return s


def steel_pot(at, size=1.0) -> Soup:
    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.07, 0.008), (0.105, 0.07), (0.095, 0.13), (0.050, 0.155), (0.064, 0.19), (0.052, 0.19), (0.0, 0.185)],
                sides=22, smooth=True), STEEL)
    s.add(torus((0, 0.155, 0), 0.056, 0.006, n=22, k=5), STEEL_DARK)
    return s.moved(place(at, 0, size))


def room_set(*, night: bool = True) -> Soup:
    """the one room: a window on the night, a shelf of steel pots, the water pot, a mat on the floor"""
    s = Soup()
    s.extend(ground(rgb(164, 76, 54), rgb(154, 68, 48), xs=(-5, 5), zs=(-1.45, 5.0), seed=9, n=40))
    for x in np.arange(-3.0, 3.1, 0.62):
        s.add(box((x, 0.002, 1.5), (0.008, 0.002, 6.0)), rgb(128, 52, 38), FLAT)
    for z in np.arange(-1.2, 3.6, 0.62):
        s.add(box((0, 0.002, z), (6.4, 0.002, 0.008)), rgb(128, 52, 38), FLAT)
    wall = rgb(150, 196, 188)
    s.add(box((0, 1.75, -1.52), (7.4, 3.6, 0.1)), wall, 5)
    s.add(box((0, 0.36, -1.462), (7.4, 0.72, 0.01)), rgb(90, 140, 140), 5)
    s.add(box((0, 0.73, -1.455), (7.4, 0.035, 0.01)), rgb(236, 216, 170), FLAT)
    # the window
    wx, wy = 0.78, 1.55
    s.add(box((wx, wy, -1.462), (0.70, 0.72, 0.01)), rgb(20, 34, 82) if night else rgb(150, 200, 244), FLAT)
    if night:
        s.add(ball((wx + 0.17, wy + 0.19, -1.45), (0.085, 0.085, 0.004)), rgb(250, 244, 210), FLAT)
        s.add(ball((wx + 0.205, wy + 0.215, -1.444), (0.068, 0.068, 0.004)), rgb(20, 34, 82), FLAT)
        for dx, dy in ((-0.22, 0.22), (-0.08, 0.06), (-0.24, -0.12), (0.10, -0.20), (0.22, -0.04), (-0.02, 0.26)):
            s.add(bead(v3(wx + dx, wy + dy, -1.448), 0.009), rgb(236, 240, 255), FLAT)
    for dx, dy, w, h in ((0, 0.40, 0.88, 0.09), (0, -0.40, 0.92, 0.09), (-0.39, 0, 0.09, 0.72), (0.39, 0, 0.09, 0.72)):
        s.add(box((wx + dx, wy + dy, -1.43), (w, h, 0.09)), rgb(128, 84, 50), BARK)
    for dx in (-0.13, 0.13):
        s.add(frustum((wx + dx, wy - 0.36, -1.43), (wx + dx, wy + 0.36, -1.43), 0.013, 0.013, sides=8), rgb(60, 52, 52))
    s.add(frustum((wx - 0.36, wy, -1.43), (wx + 0.36, wy, -1.43), 0.011, 0.011, sides=8), rgb(60, 52, 52))
    # a framed picture with a flower garland, and a calendar
    fx, fy = -0.62, 1.78
    s.add(box((fx, fy, -1.452), (0.44, 0.34, 0.022)), rgb(186, 128, 52))
    s.add(box((fx, fy, -1.438), (0.36, 0.26, 0.006)), rgb(250, 232, 190), FLAT)
    s.add(ball((fx, fy - 0.015, -1.430), (0.065, 0.082, 0.004)), rgb(240, 150, 60), FLAT)
    s.add(ball((fx, fy + 0.055, -1.426), (0.038, 0.040, 0.004)), rgb(220, 90, 50), FLAT)
    for u in np.linspace(0, 1, 17):
        x = fx - 0.23 + 0.46 * u
        y = fy + 0.17 - 0.70 * u * (1 - u)
        s.add(bead(v3(x, y, -1.42), 0.024), (rgb(252, 170, 30), rgb(250, 222, 60))[int(u * 16) % 2])
    s.add(box((-1.45, 1.72, -1.455), (0.28, 0.40, 0.012)), WHITE * 0.97, FLAT)
    s.add(box((-1.45, 1.87, -1.447), (0.28, 0.09, 0.012)), rgb(214, 60, 50), FLAT)
    for row in range(4):
        for col in range(5):
            s.add(box((-1.55 + col * 0.05, 1.76 - row * 0.05, -1.446), (0.022, 0.018, 0.004)), rgb(90, 90, 110), FLAT)
    # shelf and steel
    s.add(box((-1.12, 1.16, -1.36), (0.92, 0.045, 0.22)), rgb(150, 100, 60), BARK)
    for x, k in ((-1.40, 0.95), (-1.15, 0.78), (-0.92, 0.62), (-0.74, 0.55)):
        s.extend(steel_pot((x, 1.182, -1.36), k))
    # the water pot on its stand
    s.add(torus((-1.36, 0.16, -1.08), 0.13, 0.022, n=30, k=6), rgb(128, 84, 50))
    for i in range(3):
        a = i * math.tau / 3
        s.add(capsule((-1.36 + math.cos(a) * 0.14, 0, -1.08 + math.sin(a) * 0.14), (-1.36 + math.cos(a) * 0.12, 0.16, -1.08 + math.sin(a) * 0.12),
                      0.018), rgb(128, 84, 50))
    s.add(lathe([(0.0, 0.12), (0.12, 0.15), (0.19, 0.26), (0.17, 0.37), (0.075, 0.43), (0.095, 0.48), (0.078, 0.48), (0.0, 0.47)],
                (-1.36, 0, -1.08), sides=26, smooth=True), rgb(188, 96, 58), 5)
    s.add(lathe([(0.0, 0.48), (0.098, 0.485), (0.09, 0.51), (0.0, 0.53)], (-1.36, 0, -1.08), sides=22, smooth=True), STEEL)
    # the mat, woven in stripes
    s.add(box((0.0, 0.008, -0.05), (2.10, 0.014, 1.20)), rgb(214, 176, 104), CLOTH)
    for i, z in enumerate(np.linspace(-0.56, 0.46, 9)):
        s.add(box((0.0, 0.0165, z), (2.10, 0.002, 0.030)), (rgb(176, 58, 48), rgb(52, 110, 90))[i % 2], FLAT)
    return s


def plate(at, food: float = 1.0) -> Soup:
    """a steel plate; food 1 is a full serving of rice with sambar, 0 is empty"""
    s = Soup()
    s.add(lathe([(0.0, 0.006), (0.140, 0.008), (0.168, 0.026), (0.178, 0.030), (0.170, 0.034), (0.138, 0.016), (0.0, 0.014)], sides=34),
          STEEL)
    if food > 0.05:
        s.add(ball((-0.022, 0.024, -0.012), (0.090 * food**0.4, 0.052 * food, 0.078 * food**0.4), detail=(22, 14)), WHITE, 5)
        s.add(ball((0.040, 0.022, 0.028), (0.062 * food**0.4, 0.014, 0.056 * food**0.4), detail=(18, 8)), rgb(222, 124, 36))
        s.add(ball((-0.070, 0.022, 0.066), (0.026, 0.014, 0.024)), rgb(190, 40, 28))
        s.add(ball((0.080, 0.022, -0.050), (0.030, 0.016, 0.028)), rgb(84, 140, 52))
    return s.moved(place(at))


def tumbler(at, tip: float = 0.0) -> Soup:
    s = Soup()
    s.add(lathe([(0.0, -0.045), (0.030, -0.045), (0.038, 0.035), (0.044, 0.050), (0.036, 0.048), (0.030, 0.035), (0.0, 0.034)], sides=20), STEEL)
    return s.moved(place(at, 0, 1.0, pitch=tip))


def lantern(at, t: float = 0.0, lit: float = 1.0) -> Soup:
    s = Soup()
    metal = rgb(48, 112, 96)
    s.add(lathe([(0.0, 0.0), (0.095, 0.004), (0.098, 0.050), (0.062, 0.080), (0.048, 0.095)], sides=22), metal)
    s.add(lathe([(0.044, 0.095), (0.066, 0.135), (0.062, 0.185), (0.040, 0.225)], sides=22, smooth=True),
          rgb(255, 232, 170) if lit else rgb(180, 196, 200), FLAT)
    s.add(lathe([(0.048, 0.222), (0.062, 0.238), (0.030, 0.262), (0.040, 0.278), (0.0, 0.292)], sides=18), metal)
    s.add(torus((0, 0.215, 0), 0.098, 0.0052, rx(math.pi / 2), arc=math.pi, start=math.pi, n=30, k=5), metal * 0.8)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.094, 0.05, 0), v3(sx * 0.098, 0.215, 0)], 0.0075, sides=6), metal)
    if lit:
        flick = 1 + 0.10 * math.sin(t * 13) + 0.06 * math.sin(t * 29)
        s.add(ball((0, 0.135 + 0.012 * flick, 0.052), (0.014, 0.030 * flick, 0.010)), rgb(255, 160, 34), FLAT)
        s.add(ball((0, 0.128, 0.060), (0.007, 0.014, 0.006)), rgb(255, 250, 210), FLAT)
    return s.moved(place(at))


def tin_box(at) -> Soup:
    """the savings tin, a slot in its lid"""
    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.092, 0.002), (0.092, 0.150), (0.098, 0.152), (0.098, 0.168), (0.080, 0.176), (0.0, 0.178)], sides=30),
          rgb(48, 92, 176))
    for y in (0.012, 0.135):
        s.add(torus((0, y, 0), 0.093, 0.008, n=36, k=5), rgb(246, 190, 52))
    s.add(box((0, 0.180, 0), (0.070, 0.004, 0.014)), rgb(20, 16, 20), FLAT)
    s.add(ball((0, 0.075, 0.092), (0.036, 0.036, 0.004)), rgb(246, 190, 52), FLAT)
    return s.moved(place(at))


def coin(at, spin: float = 0.0, tilt: float = 0.0) -> Soup:
    s = Soup()
    s.add(lathe([(0.0, -0.004), (0.030, -0.004), (0.032, 0.0), (0.030, 0.004), (0.0, 0.004)], sides=18), rgb(246, 196, 66))
    s.add(torus((0, 0.004, 0), 0.020, 0.0022, n=18, k=4), rgb(196, 140, 40), FLAT)
    return s.moved(place(at, spin, 1.0, pitch=tilt))


def book(at, yaw: float = 0.0) -> Soup:
    s = Soup()
    for sx in (-1, 1):
        s.add(box((sx * 0.080, 0.008 + 0.004, 0), (0.158, 0.008, 0.215), rz(sx * 0.10)), rgb(186, 50, 46))
        s.add(box((sx * 0.076, 0.022, 0), (0.146, 0.016, 0.200), rz(sx * 0.10)), WHITE)
        for k in range(5):
            s.add(box((sx * 0.078, 0.032 + 0.006, -0.066 + k * 0.032), (0.100, 0.0015, 0.006), rz(sx * 0.10)), rgb(90, 96, 130), FLAT)
    return s.moved(place(at, yaw))


def bicycle(spin: float = 0.0, pedal: float = 0.0) -> Soup:
    """the old cycle, front wheel towards +z; its saddle is at (0, 0.80, -0.20)"""
    s = Soup()
    frame, tyre, rim = rgb(38, 62, 72), rgb(30, 28, 32), STEEL
    for z in (-0.56, 0.56):
        hub = v3(0, 0.31, z)
        s.add(torus(hub, 0.292, 0.028, rz(math.pi / 2), n=60, k=8), tyre)
        s.add(torus(hub, 0.256, 0.012, rz(math.pi / 2), n=60, k=6), rim)
        for i in range(12):
            a = spin + i * math.tau / 12
            s.add(tube([hub, hub + v3(0, math.sin(a) * 0.252, math.cos(a) * 0.252)], 0.0038, sides=4), rim * 0.92, FLAT)
        s.add(bead(hub, 0.036), STEEL_DARK)
        s.add(torus(hub, 0.335, 0.016, rz(math.pi / 2), arc=2.0, start=math.pi + 0.55, n=26, k=6), frame)  # mudguard
    crank, seat_top, head = v3(0, 0.33, 0.04), v3(0, 0.74, -0.19), v3(0, 0.74, 0.40)
    for a, b in ((crank, seat_top), (crank, head - v3(0, 0.10, 0.0)), (seat_top, head), (crank, (0, 0.31, -0.56)),
                 (seat_top, (0, 0.31, -0.56)), (head - v3(0, 0.10, 0), (0, 0.31, 0.56)), (head - v3(0, 0.10, 0), head + v3(0, 0.13, -0.035))):
        s.add(capsule(a, b, 0.022, 0.022, sides=8), frame)
    s.add(capsule(seat_top, seat_top + v3(0, 0.055, -0.008), 0.016), STEEL_DARK)
    s.add(ball((0, 0.805, -0.215), (0.058, 0.026, 0.125)), rgb(64, 40, 30))
    bar = head + v3(0, 0.15, -0.038)
    for sx in (-1, 1):
        s.add(tube(bezier(bar, bar + v3(sx * 0.14, 0.035, 0.02), bar + v3(sx * 0.20, 0.03, 0.04), bar + v3(sx * 0.215, 0.015, -0.05), 10),
                   0.016, sides=8), rim)
        s.add(capsule(bar + v3(sx * 0.215, 0.015, -0.035), bar + v3(sx * 0.212, 0.012, -0.11), 0.021, sides=8), rgb(52, 36, 30))
        a = pedal + (0 if sx > 0 else math.pi)
        tip = crank + v3(sx * 0.090, 0.135 * math.sin(a), 0.135 * math.cos(a))
        s.add(tube([crank + v3(sx * 0.045, 0, 0), crank + v3(sx * 0.075, 0, 0), tip], 0.012, sides=6), STEEL_DARK)
        s.add(box(tip + v3(sx * 0.030, -0.012, 0), (0.080, 0.022, 0.055)), rgb(40, 36, 40))
    s.add(torus(crank, 0.075, 0.010, rz(math.pi / 2), n=30, k=6), STEEL_DARK)
    s.add(ball(bar + v3(-0.10, 0.030, 0.02), 0.026), rgb(232, 236, 244))  # the bell
    s.add(box((0, 0.66, -0.60), (0.16, 0.018, 0.30)), STEEL_DARK)  # carrier
    s.add(tube([v3(0, 0.66, -0.71), v3(0, 0.31, -0.56)], 0.011, sides=6), STEEL_DARK)
    for k, y in enumerate((0.700, 0.772)):  # his lunch, in a tiffin box hung by the bar
        s.add(lathe([(0.0, y - 0.033), (0.062, y - 0.033), (0.064, y + 0.033), (0.0, y + 0.036)], (0.165, 0, 0.385), sides=22), STEEL)
        del k
    s.add(torus((0.165, 0.815, 0.385), 0.055, 0.006, rx(math.pi / 2), arc=math.pi, start=math.pi, n=24, k=5), STEEL_DARK)
    s.add(tube([v3(0.165, 0.87, 0.385), v3(0.15, 0.905, 0.37)], 0.005, sides=5), STEEL_DARK)
    return s


def umbrella(handle, top, radius: float = 0.64) -> Soup:
    """the old black umbrella, from the hand at handle to the tip above top"""
    s = Soup()
    handle, top = np.asarray(handle, F32), np.asarray(top, F32)
    s.add(tube([handle + v3(0.035, -0.090, 0), handle + v3(0.040, -0.135, 0), handle + v3(0.0, -0.150, 0), handle + v3(-0.0, -0.09, 0),
                handle, top + v3(0, 0.045, 0)], 0.014, sides=8), rgb(120, 82, 48))
    cloth = rgb(34, 34, 50)
    s.add(lathe([(radius, -0.175), (radius * 0.82, -0.075), (radius * 0.50, -0.012), (0.0, 0.028)], top, sides=10), cloth, CLOTH)
    for i in range(10):
        a = i * math.tau / 10
        d = v3(math.cos(a), 0, math.sin(a))
        s.add(tube([top + v3(0, 0.032, 0), top + d * radius * 0.50 + v3(0, -0.008, 0), top + d * radius * 0.82 + v3(0, -0.071, 0),
                    top + d * radius * 1.015 + v3(0, -0.176, 0)], 0.0065, sides=5), rgb(132, 138, 166), FLAT)
    s.add(capsule(top + v3(0, 0.02, 0), top + v3(0, 0.085, 0), 0.012, 0.006), rgb(120, 82, 48))
    return s


def shop_set() -> Soup:
    """the chappal shop on the market street"""
    rng = np.random.default_rng(51)
    s = Soup()
    s.extend(ground(rgb(176, 156, 134), rgb(160, 142, 122), seed=12, xs=(-7, 7), zs=(-4, 6), n=50))
    s.add(box((0, 1.40, -1.62), (4.6, 2.8, 0.12)), rgb(120, 168, 158), 5)
    for y in (0.62, 1.02, 1.42, 1.82):
        s.add(box((0.0, y - 0.035, -1.40), (2.9, 0.045, 0.34)), rgb(150, 100, 60), BARK)
        for i, x in enumerate(np.linspace(-1.22, 1.22, 7)):
            if y > 1.6 and i % 2:
                s.add(box((x, y + 0.06, -1.42), (0.26, 0.135, 0.22)), (rgb(226, 90, 60), rgb(60, 120, 190), rgb(240, 180, 60))[i % 3])
                continue
            for dx in (-0.070, 0.070):
                pair = slipper((0, 0, 0), new=True) if (i + int(y * 10)) % 3 else slipper((0, 0, 0), new=False)
                tint = (rgb(150, 92, 52), rgb(64, 84, 150), rgb(170, 50, 60), rgb(56, 120, 84))[(i + int(y * 5)) % 4]
                pair.items = [(p, n, np.broadcast_to(tint, c.shape).astype(F32) if k < 2 else c, ii, m)
                              for k, (p, n, c, ii, m) in enumerate(pair.items)]
                s.extend(pair.moved(place((x + dx, y + 0.075, -1.36), 0, 0.95, pitch=1.05)))
    for x in (-1.56, 1.56):
        s.add(box((x, 1.15, -1.22), (0.09, 2.3, 0.09)), rgb(128, 84, 50), BARK)
    for i, x in enumerate(np.linspace(-1.80, 1.80, 19)):  # a striped awning
        cloth = (rgb(206, 48, 44), rgb(248, 238, 220))[i % 2]
        s.add(box((x, 2.26, -1.06), (0.19, 0.035, 0.72), rx(0.40)), cloth, CLOTH)
        s.add(ball((x, 2.06, -0.725), (0.095, 0.075, 0.016)), cloth, CLOTH)
    s.add(box((-1.02, 0.30, -0.84), (0.96, 0.60, 0.40)), rgb(150, 100, 60), BARK)  # counter, at the side
    s.add(box((-1.02, 0.62, -0.84), (1.02, 0.05, 0.46)), rgb(176, 122, 74), BARK)
    for x, c in ((-1.30, rgb(150, 92, 52)), (-1.02, rgb(64, 84, 150)), (-0.74, rgb(170, 50, 60))):
        pair = Soup()
        for dx in (-0.062, 0.062):
            pair.extend(slipper((dx, 0, 0), new=True))
        pair.items = [(p, n, np.broadcast_to(c, col.shape).astype(F32) if k % 5 < 2 else col, ii, m)
                      for k, (p, n, col, ii, m) in enumerate(pair.items)]
        s.extend(pair.moved(place((x, 0.645, -0.82), 0.1, 0.9)))
    for _ in range(30):
        x, z = rng.uniform(-3, 3), rng.uniform(-0.2, 2.2)
        r = rng.uniform(0.012, 0.03)
        s.add(rock((x, r * 0.4, z), (r, r * 0.6, r), rng), rgb(140, 122, 108), ROCK)
    return s


def person_far(at, shirt, skin, hair, t: float, clap: float = 0.0, seated: bool = True) -> Soup:
    """someone in the audience: a head, shoulders and clapping hands"""
    s = Soup()
    at = np.asarray(at, F32)
    y = 0.46 if seated else 0.80
    s.add(lathe([(0.16, y), (0.19, y + 0.24), (0.17, y + 0.40), (0.06, y + 0.46)], at, sides=18, scale=(1, 1, 0.66), smooth=True), shirt, CLOTH)
    head = at + v3(0, y + 0.60, 0.01)
    s.add(ball(head, (0.115, 0.130, 0.112), detail=(18, 14)), skin)
    s.add(ball(head + v3(0, 0.042, -0.030), (0.125, 0.105, 0.122), detail=(18, 14)), hair)
    for sx in (-1, 1):
        s.add(ball(head + v3(sx * 0.042, -0.002, 0.108), (0.014, 0.016, 0.008), detail=(8, 6)), rgb(34, 22, 20), FLAT)
    s.add(tube([head + v3(-0.035, -0.050, 0.100), head + v3(0, -0.064, 0.108), head + v3(0.035, -0.050, 0.100)], 0.006, sides=5),
          rgb(128, 30, 30), FLAT)
    if clap > 0:
        gap = 0.028 + 0.055 * abs(math.sin(t * 11 + at[0] * 5))
        for sx in (-1, 1):
            hand_at = head + v3(sx * gap, -0.30, 0.200)
            s.add(capsule(at + v3(sx * 0.17, y + 0.33, 0.02), hand_at, 0.036, 0.022, sides=8), shirt, CLOTH)
            s.add(ball(hand_at, (0.020, 0.044, 0.030), detail=(10, 8)), skin)
    if seated:
        s.add(box(at + v3(0, 0.22, -0.05), (0.38, 0.44, 0.34)), rgb(96, 70, 52), BARK)
    return s


def audience(t: float, clap: float = 1.0) -> Soup:
    rng = np.random.default_rng(61)
    s = Soup()
    shirts = (rgb(70, 120, 190), rgb(214, 90, 70), rgb(90, 150, 90), rgb(232, 182, 64), rgb(150, 100, 170), rgb(236, 232, 224))
    for row, z in enumerate((-1.05, -1.75, -2.45)):
        for i, x in enumerate(np.linspace(-2.0, 2.0, 7)):
            if row == 0 and abs(x + 0.02) < 0.62:
                continue
            s.extend(person_far((x + rng.uniform(-0.08, 0.08) + 0.18 * (row % 2), 0, z), shirts[(i + row * 2) % 6],
                                (rgb(212, 150, 106), rgb(188, 128, 90), rgb(232, 176, 130))[(i + row) % 3],
                                rgb(36, 24, 22) if (i + row) % 4 else rgb(168, 164, 160), t + i * 0.37 + row, clap))
    return s


def hall_set() -> Soup:
    s = Soup()
    s.extend(ground(rgb(176, 130, 92), rgb(164, 120, 84), seed=15, xs=(-6, 6), zs=(-6, 5), n=40))
    s.add(box((0, 1.7, -4.3), (9.0, 3.6, 0.2)), rgb(236, 214, 168), 5)
    s.add(box((0, 2.55, -4.15), (3.6, 0.52, 0.05)), rgb(32, 74, 140))
    for i, x in enumerate(np.linspace(-1.55, 1.55, 11)):
        s.add(ball((x, 2.55, -4.10), (0.085, 0.085, 0.02)), (rgb(250, 190, 50), rgb(252, 250, 244))[i % 2], FLAT)
    for x in (-3.0, 3.0):
        s.add(box((x, 1.5, -4.14), (0.9, 1.5, 0.05)), rgb(150, 200, 236), FLAT)
    return s


def stage_set() -> Soup:
    """the platform and curtain where the degrees are given"""
    s = Soup()
    s.extend(ground(rgb(150, 110, 80), rgb(140, 100, 72), seed=16, xs=(-6, 6), zs=(-6, 5), n=40))
    s.add(box((0, 0.16, -0.55), (4.8, 0.32, 1.70)), rgb(186, 124, 72), BARK)
    s.add(box((0, 0.308, 0.302), (4.82, 0.03, 0.012)), rgb(246, 190, 52), FLAT)
    red = rgb(176, 30, 44)
    for i, x in enumerate(np.linspace(-2.7, 2.7, 31)):
        s.add(tube([v3(x, 0.30, -1.55 + 0.07 * (i % 2)), v3(x * 1.01, 1.75, -1.60 + 0.07 * (i % 2)), v3(x, 3.3, -1.55 + 0.07 * (i % 2))],
                   0.105, sides=10), red * (1.0 if i % 2 else 0.86), CLOTH)
    for u in np.linspace(0, 1, 41):
        x = -2.4 + 4.8 * u
        y = 2.55 - 0.42 * math.sin(u * math.pi * 3) ** 2
        s.add(ball((x, y, -1.40), 0.066, detail=(10, 8)), (rgb(250, 170, 30), rgb(252, 214, 60))[int(u * 40) % 2])
    for side in (-1, 1):
        for k, (dx, dy, c) in enumerate(((0, 0, rgb(236, 72, 100)), (0.17, 0.17, rgb(70, 140, 220)), (-0.14, 0.22, rgb(250, 190, 50)))):
            at = v3(side * 1.50 + dx, 1.55 + dy, -1.05)
            s.add(ball(at, (0.135, 0.165, 0.135)), c)
            s.add(tube([at + v3(0, -0.165, 0), v3(side * 1.50, 0.32, -1.05)], 0.0035, sides=4), rgb(230, 230, 230), FLAT)
            del k
    return s


def certificate(at, roll: float = 0.0) -> Soup:
    s = Soup()
    s.add(capsule((-0.17, 0, 0), (0.17, 0, 0), 0.034, sides=14), WHITE)
    s.add(torus((0, 0, 0), 0.037, 0.011, rz(math.pi / 2), n=22, k=6), rgb(206, 36, 40))
    for sx in (-1, 1):
        s.add(tube([v3(0, -0.02, 0.03), v3(sx * 0.035, -0.105, 0.035)], 0.010, sides=6), rgb(206, 36, 40))
    return s.moved(about((0, 0, 0), rz(roll))).moved(place(at))


def gift_box(at) -> Soup:
    s = Soup()
    s.add(box((0, 0.045, 0), (0.34, 0.09, 0.24)), rgb(214, 62, 72))
    s.add(box((0, 0.046, 0), (0.05, 0.094, 0.245)), rgb(250, 196, 60))
    s.add(box((0, 0.093, 0), (0.33, 0.006, 0.23)), rgb(250, 240, 214), FLAT)
    return s.moved(place(at))


def blanket(at, breathe: float = 0.0) -> Soup:
    """over someone lying along x, head towards -x"""
    s = Soup()
    cloth = rgb(62, 120, 170)
    oid = s.add(ball((0.04, 0.055, 0), (0.38, 0.115 + breathe, 0.175), detail=(36, 20)), cloth, CLOTH)
    s.add(ball((0.26, 0.035, 0), (0.24, 0.080, 0.16), detail=(24, 14)), cloth, CLOTH, oid=oid)
    for dx in (-0.12, 0.06, 0.24):
        s.add(torus((dx, 0.050, 0), 0.118 + breathe * 0.8 - max(0.0, dx) * 0.14, 0.007, rz(math.pi / 2), n=40, k=4, squash=(1, 1.50)),
              rgb(246, 196, 70))
    return s.moved(place(at))


def pillow(at) -> Soup:
    s = Soup()
    s.add(ball((0, 0.045, 0), (0.175, 0.062, 0.205), detail=(24, 16)), rgb(240, 226, 206), CLOTH)
    return s.moved(place(at))


def heart(at, size: float = 0.07) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    red = rgb(236, 48, 76)
    oid = s.add(ball(at + v3(-size * 0.45, size * 0.30, 0), (size * 0.62, size * 0.62, size * 0.40)), red, FLAT)
    s.add(ball(at + v3(size * 0.45, size * 0.30, 0), (size * 0.62, size * 0.62, size * 0.40)), red, FLAT, oid=oid)
    s.add(frustum(at + v3(0, size * 0.20, 0), at + v3(0, -size * 0.78, 0), size * 0.95, size * 0.04, sides=16), red, FLAT, oid=oid)
    return s
