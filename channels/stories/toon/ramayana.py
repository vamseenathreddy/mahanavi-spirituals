"""Cast for the story of the squirrel and Sri Rama: Rama, the palm squirrel and the vanaras.
Like cast.py, every figure stands on y = 0, faces +z, and is moved into place by the scene."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import (
    BROWN,
    CLOTH,
    FLAT,
    GOLD,
    GREEN,
    HAIR,
    INK,
    MAROON,
    ORANGE,
    PINK,
    RED,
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

RAMA = rgb(108, 164, 218)
PITAMBARA = rgb(252, 198, 36)
SAFFRON = rgb(236, 118, 30)
FUR, FUR_BACK, BELLY = rgb(184, 130, 88), rgb(120, 80, 54), rgb(248, 232, 206)
STRIPE, SAND_ON_FUR = rgb(255, 244, 212), rgb(246, 214, 150)
EYE = rgb(34, 22, 20)
MFACE = rgb(240, 196, 154)
SKY_BLUE_DROP = rgb(170, 226, 252)


def _smooth(a: float, b: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def _mix(a, b, k: np.ndarray) -> np.ndarray:
    return a + (b - a) * k[:, None]


def painted(mesh, centre, back, along, *, stripes=0.0, sand=0.0, wet=0.0, shade=0.0, seed=1):
    """(mesh, colour per vertex) for a part of the squirrel, painted in its own frame.
    back points out of its back, along runs from head to tail; stripes is how far they have been drawn."""
    pts = mesh[0]
    d = pts - np.asarray(centre, F32)
    n = d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-9)
    on_back = n @ np.asarray(back, F32)
    colour = np.broadcast_to(FUR, pts.shape).astype(F32).copy()
    colour = _mix(colour, FUR_BACK, _smooth(0.0, 0.75, on_back + shade))
    colour = _mix(colour, BELLY, _smooth(0.30, 0.72, -on_back))
    if stripes > 0:
        along = np.asarray(along, F32)
        run = d @ along
        where = (run - run.min()) / (np.ptp(run) + 1e-9)  # 0 at the head end, 1 at the tail end
        drawn = _smooth(0.0, 0.08, stripes * 1.08 - where)
        for x0 in (-0.046, 0.0, 0.046):
            line = np.clip(1.7 - np.abs(d[:, 0] - x0) / 0.0085, 0, 1)
            colour = _mix(colour, STRIPE, line * drawn * _smooth(0.12, 0.45, on_back))
            edge = np.clip(1.4 - np.abs(np.abs(d[:, 0] - x0) - 0.019) / 0.006, 0, 1)
            colour = _mix(colour, FUR_BACK * 0.72, edge * drawn * _smooth(0.12, 0.45, on_back))
    if sand > 0:
        speck = np.random.default_rng(seed).uniform(0, 1, len(pts))
        colour = _mix(colour, SAND_ON_FUR, (speck < 0.34 * sand).astype(F32))
    if wet > 0:
        colour = colour * (1 - 0.22 * wet)
    return mesh, colour.astype(F32)


def _paw(s: Soup, at, r=0.024) -> None:
    oid = s.add(ball(at, (r, r * 0.8, r * 1.2), detail=(10, 8)), MFACE * 0.93)
    for k in (-1, 0, 1):
        s.add(bead(v3(at[0] + k * r * 0.55, at[1] - r * 0.15, at[2] + r * 1.1), r * 0.34), MFACE * 0.93, oid=oid)


def _squirrel_head(t: float, *, sand, wet, mouth, sad, tears, shut, look_up, tilt, turn) -> Soup:
    """the head, about (0, 0, 0)"""
    h = Soup()
    radii = v3(0.104, 0.096, 0.094)
    mesh, colour = painted(ball((0, 0, 0), radii, detail=(48, 32)), (0, 0, 0), (0, 0.55, -0.83), (0, -1, 0),
                           sand=sand, wet=wet, shade=-0.25, seed=5)
    colour = np.where(((mesh[0][:, 2] > 0.035) & (mesh[0][:, 1] < 0.004))[:, None], BELLY * (1 - 0.25 * wet), colour)
    h.add(mesh, colour.astype(F32))
    cheek = BELLY * (1 - 0.25 * wet)
    for sx in (-1, 1):
        h.add(ball((sx * 0.047, -0.030, 0.060), (0.040, 0.034, 0.036), detail=(16, 12)), cheek)
    h.add(ball((0, -0.018, 0.088), (0.033, 0.027, 0.028), detail=(16, 12)), cheek)
    h.add(ball((0, -0.006, 0.116), (0.014, 0.010, 0.009), detail=(10, 8)), rgb(214, 96, 100))
    if mouth > 0.08:
        h.add(ball((0, -0.042, 0.096), (0.018, 0.016 * mouth, 0.010), detail=(12, 8)), MAROON, FLAT)
    else:
        for sx in (-1, 1):
            h.add(tube([v3(0, -0.020, 0.116), v3(0, -0.034, 0.111), v3(sx * 0.018, -0.043 + 0.006 * sad, 0.100)],
                       0.0028, sides=5), MAROON, FLAT)
    h.add(box((0, -0.043 - 0.012 * mouth, 0.107), (0.020, 0.016, 0.004)), WHITE, FLAT)
    for sx in (-1, 1):
        eye = v3(sx * 0.047, 0.020, 0.076)
        if shut:
            h.add(tube([eye + v3(0.026 * a, -0.010 * (1 - a * a), 0.016 - 0.004 * a * a) for a in (-1, -0.5, 0, 0.5, 1)],
                       0.0048, sides=6), EYE, FLAT)
        else:
            h.add(ball(eye, (0.028, 0.033, 0.020), detail=(18, 14)), EYE)
            h.add(bead(eye + v3(sx * -0.004 + 0.008, 0.012, 0.019), 0.0085), WHITE, FLAT)
            h.add(bead(eye + v3(-0.008, -0.010, 0.019), 0.0042), WHITE, FLAT)
        brow_in, brow_out = 0.069 + 0.015 * sad, 0.062 - 0.010 * sad
        h.add(tube([v3(sx * 0.024, brow_in, 0.088), v3(sx * 0.046, 0.068, 0.085), v3(sx * 0.070, brow_out, 0.074)],
                   0.0034, sides=5), FUR_BACK * 0.6, FLAT)
        if tears > 0:
            fall = (t * 0.8 + 0.4 * (sx > 0)) % 1.0
            h.add(ball(eye + v3(sx * 0.012, -0.030, 0.020), (0.008, 0.010, 0.006), detail=(10, 8)), SKY_BLUE_DROP, FLAT)
            h.add(ball(eye + v3(sx * 0.014, -0.045 - 0.05 * fall, 0.026), (0.006 * tears, 0.009 * tears, 0.005),
                       detail=(8, 6)), SKY_BLUE_DROP, FLAT)
        for dy in (-0.004, -0.018):
            h.add(tube([v3(sx * 0.036, -0.026 + dy, 0.104), v3(sx * 0.130, -0.022 + dy * 2.2, 0.082)], 0.0012, sides=4),
                  rgb(250, 246, 236), FLAT)
        ear = Soup()
        droop = 0.55 * sad
        ear.add(ball((sx * 0.066, 0.096, 0.000), (0.028, 0.042, 0.015), rz(-sx * (0.22 + droop)), detail=(16, 12)), FUR)
        ear.add(ball((sx * 0.066, 0.094, 0.010), (0.017, 0.027, 0.007), rz(-sx * (0.22 + droop)), detail=(12, 10)), PINK)
        h.extend(ear)
    return h.moved(about((0, -0.06, 0), ry(turn) @ rz(tilt) @ rx(-look_up)))


def _tail(s: Soup, path, fat: float, *, sand, wet) -> None:
    """a bushy tail: a swelling tube with locks of fur lying along it"""
    n = len(path)
    radii = np.array([fat * (0.34 + 0.66 * math.sin(math.pi * min(1.0, 0.12 + 0.86 * i / (n - 1))) ** 0.7) for i in range(n)])
    dim = 1 - 0.3 * wet
    oid = s.add(tube(path, radii * 0.86, sides=20), FUR * dim, 5)
    rng = np.random.default_rng(9)
    for i in range(1, n):
        along = unit(path[min(i + 1, n - 1)] - path[i - 1])
        side = unit(np.cross(along, v3(1, 0.3, 0)))
        other = np.cross(along, side)
        for k in range(12):
            a = k * math.tau / 12 + i * 0.37 + rng.uniform(-0.2, 0.2)
            out = math.cos(a) * side + math.sin(a) * other
            colour = (BELLY if k % 4 == 0 else FUR if k % 2 else FUR * 0.55 + FUR_BACK * 0.45) * dim
            if sand > 0 and rng.uniform() < 0.3 * sand:
                colour = SAND_ON_FUR
            root = path[i] + out * radii[i] * 0.72
            s.add(ball(root, (radii[i] * 0.20, radii[i] * 0.66, radii[i] * 0.20), basis(along + out * 0.55), detail=(7, 6)),
                  colour, 5, oid=oid)


def squirrel(t: float = 0.0, pose="stand", *, stripes=0.0, sand=0.0, wet=0.0, mouth=0.0, sad=0.0, tears=0.0, shut=False,
             look_up=0.0, tilt=0.0, turn=0.0, wave=0.0, clasp=False, step=0.0, tail="up") -> Soup:
    """about 0.46 tall sitting up; pose "stand" (up on its hind legs) or "run" (on all fours). tail "up" curls
    over its back, "round" wraps about its feet, "side" lies out to one side and leaves the back bare"""
    s = Soup()
    swish = math.sin(t * 3.3)
    if pose == "stand":
        breathe = 0.004 * math.sin(t * 4.0)
        body, colour = painted(ball((0, 0.172, -0.004), (0.104, 0.140 + breathe, 0.108), detail=(96, 56)), (0, 0.172, -0.004),
                               (0, 0, -1), (0, -1, 0), stripes=stripes, sand=sand, wet=wet, seed=2)
        s.add(body, colour)
        for sx in (-1, 1):
            hip, c = painted(ball((sx * 0.074, 0.085, -0.014), (0.062, 0.075, 0.075), detail=(24, 18)),
                             (sx * 0.074, 0.085, -0.014), (sx * 0.6, 0, -0.8), (0, -1, 0), sand=sand, wet=wet, seed=3)
            s.add(hip, c)
            s.add(ball((sx * 0.078, 0.022, 0.055), (0.036, 0.022, 0.078), detail=(14, 10)), MFACE * 0.93)
            shoulder = v3(sx * 0.078, 0.232, 0.040)
            if wave > 0 and sx > 0:
                elbow = v3(0.150, 0.230, 0.070)
                hand_at = v3(0.160 + 0.040 * math.sin(t * 11), 0.330, 0.100)
            elif clasp:
                elbow, hand_at = v3(sx * 0.092, 0.180, 0.085), v3(sx * 0.018, 0.232, 0.130)
            else:
                elbow, hand_at = v3(sx * 0.095, 0.170, 0.070), v3(sx * 0.034, 0.178, 0.128)
            oid = s.add(capsule(shoulder, elbow, 0.027, 0.022, sides=10), FUR * (1 - 0.22 * wet))
            s.add(capsule(elbow, hand_at, 0.022, 0.016, sides=10), FUR * (1 - 0.22 * wet), oid=oid)
            _paw(s, hand_at, 0.019)
        head = _squirrel_head(t, sand=sand, wet=wet, mouth=mouth, sad=sad, tears=tears, shut=shut, look_up=look_up,
                              tilt=tilt, turn=turn)
        head.items = [((p + v3(0, 0.366, 0.040)).astype(F32), n, c, i, m) for p, n, c, i, m in head.items]
        s.extend(head)
        if tail == "round":
            path = bezier((0, 0.060, -0.095), (0.24, 0.030, -0.17), (0.30, 0.045, 0.14 + 0.02 * swish),
                          (0.07, 0.085 + 0.02 * swish, 0.20), 20)
            _tail(s, path, 0.060, sand=sand, wet=wet)
        elif tail == "side":
            path = bezier((0, 0.060, -0.095), (0.20, 0.000, -0.20), (0.36, 0.070, -0.06),
                          (0.27 + 0.02 * swish, 0.30, 0.03), 20)
            _tail(s, path, 0.066, sand=sand, wet=wet)
        else:
            path = bezier((0, 0.060, -0.095), (0.02, 0.010, -0.33), (0.07 + 0.03 * swish, 0.36, -0.40),
                          (0.12 + 0.05 * swish, 0.55, -0.20), 20)
            _tail(s, path, 0.082, sand=sand, wet=wet)
    else:  # on all fours
        bob = abs(math.sin(step)) * 0.018 if step else 0.0
        body, colour = painted(ball((0, 0.128 + bob, -0.010), (0.096, 0.086, 0.168), detail=(96, 64)), (0, 0.128 + bob, -0.01),
                               (0, 1, 0), (0, 0, -1), stripes=stripes, sand=sand, wet=wet, seed=2)
        s.add(body, colour)
        for sx in (-1, 1):
            swing = math.sin(step + (0 if sx > 0 else 0.5)) if step else 0.0
            hip, c = painted(ball((sx * 0.072, 0.096 + bob, -0.095), (0.048, 0.066, 0.075), detail=(20, 14)),
                             (sx * 0.072, 0.096 + bob, -0.095), (sx * 0.5, 0.85, 0), (0, 0, -1), sand=sand, wet=wet, seed=3)
            s.add(hip, c)
            _paw(s, v3(sx * 0.082, 0.022 + max(0.0, -swing) * 0.03, -0.085 - 0.055 * swing), 0.025)
            front = v3(sx * 0.060, 0.022 + max(0.0, swing) * 0.035, 0.150 + 0.055 * swing)
            s.add(capsule((sx * 0.055, 0.110 + bob, 0.095), front, 0.027, 0.017, sides=10), FUR * (1 - 0.22 * wet))
            _paw(s, front, 0.021)
        head = _squirrel_head(t, sand=sand, wet=wet, mouth=mouth, sad=sad, tears=tears, shut=shut, look_up=look_up,
                              tilt=tilt, turn=turn)
        at = v3(0, 0.196 + bob, 0.158)
        head.items = [((p * 0.86 + at).astype(F32), n, c, i, m) for p, n, c, i, m in head.items]
        s.extend(head)
        lift = 0.035 * math.sin(t * 5.0)
        path = bezier((0, 0.135 + bob, -0.160), (0.0, 0.085, -0.34), (0.03, 0.30 + lift, -0.46), (0.05, 0.42 + lift, -0.30), 20)
        _tail(s, path, 0.074, sand=sand, wet=wet)
    return s


# ---------------------------------------------------------------- the vanaras
VANARAS = ((rgb(176, 110, 62), rgb(196, 36, 34)), (rgb(206, 150, 82), GREEN), (rgb(138, 96, 78), ORANGE),
           (rgb(168, 130, 100), rgb(132, 50, 150)))


def boulder(seed: int = 3, size: float = 0.27) -> Soup:
    """a rock about the origin"""
    s = Soup()
    rng = np.random.default_rng(seed)
    s.add(rock((0, 0, 0), (size * 1.15, size * 0.82, size), rng, rough=0.20, levels=1), rgb(160, 142, 132), 4)
    return s


def monkey(t: float = 0.0, kind: int = 0, pose="stand", *, walk=0.0, mouth=0.0, nod=0.0, turn=0.0, sad=False) -> Soup:
    """about 1.15 tall; pose "stand", "carry", "laugh", "point", "shoo", "cheer" or "fold" """
    fur, cloth = VANARAS[kind % len(VANARAS)]
    s = Soup()
    for sx in (-1, 1):
        step = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
        lift, ahead = max(0.0, step) * 0.08, step * 0.12
        hip, knee = v3(sx * 0.11, 0.44, 0), v3(sx * 0.165, 0.26 + lift * 0.5, 0.07 + ahead * 0.6)
        ankle = v3(sx * 0.15, 0.08 + lift, 0.01 + ahead)
        oid = s.add(capsule(hip, knee, 0.100, 0.072), cloth, CLOTH)
        s.add(capsule(knee, ankle, 0.064, 0.048), fur, oid=oid)
        s.add(ball(ankle + v3(0, -0.035, 0.06), (0.068, 0.045, 0.125), detail=(14, 10)), MFACE * 0.9)
        s.add(torus(ankle + v3(0, 0.015, 0), 0.052, 0.013, n=16, k=6), GOLD)
    s.add(ball((0, 0.46, 0), (0.195, 0.125, 0.160)), cloth, CLOTH)
    s.add(torus((0, 0.525, 0), 0.170, 0.022, squash=(1, 0.82)), GOLD)
    s.add(box((0, 0.39, 0.158), (0.10, 0.20, 0.03), rx(-0.12)), PITAMBARA, CLOTH)
    chest = s.add(ball((0, 0.66, 0.0), (0.215, 0.215, 0.165)), fur)
    s.add(ball((0, 0.63, 0.075), (0.135, 0.150, 0.105)), fur * 0.4 + MFACE * 0.6, oid=chest + 500000)
    beads(s, [v3(0.13 * a, 0.84 - 0.10 * (1 - a * a), 0.09 + 0.09 * (1 - a * a)) for a in np.linspace(-1, 1, 15)], 0.017, GOLD)

    arms = {"stand": ((0.31, 0.60, 0.03), (0.33, 0.40, 0.08)), "carry": ((0.37, 0.95, 0.04), (0.23, 1.23, 0.05)),
            "laugh": ((0.31, 0.60, 0.08), (0.13, 0.55, 0.22)), "point": ((0.31, 0.60, 0.03), (0.33, 0.40, 0.08)),
            "shoo": ((0.36, 0.76, 0.14), (0.30, 0.86, 0.36)), "cheer": ((0.36, 0.96, 0.04), (0.38, 1.24, 0.10)),
            "fold": ((0.28, 0.62, 0.10), (0.035, 0.70, 0.25))}[pose]
    for sx in (-1, 1):
        elbow, wrist = arms
        e, w = v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1], wrist[2])
        if pose == "point" and sx > 0:
            e, w = v3(0.33, 0.70, 0.16), v3(0.34, 0.60, 0.44)
        if pose == "shoo":
            w = w + v3(0.09 * math.sin(t * 13 + sx), 0.05 * math.sin(t * 13), 0)
        if pose == "cheer":
            w = w + v3(0.05 * math.sin(t * 9 + sx), 0.03 * math.sin(t * 9), 0)
        arm(s, (sx * 0.195, 0.785, 0), e, w, fur, 0.062)

    h = Soup()
    centre, radii = v3(0, 1.02, 0.02), (0.168, 0.158, 0.150)
    h.add(ball(centre, radii, detail=(28, 20)), fur)
    for sx in (-1, 1):
        h.add(ball((sx * 0.052, 1.040, 0.128), (0.072, 0.072, 0.050), detail=(18, 14)), MFACE)
    muzzle_c, muzzle_r = v3(0, 0.955, 0.130), (0.098, 0.072, 0.078)
    h.add(ball(muzzle_c, muzzle_r, detail=(24, 18)), MFACE)
    for sx in (-1, 1):
        h.add(bead(surface(muzzle_c, muzzle_r, sx * 0.022, 0.983, -0.002), 0.011), rgb(96, 60, 44), FLAT)
        eye = v3(sx * 0.052, 1.052, 0.178)
        if mouth > 0.5 and pose == "laugh":
            h.add(tube([eye + v3(0.028 * a, 0.016 * (1 - a * a), 0.004) for a in (-1, -0.5, 0, 0.5, 1)], 0.0065, sides=6), INK, FLAT)
        else:
            h.add(ball(eye, (0.030, 0.030, 0.014), detail=(14, 10)), WHITE, FLAT)
            h.add(ball(eye + v3(-sx * 0.004, -0.002 - 0.008 * sad, 0.012), (0.017, 0.019, 0.009), detail=(12, 8)), INK, FLAT)
            h.add(bead(eye + v3(0.006, 0.008, 0.022), 0.0045), WHITE, FLAT)
        lean = -0.030 if sad else 0.0
        h.add(tube([v3(sx * 0.022, 1.096 - lean * 0.5, 0.180), v3(sx * 0.056, 1.104, 0.172), v3(sx * 0.090, 1.092 + lean, 0.150)],
                   0.0075, sides=6), fur * 0.55, FLAT)
        ear = v3(sx * 0.178, 1.035, -0.005)
        h.add(ball(ear, (0.050, 0.060, 0.022), ry(sx * 0.35), detail=(16, 12)), fur)
        h.add(ball(ear + v3(0, 0, 0.016), (0.030, 0.038, 0.012), ry(sx * 0.35), detail=(12, 10)), PINK * 0.5 + MFACE * 0.5)
        h.add(torus(ear + v3(sx * 0.012, -0.068, 0), 0.022, 0.008, rx(math.pi / 2), n=14, k=6), GOLD)
    if mouth > 0.05:
        inside = surface(muzzle_c, muzzle_r, 0, 0.930, -0.006)
        h.add(ball(inside, (0.052, 0.038 * mouth, 0.014), detail=(16, 10)), MAROON, FLAT)
        h.add(box(inside + v3(0, 0.024 * mouth, 0.008), (0.060, 0.012, 0.006)), WHITE, FLAT)
    else:
        pts = [surface(muzzle_c, muzzle_r, 0.050 * a, 0.928 + (0.020 * a * a if not sad else -0.018 * a * a), 0.004)
               for a in (-1, -0.5, 0, 0.5, 1)]
        h.add(tube(pts, 0.0055, sides=6), MAROON, FLAT)
    h.add(torus((0, 1.135, 0.01), 0.112, 0.020, rx(-0.08), n=30, k=7), GOLD)
    h.add(bead(v3(0, 1.148, 0.118), 0.022), RED)
    tuft = [(0.0, 1.20, 0.02), (-0.04, 1.185, 0.01), (0.045, 1.19, 0.0)]
    for i, p in enumerate(tuft):
        h.add(ball(p, (0.035, 0.045, 0.035), rz((i - 1) * 0.4), detail=(12, 10)), fur)
    s.extend(h.moved(about((0, 0.86, 0), ry(turn) @ rx(nod))))

    curl = 0.05 * math.sin(t * 2.6 + kind)
    tail = bezier((0, 0.46, -0.14), (0.04, 0.26, -0.48), (0.10 + curl, 0.82, -0.50), (0.03 + curl, 1.00, -0.34), 20)
    s.add(tube(tail, np.linspace(0.040, 0.026, 20), sides=10), fur)
    return s


# ---------------------------------------------------------------- Sri Rama
def _fingers(s: Soup, wrist, forward, up, skin, *, extend=(1, 1, 1, 1), curl=0.5, size=1.0, thumb=1) -> None:
    """an open hand: palm from the wrist along forward, its back towards up; curl bends the fingers down"""
    wrist = np.asarray(wrist, F32)
    f = unit(np.asarray(forward, F32))
    u = unit(np.asarray(up, F32) - f * np.dot(np.asarray(up, F32), f))
    side = np.cross(u, f)
    m = np.stack([side, u, f], axis=1).astype(F32)
    palm = s.add(ball(wrist + f * 0.046 * size, (0.048 * size, 0.020 * size, 0.052 * size), m, detail=(18, 12)), skin)
    for i, x in enumerate((-0.033, -0.011, 0.011, 0.033)):
        full = extend[i]
        base = wrist + f * 0.085 * size + side * x * size
        bend = curl if full else 1.5
        d1 = unit(f * math.cos(bend * 0.6) - u * math.sin(bend * 0.6))
        d2 = unit(f * math.cos(bend * 1.5) - u * math.sin(bend * 1.5))
        mid = base + d1 * (0.040 if full else 0.026) * size
        tip = mid + d2 * (0.034 if full else 0.020) * size
        s.add(capsule(base, mid, 0.0115 * size, 0.0105 * size, sides=8), skin, oid=palm + 600000 + i)
        s.add(capsule(mid, tip, 0.0105 * size, 0.0090 * size, sides=8), skin, oid=palm + 600000 + i)
    root = wrist + f * 0.030 * size + side * thumb * 0.044 * size
    end = root + unit(f * 0.8 + side * thumb * 0.35 - u * 0.35) * 0.055 * size
    s.add(capsule(root, end, 0.0135 * size, 0.0100 * size, sides=8), skin, oid=palm + 600010)


CUP_AT = (0.0, 0.790, 0.345)  # where the squirrel sits in Rama's hands (standing)


def rama(t: float = 0.0, pose="bless", *, kneel=0.0, nod=0.0, turn=0.0, smile=0.0, closed=False, stroke=0.0) -> Soup:
    """about 1.75 tall with the crown. pose "bow" (holding the bow), "bless", "cup" (both hands held out
    together), "stroke" (the right hand stroking what the left holds; stroke runs 0..1 from head to tail)"""
    s = Soup()
    drop = 0.27 * kneel
    down = v3(0, -drop, 0)
    for sx in (-1, 1):
        stand = (v3(sx * 0.100, 0.66, 0.0), v3(sx * 0.118, 0.36, 0.025), v3(sx * 0.125, 0.085, 0.0))
        if sx < 0:  # this knee comes to the ground
            knelt = (v3(-0.105, 0.40, 0.0), v3(-0.135, 0.085, 0.17), v3(-0.14, 0.085, -0.20))
        else:  # this foot stays planted in front
            knelt = (v3(0.105, 0.40, 0.0), v3(0.165, 0.40, 0.27), v3(0.160, 0.085, 0.24))
        hip, knee, ankle = (a * (1 - kneel) + b * kneel for a, b in zip(stand, knelt, strict=True))
        oid = s.add(capsule(hip, knee, 0.105, 0.076), PITAMBARA, CLOTH)
        s.add(capsule(knee, ankle, 0.070, 0.048), PITAMBARA, CLOTH, oid=oid)
        s.add(torus(ankle + v3(0, 0.03, 0), 0.058, 0.016, n=18, k=6), RED)
        s.add(ball(ankle + v3(0, -0.038, 0.058), (0.062, 0.042, 0.108), detail=(16, 10)), RAMA)
        s.add(torus(ankle + v3(0, -0.004, 0), 0.050, 0.012, n=16, k=6), GOLD)

    u = Soup()  # everything above the hips
    u.add(lathe([(0.195, 0.54), (0.182, 0.63), (0.150, 0.72)], scale=(1, 1, 0.80), smooth=True), PITAMBARA, CLOTH)
    u.add(torus((0, 0.545, 0), 0.196, 0.018, squash=(1, 0.8)), RED)
    u.add(box((0, 0.545, 0.160), (0.095, 0.24, 0.034), rx(-0.1)), SAFFRON, CLOTH)
    u.add(torus((0, 0.715, 0), 0.150, 0.028, squash=(1, 0.78)), GOLD)
    u.add(lathe([(0.138, 0.70), (0.145, 0.80), (0.190, 0.94), (0.208, 1.03), (0.168, 1.085), (0.060, 1.11)],
                scale=(1, 1, 0.70), smooth=True), RAMA)
    sash = bezier((-0.180, 1.070, 0.060), (-0.060, 0.975, 0.200), (0.085, 0.820, 0.170), (0.150, 0.700, 0.085), 16)
    u.add(tube(sash, 0.040, sides=10, flat_axis=(0, 0, 1), flat=0.30), SAFFRON, CLOTH)
    beads(u, [v3(0.125 * a, 1.075 - 0.095 * (1 - a * a), 0.085 + 0.072 * (1 - a * a)) for a in np.linspace(-1, 1, 15)], 0.019, GOLD)
    group = [None, None]
    for i, a in enumerate(np.linspace(-1, 1, 31)):  # the forest garland
        p = v3(0.185 * a, 1.065 - 0.37 * (1 - a * a), 0.055 + 0.150 * math.sqrt(max(0.0, 1 - a * a)))
        group[i % 2] = u.add(bead(p, 0.030), (WHITE, rgb(236, 70, 90))[i % 2], oid=group[i % 2])
    u.add(frustum((0, 1.095, 0), (0, 1.17, 0), 0.062, 0.062), RAMA)
    # quiver on the back
    u.add(frustum((-0.13, 0.66, -0.20), (0.17, 1.12, -0.20), 0.062, 0.072, sides=12), rgb(150, 40, 30))
    u.add(torus((0.17, 1.12, -0.20), 0.072, 0.012, rz(-0.58), n=18, k=6), GOLD)
    for k in (-1, 0, 1):
        a, b = v3(0.17 + 0.026 * k, 1.12, -0.20), v3(0.29 + 0.075 * k, 1.40, -0.20)
        u.add(frustum(a, b, 0.008, 0.008, sides=6), BROWN)
        u.add(ball(b, (0.018, 0.045, 0.010), rz(-0.4 - 0.1 * k), detail=(10, 8)), (RED, WHITE, RED)[k + 1])

    arms = {"bow": (((-0.355, 0.850, 0.045), (-0.455, 0.790, 0.170)), ((0.330, 0.830, 0.030), (0.330, 0.620, 0.100))),
            "bless": (((-0.355, 0.850, 0.045), (-0.455, 0.790, 0.170)), ((0.370, 0.850, 0.100), (0.300, 1.035, 0.220))),
            "cup": (((-0.305, 0.805, 0.110), (-0.095, 0.765, 0.270)), ((0.305, 0.805, 0.110), (0.095, 0.765, 0.270))),
            "stroke": (((-0.305, 0.805, 0.110), (-0.095, 0.765, 0.270)), ((0.350, 0.900, 0.130), (0.185, 0.945, 0.305)))}[pose]
    holding_bow = pose in ("bow", "bless")
    for sx, (elbow, wrist) in zip((-1, 1), arms, strict=True):
        shoulder = v3(sx * 0.205, 1.015, 0)
        if pose == "stroke" and sx > 0:
            wrist = (0.240 - 0.150 * stroke, 1.062 - 0.012 * math.sin(math.pi * stroke), 0.400)
        if pose in ("cup", "stroke") and not (pose == "stroke" and sx > 0):
            elbow_v, wrist_v = np.asarray(elbow, F32), np.asarray(wrist, F32)
            oid = u.add(capsule(shoulder, elbow_v, 0.066, 0.054), RAMA)
            u.add(capsule(elbow_v, wrist_v, 0.054, 0.040), RAMA, oid=oid)
            d = unit(elbow_v - shoulder)
            u.add(frustum(shoulder + (elbow_v - shoulder) * 0.5 - d * 0.02, shoulder + (elbow_v - shoulder) * 0.5 + d * 0.02,
                          0.064, 0.064), GOLD)
            d = unit(wrist_v - elbow_v)
            u.add(frustum(wrist_v - d * 0.055, wrist_v - d * 0.015, 0.047, 0.047), GOLD)
            _fingers(u, wrist_v, (-sx * 0.75, 0.02, 0.66), (0, 1, 0), RAMA, curl=-0.42, size=1.12, thumb=sx)
        elif pose == "stroke":
            elbow_v, wrist_v = np.asarray(elbow, F32), np.asarray(wrist, F32)
            oid = u.add(capsule(shoulder, elbow_v, 0.066, 0.054), RAMA)
            u.add(capsule(elbow_v, wrist_v, 0.054, 0.038), RAMA, oid=oid)
            d = unit(wrist_v - elbow_v)
            u.add(frustum(wrist_v - d * 0.060, wrist_v - d * 0.022, 0.045, 0.045), GOLD)
            _fingers(u, wrist_v, (-0.84, -0.54, -0.03), (0.0, 1.0, 0.0), RAMA, extend=(0, 1, 1, 1), curl=0.30, size=1.28,
                     thumb=1)
        else:
            arm(u, shoulder, elbow, wrist, RAMA, 0.064)

    # the bow: in his hand, or slung behind him
    pts = bezier((-0.37, 0.10, 0.17), (-0.585, 0.46, 0.19), (-0.585, 1.16, 0.19), (-0.37, 1.54, 0.17), 22)
    bow = Soup()
    bow.add(tube(pts, 0.024 * np.sin(np.linspace(0.35, math.pi - 0.35, 22)) + 0.008, sides=10), rgb(176, 112, 40), 3)
    for i in (4, 11, 17):
        bow.add(torus(pts[i], 0.028, 0.010, rz(0.28 - 0.028 * i), n=16, k=6), GOLD)
    for p in (pts[0], pts[-1]):
        bow.add(bead(p, 0.022), GOLD)
    bow.add(tube([pts[0], pts[-1]], 0.0035, sides=4), WHITE, FLAT)
    if not holding_bow:
        bow = bow.moved(about((-0.45, 0.80, 0.18), rz(-0.55)))
        shift = v3(0.40, 0.04, -0.46)
        bow.items = [((p + shift).astype(F32), n, c, i, m) for p, n, c, i, m in bow.items]
    u.extend(bow)

    h = Soup()
    centre, radii = v3(0, 1.325, 0.018), (0.166, 0.180, 0.158)
    h.add(ball(centre, radii, detail=(32, 22)), RAMA)
    hair = h.add(ball((0, 1.378, -0.046), (0.182, 0.164, 0.168)), HAIR)
    for sx in (-1, 1):
        lock = bezier((sx * 0.155, 1.36, -0.03), (sx * 0.215, 1.24, -0.04), (sx * 0.160, 1.14, -0.02), (sx * 0.225, 1.085, 0.0), 10)
        h.add(tube(lock, np.linspace(0.055, 0.022, 10), sides=10), HAIR, oid=hair)
        h.add(ball((sx * 0.176, 1.262, 0.024), (0.026, 0.040, 0.022), detail=(12, 10)), GOLD)
        h.add(bead(v3(sx * 0.178, 1.220, 0.028), 0.015), RED)
    face(h, centre, radii, 0.066, 1.325, 0.030, closed=closed, mouth_y=1.238, mouth_w=0.048, open_mouth=smile)
    h.add(ball(surface(centre, radii, 0, 1.283, 0.006), (0.020, 0.028, 0.022)), rgb(88, 140, 198))
    for sx in (-1, 1):  # the white and red forehead mark
        h.add(tube([surface(centre, radii, sx * 0.022 * k, y, 0.012) for k, y in ((0.35, 1.374), (1.0, 1.392), (1.05, 1.420))],
                   0.0075, sides=6), WHITE, FLAT)
    h.add(tube([surface(centre, radii, 0, y, 0.014) for y in (1.374, 1.396, 1.418)], 0.0068, sides=6), RED, FLAT)
    crown(h, (0, 1.462, -0.015), 0.96)
    h.add(lathe([(0.062, 0.0), (0.040, 0.07), (0.0, 0.14)], (0, 1.70, -0.015), sides=14), GOLD)
    h.add(bead(v3(0, 1.85, -0.015), 0.026), RED)
    u.extend(h.moved(about((0, 1.14, 0), ry(turn) @ rx(nod))))

    u.items = [((p + down).astype(F32), n, c, i, m) for p, n, c, i, m in u.items]
    s.extend(u)
    return s


__all__ = ["CUP_AT", "PITAMBARA", "YELLOW", "boulder", "monkey", "painted", "rama", "squirrel"]
