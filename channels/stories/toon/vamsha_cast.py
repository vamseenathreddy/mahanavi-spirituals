"""Cast and sets for the film of Sri Rama's family line (vamsha_film): kings, sages, Brahma, Surya and his
horses, Matsya and Manu's boat, Ravana, a demon, the earth, Ganga coming down, and the places they stand in.
Like cast.py, every figure stands on y = 0, faces +z and is moved into place by the scene."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import homes
from channels.stories.toon.cast import (
    BROWN,
    CLOTH,
    CLOUD,
    CREAM,
    FAIR,
    FLAT,
    GOLD,
    GREEN,
    HAIR,
    INK,
    MAROON,
    ORANGE,
    PINK,
    RED,
    ROCK,
    TEAL,
    WHITE,
    YELLOW,
    about,
    arm,
    beads,
    crown,
    face,
    surface,
)
from channels.stories.toon.engine import (
    F32,
    Soup,
    ball,
    basis,
    bead,
    bezier,
    box,
    capsule,
    disc,
    frustum,
    lathe,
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

SAFFRON = rgb(236, 118, 30)
GREYHAIR, WHITEHAIR = rgb(178, 170, 162), rgb(238, 234, 226)
WOOD = rgb(160, 100, 52)

ARMS = {  # elbow, wrist on the figure's +x side; the other side is its mirror
    "down": ((0.30, 0.80, 0.03), (0.33, 0.60, 0.10)),
    "fold": ((0.29, 0.79, 0.14), (0.030, 0.90, 0.27)),
    "bless": ((0.37, 0.84, 0.10), (0.31, 1.04, 0.24)),
    "raise": ((0.38, 1.12, 0.06), (0.41, 1.40, 0.14)),
    "point": ((0.38, 0.98, 0.14), (0.50, 1.14, 0.42)),
    "hold": ((0.30, 0.80, 0.12), (0.12, 0.82, 0.30)),
    "chest": ((0.30, 0.82, 0.14), (0.06, 0.94, 0.24)),
    "out": ((0.40, 0.86, 0.08), (0.53, 0.82, 0.30)),
}


def moved(s: Soup, pos=(0, 0, 0), yaw: float = 0.0, scale: float = 1.0) -> Soup:
    from channels.stories.toon.engine import place

    return s.moved(place(pos, yaw, scale))


def head(skin=FAIR, *, hair=HAIR, moustache=HAIR, beard=None, beard_len=0.06, crown_k=1.0, jata=False, angry=False,
         closed=False, open_mouth=0.0, tilak=True, earrings=True) -> Soup:
    """a head about its own middle, facing +z"""
    h = Soup()
    centre, radii = v3(0, 0, 0), v3(0.166, 0.180, 0.158)
    h.add(ball(centre, radii, detail=(32, 22)), skin)
    cap = h.add(ball((0, 0.052, -0.066), (0.180, 0.160, 0.160)), hair)
    for sx in (-1, 1):
        lock = bezier((sx * 0.152, 0.035, -0.05), (sx * 0.205, -0.085, -0.06), (sx * 0.160, -0.175, -0.04),
                      (sx * 0.210, -0.230, -0.02), 10)
        h.add(tube(lock, np.linspace(0.050, 0.020, 10), sides=8), hair, oid=cap)
        if earrings:
            h.add(torus((sx * 0.176, -0.060, 0.004), 0.028, 0.010, rx(math.pi / 2), n=16, k=6), GOLD)
            h.add(bead(v3(sx * 0.178, -0.100, 0.008), 0.014), RED)
    face(h, centre, radii, 0.066, 0.0, 0.030, closed=closed, mouth_y=-0.095, mouth_w=0.046, open_mouth=open_mouth,
         brows=not angry)
    if angry:  # brows that come down to the middle
        for sx in (-1, 1):
            h.add(tube([surface(centre, radii, sx * 0.028, 0.040, 0.012), surface(centre, radii, sx * 0.066, 0.068, 0.012),
                        surface(centre, radii, sx * 0.112, 0.074, 0.01)], 0.0085, sides=6), INK, FLAT)
    h.add(ball(surface(centre, radii, 0, -0.042, 0.006), (0.021, 0.029, 0.023)), np.clip(np.asarray(skin) * 0.90, 0, 1))
    if tilak:
        h.add(tube([surface(centre, radii, 0, y, 0.014) for y in (0.050, 0.075, 0.098)], 0.0070, sides=6), RED, FLAT)
        for sx in (-1, 1):
            h.add(tube([surface(centre, radii, sx * 0.022 * k, y, 0.012) for k, y in ((0.35, 0.050), (1.0, 0.068), (1.05, 0.098))],
                       0.0060, sides=6), WHITE, FLAT)
    if moustache is not None:
        for sx in (-1, 1):
            pts = [surface(centre, radii, sx * x, y, 0.014) for x, y in ((0.004, -0.066), (0.042, -0.074), (0.074, -0.066))]
            pts.append(surface(centre, radii, sx * 0.096, -0.048, 0.012))
            h.add(tube(pts, [0.016, 0.013, 0.008, 0.003], sides=8), moustache, FLAT if moustache is INK else 0)
    if beard is not None:
        tuft = None
        for a in np.linspace(-1.35, 1.35, 13):
            p = surface(centre, radii, 0.138 * math.sin(a), -0.108 - 0.050 * math.cos(a), -0.004)
            tuft = h.add(ball(p, (0.040, 0.040, 0.030), detail=(12, 9)), beard, oid=tuft)
        h.add(ball((0, -0.170, 0.096), (0.096, 0.072, 0.050), detail=(18, 12)), beard, oid=tuft)
        h.add(frustum((0, -0.180, 0.096), (0, -0.215 - beard_len * 2.2, 0.150), 0.090, 0.006, sides=14), beard, oid=tuft)
    if crown_k:
        crown(h, (0, 0.137, -0.033), 0.96 * crown_k)
        h.add(lathe([(0.062 * crown_k, 0.0), (0.040 * crown_k, 0.07 * crown_k), (0.0, 0.14 * crown_k)],
                    (0, 0.137 + 0.238 * crown_k, -0.033), sides=14), GOLD)
        h.add(bead(v3(0, 0.137 + 0.385 * crown_k, -0.033), 0.026 * crown_k), RED)
    if jata:  # matted hair tied up on the head
        for y, r in ((0.185, 0.110), (0.285, 0.078), (0.350, 0.050)):
            h.add(ball((0, y, -0.040), (r, r * 0.80, r), detail=(18, 12)), hair, oid=cap)
        h.add(torus((0, 0.205, -0.040), 0.108, 0.020, n=28, k=6), BROWN)
    return h


def person(t: float = 0.0, left="down", right="down", *, skin=FAIR, dhoti=YELLOW, sash=RED, crown_k=1.0, moustache=HAIR,
           beard=None, beard_len=0.06, hair=HAIR, jata=False, rudraksha=False, garland=False, angry=False, closed=False,
           open_mouth=0.0, nod=0.0, turn=0.0, step=0.0, with_head=True, tilak=True, cape=None) -> Soup:
    """a man about 1.75 tall with a crown"""
    s = Soup()
    for sx in (-1, 1):
        swing = math.sin(step + (0 if sx > 0 else math.pi)) if step else 0.0
        lift, ahead = max(0.0, swing) * 0.07, swing * 0.12
        hip, knee = v3(sx * 0.100, 0.66, 0.0), v3(sx * 0.118, 0.36 + lift * 0.5, 0.025 + ahead * 0.6)
        ankle = v3(sx * 0.125, 0.085 + lift, ahead)
        oid = s.add(capsule(hip, knee, 0.105, 0.076), dhoti, CLOTH)
        s.add(capsule(knee, ankle, 0.070, 0.048), dhoti, CLOTH, oid=oid)
        s.add(ball(ankle + v3(0, -0.038, 0.058), (0.062, 0.042, 0.108), detail=(16, 10)), skin)
        s.add(torus(ankle + v3(0, -0.004, 0), 0.050, 0.012, n=16, k=6), GOLD)
    u = Soup()
    if cape is not None:  # a shawl hanging down the back
        u.add(tube([v3(0, 1.085, -0.095), v3(0, 0.86, -0.175), v3(0, 0.58, -0.215), v3(0, 0.28, -0.235)], [0.19, 0.22, 0.25, 0.27],
                   sides=18, flat_axis=(0, 0, 1), flat=0.14), cape, CLOTH)
    u.add(lathe([(0.195, 0.54), (0.182, 0.63), (0.150, 0.72)], scale=(1, 1, 0.80), smooth=True), dhoti, CLOTH)
    u.add(torus((0, 0.545, 0), 0.196, 0.018, squash=(1, 0.8)), sash)
    u.add(box((0, 0.545, 0.160), (0.095, 0.24, 0.034), rx(-0.1)), sash, CLOTH)
    u.add(torus((0, 0.715, 0), 0.150, 0.028, squash=(1, 0.78)), GOLD if crown_k else sash)
    u.add(lathe([(0.138, 0.70), (0.145, 0.80), (0.190, 0.94), (0.208, 1.03), (0.168, 1.085), (0.060, 1.11)],
                scale=(1, 1, 0.70), smooth=True), skin)
    u.add(frustum((0, 1.095, 0), (0, 1.17, 0), 0.062, 0.062), skin)
    drape = bezier((-0.180, 1.070, 0.060), (-0.060, 0.975, 0.200), (0.085, 0.820, 0.170), (0.150, 0.700, 0.085), 16)
    u.add(tube(drape, 0.040, sides=10, flat_axis=(0, 0, 1), flat=0.30), sash, CLOTH)
    thread = bezier((0.165, 1.075, 0.070), (0.060, 0.985, 0.200), (-0.085, 0.830, 0.170), (-0.140, 0.715, 0.095), 16)
    u.add(tube(thread, 0.006, sides=5), CREAM, FLAT)
    if crown_k:
        beads(u, [v3(0.125 * a, 1.075 - 0.095 * (1 - a * a), 0.085 + 0.072 * (1 - a * a)) for a in np.linspace(-1, 1, 15)],
              0.019, GOLD)
        beads(u, [v3(0.140 * a, 1.075 - 0.190 * (1 - a * a), 0.085 + 0.085 * (1 - a * a)) for a in np.linspace(-1, 1, 23)],
              0.012, GOLD)
    if rudraksha:
        for spread, drop in ((0.11, 0.12), (0.15, 0.26)):
            beads(u, [v3(spread * a, 1.085 - drop * (1 - a * a), 0.085 + 0.090 * (1 - a * a)) for a in np.linspace(-1, 1, 21)],
                  0.018, BROWN)
    if garland:
        group = [None, None]
        for i, a in enumerate(np.linspace(-1, 1, 31)):
            p = v3(0.185 * a, 1.065 - 0.37 * (1 - a * a), 0.055 + 0.150 * math.sqrt(max(0.0, 1 - a * a)))
            group[i % 2] = u.add(bead(p, 0.030), (WHITE, rgb(236, 70, 90))[i % 2], oid=group[i % 2])
    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = ARMS[pose] if isinstance(pose, str) else pose
        wave = 0.012 * math.sin(t * 2.1 + sx)
        arm(u, (sx * 0.205, 1.015, 0), (sx * elbow[0], elbow[1], elbow[2]), (sx * wrist[0], wrist[1] + wave, wrist[2]),
            skin, 0.064)
    if with_head:
        h = head(skin, hair=hair, moustache=moustache, beard=beard, beard_len=beard_len, crown_k=crown_k, jata=jata,
                 angry=angry, closed=closed, open_mouth=open_mouth, tilak=tilak, earrings=crown_k > 0)
        h = h.moved(about((0, -0.16, 0), ry(turn) @ rx(nod)))
        u.extend(moved(h, (0, 1.325, 0.018)))
    s.extend(u)
    return s


def rishi(t: float = 0.0, left="bless", right="hold", *, beard=WHITEHAIR, dhoti=SAFFRON, **kw) -> Soup:
    """a sage: matted hair, beard, rudraksha beads, and the water pot in his hand"""
    s = person(t, left, right, dhoti=dhoti, sash=ORANGE, crown_k=0, moustache=beard, beard=beard, hair=beard, jata=True,
               rudraksha=True, **kw)
    if right == "hold":
        at = v3(0.12, 0.82, 0.36)
        s.add(lathe([(0.0, -0.085), (0.052, -0.070), (0.068, -0.020), (0.050, 0.035), (0.028, 0.052), (0.034, 0.072)], at,
                    sides=20, smooth=True), rgb(196, 128, 60))
        s.add(torus(at + v3(0, 0.085, 0), 0.044, 0.007, rx(math.pi / 2), arc=math.pi, start=math.pi, n=14, k=5), rgb(196, 128, 60))
    return s


def lotus(at, size: float = 1.0, colour=PINK) -> Soup:
    s = Soup()
    for ring, (n, r, y, tilt, c) in enumerate(((14, 0.50, 0.03, 0.30, colour), (12, 0.38, 0.09, 0.70, np.clip(colour * 1.12, 0, 1)),
                                              (10, 0.27, 0.13, 1.05, np.clip(colour * 1.24, 0, 1)))):
        for i in range(n):
            a = i * math.tau / n + ring * 0.22
            p = v3(math.cos(a) * r, y, math.sin(a) * r * 0.82)
            s.add(ball(p, (0.085, 0.028, 0.190), ry(math.pi / 2 - a) @ rx(-tilt), detail=(14, 8)), c)
    s.add(lathe([(0.0, 0.10), (0.34, 0.12), (0.36, 0.18), (0.30, 0.22), (0.0, 0.23)], scale=(1, 1, 0.82), smooth=True), YELLOW)
    return moved(s, at, 0.0, size)


def brahma(t: float = 0.0) -> Soup:
    """the creator: seated on the lotus, four arms, the three faces that can be seen, white beards"""
    s = Soup()
    skin = rgb(236, 150, 120)
    red = rgb(196, 40, 44)
    s.extend(lotus((0, 0, 0)))
    for sx in (-1, 1):
        oid = s.add(capsule((sx * 0.13, 0.34, -0.02), (sx * 0.40, 0.28, 0.14), 0.115, 0.085), red, CLOTH)
        s.add(capsule((sx * 0.40, 0.28, 0.14), (-sx * 0.08, 0.27 + 0.02 * (sx > 0), 0.30), 0.080, 0.050), red, CLOTH, oid=oid)
    s.add(ball((0, 0.34, -0.02), (0.22, 0.13, 0.19)), red, CLOTH)
    s.add(torus((0, 0.43, -0.01), 0.165, 0.028, squash=(1, 0.75)), GOLD)
    s.add(lathe([(0.155, 0.40), (0.145, 0.52), (0.200, 0.68), (0.215, 0.76), (0.170, 0.82), (0.060, 0.85)], scale=(1, 1, 0.70),
                smooth=True), skin)
    beads(s, [v3(0.13 * a, 0.81 - 0.12 * (1 - a * a), 0.085 + 0.07 * (1 - a * a)) for a in np.linspace(-1, 1, 17)], 0.017, GOLD)
    beads(s, [v3(0.15 * a, 0.81 - 0.24 * (1 - a * a), 0.085 + 0.08 * (1 - a * a)) for a in np.linspace(-1, 1, 25)], 0.011, GOLD)
    s.add(tube(bezier((-0.19, 0.82, 0.02), (-0.04, 0.68, 0.19), (0.10, 0.52, 0.16), (0.16, 0.42, 0.08), 16), 0.040, sides=10,
               flat_axis=(0, 0, 1), flat=0.28), YELLOW, CLOTH)
    s.add(frustum((0, 0.83, 0), (0, 0.93, 0), 0.075, 0.075), skin)
    arm(s, (-0.205, 0.765, 0.0), (-0.36, 0.55, 0.10), (-0.20, 0.54, 0.30), skin, 0.058)  # the book
    arm(s, (0.205, 0.765, 0.0), (0.36, 0.55, 0.10), (0.20, 0.54, 0.30), skin, 0.058)  # the water pot
    arm(s, (-0.205, 0.765, -0.06), (-0.46, 0.72, -0.06), (-0.52, 0.98, 0.04), skin, 0.052)  # the beads
    arm(s, (0.205, 0.765, -0.06), (0.46, 0.72, -0.06), (0.52, 0.98, 0.04), skin, 0.052)  # the ladle
    s.add(box((-0.19, 0.58, 0.37), (0.17, 0.085, 0.055), rz(0.12) @ rx(-0.3)), rgb(214, 160, 80))
    s.add(box((-0.19, 0.58, 0.401), (0.15, 0.060, 0.006), rz(0.12) @ rx(-0.3)), CREAM, FLAT)
    s.add(lathe([(0.0, -0.08), (0.050, -0.066), (0.065, -0.018), (0.046, 0.034), (0.026, 0.050), (0.033, 0.068)], (0.19, 0.60, 0.36),
                sides=18, smooth=True), GOLD)
    for i in range(16):
        a = i * math.tau / 16
        s.add(bead(v3(-0.54 + 0.055 * math.cos(a), 0.99 + 0.075 * math.sin(a), 0.09), 0.015), BROWN)
    s.add(tube([v3(0.52, 0.86, 0.06), v3(0.55, 1.18, 0.08)], 0.016, sides=8), GOLD)
    s.add(ball((0.556, 1.22, 0.08), (0.052, 0.040, 0.030)), GOLD)
    for sx, yaw in ((-1, -1.18), (1, 1.18), (0, 0.0)):
        h = head(skin, hair=WHITEHAIR, moustache=WHITEHAIR, beard=WHITEHAIR, beard_len=0.05, crown_k=0.78, earrings=True,
                 closed=False)
        s.extend(moved(h, (sx * 0.175, 1.045, -0.06 if sx else 0.015), yaw, 0.93 if sx else 1.0))
    return s


SILVER = rgb(214, 204, 190)


def horse(t: float = 0.0, colour=WHITE, mane=SILVER, *, phase: float = 0.0, gallop: float = 0.0,
          cloth=RED) -> Soup:
    """faces +z, about 1.25 to the tips of its ears"""
    s = Soup()
    body = s.add(capsule((0, 0.62, -0.34), (0, 0.66, 0.16), 0.170, 0.180, sides=18), colour)
    s.add(ball((0, 0.66, 0.17), (0.165, 0.175, 0.170)), colour, oid=body)
    neck = bezier((0, 0.70, 0.22), (0, 0.90, 0.36), (0, 1.00, 0.34), (0, 1.11, 0.39), 12)
    s.add(tube(neck, np.linspace(0.115, 0.066, 12), sides=14), colour, oid=body)
    s.add(ball((0, 1.125, 0.455), (0.072, 0.082, 0.130), rx(0.55), detail=(20, 14)), colour, oid=body)
    s.add(ball((0, 1.055, 0.555), (0.052, 0.052, 0.062)), np.clip(colour * 0.86, 0, 1), oid=body)
    for sx in (-1, 1):
        s.add(ball((sx * 0.064, 1.165, 0.470), (0.016, 0.022, 0.018)), INK, FLAT)
        s.add(bead(v3(sx * 0.070, 1.172, 0.485), 0.0055), WHITE, FLAT)
        s.add(bead(v3(sx * 0.026, 1.065, 0.612), 0.010), INK, FLAT)
        s.add(frustum((sx * 0.040, 1.185, 0.400), (sx * 0.058, 1.300, 0.392), 0.030, 0.003, sides=8), colour, oid=body)
    for i in range(1, 12, 1):
        s.add(ball(neck[i] + v3(0, 0.035, -0.072), (0.028, 0.062, 0.048), rx(-0.6), detail=(10, 8)), mane)
    s.add(ball((0, 1.215, 0.455), (0.030, 0.055, 0.035), rx(0.8)), mane)
    s.add(torus((0, 1.075, 0.535), 0.066, 0.010, rx(1.15), n=20, k=5), cloth)
    s.add(tube([v3(0.064, 1.08, 0.53), v3(0.09, 1.02, 0.30), v3(0.02, 0.86, 0.05)], 0.008, sides=5), cloth)
    s.add(tube([v3(-0.064, 1.08, 0.53), v3(-0.09, 1.02, 0.30), v3(-0.02, 0.86, 0.05)], 0.008, sides=5), cloth)
    for x, z in ((-0.095, 0.17), (0.095, 0.17), (-0.095, -0.32), (0.095, -0.32)):
        ph = phase + t * 9 * gallop + (0 if (x > 0) == (z > 0) else math.pi)
        lift, fwd = max(0.0, math.sin(ph)) * 0.12 * gallop, math.cos(ph) * 0.09 * gallop
        hip, knee, hoof = v3(x, 0.60, z), v3(x, 0.33 + lift, z + 0.02 + fwd * 0.5), v3(x, 0.060 + lift, z + fwd)
        oid = s.add(capsule(hip, knee, 0.062, 0.040, sides=10), colour)
        s.add(capsule(knee, hoof, 0.036, 0.028, sides=10), colour, oid=oid)
        s.add(frustum(hoof + v3(0, -0.055, 0), hoof + v3(0, 0.0, 0), 0.046, 0.032, sides=12), rgb(90, 66, 52))
    s.add(tube(bezier((0, 0.72, -0.48), (0, 0.74, -0.68), (0, 0.48, -0.72), (0, 0.28 + 0.03 * math.sin(t * 3), -0.66), 14),
               np.linspace(0.055, 0.024, 14), sides=10), mane)
    s.add(ball((0, 0.815, -0.07), (0.185, 0.040, 0.190)), cloth, CLOTH)
    s.add(torus((0, 0.805, -0.07), 0.176, 0.012, squash=(1, 1.04), n=30, k=5), GOLD)
    return s


def sun_disc(t: float, at=(0, 1.35, -0.55), r: float = 0.52) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    s.add(disc(at, r, r, n=48), rgb(255, 214, 66), FLAT)
    s.add(disc(at + v3(0, 0, 0.004), r * 0.82, r * 0.82, n=48), rgb(255, 232, 130), FLAT)
    for i in range(32):
        a = i * math.tau / 32 + t * 0.16
        out = v3(math.cos(a), math.sin(a), 0)
        long = 0.34 if i % 2 else 0.20
        s.add(frustum(at + out * (r * 1.06), at + out * (r * 1.06 + long * (1 + 0.14 * math.sin(t * 4 + i))), 0.034, 0.002,
                      sides=6), rgb(255, 170, 40) if i % 2 else rgb(255, 206, 60), FLAT)
    return s


def wheel(at, r: float = 0.24, t: float = 0.0) -> Soup:
    """a chariot wheel facing +z"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(torus(at, r, 0.030, rx(math.pi / 2), n=36, k=8), GOLD)
    s.add(torus(at, r * 0.82, 0.012, rx(math.pi / 2), n=36, k=6), RED)
    for i in range(8):
        a = i * math.tau / 8 + t * 2.0
        s.add(capsule(at, at + v3(math.cos(a) * r, math.sin(a) * r, 0), 0.015, 0.012, sides=6), GOLD)
    s.add(ball(at, (0.055, 0.055, 0.04)), RED)
    return s


def chariot(t: float) -> Soup:
    """the front of a chariot; whoever rides stands at y = 0.62"""
    s = Soup()
    s.add(box((0, 0.57, -0.06), (0.92, 0.09, 0.50)), GOLD)
    s.add(box((0, 0.66, 0.17), (0.80, 0.12, 0.05)), RED)
    s.add(torus((0, 0.725, 0.17), 0.40, 0.018, rx(math.pi / 2), arc=math.pi, start=0, n=30, k=6, squash=(1, 0.30)), GOLD)
    for sx in (-1, 1):
        s.add(capsule((sx * 0.43, 0.56, 0.17), (sx * 0.43, 0.86, 0.17), 0.024, sides=10), GOLD)
        s.add(bead(v3(sx * 0.43, 0.90, 0.17), 0.045), RED)
        s.extend(wheel((sx * 0.62, 0.40, 0.05), 0.27, t * sx))
    return s


def matsya(t: float = 0.0) -> Soup:
    """the great golden fish with its horn; about 1.9 long, its middle at the origin, head towards +x"""
    s = Soup()
    pts, nrm, faces = ball((0, 0, 0), (0.66, 0.27, 0.22), detail=(56, 36))
    k = np.clip(0.5 - pts[:, 1] / 0.36, 0, 1)[:, None]
    ripple = (np.sin(pts[:, 0] * 46) * np.sin(pts[:, 1] * 52) > 0.3)[:, None]
    colour = rgb(246, 170, 38) * (1 - k) + rgb(255, 232, 130) * k
    colour = np.where(ripple, colour * 0.84, colour).astype(F32)
    body = s.add((pts, nrm, faces), colour)
    s.add(ball((0.42, -0.005, 0), (0.30, 0.245, 0.205), detail=(30, 20)), rgb(252, 188, 52), oid=body)
    wag = 0.09 * math.sin(t * 5.0)
    for up in (1, -1):
        s.add(tube(bezier((-0.58, 0, 0), (-0.74, up * 0.05, wag * 0.4), (-0.86, up * 0.20, wag), (-1.00, up * 0.36, wag * 1.4), 14),
                   np.linspace(0.060, 0.150, 14) * np.sin(np.linspace(0.6, math.pi - 0.12, 14)), sides=10, flat_axis=(0, 0, 1),
                   flat=0.16), ORANGE)
    s.add(tube(bezier((0.20, 0.23, 0), (0.06, 0.50, 0), (-0.18, 0.47, 0), (-0.40, 0.20, 0), 14),
               0.085 * np.sin(np.linspace(0.2, math.pi - 0.2, 14)), sides=8, flat_axis=(0, 0, 1), flat=0.16), ORANGE)
    s.add(tube(bezier((0.22, -0.08, 0.20), (0.10, -0.20, 0.30), (-0.02, -0.27, 0.30), (-0.16, -0.26, 0.26), 12),
               0.070 * np.sin(np.linspace(0.3, math.pi - 0.2, 12)), sides=8, flat_axis=(0, 0, 1), flat=0.18), ORANGE)
    s.add(ball((0.54, 0.055, 0.176), (0.066, 0.070, 0.030)), WHITE, FLAT)
    s.add(ball((0.56, 0.050, 0.204), (0.036, 0.040, 0.016)), INK, FLAT)
    s.add(bead(v3(0.574, 0.068, 0.220), 0.011), WHITE, FLAT)
    s.add(tube(bezier((0.72, -0.045, 0.03), (0.66, -0.085, 0.17), (0.56, -0.088, 0.21), (0.50, -0.070, 0.19), 10), 0.011,
               sides=6), MAROON, FLAT)
    s.add(tube(bezier((0.56, 0.21, 0), (0.64, 0.34, 0), (0.76, 0.42, 0), (0.78, 0.60, 0), 14), np.linspace(0.060, 0.004, 14),
               sides=10), rgb(255, 222, 92))
    return s


def boat(t: float = 0.0) -> Soup:
    """Manu's boat, about 1.4 long, its deck at y = 0"""
    s = Soup()
    pts, _, faces = ball((0, 0, 0), (0.70, 0.30, 0.32), detail=(48, 28))
    pts = pts.copy()
    pts[:, 1] = np.minimum(pts[:, 1], 0.015)
    s.add((pts, None, faces), WOOD, 3)
    s.add(torus((0, 0.02, 0), 0.69, 0.035, squash=(1, 0.46), n=64, k=8), rgb(116, 66, 34))
    for y in (-0.085, -0.17):
        s.add(torus((0, y, 0), 0.69 * math.sqrt(1 - (y / 0.30) ** 2), 0.014, squash=(1, 0.46), n=64, k=6), GOLD)
    for sx in (-1, 1):
        s.add(tube(bezier((sx * 0.64, 0.0, 0), (sx * 0.84, 0.08, 0), (sx * 0.86, 0.34, 0), (sx * 0.70, 0.38, 0), 14),
                   np.linspace(0.070, 0.022, 14), sides=10), WOOD, 3)
        s.add(bead(v3(sx * 0.70, 0.38, 0), 0.040), GOLD)
    s.add(frustum((-0.34, 0.0, -0.05), (-0.34, 1.12, -0.05), 0.022, 0.018, sides=10), WOOD)
    wave = 0.04 * math.sin(t * 4)
    s.add(tube(bezier((-0.34, 1.05, -0.05), (-0.52, 1.05 + wave, -0.02), (-0.66, 0.95 - wave, -0.04), (-0.82, 0.96 + wave, -0.02), 12),
               np.linspace(0.085, 0.012, 12), sides=8, flat_axis=(0, 0, 1), flat=0.10), SAFFRON, CLOTH)
    return s


def flood(t: float, seed: int = 5) -> Soup:
    """the great water, its surface about y = 0"""
    xs = np.linspace(-11, 11, 111)
    zs = np.linspace(-26, 3.6, 120)
    gx, gz = np.meshgrid(xs, zs)

    def height(x, z):
        calm = np.clip(1.0 - (z - 0.6) / 2.4, 0.25, 1.0)
        return (0.115 * np.sin(x * 1.25 + t * 1.6) * np.sin(z * 0.95 + t * 1.25) + 0.060 * np.sin(x * 2.6 - z * 1.8 + t * 2.4)
                + 0.030 * np.sin(x * 5.3 + z * 3.9 - t * 3.1)) * calm

    gy = height(gx, gz)
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(F32)
    dx = (height(gx + 0.02, gz) - gy) / 0.02
    dz = (height(gx, gz + 0.02) - gy) / 0.02
    nrm = unit(np.stack([-dx, np.ones_like(dx), -dz], -1).reshape(-1, 3).astype(F32))
    cols = len(xs)
    i = (np.arange(len(zs) - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    k = np.clip((gy + 0.16) / 0.32, 0, 1).reshape(-1, 1)
    colour = (rgb(22, 66, 118) * (1 - k) + rgb(66, 146, 190) * k).astype(F32)
    colour = np.where((gy.reshape(-1, 1) > 0.132), rgb(206, 234, 244), colour).astype(F32)
    s = Soup()
    s.add((pts, nrm, faces), colour)
    return s


def rain(t: float, n: int = 130, seed: int = 7) -> Soup:
    s = Soup()
    rng = np.random.default_rng(seed)
    spots = rng.uniform((-2.6, 0, -2.5), (2.6, 4.4, 1.0), (n, 3))
    for x, y, z in spots:
        fall = (y - t * 5.2) % 4.4
        s.add(frustum((x, fall, z), (x + 0.04, fall + 0.17, z), 0.0042, 0.0042, sides=4), rgb(196, 220, 244), FLAT)
    return s


def stars(seed: int = 2, n: int = 240, z: float = -12.0, wide: float = 8.0, low: float = -2.0, high: float = 11.0) -> Soup:
    s = Soup()
    rng = np.random.default_rng(seed)
    for _ in range(n):
        x, y = rng.uniform(-wide, wide), rng.uniform(low, high)
        r = float(rng.choice((0.016, 0.022, 0.030, 0.045), p=(0.45, 0.30, 0.19, 0.06)))
        c = (rgb(255, 255, 255), rgb(255, 232, 170), rgb(190, 214, 255))[rng.integers(3)]
        s.add(bead(v3(x, y, z + rng.uniform(-1.5, 1.5)), r), c, FLAT)
    return s


def halo(t: float, at, r: float = 0.62, n: int = 36, colour=(255, 206, 82)) -> Soup:
    """a slowly turning ring of light behind a figure"""
    s = Soup()
    at = np.asarray(at, F32)
    c = rgb(*colour)
    s.add(torus(at, r, 0.012, rx(math.pi / 2), n=72, k=6), c, FLAT)
    s.add(torus(at, r * 1.16, 0.006, rx(math.pi / 2), n=72, k=5), c, FLAT)
    for i in range(n):
        a = i * math.tau / n + t * 0.35
        s.add(bead(at + v3(math.cos(a) * r * 1.08, math.sin(a) * r * 1.08, 0), 0.020 if i % 3 else 0.030), c, FLAT)
    return s


def clouds_under(t: float, y: float = 0.0, seed: int = 9, n: int = 22, z: float = -0.6, wide: float = 2.2,
                 colour=(255, 244, 236)) -> Soup:
    """a floor of soft cloud"""
    s = Soup()
    rng = np.random.default_rng(seed)
    for i in range(n):
        x, zz = rng.uniform(-wide, wide), z + rng.uniform(-1.0, 0.9)
        drift = 0.06 * math.sin(t * 0.7 + i)
        for _ in range(4):
            off = rng.uniform((-0.28, -0.05, -0.2), (0.28, 0.07, 0.2))
            r = rng.uniform(0.16, 0.30)
            s.add(ball(v3(x + drift, y - 0.14, zz) + off.astype(F32), (r, r * 0.55, r * 0.8), detail=(14, 10)), rgb(*colour), CLOUD)
    return s


def tower(x: float, z: float, high: float, wide: float, wall=(244, 224, 188), roof=(214, 120, 62)) -> Soup:
    """a palace tower with a dome and a gold pot on top"""
    s = Soup()
    wall, roof = rgb(*wall), rgb(*roof)
    s.add(box((x, high / 2, z), (wide, high, wide * 0.7)), wall)
    for y in (high * 0.36, high * 0.70, high * 0.985):
        s.add(box((x, y, z), (wide * 1.12, 0.075, wide * 0.82)), GOLD)
    for row in (0.20, 0.53, 0.84):
        for k in (-1, 0, 1) if wide > 0.9 else (0,):
            wx = x + k * wide * 0.28
            s.add(box((wx, high * row, z + wide * 0.355), (wide * 0.14, high * 0.10, 0.02)), rgb(96, 46, 40), FLAT)
            s.add(disc((wx, high * row + high * 0.05, z + wide * 0.366), wide * 0.07, wide * 0.07), rgb(96, 46, 40), FLAT)
    r = wide * 0.50
    s.add(lathe([(r, 0.0), (r * 1.05, r * 0.30), (r * 0.86, r * 0.72), (r * 0.46, r * 1.02), (r * 0.10, r * 1.18), (0.0, r * 1.22)],
                (x, high + 0.03, z), sides=28, smooth=True), roof)
    s.add(lathe([(0.0, 0.0), (r * 0.16, r * 0.05), (r * 0.20, r * 0.18), (r * 0.08, r * 0.28), (r * 0.12, r * 0.36), (0.0, r * 0.56)],
                (x, high + r * 1.22, z), sides=16), GOLD)
    return s


def city(seed: int = 3) -> Soup:
    """Ayodhya: the palace towers, its wall and the paved ground before it"""
    s = Soup()
    s.extend(homes.ground(rgb(220, 186, 140), rgb(196, 160, 120), xs=(-16.0, 16.0), zs=(-14.0, 6.0), seed=seed))
    for x, z, high, wide in ((0.0, -8.6, 3.5, 2.0), (-2.45, -8.0, 2.5, 1.25), (2.45, -8.0, 2.5, 1.25), (-4.3, -9.4, 3.1, 1.2),
                             (4.3, -9.4, 3.1, 1.2), (-6.3, -8.4, 2.0, 1.3), (6.3, -8.4, 2.0, 1.3), (-1.35, -10.4, 4.6, 0.9),
                             (1.35, -10.4, 4.6, 0.9)):
        s.extend(tower(x, z, high, wide))
    for i in range(-30, 31):
        x = i * 0.34
        s.add(box((x, 0.66, -7.1), (0.20, 0.20, 0.26)), rgb(232, 206, 164))
    s.add(box((0, 0.28, -7.1), (21.0, 0.56, 0.24)), rgb(232, 206, 164))
    s.add(box((0, 0.56, -7.1), (21.0, 0.05, 0.30)), GOLD)
    s.add(box((0, 0.26, -6.95), (0.80, 0.52, 0.02)), rgb(110, 56, 38), FLAT)
    s.add(disc((0, 0.52, -6.94), 0.40, 0.36), rgb(110, 56, 38), FLAT)
    return s


def flag(t: float, at, high: float = 1.5, colour=SAFFRON, phase: float = 0.0) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    s.add(frustum(at, at + v3(0, high, 0), 0.022, 0.018, sides=8), WOOD)
    s.add(bead(at + v3(0, high + 0.03, 0), 0.040), GOLD)
    top = at + v3(0, high - 0.06, 0)
    wave = 0.05 * math.sin(t * 4.2 + phase)
    s.add(tube(bezier(top, top + v3(0.18, wave, 0.02), top + v3(0.36, -0.10 - wave, -0.02), top + v3(0.56, -0.08 + wave, 0), 14),
               np.linspace(0.135, 0.008, 14), sides=8, flat_axis=(0, 0, 1), flat=0.09), colour, CLOTH)
    return s


def toran(t: float, y: float = 2.42, z: float = -0.9, wide: float = 1.9) -> Soup:
    """a string of marigolds and mango leaves across the top"""
    s = Soup()
    for i in range(61):
        a = i / 60 * 2 - 1
        p = v3(a * wide, y - 0.22 * (1 - a * a) + 0.01 * math.sin(t * 2 + i), z)
        s.add(bead(p, 0.045), ORANGE if i % 4 < 2 else YELLOW)
        if i % 4 == 2:
            s.add(ball(p + v3(0, -0.10, 0), (0.028, 0.085, 0.010), detail=(10, 8)), GREEN)
    return s


def ravana(t: float = 0.0, *, open_mouth: float = 0.0, left="out", right="raise") -> Soup:
    """the ten-headed king of Lanka, a sword in his raised hand"""
    skin, dhoti = rgb(104, 122, 176), rgb(128, 20, 46)
    s = person(t, left, right, skin=skin, dhoti=dhoti, sash=GOLD, with_head=False)
    for k in range(-4, 6):
        if k == 0:
            continue
        d = abs(k)
        h = head(skin, moustache=HAIR, crown_k=0.82, angry=True, open_mouth=open_mouth * 0.7, tilak=True, earrings=d >= 4)
        x = math.copysign(0.130 + 0.200 * d, k)
        bob = 0.012 * math.sin(t * 3 + k)
        s.extend(moved(h, (x, 1.335 + 0.045 * d - 0.007 * d * d + bob, -0.040 - 0.030 * d), 0.11 * k, 0.76))
    s.extend(moved(head(skin, moustache=HAIR, crown_k=1.05, angry=True, open_mouth=open_mouth, tilak=True), (0, 1.33, 0.02)))
    _, wrist = ARMS[right]
    grip = v3(wrist[0], wrist[1], wrist[2] + 0.02)
    s.add(capsule(grip + v3(0, -0.05, 0), grip + v3(0, 0.07, 0), 0.022, sides=8), GOLD)
    s.add(box(grip + v3(0, 0.085, 0), (0.17, 0.028, 0.040)), GOLD)
    s.add(tube([grip + v3(0, 0.09, 0), grip + v3(0.02, 0.40, 0), grip + v3(0.07, 0.62, 0)], [0.052, 0.050, 0.004], sides=8,
               flat_axis=(0, 0, 1), flat=0.20), rgb(214, 224, 236))
    return s


def demon(t: float = 0.0, *, open_mouth: float = 0.8) -> Soup:
    """Dhundhu: huge, green-black, horned and fanged"""
    skin = rgb(88, 118, 82)
    s = person(t, "raise", "out", skin=skin, dhoti=rgb(52, 36, 40), sash=rgb(140, 60, 30), with_head=False)
    h = head(skin, hair=rgb(60, 28, 20), moustache=rgb(60, 28, 20), crown_k=0, angry=True, open_mouth=open_mouth, tilak=False,
             earrings=False)
    centre, radii = v3(0, 0, 0), v3(0.166, 0.180, 0.158)
    for sx in (-1, 1):
        h.add(tube(bezier((sx * 0.09, 0.13, 0.02), (sx * 0.24, 0.20, 0.02), (sx * 0.28, 0.32, 0.02), (sx * 0.20, 0.42, 0.04), 12),
                   np.linspace(0.052, 0.004, 12), sides=10), CREAM)
        h.add(frustum(surface(centre, radii, sx * 0.030, -0.088, 0.016), surface(centre, radii, sx * 0.034, -0.135, 0.030), 0.013,
                      0.001, sides=6), WHITE, FLAT)
        h.add(bead(surface(centre, radii, sx * 0.064, 0.0, 0.034), 0.014), RED, FLAT)
    rng = np.random.default_rng(13)
    for _ in range(30):
        a, b = rng.uniform(-math.pi, math.pi), rng.uniform(0.15, 1.35)
        out = v3(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b) - 0.6)
        h.add(frustum(out * 0.14, out * rng.uniform(0.24, 0.32), 0.035, 0.002, sides=6), rgb(60, 28, 20))
    s.extend(moved(h, (0, 1.325, 0.018)))
    for sx in (-1, 1):
        s.add(torus((sx * 0.205, 1.015, 0), 0.085, 0.022, rz(sx * 0.9), n=24, k=6), GOLD)
    return s


def globe(t: float, r: float = 0.44) -> Soup:
    """the earth, its middle at the origin"""
    s = Soup()
    s.add(ball((0, 0, 0), r, detail=(64, 44)), rgb(48, 132, 214))
    rng = np.random.default_rng(21)
    spin = t * 0.5
    for _ in range(16):
        lat, lon = rng.uniform(-0.9, 1.0), rng.uniform(-math.pi, math.pi) + spin
        for _ in range(5):
            la, lo = lat + rng.uniform(-0.22, 0.22), lon + rng.uniform(-0.25, 0.25)
            d = v3(math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo))
            w = rng.uniform(0.07, 0.13) * r / 0.44
            s.add(ball(d * (r - 0.004), (w, 0.014, w * 0.85), basis(d), detail=(12, 8)), rgb(72, 164, 82), oid=990001)
    s.add(torus((0, 0, 0), r * 1.30, 0.012, rx(0.30) @ rz(0.16), n=90, k=6), GOLD, FLAT)
    return s


def ganga(t: float, to=(0.0, 1.50, -0.02)) -> Soup:
    """the river coming down from the sky into Shiva's hair and flowing out on both sides"""
    s = Soup()
    to = np.asarray(to, F32)
    path = bezier((0.80, 4.20, -1.20), (0.75, 3.00, -0.55), (-0.45, 2.55, -0.10), to, 48)
    swell = 1 + 0.16 * np.sin(np.arange(48) * 0.85 - t * 11)
    s.add(tube(path, np.linspace(0.17, 0.085, 48) * swell, sides=16), rgb(120, 196, 250), CLOUD)
    s.add(tube(path + v3(0.02, 0, 0.09), np.linspace(0.055, 0.030, 48) * swell, sides=8), rgb(226, 246, 255), FLAT)
    rng = np.random.default_rng(4)
    for i in range(70):
        u = (t * 0.75 + i / 70) % 1.0
        k = u * 47
        a, f = int(k), k - int(k)
        p = path[a] * (1 - f) + path[min(47, a + 1)] * f
        off = rng.uniform(-0.19, 0.19, 3).astype(F32) * (1.0 - 0.5 * u)
        s.add(bead(p + off + v3(0, 0, 0.08), rng.uniform(0.012, 0.030)), rgb(240, 252, 255), FLAT)
    for i in range(46):
        life = (t * 1.6 + i / 46) % 1.0
        a = rng.uniform(-math.pi, math.pi)
        out = v3(math.cos(a) * 0.45 * life, 0.30 * life - 0.62 * life**2, math.sin(a) * 0.22 * life)
        s.add(bead(to + out, 0.028 * (1 - 0.6 * life)), rgb(226, 246, 255), FLAT)
    for sx in (-1, 1):
        side = bezier(to + v3(sx * 0.05, -0.02, 0), to + v3(sx * 0.42, 0.02, 0.02), to + v3(sx * 0.46, -0.55, 0.10),
                      v3(sx * 0.80, 0.04, 0.30), 30)
        flow = 1 + 0.22 * np.sin(np.arange(30) * 0.9 - t * 10)
        s.add(tube(side, np.linspace(0.030, 0.062, 30) * flow, sides=10), rgb(150, 214, 252), CLOUD)
    return s


def mound(at, seed: int, size: float = 0.34) -> Soup:
    """a heap of ash"""
    s = Soup()
    rng = np.random.default_rng(seed)
    at = np.asarray(at, F32)
    s.add(rock(at + v3(0, size * 0.20, 0), (size, size * 0.46, size * 0.9), rng, rough=0.16, levels=2), rgb(152, 146, 146), ROCK)
    for _ in range(7):
        p = at + v3(rng.uniform(-size, size), 0.04, rng.uniform(-size * 0.8, size))
        s.add(rock(p, (size * 0.18, size * 0.10, size * 0.16), rng, rough=0.3), rgb(176, 170, 168), ROCK)
    return s


def bow(t: float = 0.0, at=(-0.37, 0.10, 0.17)) -> Soup:
    """a tall bow held in the left hand"""
    s = Soup()
    x, y, z = at
    pts = bezier((x, y, z), (x - 0.215, y + 0.36, z + 0.02), (x - 0.215, y + 1.06, z + 0.02), (x, y + 1.44, z), 22)
    s.add(tube(pts, 0.024 * np.sin(np.linspace(0.35, math.pi - 0.35, 22)) + 0.008, sides=10), rgb(176, 112, 40), 3)
    for i in (4, 11, 17):
        s.add(torus(pts[i], 0.028, 0.010, rz(0.28 - 0.028 * i), n=16, k=6), GOLD)
    s.add(tube([pts[0], pts[-1]], 0.0035, sides=4), WHITE, FLAT)
    return s


__all__ = ["ARMS", "GREYHAIR", "SAFFRON", "TEAL", "WHITEHAIR", "boat", "bow", "brahma", "chariot", "city", "clouds_under",
           "demon", "flag", "flood", "ganga", "globe", "halo", "head", "horse", "lotus", "matsya", "mound", "moved",
           "person", "rain", "ravana", "rishi", "stars", "sun_disc", "toran", "tower", "wheel"]
