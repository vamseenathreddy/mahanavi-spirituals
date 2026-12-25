"""Cast and props for the film of Sri Krishna's family line (krishna_vamsha_film): Krishna with his flute, the blue
baby, the moon, a palanquin, a python, a many-armed king, drums, a cradle and the rest. Like cast.py, every figure
stands on y = 0, faces +z and is moved into place by the scene."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import family
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon.cast import (
    CLOTH,
    CREAM,
    FLAT,
    GOLD,
    INK,
    MAROON,
    ORANGE,
    RED,
    WHITE,
    YELLOW,
    about,
    arm,
)
from channels.stories.toon.engine import (
    F32,
    Soup,
    ball,
    bead,
    bezier,
    box,
    capsule,
    disc,
    lathe,
    rgb,
    rx,
    rz,
    torus,
    tube,
    v3,
)

BLUE_SKIN = rgb(92, 142, 214)
BAMBOO = rgb(236, 196, 96)
ROPE = rgb(214, 170, 90)
PALE = rgb(250, 246, 220)


def recolour(s: Soup, old, new, tol: float = 0.02) -> Soup:
    """every part painted `old` painted `new` instead"""
    out = Soup()
    for p, n, c, i, k in s.items:
        if len(c) and np.abs(c[0, 0] - old).max() < tol:
            c = np.broadcast_to(np.asarray(new, F32), c.shape).astype(F32)
        out.items.append((p, n, c, i, k))
    return out


def feather(s: Soup, nod: float = 0.0) -> None:
    """a peacock feather standing in the crown of a vamsha_cast person"""
    pivot, turn = v3(0, -0.16, 0), rx(nod)

    def on_head(x, y, z):
        return turn @ (v3(x, y, z) - pivot) + pivot + v3(0, 1.325, 0.018)

    stem = bezier(on_head(0.030, 0.215, 0.050), on_head(0.060, 0.320, 0.050), on_head(0.095, 0.400, 0.040),
                  on_head(0.140, 0.440, 0.030), 10)
    s.add(tube(stem, 0.008, sides=6), rgb(40, 130, 90))
    eye = stem[-1] + v3(0.008, 0.014, 0.010)
    s.add(ball(eye, (0.076, 0.100, 0.014), rz(-0.9)), rgb(36, 150, 96))
    s.add(ball(eye + v3(0, 0, 0.012), (0.050, 0.064, 0.010), rz(-0.9)), rgb(236, 190, 60), FLAT)
    s.add(ball(eye + v3(0, 0, 0.022), (0.030, 0.038, 0.008), rz(-0.9)), rgb(30, 70, 178), FLAT)


def krishna(t: float = 0.0, pose: str = "flute", *, nod: float = 0.0, closed: bool = False) -> Soup:
    """Sri Krishna standing, about 1.75 tall: yellow silk, the forest garland, the peacock feather; he plays the
    flute, blesses, or teaches with one hand raised"""
    arms = {"flute": (((0.40, 0.99, 0.15), (0.29, 1.195, 0.265)), ((0.22, 0.93, 0.24), (-0.060, 1.200, 0.290))),
            "bless": ("down", "bless"), "teach": ("hold", "raise"), "open": ("out", "out")}
    left, right = arms[pose]
    if pose == "flute":
        nod = nod or 0.06
    s = vc.person(t, left, right, skin=BLUE_SKIN, dhoti=YELLOW, sash=ORANGE, crown_k=0.66, moustache=None, garland=True, nod=nod,
                  closed=closed)
    feather(s, nod)
    if pose == "flute":
        a, b = v3(0.085, 1.228, 0.232), v3(-0.520, 1.196, 0.322)
        oid = s.add(capsule(a, b, 0.019, 0.019, sides=12), BAMBOO)
        for k in (0.42, 0.52, 0.62, 0.72):
            s.add(bead(a + (b - a) * k + v3(0, 0.006, 0.018), 0.0062), MAROON, FLAT, oid=oid)
        for k in (0.08, 0.92):
            s.add(torus(a + (b - a) * k, 0.021, 0.006, rz(math.pi / 2), n=16, k=6), RED)
        tail = a + (b - a) * 0.94
        for dx in (-0.018, 0.018):
            sway = 0.014 * math.sin(t * 3 + dx * 60)
            s.add(tube([tail, tail + v3(dx + sway, -0.10, 0.0)], 0.0055, sides=6), RED)
            s.add(bead(tail + v3(dx + sway, -0.115, 0.0), 0.016), GOLD)
        s = s.moved(about((0, 0.70, 0), rz(0.035 + 0.008 * math.sin(t * 1.3))))
    return s


def baby_krishna(t: float = 0.0) -> Soup:
    """the newborn, blue, asleep in a yellow wrap"""
    s = recolour(family.baby(t), family.SKIN_BABY, BLUE_SKIN)
    s = recolour(s, rgb(250, 232, 180), YELLOW)
    return s


def basket(t: float = 0.0) -> Soup:
    """a round woven basket, its floor at y = 0"""
    s = Soup()
    reed, dark = rgb(188, 136, 72), rgb(146, 98, 50)
    s.add(lathe([(0.0, 0.0), (0.24, 0.0), (0.34, 0.11), (0.38, 0.22)], sides=40, smooth=True), reed)
    for y, r in ((0.035, 0.27), (0.09, 0.325), (0.15, 0.358), (0.22, 0.382)):
        s.add(torus((0, y, 0), r, 0.018, n=56, k=7), dark if y > 0.2 else reed * 0.9)
    s.add(ball((0, 0.16, 0), (0.31, 0.06, 0.31)), rgb(240, 214, 150), CLOTH)
    return s


def moon(t: float, at, r: float = 0.42, *, glow: bool = True) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    s.add(disc(at, r, r, n=56), PALE, FLAT)
    for x, y, k in ((-0.35, 0.30, 0.16), (0.28, -0.10, 0.22), (-0.10, -0.42, 0.12), (0.38, 0.42, 0.09), (-0.48, -0.08, 0.08)):
        s.add(disc(at + v3(x * r, y * r, 0.004), k * r, k * r, n=28), rgb(228, 220, 188), FLAT)
    if glow:
        for i, (k, w) in enumerate(((1.12, 0.014), (1.26, 0.008), (1.42, 0.005))):
            s.add(torus(at, r * k, w, rx(math.pi / 2), n=80, k=5), rgb(236, 232, 196) * (1 - 0.14 * i), FLAT)
        for i in range(28):
            a = i * math.tau / 28 + t * 0.25
            s.add(bead(at + v3(math.cos(a), math.sin(a), 0) * r * (1.62 + 0.06 * math.sin(t * 3 + i)), 0.014 + 0.008 * (i % 2)), PALE, FLAT)
    return s


def tears(t: float, sources, to, grow: float = 1.0) -> Soup:
    """drops of joy that fall from the sage's eyes and stream to where the moon forms"""
    s = Soup()
    to = np.asarray(to, F32)
    for j, src in enumerate(sources):
        src = np.asarray(src, F32)
        path = bezier(src, src + v3((-1) ** j * 0.22, -0.20, 0.30), to + v3((-1) ** j * 0.45, -0.55, 0.20), to, 40)
        for i in range(16):
            u = (t * 0.62 + i / 16 + j * 0.031) % 1.0
            if u > grow:
                continue
            k = u * 39
            a, f = int(k), k - int(k)
            p = path[a] * (1 - f) + path[min(39, a + 1)] * f
            s.add(ball(p, (0.020, 0.030 if u < 0.3 else 0.022, 0.020), detail=(10, 8)), rgb(168, 222, 255), FLAT)
    return s


def palanquin(t: float = 0.0) -> Soup:
    """a king's litter: the seat at y = 1.02, its poles at shoulder height, running along z"""
    s = Soup()
    red, gold = rgb(176, 30, 44), GOLD
    for sx in (-1, 1):
        s.add(capsule((sx * 0.34, 1.08, -1.05), (sx * 0.34, 1.08, 1.05), 0.034, sides=12), rgb(140, 92, 48))
        for z in (-1.07, 1.07):
            s.add(bead(v3(sx * 0.34, 1.08, z), 0.050), gold)
    s.add(box((0, 1.04, 0), (0.78, 0.09, 0.62)), gold)
    s.add(box((0, 1.17, 0.29), (0.76, 0.20, 0.05)), red)
    s.add(box((0, 1.175, 0.318), (0.58, 0.07, 0.012)), gold)
    for sx in (-1, 1):
        s.add(box((sx * 0.37, 1.17, 0), (0.05, 0.20, 0.60)), red)
        for z in (-0.28, 0.28):
            s.add(capsule((sx * 0.37, 1.10, z), (sx * 0.37, 2.02, z), 0.018, sides=8), gold)
    s.add(lathe([(0.56, 0.0), (0.54, 0.045), (0.36, 0.14), (0.16, 0.21), (0.0, 0.235)], (0, 2.0, 0), sides=28, scale=(1, 1, 0.66),
                smooth=True), red)
    for i in range(20):
        a = i * math.tau / 20
        p = v3(0.555 * math.cos(a), 1.99, 0.366 * math.sin(a))
        s.add(tube([p, p + v3(0, -0.085 - 0.012 * math.sin(t * 5 + i), 0)], 0.010, sides=5), gold)
    s.add(bead(v3(0, 2.27, 0), 0.055), gold)
    return s


def python_coil(t: float = 0.0, scale: float = 1.0) -> Soup:
    """a great python: three coils on the ground, the neck reared, a forked tongue"""
    s = Soup()
    skin, mark, belly = rgb(120, 130, 56), rgb(86, 62, 34), rgb(214, 196, 128)
    pts, radii = [], []
    for i in range(150):
        u = i / 149
        a = u * math.tau * 2.6
        r = 0.66 - 0.26 * u
        pts.append(v3(r * math.cos(a), 0.14 + 0.36 * u, r * math.sin(a) * 0.72))
        radii.append(0.035 + 0.115 * min(1.0, u * 2.6))
    top = pts[-1]
    sway = 0.07 * math.sin(t * 2.0)
    neck = bezier(top, top + v3(0.30, 0.40, 0.05), v3(-0.22 + sway, 0.90, 0.30), v3(0.02 + sway, 1.20, 0.46), 44)
    pts += list(neck[1:])
    radii += list(np.linspace(0.150, 0.092, 43))
    pts = np.asarray(pts, F32)
    body = s.add(tube(pts, np.asarray(radii, F32), sides=18), skin)
    for i in range(6, len(pts) - 3, 6):
        d = pts[i + 1] - pts[i - 1]
        d /= np.linalg.norm(d) or 1
        s.add(tube([pts[i] - d * 0.028, pts[i] + d * 0.028], radii[i] * 1.06, sides=18), mark, oid=body)
    head = pts[-1] + v3(0.0, 0.035, 0.085)
    s.add(ball(head, (0.130, 0.095, 0.165)), skin, oid=body)
    s.add(ball(head + v3(0, -0.045, 0.040), (0.100, 0.050, 0.125)), belly, oid=body)
    for sx in (-1, 1):
        eye = head + v3(sx * 0.078, 0.045, 0.100)
        s.add(ball(eye, (0.034, 0.036, 0.024)), YELLOW, FLAT)
        s.add(ball(eye + v3(sx * 0.004, 0, 0.022), (0.008, 0.028, 0.006)), INK, FLAT)
    flick = max(0.0, math.sin(t * 9))
    if flick > 0.1:
        base = head + v3(0, -0.035, 0.160)
        mid = base + v3(0, -0.02, 0.13 * flick)
        s.add(tube([base, mid], 0.010, sides=6), RED, FLAT)
        for sx in (-1, 1):
            s.add(tube([mid, mid + v3(sx * 0.045 * flick, -0.01, 0.065 * flick)], 0.0075, sides=5), RED, FLAT)
    return s.moved(np.diag([scale, scale, scale, 1]).astype(F32))


def many_arms(t: float, skin, *, spread: float = 1.0) -> Soup:
    """the other arms of the thousand-armed king, fanned out behind a person standing at the origin"""
    s = Soup()
    for layer, (n, z, reach, r) in enumerate(((7, -0.07, 0.56, 0.042), (8, -0.16, 0.72, 0.034), (9, -0.26, 0.90, 0.028))):
        for i in range(n):
            a = -0.55 + (i + 0.35 * layer) / (n - 1) * 2.0
            wave = 0.02 * math.sin(t * 3 + i * 1.7 + layer)
            for sx in (-1, 1):
                shoulder = v3(sx * 0.17, 1.00, z * 0.5)
                wrist = v3(sx * (0.17 + reach * spread * math.cos(a)), 1.00 + reach * spread * math.sin(a) + wave, z)
                elbow = shoulder + (wrist - shoulder) * 0.5 + v3(0, -0.06, -0.02)
                arm(s, shoulder, elbow, wrist, skin, r)
                if (i + layer) % 3 == 0:
                    s.add(disc(wrist + v3(sx * 0.02, 0.07, 0.02), 0.048, 0.048, n=20), rgb(214, 224, 236), FLAT)
                    s.add(torus(wrist + v3(sx * 0.02, 0.07, 0.02), 0.050, 0.008, rx(math.pi / 2), n=24, k=5), GOLD)
    return s


def ropes(t: float, grow: float = 1.0) -> Soup:
    """the cords round the captive's middle, for a person standing at the origin"""
    s = Soup()
    for k, y in enumerate((0.73, 0.80, 0.87, 0.94)):
        if k / 4 > grow:
            continue
        s.add(torus((0, y, 0), 0.235 + 0.012 * (k % 2), 0.020, rz(0.10 * (-1) ** k), n=48, k=8, squash=(1.0, 0.78)), ROPE)
    s.add(bead(v3(0, 0.83, 0.20), 0.045), ROPE)
    return s


def gem(at, k: float, colour) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    s.add(lathe([(0.0, -0.11 * k), (0.085 * k, 0.0), (0.052 * k, 0.050 * k), (0.0, 0.062 * k)], at, sides=8), colour)
    s.add(bead(at + v3(-0.022 * k, 0.024 * k, 0.060 * k), 0.013 * k), WHITE, FLAT)
    return s


def drum(t: float, at, k: float = 1.0, phase: float = 0.0) -> Soup:
    """a kettledrum of the gods, its two sticks beating"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(lathe([(0.0, -0.26 * k), (0.16 * k, -0.22 * k), (0.28 * k, -0.04 * k), (0.30 * k, 0.12 * k)], at, sides=32, smooth=True), rgb(160, 52, 36))
    s.add(lathe([(0.0, 0.150 * k), (0.285 * k, 0.130 * k), (0.305 * k, 0.110 * k)], at, sides=40), CREAM)
    for y, r in ((0.11, 0.305), (-0.04, 0.283)):
        s.add(torus(at + v3(0, y * k, 0), r * k, 0.020 * k, n=48, k=6), GOLD)
    for i in range(10):
        a = i * math.tau / 10
        s.add(tube([at + v3(0.29 * k * math.cos(a), 0.10 * k, 0.29 * k * math.sin(a)),
                    at + v3(0.19 * k * math.cos(a + 0.3), -0.18 * k, 0.19 * k * math.sin(a + 0.3))], 0.008 * k, sides=5), ROPE)
    for sx in (-1, 1):
        lift = max(0.0, math.sin(t * 11 + phase + (0 if sx > 0 else math.pi))) * 0.16 * k
        head = at + v3(sx * 0.10 * k, 0.17 * k + lift, 0.10 * k)
        s.add(capsule(head, head + v3(sx * 0.20 * k, 0.22 * k, 0.10 * k), 0.018 * k, sides=8), rgb(146, 94, 46))
        s.add(bead(head, 0.042 * k), ORANGE)
    return s


def cradle(t: float) -> Soup:
    """a swinging cradle, its floor at y = 0.45"""
    s = Soup()
    wood = rgb(150, 92, 46)
    s.add(box((0, 0.45, 0), (0.80, 0.05, 0.40)), wood)
    for z in (-0.20, 0.20):
        s.add(box((0, 0.56, z), (0.80, 0.17, 0.035)), wood)
        s.add(box((0, 0.63, z + 0.020), (0.80, 0.030, 0.012)), GOLD)
    for sx in (-1, 1):
        s.add(box((sx * 0.40, 0.56, 0), (0.035, 0.17, 0.40)), wood)
        for z in (-0.20, 0.20):
            s.add(capsule((sx * 0.40, 0.62, z), (sx * 0.30, 1.90, 0.0), 0.012, sides=6), GOLD)
    s.add(capsule((-0.55, 1.90, 0), (0.55, 1.90, 0), 0.040, sides=12), wood)
    swing = 0.10 * math.sin(t * 2.2)
    return s.moved(about((0, 1.90, 0), rz(swing)))


def garland_arc(a, b, droop: float = 0.35, n: int = 40) -> Soup:
    s = Soup()
    a, b = np.asarray(a, F32), np.asarray(b, F32)
    for i in range(n + 1):
        k = i / n
        p = a * (1 - k) + b * k + v3(0, -droop * 4 * k * (1 - k), 0)
        s.add(bead(p, 0.032), (WHITE, rgb(236, 70, 90), ORANGE, WHITE)[i % 4])
    return s


def throne(k: float = 1.0) -> Soup:
    """a golden seat behind a standing or sitting figure"""
    s = Soup()
    red = rgb(150, 24, 42)
    s.add(box((0, 0.30, -0.10), (0.96, 0.60, 0.46)), red)
    for y in (0.02, 0.58):
        s.add(box((0, y, -0.10), (1.04, 0.06, 0.52)), GOLD)
    s.add(box((0, 1.05, -0.34), (0.82, 0.96, 0.08)), red)
    s.add(torus((0, 1.52, -0.34), 0.41, 0.045, rx(math.pi / 2), arc=math.pi, start=0, n=40, k=8), GOLD)
    s.add(disc((0, 1.52, -0.31), 0.38, 0.38, n=40), rgb(196, 46, 60))
    for sx in (-1, 1):
        s.add(capsule((sx * 0.45, 0.60, -0.34), (sx * 0.45, 1.55, -0.34), 0.038, sides=10), GOLD)
        s.add(bead(v3(sx * 0.45, 1.63, -0.34), 0.070), RED)
        s.add(box((sx * 0.45, 0.72, -0.08), (0.10, 0.09, 0.42)), GOLD)
    s.add(bead(v3(0, 1.99, -0.34), 0.075), RED)
    return s.moved(np.diag([k, k, k, 1]).astype(F32))


def bars(z: float = 1.25, wide: float = 2.4, high: float = 3.6, step: float = 0.36) -> Soup:
    """the prison grating"""
    s = Soup()
    iron = rgb(70, 66, 78)
    n = int(wide / step)
    for i in range(-n, n + 1):
        x = i * step
        if abs(x) < 0.5:
            continue  # the gate stands open before the child
        s.add(capsule((x, -0.1, z), (x, high, z), 0.028, sides=10), iron)
    for y in (0.08, 2.60):
        for a, b in ((-wide, -0.54), (0.54, wide)):
            s.add(capsule((a, y, z), (b, y, z), 0.034, sides=10), iron)
    return s


def stone_wall(z: float = -1.6, seed: int = 8) -> Soup:
    s = Soup()
    rng = np.random.default_rng(seed)
    for row in range(14):
        for i in range(-6, 7):
            x = i * 0.62 + (row % 2) * 0.31
            shade = rng.uniform(0.82, 1.08)
            s.add(box((x, row * 0.32 + 0.16, z + rng.uniform(-0.03, 0.03)), (0.59, 0.29, 0.30)), np.clip(rgb(86, 80, 102) * shade, 0, 1))
    return s
