"""The cartoon cast and the Kailasa set. Every figure is built around its own feet (or seat) at the
origin, facing +z (towards the camera); a scene moves it into place."""

from __future__ import annotations

import math

import numpy as np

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

GOLD, RED, MAROON = rgb(250, 190, 50), rgb(200, 40, 34), rgb(128, 22, 34)
YELLOW, ORANGE, GREEN = rgb(252, 188, 36), rgb(236, 122, 30), rgb(44, 132, 72)
TEAL, BLUE, CREAM = rgb(22, 132, 124), rgb(30, 78, 182), rgb(250, 240, 208)
INK, HAIR, WHITE = rgb(38, 22, 18), rgb(36, 24, 22), rgb(252, 252, 250)
ELEPHANT, FAIR, SHIVA = rgb(242, 150, 112), rgb(240, 178, 126), rgb(136, 178, 222)
PINK, EAR, BROWN = rgb(240, 134, 156), rgb(246, 180, 160), rgb(120, 74, 40)
MOUSE, SILVER = rgb(150, 122, 108), rgb(214, 224, 236)
FLAT, FOLIAGE, ROCK, SNOW, CLOUD, GROUND, CLOTH, BARK = 1, 7, 4, 5, 8, 9, 10, 2


def about(pivot, rot) -> np.ndarray:
    """turn about a point"""
    m = np.eye(4, dtype=F32)
    m[:3, :3] = rot
    m[:3, 3] = np.asarray(pivot, F32) - rot @ np.asarray(pivot, F32)
    return m


def surface(centre, radii, x, y, out: float = 0.006) -> np.ndarray:
    """the point on the front of an egg-shaped head at (x, y)"""
    k = 1 - ((x - centre[0]) / radii[0]) ** 2 - ((y - centre[1]) / radii[1]) ** 2
    return v3(x, y, centre[2] + radii[2] * math.sqrt(max(k, 0.05)) + out)


def face(s: Soup, head, radii, spread, y, size, *, closed=False, kajal=False, mouth_y=None, mouth_w=0.05,
         open_mouth=0.0, brows=True) -> None:
    for sx in (-1, 1):
        x = sx * spread
        p = surface(head, radii, x, y)
        if closed and not (closed == "peek" and sx > 0):  # "peek": one eye open, pretending to sleep
            pts = [surface(head, radii, x + size * 1.2 * a, y - size * 0.45 * (1 - a * a), 0.01) for a in (-1, -0.5, 0, 0.5, 1)]
            s.add(tube(pts, size * 0.2, sides=6), INK, FLAT)
        else:
            s.add(ball(p, (size * 1.15, size * 0.92, size * 0.45)), WHITE, FLAT)
            s.add(ball(p + v3(-sx * size * 0.12, -size * 0.04, size * 0.3), (size * 0.66, size * 0.72, size * 0.34)), INK, FLAT)
            s.add(bead(p + v3(size * 0.14, size * 0.24, size * 0.66), size * 0.18), WHITE, FLAT)
            lid = [surface(head, radii, x + size * 1.3 * a, y + size * (1.0 - 0.45 * a * a), 0.014) for a in (-1, -0.5, 0, 0.5, 1)]
            s.add(tube(lid, size * (0.22 if kajal else 0.14), sides=6), INK, FLAT)
        if brows:
            # the outer end sits a little lower, or a face seen from above looks cross
            pts = [surface(head, radii, x + size * 1.35 * a, y + size * (1.95 - 0.35 * a * a - 0.32 * a * sx), 0.01)
                   for a in (-1, -0.33, 0.33, 1)]
            s.add(tube(pts, size * 0.17, sides=6), INK, FLAT)
    if mouth_y is not None:
        if open_mouth > 0.05:
            s.add(ball(surface(head, radii, 0, mouth_y, -0.004), (mouth_w * 0.75, mouth_w * 0.55 * open_mouth, 0.012)), MAROON, FLAT)
        else:
            pts = [surface(head, radii, mouth_w * a, mouth_y + mouth_w * 0.45 * a * a, 0.008) for a in (-1, -0.5, 0, 0.5, 1)]
            s.add(tube(pts, mouth_w * 0.11, sides=6), MAROON, FLAT)


def beads(s: Soup, pts, r: float, colour) -> None:
    group = None
    for p in pts:
        group = s.add(bead(p, r), colour, oid=group)


def hand(s: Soup, wrist, toward, skin, r: float = 0.055) -> None:
    wrist, toward = np.asarray(wrist, F32), unit(np.asarray(toward, F32))
    tip = wrist + toward * r * 1.2
    oid = s.add(capsule(wrist, tip, r * 0.95, r * 0.8, sides=10), skin)
    side = unit(np.cross(toward, v3(0, 0, 1)))
    s.add(capsule(wrist + side * r * 0.7, wrist + side * r * 1.25 + toward * r * 0.7, r * 0.34, sides=8), skin, oid=oid)


def arm(s: Soup, shoulder, elbow, wrist, skin, r: float, band=GOLD) -> None:
    shoulder, elbow, wrist = (np.asarray(p, F32) for p in (shoulder, elbow, wrist))
    oid = s.add(capsule(shoulder, elbow, r, r * 0.82), skin)
    s.add(capsule(elbow, wrist, r * 0.82, r * 0.62), skin, oid=oid)
    for a, b, k, rr in ((shoulder, elbow, 0.5, r * 0.95), (elbow, wrist, 0.82, r * 0.7)):
        d = unit(b - a)
        s.add(frustum(a + (b - a) * k - d * 0.018, a + (b - a) * k + d * 0.018, rr, rr), band)
    hand(s, wrist, unit(wrist - elbow), skin, r * 0.8)


def crown(s: Soup, at, k: float = 1.0) -> None:
    x, y, z = at
    prof = [(0.165, 0.0), (0.178, 0.045), (0.14, 0.05), (0.158, 0.11), (0.104, 0.125), (0.11, 0.185), (0.05, 0.21), (0.0, 0.29)]
    s.add(lathe([(r * k, h * k) for r, h in prof], (x, y, z), sides=18), GOLD)
    s.add(lathe([(0.18 * k, 0.008 * k), (0.183 * k, 0.038 * k)], (x, y, z), sides=18), RED)
    for i in range(7):
        a = math.pi / 2 + (i - 3) * 0.42
        s.add(bead(v3(x + math.cos(a) * 0.165 * k, y + 0.078 * k, z + math.sin(a) * 0.165 * k), 0.022 * k),
              GREEN if i % 2 else RED)
    s.add(bead(v3(x, y + 0.29 * k, z), 0.028 * k), RED)


# ---------------------------------------------------------------- Vinayaka
def _on_chest(x: float, y: float) -> np.ndarray:
    """the point on the front of Vinayaka's chest or belly at (x, y)"""
    front = [surface(c, r, x, y)[2] for c, r in (((0, 0.67, 0.035), (0.30, 0.28, 0.275)), ((0, 0.88, -0.01), (0.245, 0.19, 0.19)))
             if ((x - c[0]) / r[0]) ** 2 + ((y - c[1]) / r[1]) ** 2 < 1]
    return v3(x, y, max(front, default=0.12))


GANESHA_ARMS = {  # elbow, wrist for the +x arm; mirrored for the other
    "rest": ((0.40, 0.72, 0.06), (0.34, 0.60, 0.25)),
    "down": ((0.40, 0.68, 0.02), (0.41, 0.48, 0.08)),
    "up": ((0.50, 1.00, 0.08), (0.52, 1.30, 0.20)),
    "reach": ((0.42, 1.08, 0.18), (0.36, 1.40, 0.34)),
    "fold": ((0.37, 0.70, 0.16), (0.055, 0.72, 0.43)),
    "hold": ((0.46, 0.80, 0.14), (0.44, 0.99, 0.34)),
    "chin": ((0.38, 0.70, 0.22), (0.25, 0.90, 0.38)),
}


def ganesha(t: float = 0.0, left="rest", right="rest", head_tilt=0.0, head_turn=0.0, nod=0.0, closed=False,
            walk=0.0, swing=0.0) -> Soup:
    s = Soup()
    for sx in (-1, 1):
        step = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
        lift, ahead = max(0.0, step) * 0.09, step * 0.11
        hip, knee, ankle = v3(sx * 0.13, 0.45, 0), v3(sx * 0.19, 0.28 + lift * 0.6, 0.05 + ahead * 0.6), v3(sx * 0.17, 0.10 + lift, 0.02 + ahead)
        oid = s.add(capsule(hip, knee, 0.135, 0.10), YELLOW, CLOTH)
        s.add(capsule(knee, ankle, 0.095, 0.062), YELLOW, CLOTH, oid=oid)
        s.add(ball(ankle + v3(0.0, -0.045, 0.06), (0.095, 0.055, 0.14)), ELEPHANT)
        s.add(torus(ankle + v3(0, 0.005, 0), 0.066, 0.016, n=20, k=6), GOLD)
        s.add(torus(knee * 0.3 + ankle * 0.7, 0.078, 0.014, n=20, k=6), RED)
    s.add(ball((0, 0.46, 0.0), (0.27, 0.17, 0.23)), YELLOW, CLOTH)
    s.add(box((0, 0.34, 0.185), (0.12, 0.25, 0.05), rx(-0.16)), ORANGE, CLOTH)
    s.add(box((0, 0.23, 0.205), (0.13, 0.035, 0.056), rx(-0.16)), RED)
    s.add(ball((0, 0.67, 0.035), (0.30, 0.28, 0.275)), ELEPHANT)
    s.add(ball((0, 0.88, -0.01), (0.245, 0.19, 0.19)), ELEPHANT)
    s.add(bead(v3(0.0, 0.62, 0.312), 0.018), rgb(150, 70, 55), FLAT)
    s.add(torus((0, 0.525, 0.03), 0.292, 0.03, squash=(1, 0.93)), RED)
    for i in range(9):
        a = math.pi / 2 + (i - 4) * 0.3
        s.add(bead(v3(math.cos(a) * 0.31, 0.525, 0.03 + math.sin(a) * 0.29), 0.02), GOLD)
    thread = [_on_chest(x, y) for x, y, _ in bezier((0.20, 0.985, 0), (0.09, 0.91, 0), (-0.11, 0.72, 0), (-0.23, 0.57, 0), 18)]
    s.add(tube(thread, 0.011, sides=6), CREAM)
    beads(s, [v3(0.17 * a, 0.985 - 0.13 * (1 - a * a), 0.14 + 0.11 * (1 - a * a)) for a in np.linspace(-1, 1, 15)], 0.023, GOLD)
    s.add(bead(v3(0, 0.835, 0.27), 0.036), RED)

    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = GANESHA_ARMS[pose]
        wave = 0.03 * math.sin(t * 9 + sx) if pose == "up" else 0.0
        arm(s, (sx * 0.215, 0.95, 0.0), (sx * elbow[0], elbow[1], elbow[2]), (sx * wrist[0], wrist[1] + wave, wrist[2]),
            ELEPHANT, 0.088)

    h = Soup()
    centre, radii = v3(0, 1.20, 0.03), (0.245, 0.235, 0.23)
    h.add(ball(centre, radii, detail=(28, 20)), ELEPHANT)
    dome = h.add(ball((-0.072, 1.325, 0.07), 0.105), ELEPHANT)
    h.add(ball((0.072, 1.325, 0.07), 0.105), ELEPHANT, oid=dome)
    flap = 0.16 * math.sin(t * 5.2)
    for sx in (-1, 1):
        ear = Soup()
        ear.add(ball((sx * 0.355, 1.20, -0.03), (0.185, 0.225, 0.035), rz(sx * -0.18), detail=(24, 16)), ELEPHANT)
        ear.add(ball((sx * 0.35, 1.19, 0.0), (0.132, 0.17, 0.018), rz(sx * -0.18), detail=(24, 16)), EAR)
        ear.add(torus((sx * 0.40, 0.985, 0.0), 0.032, 0.012, rx(math.pi / 2), n=18, k=6), GOLD)
        h.extend(ear.moved(about((sx * 0.2, 1.2, -0.03), ry(sx * (0.12 + flap)))))
    first = bezier((0, 1.17, 0.21), (0.0, 1.04, 0.43), (0.0 + swing, 0.86, 0.40), (0.10 + swing, 0.80, 0.40), 12)
    tip = bezier((0.10 + swing, 0.80, 0.40), (0.19 + swing, 0.755, 0.40), (0.24 + swing, 0.83, 0.42), (0.18 + swing, 0.87, 0.44), 8)
    trunk = np.concatenate([first, tip[1:]])
    h.add(tube(trunk, np.linspace(0.098, 0.030, len(trunk)), sides=14), ELEPHANT)
    for i in (5, 8, 11):
        d = unit(trunk[i + 1] - trunk[i - 1])
        r = 0.098 - 0.068 * i / (len(trunk) - 1) + 0.004
        h.add(frustum(trunk[i] - d * 0.005, trunk[i] + d * 0.005, r, r, sides=14), rgb(222, 128, 96), FLAT)
    for sx in (-1, 1):
        a, b = v3(sx * 0.095, 1.09, 0.20), v3(sx * 0.17, 0.985, 0.31)
        if sx < 0:
            b = a + (b - a) * 0.62
        h.add(capsule(a, b, 0.030, 0.008, sides=10), CREAM)
    face(h, centre, radii, 0.112, 1.235, 0.036, closed=closed)
    u = [surface(centre, radii, 0.045 * a, 1.325 + 0.055 * a * a, 0.035) for a in (-1, -0.7, -0.35, 0, 0.35, 0.7, 1)]
    h.add(tube(u, 0.010, sides=6), WHITE, FLAT)
    h.add(tube([surface(centre, radii, 0, y, 0.04) for y in (1.335, 1.36, 1.385)], 0.012, sides=6), RED, FLAT)
    crown(h, (0, 1.39, -0.005), 1.02)
    s.extend(h.moved(about((0, 1.02, 0), ry(head_turn) @ rz(head_tilt) @ rx(nod))))
    return s


# ---------------------------------------------------------------- Kumaraswamy
def kumara(t: float = 0.0, pose="spear", seated=False, smile=0.0, look_up=0.0) -> Soup:
    s = Soup()
    for sx in (-1, 1):
        if seated:
            hip, knee, ankle = v3(sx * 0.10, 0.62, 0), v3(sx * 0.27, 0.56, 0.20), v3(sx * 0.30, 0.30, 0.18)
        else:
            hip, knee, ankle = v3(sx * 0.095, 0.62, 0), v3(sx * 0.115, 0.34, 0.025), v3(sx * 0.12, 0.085, 0.0)
        s.add(capsule(hip, knee, 0.10, 0.075), RED, CLOTH)
        s.add(capsule(knee, ankle, 0.068, 0.046), FAIR)
        s.add(ball(ankle + v3(0, -0.035, 0.05), (0.06, 0.04, 0.10)), FAIR)
        s.add(torus(ankle + v3(0, 0.01, 0), 0.05, 0.012, n=16, k=6), GOLD)
    s.add(lathe([(0.19, 0.50), (0.175, 0.60), (0.145, 0.68)], scale=(1, 1, 0.8), smooth=True), RED, CLOTH)
    s.add(torus((0, 0.505, 0), 0.19, 0.018, squash=(1, 0.8)), GOLD)
    s.add(box((0, 0.52, 0.155), (0.085, 0.24, 0.035), rx(-0.1)), YELLOW, CLOTH)
    s.add(torus((0, 0.67, 0), 0.145, 0.028, squash=(1, 0.78)), GOLD)
    s.add(lathe([(0.135, 0.66), (0.14, 0.76), (0.185, 0.90), (0.20, 0.98), (0.16, 1.035), (0.06, 1.06)], scale=(1, 1, 0.7), smooth=True), FAIR)
    sash = bezier((-0.17, 1.02, 0.07), (-0.05, 0.93, 0.19), (0.08, 0.78, 0.17), (0.14, 0.66, 0.09), 14)
    s.add(tube(sash, 0.028, sides=8, flat_axis=(0, 0, 1), flat=0.35), GREEN, CLOTH)
    beads(s, [v3(0.12 * a, 1.02 - 0.085 * (1 - a * a), 0.085 + 0.07 * (1 - a * a)) for a in np.linspace(-1, 1, 13)], 0.018, GOLD)
    s.add(frustum((0, 1.04, 0), (0, 1.12, 0), 0.06, 0.06), FAIR)

    arms = {"spear": (((-0.33, 0.78, 0.04), (-0.33, 0.66, 0.20)), ((0.34, 0.80, 0.04), (0.36, 0.86, 0.19))),
            "reach": (((-0.36, 1.06, 0.16), (-0.34, 1.36, 0.30)), ((0.34, 0.80, 0.04), (0.36, 0.86, 0.19))),
            "up": (((-0.36, 1.10, 0.08), (-0.38, 1.40, 0.16)), ((0.36, 1.10, 0.08), (0.38, 1.40, 0.16))),
            "ride": (((-0.30, 0.78, 0.10), (-0.20, 0.64, 0.30)), ((0.34, 0.86, 0.06), (0.36, 0.92, 0.22)))}[pose]
    for sx, (elbow, wrist) in zip((-1, 1), arms, strict=True):
        arm(s, (sx * 0.195, 0.965, 0), elbow, wrist, FAIR, 0.060)
    if pose != "up":
        bottom, top = v3(0.37, 0.05 if not seated else 0.45, 0.20), v3(0.37, 1.52, 0.20)
        s.add(frustum(bottom, top, 0.018, 0.018, sides=8), BROWN, 3)
        s.add(torus(top, 0.03, 0.018, n=16, k=6), GOLD)
        s.add(ball(top + v3(0, 0.155, 0), (0.072, 0.155, 0.022)), SILVER)
        s.add(frustum(top + v3(0, 0.26, 0), top + v3(0, 0.37, 0), 0.028, 0.0, sides=8), SILVER)

    h = Soup()
    centre, radii = v3(0, 1.27, 0.015), (0.165, 0.18, 0.16)
    h.add(ball(centre, radii, detail=(28, 20)), FAIR)
    hair = h.add(ball((0, 1.325, -0.045), (0.182, 0.165, 0.168)), HAIR)
    for sx in (-1, 1):
        h.add(ball((sx * 0.165, 1.20, -0.02), (0.052, 0.09, 0.06)), HAIR, oid=hair)
        h.add(bead(v3(sx * 0.168, 1.225, 0.045), 0.03), GOLD)
    face(h, centre, radii, 0.066, 1.275, 0.030, mouth_y=1.185, mouth_w=0.045, open_mouth=smile)
    h.add(ball(surface(centre, radii, 0, 1.232, 0.006), (0.020, 0.024, 0.022)), rgb(222, 150, 104))
    h.add(tube([surface(centre, radii, 0, y, 0.012) for y in (1.33, 1.352, 1.374)], 0.010, sides=6), RED, FLAT)
    crown(h, (0, 1.41, -0.02), 0.82)
    s.extend(h.moved(about((0, 1.10, 0), rx(-look_up))))
    return s


# ---------------------------------------------------------------- Shiva
def shiva(t: float = 0.0, closed=True, pose="bless", nod=0.0, open_mouth=0.0) -> Soup:
    s = Soup()
    seat = s.add(ball((0, 0.035, 0.03), (0.66, 0.055, 0.50), detail=(30, 10)), ORANGE, CLOTH)
    rng = np.random.default_rng(11)
    for _ in range(34):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(0.55, 0.92)
        p = v3(math.cos(a) * 0.66 * r, 0.035 + 0.055 * math.sqrt(1 - r * r) + 0.002, 0.03 + math.sin(a) * 0.50 * r)
        s.add(ball(p, (0.07, 0.008, 0.018), ry(-a)), rgb(92, 46, 20), FLAT, oid=seat + 100000)
    saffron = rgb(232, 116, 28)
    for sx in (-1, 1):
        oid = s.add(capsule((sx * 0.14, 0.20, -0.02), (sx * 0.50, 0.15, 0.17), 0.135, 0.095), saffron, CLOTH)
        s.add(capsule((sx * 0.50, 0.15, 0.17), (-sx * 0.10, 0.13 + 0.015 * (sx > 0), 0.36), 0.09, 0.055), saffron, CLOTH, oid=oid)
        s.add(ball((-sx * 0.19, 0.12, 0.37), (0.10, 0.042, 0.06), ry(sx * 0.3)), SHIVA)
    s.add(ball((0, 0.21, -0.02), (0.235, 0.15, 0.20)), saffron, CLOTH)
    s.add(torus((0, 0.30, -0.01), 0.175, 0.03, squash=(1, 0.75)), rgb(150, 84, 36))
    s.add(lathe([(0.165, 0.28), (0.165, 0.40), (0.225, 0.62), (0.245, 0.72), (0.19, 0.78), (0.07, 0.81)], scale=(1, 1, 0.68), smooth=True), SHIVA)
    s.add(bead(v3(0, 0.41, 0.113), 0.014), rgb(60, 90, 130), FLAT)
    for drop, spread, n, z in ((0.12, 0.12, 15, 0.125), (0.27, 0.16, 27, 0.135)):
        beads(s, [v3(spread * a, 0.775 - drop * (1 - a * a), 0.07 + z * (1 - a * a) ** 0.5) for a in np.linspace(-1, 1, n)], 0.019, BROWN)
    s.add(frustum((0, 0.79, 0), (0, 0.90, 0), 0.085, 0.08), SHIVA)
    s.add(torus((0, 0.835, 0), 0.087, 0.016, n=24, k=6), rgb(50, 80, 170))
    snake = rgb(96, 140, 52)
    s.add(torus((0, 0.805, 0.01), 0.125, 0.034, rx(0.28), n=36, k=10), snake, 3)
    sway = 0.025 * math.sin(t * 3.1)
    rear = bezier((0.11, 0.81, 0.08), (0.34, 0.74, 0.14), (0.38 + sway, 0.98, 0.14), (0.29 + sway, 1.05, 0.18), 14)
    s.add(tube(rear, np.linspace(0.033, 0.027, 14), sides=10), snake, 3)
    head_p = rear[-1] + v3(-0.01, 0.025, 0.02)
    s.add(ball(head_p, (0.048, 0.036, 0.055)), snake)
    for sx in (-1, 1):
        s.add(bead(head_p + v3(sx * 0.026, 0.014, 0.044), 0.009), YELLOW, FLAT)
    s.add(tube([head_p + v3(0, -0.008, 0.055), head_p + v3(0, -0.02, 0.095)], 0.004, sides=5), RED, FLAT)

    right = {"bless": ((-0.40, 0.50, 0.10), (-0.34, 0.70, 0.24)), "give": ((-0.42, 0.52, 0.14), (-0.28, 0.62, 0.45))}[pose]
    arm(s, (-0.23, 0.735, 0), right[0], right[1], SHIVA, 0.075, band=BROWN)
    arm(s, (0.23, 0.735, 0), (0.42, 0.47, 0.04), (0.44, 0.26, 0.24), SHIVA, 0.075, band=BROWN)

    h = Soup()
    centre, radii = v3(0, 1.055, 0.015), (0.17, 0.19, 0.165)
    h.add(ball(centre, radii, detail=(28, 20)), SHIVA)
    hair = h.add(ball((0, 1.135, -0.045), (0.195, 0.16, 0.18)), HAIR)
    h.add(ball((0, 1.305, -0.02), (0.12, 0.105, 0.11)), HAIR)
    h.add(ball((0, 1.425, -0.02), (0.07, 0.065, 0.065)), HAIR)
    h.add(torus((0, 1.25, -0.02), 0.098, 0.02, n=28, k=6), BROWN)
    for sx in (-1, 1):
        lock = bezier((sx * 0.14, 1.18, -0.05), (sx * 0.24, 1.08, -0.04), (sx * 0.17, 0.95, -0.05), (sx * 0.26, 0.84, -0.06), 10)
        h.add(tube(lock, np.linspace(0.055, 0.02, 10), sides=8), HAIR, oid=hair)
        h.add(torus((sx * 0.178, 1.0, 0.01), 0.038, 0.012, rx(math.pi / 2), n=18, k=6), GOLD)
    moon = [v3(0.13 + 0.085 * math.cos(a), 1.30 + 0.085 * math.sin(a), 0.085) for a in np.linspace(-1.9, 1.2, 14)]
    h.add(tube(moon, 0.022 * np.sin(np.linspace(0.12, math.pi - 0.12, 14)), sides=8), rgb(255, 250, 222), FLAT)
    wave = 0.02 * math.sin(t * 5)
    ganga = bezier((-0.02, 1.47, 0.02), (-0.13, 1.59 + wave, 0.03), (-0.25, 1.47 - wave, 0.04), (-0.28, 1.30, 0.05), 14)
    h.add(tube(ganga, np.linspace(0.010, 0.022, 14), sides=8), rgb(160, 226, 252), FLAT)
    for i in range(4):
        drop = (t * 1.3 + i / 4) % 1
        h.add(ball((-0.28 - 0.03 * drop, 1.30 - 0.34 * drop, 0.05), (0.012, 0.022, 0.012), detail=(8, 6)), rgb(160, 226, 252), FLAT)
    face(h, centre, radii, 0.068, 1.055, 0.030, closed=closed, mouth_y=0.965, mouth_w=0.045, open_mouth=open_mouth)
    h.add(ball(surface(centre, radii, 0, 1.012, 0.006), (0.020, 0.028, 0.022)), rgb(118, 156, 200))
    for y in (1.128, 1.150, 1.172):
        h.add(tube([surface(centre, radii, 0.085 * a, y - 0.008 * a * a, 0.008) for a in (-1, -0.5, 0, 0.5, 1)], 0.0055, sides=6), WHITE, FLAT)
    h.add(ball(surface(centre, radii, 0, 1.15, 0.012), (0.014, 0.038, 0.008)), RED, FLAT)
    s.extend(h.moved(about((0, 0.86, 0), rx(nod))))
    return s


def trishul(t: float = 0.0) -> Soup:
    s = Soup()
    s.add(frustum((0, 0, 0), (0, 1.55, 0), 0.026, 0.024, sides=10), BROWN, 3)
    s.add(torus((0, 1.55, 0), 0.042, 0.022, n=18, k=6), GOLD)
    s.add(capsule((0, 1.56, 0), (0, 1.80, 0), 0.026, 0.018, sides=10), GOLD)
    s.add(frustum((0, 1.80, 0), (0, 1.97, 0), 0.04, 0.0, sides=8), GOLD)
    for sx in (-1, 1):
        prong = bezier((0, 1.58, 0), (sx * 0.20, 1.57, 0), (sx * 0.19, 1.70, 0), (sx * 0.17, 1.90, 0), 14)
        s.add(tube(prong, np.linspace(0.026, 0.004, 14), sides=8), GOLD)
    wave = 0.03 * math.sin(t * 4)
    flag = bezier((0.02, 1.48, 0), (0.14, 1.47 + wave, 0.02), (0.18, 1.33 - wave, 0), (0.28, 1.28 + wave, 0.02), 12)
    s.add(tube(flag, np.linspace(0.02, 0.06, 12), sides=8, flat_axis=(0, 0, 1), flat=0.15), RED, CLOTH)
    return s


# ---------------------------------------------------------------- Parvati
def parvati(t: float = 0.0, pose="lotus", closed=False, nod=0.0) -> Soup:
    s = Soup()
    skirt = [(0.53, 0.0), (0.50, 0.055), (0.36, 0.17), (0.22, 0.33), (0.15, 0.45), (0.13, 0.50)]
    s.add(lathe(skirt, scale=(1, 1, 0.82), smooth=True, sides=36), RED, CLOTH)
    s.add(torus((0, 0.045, 0), 0.51, 0.028, squash=(1, 0.82)), GOLD)
    s.add(torus((0, 0.10, 0), 0.44, 0.012, squash=(1, 0.82)), GOLD)
    for i in range(9):
        a = math.pi / 2 + (i - 4) * 0.33
        c, sn = math.cos(a), math.sin(a)
        pts = [v3(c * r, y, sn * r * 0.82) for r, y in ((0.163, 0.43), (0.233, 0.33), (0.367, 0.175), (0.49, 0.07))]
        s.add(tube(pts, 0.006, sides=5), rgb(150, 20, 28), FLAT)
    for i in range(14):
        a = math.pi / 2 + (i - 6.5) * 0.27
        s.add(bead(v3(math.cos(a) * 0.335, 0.215 if i % 2 else 0.19, math.sin(a) * 0.335 * 0.83), 0.014), GOLD)
    s.add(lathe([(0.12, 0.47), (0.125, 0.58), (0.168, 0.70), (0.168, 0.77), (0.13, 0.82), (0.05, 0.85)], scale=(1, 1, 0.7), smooth=True), FAIR)
    s.add(lathe([(0.135, 0.62), (0.176, 0.70), (0.176, 0.76), (0.14, 0.815)], scale=(1, 1, 0.73), smooth=True), GREEN, CLOTH)
    s.add(torus((0, 0.485, 0), 0.135, 0.022, squash=(1, 0.75)), GOLD)
    pallu = bezier((0.14, 0.47, 0.085), (0.04, 0.58, 0.19), (-0.10, 0.72, 0.17), (-0.155, 0.845, 0.03), 16)
    s.add(tube(pallu, 0.062, sides=10, flat_axis=(0, 0, 1), flat=0.22), YELLOW, CLOTH)
    beads(s, [v3(0.10 * a, 0.815 - 0.07 * (1 - a * a), 0.07 + 0.065 * (1 - a * a)) for a in np.linspace(-1, 1, 13)], 0.014, GOLD)
    beads(s, [v3(0.13 * a, 0.815 - 0.19 * (1 - a * a), 0.07 + 0.11 * (1 - a * a)) for a in np.linspace(-1, 1, 21)], 0.011, GOLD)
    s.add(frustum((0, 0.83, 0), (0, 0.92, 0), 0.052, 0.05), FAIR)
    for sx in (-1, 1):
        if pose == "bless" and sx < 0:
            elbow, wrist = (-0.33, 0.62, 0.10), (-0.28, 0.80, 0.22)
        else:
            elbow, wrist = (sx * 0.29, 0.57, 0.07), (sx * 0.065, 0.585, 0.24)
        arm(s, (sx * 0.165, 0.775, 0), elbow, wrist, FAIR, 0.050)
    if pose == "lotus":
        for i in range(9):
            a = i * 2 * math.pi / 9
            petal = ball((math.cos(a) * 0.052, 0.665, 0.265 + math.sin(a) * 0.052), (0.026, 0.055, 0.014), ry(-a + math.pi / 2) @ rx(0.6))
            s.add(petal, PINK)
        s.add(bead(v3(0, 0.66, 0.265), 0.035), YELLOW)

    h = Soup()
    centre, radii = v3(0, 1.04, 0.012), (0.145, 0.165, 0.142)
    h.add(ball(centre, radii, detail=(28, 20)), FAIR)
    hair = h.add(ball((0, 1.085, -0.045), (0.165, 0.152, 0.15)), HAIR)
    h.add(ball((0, 1.04, -0.165), (0.105, 0.095, 0.085)), HAIR, oid=hair)
    for i in range(11):
        a = i * 2 * math.pi / 11
        h.add(bead(v3(math.cos(a) * 0.095, 1.04 + math.sin(a) * 0.085, -0.215), 0.02), WHITE)
    for sx in (-1, 1):
        h.add(ball((sx * 0.128, 1.03, -0.01), (0.035, 0.085, 0.07)), HAIR, oid=hair)
        h.add(bead(v3(sx * 0.152, 1.0, 0.025), 0.018), GOLD)
        h.add(frustum((sx * 0.155, 0.985, 0.025), (sx * 0.158, 0.945, 0.025), 0.008, 0.032, sides=10), GOLD)
    face(h, centre, radii, 0.057, 1.048, 0.027, closed=closed, kajal=True, mouth_y=0.968, mouth_w=0.036)
    h.add(ball(surface(centre, radii, 0, 1.012, 0.004), (0.015, 0.021, 0.018)), rgb(222, 150, 104))
    h.add(bead(surface(centre, radii, 0.02, 1.003, 0.018), 0.008), GOLD, FLAT)
    h.add(ball(surface(centre, radii, 0, 1.11, 0.01), (0.015, 0.018, 0.008)), RED, FLAT)
    crown(h, (0, 1.17, -0.03), 0.72)
    s.extend(h.moved(about((0, 0.88, 0), rx(nod))))
    return s


# ---------------------------------------------------------------- the two mounts
def peacock(t: float = 0.0, flying=False, flap=0.0) -> Soup:
    """faces +z; standing on y = 0"""
    s = Soup()
    body = s.add(ball((0, 0.47, -0.02), (0.20, 0.20, 0.36)), BLUE)
    s.add(ball((0, 0.50, 0.17), (0.17, 0.18, 0.19)), BLUE, oid=body)
    neck = bezier((0, 0.56, 0.27), (0, 0.72, 0.52), (0, 0.86, 0.34), (0, 1.02, 0.47), 16)
    s.add(tube(neck, np.linspace(0.11, 0.055, 16), sides=14), BLUE, oid=body)
    for i in range(3, 12, 2):
        s.add(torus(neck[i], 0.115 - 0.0045 * i, 0.008, rx(math.pi / 2 - 0.3 * (i < 6)), n=20, k=5), TEAL, FLAT)
    s.add(ball((0, 1.05, 0.50), (0.075, 0.07, 0.085)), BLUE)
    s.add(frustum((0, 1.04, 0.57), (0, 1.01, 0.68), 0.034, 0.003, sides=8), GOLD)
    for sx in (-1, 1):
        s.add(ball((sx * 0.058, 1.065, 0.535), (0.03, 0.022, 0.03)), WHITE, FLAT)
        s.add(bead(v3(sx * 0.076, 1.065, 0.55), 0.013), INK, FLAT)
    for k in (-1, 0, 1):
        tip = v3(k * 0.07, 1.21 - 0.02 * abs(k), 0.45)
        s.add(tube([v3(0, 1.11, 0.49), tip], 0.006, sides=5), INK, FLAT)
        s.add(bead(tip, 0.024), TEAL if k else GOLD)
    for sx in (-1, 1):
        wing = Soup()
        if flying:
            vane = wing.add(ball((sx * 0.42, 0.55, -0.04), (0.33, 0.024, 0.17), ry(sx * 0.28), detail=(28, 12)), TEAL)
            wing.add(ball((sx * 0.30, 0.565, 0.02), (0.20, 0.03, 0.11), ry(sx * 0.2)), BLUE)
            for j in range(6):  # the flight feathers show only past the edge of the wing
                at = v3(sx * (0.30 + 0.105 * j), 0.545 - 0.001 * j, -0.17 - 0.028 * j)
                wing.add(ball(at, (0.055, 0.014, 0.15), ry(sx * (0.3 + 0.13 * j))), GREEN if j % 2 else TEAL, oid=vane)
            s.extend(wing.moved(about((sx * 0.14, 0.55, 0), rz(sx * flap))))
        else:
            s.add(ball((sx * 0.19, 0.50, -0.06), (0.05, 0.14, 0.27), rx(0.12)), TEAL)
    n = 15
    for i in range(n):
        u = i / (n - 1) * 2 - 1
        root = v3(u * 0.08, 0.50, -0.30)
        if flying:
            end = v3(u * 0.62, 0.42 - 0.10 * abs(u) + 0.03 * math.sin(t * 7 + i), -1.45 + 0.30 * u * u)
            mid, normal_axis = root * 0.45 + end * 0.55 + v3(0, 0.08, 0), (0, 1, 0)
        else:
            a = u * 1.75
            end = v3(math.sin(a) * 0.98, 0.52 + math.cos(a) * 0.98, -0.52 - 0.02 * (i % 2))
            mid, normal_axis = root * 0.45 + end * 0.55, (0, 0, 1)
        feather = bezier(root, mid, mid, end, 9)
        s.add(tube(feather, np.linspace(0.018, 0.052, 9), sides=8, flat_axis=normal_axis, flat=0.2), GREEN if i % 2 else TEAL)
        lay = rx(-math.pi / 2) if flying else np.eye(3, dtype=F32)
        out = v3(0, 0.016, 0) if flying else v3(0, 0, 0.016)
        for k, (rr, colour) in enumerate(((0.092, GREEN), (0.070, GOLD), (0.046, BLUE), (0.022, INK))):
            s.add(ball(end + out * k, (rr, rr * 1.15, 0.008), lay), colour, FLAT if k == 3 else 0)
    for sx in (-1, 1):
        if not flying:
            s.add(frustum((sx * 0.08, 0.32, 0.02), (sx * 0.09, 0.03, 0.04), 0.022, 0.016, sides=6), GOLD)
            for toe in (-0.6, 0.0, 0.6):
                s.add(capsule((sx * 0.09, 0.02, 0.04), (sx * 0.09 + toe * 0.07, 0.012, 0.13), 0.012, sides=6), GOLD)
        else:
            s.add(frustum((sx * 0.08, 0.34, -0.05), (sx * 0.09, 0.24, -0.30), 0.022, 0.014, sides=6), GOLD)
    return s


def mouse(t: float = 0.0, look_up=0.0) -> Soup:
    s = Soup()
    body = s.add(ball((0, 0.145, -0.03), (0.135, 0.13, 0.175), rx(-0.25)), MOUSE)
    s.add(ball((0, 0.16, 0.06), (0.095, 0.11, 0.09)), rgb(214, 190, 170), oid=body + 300000)
    s.add(ball((0, 0.235, -0.04), (0.115, 0.055, 0.12), rx(-0.25)), RED, CLOTH)
    s.add(torus((0, 0.235, -0.04), 0.115, 0.012, rx(-0.25), n=28, k=6, squash=(1, 1.04)), GOLD)
    for sx in (-1, 1):
        s.add(ball((sx * 0.085, 0.035, -0.07), (0.05, 0.035, 0.085)), EAR)
        s.add(capsule((sx * 0.06, 0.13, 0.08), (sx * 0.075, 0.035, 0.14), 0.028, 0.022, sides=8), MOUSE)
        s.add(bead(v3(sx * 0.076, 0.028, 0.155), 0.028), EAR)
    h = Soup()
    head = h.add(ball((0, 0.30, 0.11), (0.105, 0.10, 0.10)), MOUSE)
    h.add(frustum((0, 0.29, 0.17), (0, 0.265, 0.31), 0.062, 0.016, sides=12), MOUSE, oid=head)
    h.add(bead(v3(0, 0.265, 0.315), 0.022), PINK)
    twitch = 0.12 * max(0.0, math.sin(t * 6))
    for sx in (-1, 1):
        ear = Soup()
        ear.add(ball((sx * 0.11, 0.42, 0.075), (0.082, 0.088, 0.018), rz(sx * -0.35)), MOUSE)
        ear.add(ball((sx * 0.11, 0.42, 0.092), (0.055, 0.06, 0.008), rz(sx * -0.35)), PINK, FLAT)
        h.extend(ear.moved(about((sx * 0.07, 0.36, 0.09), rz(sx * twitch))))
        h.add(ball((sx * 0.055, 0.335, 0.195), (0.024, 0.03, 0.02)), INK, FLAT)
        h.add(bead(v3(sx * 0.049, 0.347, 0.214), 0.0075), WHITE, FLAT)
        for dy in (-0.02, 0.008, 0.036):
            h.add(tube([v3(sx * 0.02, 0.27, 0.28), v3(sx * 0.17, 0.27 + dy, 0.26)], 0.0022, sides=4), INK, FLAT)
    s.extend(h.moved(about((0, 0.23, 0.07), rx(-look_up))))
    sway = 0.07 * math.sin(t * 3.4)
    tail = bezier((0, 0.09, -0.19), (0.14, 0.01, -0.36), (-0.12 + sway, 0.04, -0.42), (0.04 + sway, 0.24, -0.47), 18)
    s.add(tube(tail, np.linspace(0.024, 0.007, 18), sides=8), EAR)
    return s


# ---------------------------------------------------------------- things
def fruit(t: float = 0.0) -> Soup:
    """the divine fruit, about 0.3 tall, centred on the origin"""
    s = Soup()
    pts, nrm, faces = ball((0, 0, 0), (0.125, 0.15, 0.115), detail=(28, 20))
    pts = pts + np.stack([0.03 * np.clip(-pts[:, 1] / 0.15, 0, 1) ** 2, np.zeros(len(pts)), np.zeros(len(pts))], -1).astype(F32)
    k = np.clip((pts[:, 0] * 2.2 - pts[:, 1] * 2.6) + 0.45, 0, 1)[:, None]
    colour = rgb(255, 214, 40) * (1 - k) + rgb(240, 104, 30) * k
    s.add((pts, nrm, faces), colour.astype(F32))
    s.add(tube([v3(0, 0.14, 0), v3(0.004, 0.185, 0), v3(0.02, 0.215, 0)], 0.012, sides=8), BROWN)
    leaf = bezier((0.01, 0.19, 0), (0.06, 0.26, 0.02), (0.12, 0.25, 0.02), (0.17, 0.20, 0.01), 10)
    s.add(tube(leaf, 0.052 * np.sin(np.linspace(0.15, math.pi - 0.15, 10)), sides=8, flat_axis=(0, 0, 1), flat=0.18), rgb(70, 160, 60))
    return s


def diya(t: float = 0.0, phase: float = 0.0, lit: float = 1.0) -> Soup:
    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.06, 0.005), (0.11, 0.05), (0.125, 0.085), (0.105, 0.085), (0.0, 0.07)], sides=18), rgb(176, 92, 40))
    s.add(torus((0, 0.085, 0), 0.115, 0.012, n=24, k=6), GOLD)
    if lit > 0:
        f = lit * (1 + 0.12 * math.sin(t * 13 + phase) + 0.07 * math.sin(t * 29 + phase * 2))
        lean = 0.012 * math.sin(t * 7 + phase)
        s.add(tube(bezier((0, 0.08, 0.02), (0.045 * f, 0.115, 0.02), (0.01, 0.155, 0.02), (lean, 0.08 + 0.135 * f, 0.02), 10),
                   0.036 * f * np.sin(np.linspace(0.25, math.pi - 0.02, 10)), sides=10), rgb(255, 166, 30), FLAT)
        s.add(ball((lean * 0.4, 0.115, 0.05), (0.014 * f, 0.03 * f, 0.012)), rgb(255, 246, 180), FLAT)
    return s


def worlds(t: float, grow: float, radius: float = 0.55) -> Soup:
    """little planets turning about the origin"""
    s = Soup()
    if grow <= 0:
        return s
    s.add(torus((0, 0, 0), radius * grow, 0.008, rx(math.pi / 2), n=72, k=5), rgb(255, 226, 140), FLAT)
    colours = (rgb(70, 140, 220), rgb(90, 180, 100), rgb(236, 130, 50), rgb(150, 100, 200), rgb(220, 70, 60), rgb(250, 205, 70), rgb(70, 190, 190))
    for i, colour in enumerate(colours):
        a = i * 2 * math.pi / len(colours) + t * 0.9
        p = v3(math.cos(a) * radius * grow, math.sin(a) * radius * grow, 0.02 * math.sin(3 * a))
        s.add(ball(p, 0.082 * grow), colour, ROCK)
        if i % 3 == 0:
            s.add(torus(p, 0.125 * grow, 0.012 * grow, rx(1.1) @ rz(0.4), n=32, k=5), CREAM, FLAT)
    return s


def petals(u: float, centre=(0, 0, 0), n: int = 130, keep=None) -> Soup:
    rng = np.random.default_rng(7)
    s = Soup()
    colours = (ORANGE, YELLOW, RED, PINK)
    centre = np.asarray(centre, F32)
    for i in range(n):
        x, z = rng.uniform(-2.2, 2.2), rng.uniform(-1.0, 2.2)
        y0, speed, phase, size = rng.uniform(1.9, 4.6), rng.uniform(0.5, 1.0), rng.uniform(0, 6.3), rng.uniform(0.035, 0.06)
        y = y0 - speed * u
        if y < 0.02:
            continue
        p = centre + v3(x + 0.12 * math.sin(u * 2 + phase), y, z + 0.08 * math.cos(u * 2.4 + phase))
        if keep is not None and not keep(p):
            continue
        turn = ry(phase + u * 2) @ rz(0.7 * math.sin(u * 3 + phase))
        s.add(ball(p, (size, size * 0.22, size * 0.6), turn, detail=(8, 4)), colours[i % 4])
    return s


# ---------------------------------------------------------------- Kailasa
def _ground_height(x, z):
    far = np.clip((-z - 9) / 26, 0, 1)
    return -0.62 + far * 1.2 + 0.30 * np.sin(x * 0.33 + 1.7) * np.sin(z * 0.27) * np.clip((np.hypot(x, z) - 3) / 5, 0, 1)


def _ground(rng) -> Soup:
    xs, zs = np.linspace(-42, 42, 121), np.linspace(-62, 16, 115)
    gx, gz = np.meshgrid(xs, zs)
    gy = _ground_height(gx, gz) + rng.uniform(-0.05, 0.05, gx.shape)
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(F32)
    cols = len(xs)
    i = (np.arange(len(zs) - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    patch = np.sin(pts[:, 0] * 0.9) * np.sin(pts[:, 2] * 0.7 + 1) + 0.35 * np.sin(pts[:, 0] * 2.1 + pts[:, 2] * 1.7)
    grass, stone = np.clip((patch - 0.35) * 2.5, 0, 1)[:, None], np.clip((-patch - 0.55) * 2.5, 0, 1)[:, None]
    colour = rgb(228, 237, 247) * (1 - grass - stone) + rgb(160, 188, 148) * grass + rgb(182, 170, 164) * stone
    colour = colour.astype(F32)
    s = Soup()
    s.add((pts, None, faces), colour, GROUND)
    return s


def _mountain(rng, x, z, radius, high) -> Soup:
    rows, sides = 11, 18
    v = np.linspace(0, 1, rows)
    pts = []
    for k, f in enumerate(v):
        ang = np.linspace(0, 2 * math.pi, sides, endpoint=False) + k * 0.17
        r = radius * (1 - f) ** 1.15 * rng.uniform(0.74, 1.22, sides) + 0.02
        y = f * high + rng.uniform(-0.04, 0.04, sides) * high * (f < 0.98) - 0.8
        pts.append(np.stack([x + r * np.cos(ang), y, z + r * np.sin(ang)], -1))
    pts = np.concatenate(pts).astype(F32)
    i = (np.arange(rows - 1)[:, None] * sides + np.arange(sides)).ravel()
    j = (np.arange(rows - 1)[:, None] * sides + (np.arange(sides) + 1) % sides).ravel()
    faces = np.concatenate([np.stack([i, i + sides, j + sides], -1), np.stack([i, j + sides, j], -1)])
    mid_h = (pts[faces].mean(axis=1)[:, 1] + 0.8) / high
    snow = mid_h + rng.uniform(-0.11, 0.11, len(faces)) > 0.50
    shade = rng.uniform(0.92, 1.06, (len(faces), 1))
    colour = (np.where(snow[:, None], rgb(240, 246, 255), rgb(118, 138, 176)) * shade).astype(F32)
    s = Soup()
    s.add((pts, None, faces), colour, SNOW)
    return s


def _deodar(rng, x, z, k) -> Soup:
    s = Soup()
    y = float(_ground_height(np.float32(x), np.float32(z))) - 0.05
    s.add(frustum((x, y, z), (x, y + 0.7 * k, z), 0.09 * k, 0.07 * k, sides=7), rgb(122, 78, 52), BARK)
    greens = (rgb(46, 112, 88), rgb(58, 130, 92), rgb(38, 96, 84))
    green, group = greens[int(rng.integers(3))], None
    for t in range(5):
        base, r = y + (0.45 + 0.42 * t) * k, (0.78 - 0.13 * t) * k
        prof = [(r, 0.0), (r * 0.28, 0.42 * k), (0.0, 0.62 * k)]
        group = s.add(lathe(prof, (x, base, z), sides=9, m=None), green, FOLIAGE, oid=group)
        if t > 2:
            s.add(lathe([(r * 0.34, 0.40 * k), (0.0, 0.66 * k)], (x, base, z), sides=9), rgb(236, 244, 252), SNOW)
    return s


def _cloud(rng, x, y, z, k) -> Soup:
    s = Soup()
    group = None
    for dx, dy, r in ((-1.1, -0.1, 0.6), (-0.4, 0.15, 0.85), (0.45, 0.05, 0.75), (1.15, -0.12, 0.5), (0.05, -0.2, 0.7)):
        group = s.add(ball((x + dx * k, y + dy * k, z + rng.uniform(-0.2, 0.2)), (r * k, r * k * 0.62, r * k * 0.6), detail=(16, 10)),
                      rgb(250, 252, 255), CLOUD, oid=group)
    return s


def _ledge(rng) -> Soup:
    """the flat rock the family sits on; its top is y = 0"""
    s = Soup()
    sides = 46
    ang = np.linspace(0, 2 * math.pi, sides, endpoint=False)
    wob = rng.uniform(0.93, 1.07, sides)
    rings = [(0.001, 0.0, 1.0), (2.30, 0.0, 1.0), (2.42, -0.10, 1.0), (2.25, -0.38, 1.0), (1.95, -0.85, 1.0)]
    pts = np.concatenate([np.stack([np.cos(ang) * r * (wob if r > 0.1 else 1), np.full(sides, y),
                                    np.sin(ang) * r * (wob if r > 0.1 else 1) * 0.92 + 0.25], -1) for r, y, _ in rings]).astype(F32)
    i = (np.arange(len(rings) - 1)[:, None] * sides + np.arange(sides)).ravel()
    j = (np.arange(len(rings) - 1)[:, None] * sides + (np.arange(sides) + 1) % sides).ravel()
    faces = np.concatenate([np.stack([i, i + sides, j + sides], -1), np.stack([i, j + sides, j], -1)])
    mid = pts[faces].mean(axis=1)
    top = mid[:, 1] > -0.02
    colour = np.where(top[:, None], rgb(206, 172, 138), rgb(156, 118, 96) * rng.uniform(0.9, 1.08, (len(faces), 1)))
    s.add((pts, None, faces), colour.astype(F32), ROCK)
    for r, wide in ((1.95, 0.022), (1.80, 0.010)):
        s.add(torus((0, 0.0, 0.25), r, wide, n=90, k=5, squash=(1, 0.92)), rgb(236, 180, 80))
    return s


def kailasa(seed: int = 4) -> Soup:
    rng = np.random.default_rng(seed)
    s = Soup()
    s.extend(_ground(rng))
    s.extend(_ledge(rng))
    for x, z, r, h in ((-2, -58, 17, 15), (-23, -50, 13, 10), (19, -53, 14, 11), (10, -70, 16, 19), (-15, -72, 15, 15),
                       (34, -46, 12, 8), (-38, -42, 12, 8), (30, -68, 15, 13), (-33, -66, 14, 12)):
        s.extend(_mountain(rng, x, z, r, h))
    placed = 0
    while placed < 74:
        x, z = rng.uniform(-18, 18), rng.uniform(-24, 3)
        if math.hypot(x, z) < 4.4 or (z > -6 and abs(x) < 3.6):
            continue
        s.extend(_deodar(rng, float(x), float(z), float(rng.uniform(0.7, 1.55))))
        placed += 1
    for _ in range(110):
        a, r = rng.uniform(0, 2 * math.pi), rng.uniform(2.45, 7.0) if _ % 4 else rng.uniform(2.35, 2.8)
        x, z = math.cos(a) * r, math.sin(a) * r * 0.92 + 0.25
        size = rng.uniform(0.08, 0.34)
        s.add(rock((x, float(_ground_height(np.float32(x), np.float32(z))) + size * 0.3, z), (size, size * 0.75, size), rng),
              rgb(150, 136, 130) * rng.uniform(0.9, 1.1), ROCK)
    for n in range(520):
        a = rng.uniform(0, 2 * math.pi)
        onledge = n < 170
        r = rng.uniform(1.95, 2.26) if onledge else rng.uniform(2.5, 8.5)
        x, z = math.cos(a) * r, math.sin(a) * r * 0.92 + 0.25
        if onledge and -1.2 < a - math.pi / 2 < 1.2 and r < 2.15:
            continue
        y = 0.0 if onledge else float(_ground_height(np.float32(x), np.float32(z)))
        green = (rgb(86, 148, 78), rgb(116, 168, 84), rgb(62, 120, 78))[n % 3]
        base = v3(x, y, z)
        blades, faces = [], []
        for b in range(5):
            lean = v3(rng.uniform(-0.08, 0.08), rng.uniform(0.09, 0.20), rng.uniform(-0.08, 0.08))
            side = v3(rng.uniform(-0.02, 0.02), 0, rng.uniform(-0.02, 0.02)) + v3(0.014, 0, 0)
            blades.extend([base - side, base + side, base + lean])
            faces.append((3 * b, 3 * b + 1, 3 * b + 2))
        s.add((np.array(blades, F32), None, np.array(faces)), green, FOLIAGE)
        if n % 5 == 0:
            top = base + v3(0.02, rng.uniform(0.11, 0.2), 0.02)
            colour = (WHITE, PINK, YELLOW, ORANGE)[int(rng.integers(4))]
            petal = s.add(ball(top, (0.036, 0.014, 0.036), detail=(8, 5)), colour)
            s.add(bead(top + v3(0, 0.016, 0), 0.013), YELLOW, oid=petal + 400000)
    for x, y, z, k in ((-9, 8.5, -24, 1.5), (8, 11, -30, 2.0), (-3, 14, -34, 1.6), (15, 7.5, -22, 1.2), (-17, 12, -30, 1.8),
                       (2, 9.2, -40, 1.7), (-24, 7, -26, 1.3), (22, 13, -36, 1.9)):
        s.extend(_cloud(rng, x, y, z, k))
    return s


def lamp_ring() -> list[np.ndarray]:
    """where the small lamps stand around the ledge"""
    return [place((math.cos(a) * 2.02, 0.0, math.sin(a) * 2.02 * 0.92 + 0.25)) for a in np.linspace(0.25, math.pi - 0.25, 6)]


__all__ = ["box", "diya", "fruit", "ganesha", "kailasa", "kumara", "lamp_ring", "mouse", "parvati", "peacock",
           "petals", "shiva", "trishul", "worlds"]
