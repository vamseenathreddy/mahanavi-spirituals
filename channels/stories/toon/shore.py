"""The sea shore where the bridge to Lanka is being built: sand, moving water, stones, palms, the far island.
The sea is towards -z; the action stands on the sand around the origin."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import BARK, FLAT, ROCK, _cloud
from channels.stories.toon.engine import (
    F32,
    Soup,
    ball,
    bead,
    bezier,
    frustum,
    lathe,
    rgb,
    rock,
    ry,
    tube,
    v3,
)

SAND_MAT = 11
SEA_LEVEL = -0.055
DAY = {"top": rgb(96, 172, 236), "low": rgb(214, 242, 252), "fog": rgb(178, 222, 244), "fog_start": 10.0, "fog_scale": 46.0,
       "fog_most": 0.80}
DUSK = {"top": rgb(120, 116, 190), "low": rgb(255, 190, 118), "fog": rgb(250, 176, 132), "fog_start": 10.0,
        "fog_scale": 40.0, "fog_most": 0.80, "sun": v3(0.66, 0.44, 0.24), "sky_light": v3(0.66, 0.56, 0.66),
        "ground_light": v3(0.58, 0.42, 0.36)}


def mix_looks(a: dict, b: dict, k: float) -> dict:
    """part of the way from one light to the other"""
    from channels.stories.toon.engine import LOOK

    return {key: np.asarray({**LOOK, **a}[key], F32) * (1 - k) + np.asarray({**LOOK, **b}[key], F32) * k
            if isinstance({**LOOK, **a}[key], np.ndarray) else {**LOOK, **a}[key] * (1 - k) + {**LOOK, **b}[key] * k
            for key in set(a) | set(b)}


def shore_z(x):
    """where the sand meets the water"""
    return -1.95 + 0.34 * np.sin(x * 0.55 + 0.8) + 0.12 * np.sin(x * 1.7)


def sand_height(x, z):
    inland = z - shore_z(x)
    dip = np.clip((0.35 - inland) / 0.9, 0, 1)
    dune = 0.16 * np.sin(x * 0.9 + 1.0) * np.sin(z * 0.8) * np.clip((np.abs(x) - 2.2) / 2, 0, 1)
    return -0.42 * dip + dune


def _sand() -> Soup:
    xs = np.concatenate([np.linspace(-30, -8, 24)[:-1], np.linspace(-8, 8, 161), np.linspace(8, 30, 24)[1:]])
    zs = np.concatenate([np.linspace(-3.4, 4, 75), np.linspace(4, 18, 30)[1:]])
    gx, gz = np.meshgrid(xs, zs)
    pts = np.stack([gx, sand_height(gx, gz), gz], -1).reshape(-1, 3).astype(F32)
    cols = len(xs)
    i = (np.arange(len(zs) - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    inland = pts[:, 2] - shore_z(pts[:, 0])
    damp = np.clip((0.75 - inland) / 0.55, 0, 1)[:, None]
    colour = (rgb(236, 196, 132) * (1 - damp) + rgb(188, 146, 98) * damp).astype(F32)
    s = Soup()
    s.add((pts, None, faces), colour, SAND_MAT)
    return s


def water(t: float) -> Soup:
    """the moving sea and the line of foam along the sand"""
    s = Soup()
    xs = np.concatenate([np.linspace(-90, -10, 30)[:-1], np.linspace(-10, 10, 101), np.linspace(10, 90, 30)[1:]])
    zs = np.concatenate([np.linspace(-140, -24, 40)[:-1], np.linspace(-24, -8, 50)[:-1], np.linspace(-8, -1.1, 56)])
    gx, gz = np.meshgrid(xs, zs)
    away = np.clip((shore_z(gx) - gz) / 2.5, 0, 1)
    wave = (np.sin(gx * 2.1 + t * 1.9) * np.sin(gz * 1.7 + t * 1.4) + 0.6 * np.sin(gx * 0.7 - gz * 1.1 + t * 1.1))
    gy = SEA_LEVEL + wave * (0.006 + 0.030 * away)
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(F32)
    cols = len(xs)
    i = (np.arange(len(zs) - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    out = np.clip((shore_z(pts[:, 0]) - pts[:, 2]) / 9.0, 0, 1)[:, None]
    colour = rgb(96, 206, 210) * (1 - out) + rgb(28, 112, 190) * out
    band = np.sin(pts[:, 2] * 3.1 + 1.3 * np.sin(pts[:, 0] * 0.9) + t * 1.6) * np.sin(pts[:, 0] * 1.7 + pts[:, 2] * 0.6 - t * 0.7)
    colour = colour + np.clip((band - 0.55) * 2.0, 0, 1)[:, None] * rgb(90, 80, 56)
    s.add((pts, None, faces), np.clip(colour, 0, 1).astype(F32), 5)

    x = np.linspace(-9, 9, 150, dtype=F32)
    for k, (back, wide, phase) in enumerate(((0.02, 0.030, 0.0), (0.34, 0.016, 2.4))):
        push = 0.09 * math.sin(t * 1.5 + phase)
        z = shore_z(x) - back + push * (1 if k == 0 else 0.6) + 0.025 * np.sin(x * 7 + t * 2)
        path = np.stack([x, np.full_like(x, SEA_LEVEL + 0.022), z], -1)
        radii = wide * (0.65 + 0.35 * np.sin(x * 4.3 + t * 2.6 + k))
        s.add(tube(path, radii, sides=8), rgb(244, 252, 255), FLAT)
    return s


def bridge_stones(n: int = 56) -> list[tuple[np.ndarray, np.ndarray]]:
    """(place, size) of each stone, nearest first; the path leans right towards the island"""
    rng = np.random.default_rng(21)
    out = []
    for i in range(n):
        step = i // 2
        z = -2.05 - step * 0.52 * (1 + step * 0.006)
        x = 0.30 + (-z - 2.0) * 0.085 + (-0.26 if i % 2 else 0.26) + rng.uniform(-0.05, 0.05)
        size = v3(0.33, 0.20, 0.33) * rng.uniform(0.9, 1.14)
        out.append((v3(x, -0.015 + rng.uniform(-0.025, 0.02), z + (0.20 if i % 2 else 0.0)), size))
    return out


def bridge(upto: int = 56) -> Soup:
    """the first stones of the bridge"""
    s = Soup()
    colours = (rgb(164, 150, 140), rgb(142, 130, 126), rgb(178, 158, 138), rgb(128, 122, 128))
    for i, (at, size) in enumerate(bridge_stones()[:upto]):
        rng = np.random.default_rng(100 + i)
        s.add(rock(at, size, rng, rough=0.16, levels=1), colours[i % 4], ROCK)
    return s


def _palm(rng, x, z, k, lean) -> Soup:
    s = Soup()
    base = v3(x, float(sand_height(np.float32(x), np.float32(z))) - 0.1, z)
    path = bezier(base, base + v3(lean * 0.06, 0.85 * k, 0), base + v3(lean * 0.24, 1.65 * k, 0),
                  base + v3(lean * 0.55, 2.35 * k, 0), 18)
    oid = s.add(tube(path, np.linspace(0.105, 0.058, 18) * k, sides=10), rgb(146, 100, 62), BARK)
    for i in range(1, 17, 2):
        s.add(ball(path[i], (0.108 * k - 0.0028 * i * k, 0.022 * k, 0.108 * k - 0.0028 * i * k), detail=(10, 6)),
              rgb(112, 74, 46), oid=oid)
    top = path[-1]
    for i in range(8):
        a = i * math.tau / 8 + rng.uniform(-0.25, 0.25)
        reach = k * rng.uniform(0.9, 1.3)
        out = v3(math.cos(a), 0, math.sin(a))
        leaf = bezier(top, top + out * reach * 0.34 + v3(0, 0.42 * k, 0), top + out * reach * 0.72 + v3(0, 0.34 * k, 0),
                      top + out * reach + v3(0, -0.22 * k * rng.uniform(0.6, 1.4), 0), 16)
        wide = 0.19 * k * np.sin(np.linspace(0.12, math.pi - 0.06, 16)) * (1 - 0.30 * (np.arange(16) % 2))
        green = (rgb(56, 140, 66), rgb(80, 160, 62), rgb(40, 120, 70))[i % 3]
        s.add(tube(leaf, wide, sides=8, flat_axis=(0, 1, 0), flat=0.16), green, 5)
        s.add(tube(leaf, 0.012 * k, sides=5), rgb(150, 170, 70), 5)
    for dx, dz in ((-0.09, 0.05), (0.09, 0.06), (0.0, -0.08)):
        s.add(ball(top + v3(dx * k, -0.08 * k, dz * k), 0.085 * k, detail=(12, 10)), rgb(120, 92, 46))
    return s


def _island() -> Soup:
    """Lanka on the horizon: a green hill with a golden city"""
    s = Soup()
    at = v3(5.2, -0.3, -62)
    hill = s.add(ball(at, (8.5, 2.1, 4.0), detail=(36, 18)), rgb(70, 130, 96), 5)
    s.add(ball(at + v3(-6.5, -0.2, 1.0), (4.5, 1.2, 2.5), detail=(24, 12)), rgb(92, 150, 104), 5, oid=hill)
    gold, dim = rgb(255, 196, 62), rgb(226, 150, 46)
    s.add(lathe([(1.0, 0.0), (1.0, 0.55)], at + v3(0, 1.75, 0.6), sides=12, scale=(3.4, 1, 1.4)), dim)
    for dx, high, wide in ((-2.6, 1.5, 0.46), (-1.4, 2.2, 0.56), (0.0, 3.3, 0.72), (1.45, 2.4, 0.56), (2.7, 1.6, 0.46)):
        base = at + v3(dx, 2.0, 0.6)
        s.add(lathe([(wide, 0.0), (wide * 0.82, high * 0.55)], base, sides=10), gold)
        s.add(lathe([(wide * 1.05, 0.0), (wide * 0.72, high * 0.16), (0.04, high * 0.55)], base + v3(0, high * 0.55, 0),
                    sides=10, smooth=True), dim)
        s.add(bead(base + v3(0, high * 1.14, 0), wide * 0.2), gold)
    return s


def _scatter() -> Soup:
    """pebbles, shells and dry tufts, away from where the action is"""
    s = Soup()
    rng = np.random.default_rng(31)
    placed = 0
    while placed < 150:
        x, z = rng.uniform(-6.5, 6.5), rng.uniform(-1.5, 9.0)
        if z < shore_z(x) + 0.25 or (abs(x) < 1.35 and -1.6 < z < 2.4):
            continue
        y = float(sand_height(np.float32(x), np.float32(z)))
        kind = placed % 6
        if kind < 3:
            size = rng.uniform(0.025, 0.09)
            s.add(rock((x, y + size * 0.3, z), (size, size * 0.6, size), rng),
                  rgb(168, 150, 136) * rng.uniform(0.85, 1.12), ROCK)
        elif kind == 3:
            colour = (rgb(255, 236, 224), rgb(246, 188, 170), rgb(255, 250, 240))[placed % 3]
            shell = s.add(ball((x, y + 0.008, z), (0.05, 0.022, 0.042), ry(rng.uniform(0, 6)), detail=(10, 6)), colour)
            s.add(ball((x, y + 0.012, z - 0.034), (0.016, 0.012, 0.012), detail=(8, 5)), colour * 0.9, oid=shell)
        else:
            oid = None
            for _ in range(6):
                lean = v3(rng.uniform(-0.11, 0.11), rng.uniform(0.10, 0.24), rng.uniform(-0.11, 0.11))
                oid = s.add(frustum((x, y, z), v3(x, y, z) + lean, 0.010, 0.002, sides=4), rgb(150, 164, 82), 7, oid=oid)
        placed += 1
    for x, z, size in ((-2.3, -1.1, 0.42), (-2.75, -0.75, 0.24), (2.55, -0.3, 0.36), (2.2, -1.75, 0.5), (-3.6, -2.3, 0.6),
                       (3.9, -2.9, 0.7)):
        s.add(rock((x, size * 0.25, z), (size, size * 0.72, size * 0.85), rng), rgb(150, 132, 124), ROCK)
    return s


def shore() -> Soup:
    """everything that does not move"""
    rng = np.random.default_rng(6)
    s = Soup()
    s.extend(_sand())
    s.extend(_island())
    s.extend(_scatter())
    for x, z, k, lean in ((-2.35, -0.55, 1.05, 1.0), (-3.3, 0.9, 1.25, 0.7), (-3.1, -1.6, 0.85, 1.2), (2.75, -0.95, 1.1, -0.9),
                          (3.7, 0.6, 1.3, -0.6), (-5.2, -0.4, 1.2, 0.8), (5.0, -1.4, 1.15, -1.0)):
        s.extend(_palm(rng, x, z, k, lean))
    for x, z, high in ((-30, -70, 3.6), (-44, -58, 5.0), (34, -66, 4.2), (48, -52, 5.5)):
        s.add(ball((x, -0.6, z), (13, high, 6), detail=(30, 16)), rgb(96, 142, 120), 5)
    for x, y, z, k in ((-10, 8.0, -34, 1.7), (9, 10.5, -40, 2.1), (-2, 14.0, -46, 1.9), (17, 7.0, -30, 1.4),
                       (-20, 11, -40, 2.0), (3, 6.4, -55, 1.8), (-30, 7, -36, 1.5), (27, 13, -48, 2.2)):
        s.extend(_cloud(rng, x, y, z, k))
    return s


# ---------------------------------------------------------------- what flies about
def splash(at, age: float, size: float = 1.0, seed: int = 2) -> Soup:
    """water thrown up from a point, age seconds after"""
    s = Soup()
    if not 0 <= age <= 0.9:
        return s
    rng = np.random.default_rng(seed)
    for _ in range(34):
        a, out, up = rng.uniform(0, math.tau), rng.uniform(0.25, 1.0), rng.uniform(1.0, 2.6)
        p = np.asarray(at, F32) + v3(math.cos(a) * out * age, up * age - 2.9 * age * age, math.sin(a) * out * age) * size
        if p[1] < SEA_LEVEL:
            continue
        r = 0.022 * size * rng.uniform(0.6, 1.5) * (1 - age * 0.7)
        s.add(ball(p, (r, r * 1.5, r), detail=(8, 6)), rgb(216, 244, 255), FLAT)
    ring = 0.10 + age * 0.55
    s.add(tube([v3(at[0] + math.cos(a) * ring * size, SEA_LEVEL + 0.02, at[2] + math.sin(a) * ring * size)
                for a in np.linspace(0, math.tau, 30)], max(0.001, 0.016 * size * (1 - age)), sides=6), rgb(236, 250, 255), FLAT)
    return s


def sand_puff(at, age: float, seed: int = 4, amount: int = 46) -> Soup:
    """grains shaken off a small body"""
    s = Soup()
    if age < 0:
        return s
    rng = np.random.default_rng(seed)
    for _ in range(amount):
        born, a, out, up = rng.uniform(0, 0.55), rng.uniform(0, math.tau), rng.uniform(0.15, 0.6), rng.uniform(0.2, 0.9)
        life = age - born
        if not 0 <= life <= 0.75:
            continue
        p = np.asarray(at, F32) + v3(math.cos(a) * out * life, up * life - 2.0 * life * life, math.sin(a) * out * life)
        s.add(bead(p, 0.010 * rng.uniform(0.7, 1.5)), rgb(250, 206, 120), FLAT)
    return s


__all__ = ["DAY", "DUSK", "SEA_LEVEL", "bridge", "bridge_stones", "mix_looks", "sand_height", "sand_puff", "shore",
           "shore_z", "splash", "water"]
