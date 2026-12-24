"""The second part of the Nanna story: the wedding pandiri, the send-off car, the married daughter's home,
and the small things held in it. Sets stand on y = 0."""

from __future__ import annotations

import itertools
import math

import numpy as np

from channels.stories.toon.cast import CLOTH, FLAT, FOLIAGE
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
    ry,
    rz,
    torus,
    tube,
    v3,
)
from channels.stories.toon.homes import ground
from channels.stories.toon.office import WOOD, WOOD_DARK, car, night_window, plant

MARIGOLD, YELLOW_FLOWER, JASMINE = rgb(250, 150, 24), rgb(252, 208, 40), rgb(250, 248, 236)
ROSE, LEAF, LEAF_DARK = rgb(232, 52, 92), rgb(96, 164, 66), rgb(62, 128, 52)
GOLD, BRASS = rgb(246, 192, 56), rgb(206, 156, 62)
STAGE = 0.22  # where bride and groom stand


def flowers(path, size: float, colours, step: float) -> Soup:
    """a string of blooms along a path of points"""
    s = Soup()
    path = [np.asarray(p, F32) for p in path]
    carry, i = 0.0, 0
    for a, b in itertools.pairwise(path):
        length = float(np.linalg.norm(b - a))
        while carry < length:
            s.add(ball(a + (b - a) * (carry / length), (size, size * 0.86, size), detail=(7, 5)), colours[i % len(colours)])
            carry += step
            i += 1
        carry -= length
    return s


def banana_leaf(at, lean: float, high: float = 0.90) -> Soup:
    s = Soup()
    x, y, z = at
    spine = bezier((x, y, z), (x + lean * 0.25, y + high * 0.45, z + 0.02), (x + lean * 0.60, y + high * 0.80, z + 0.02),
                   (x + lean, y + high * 0.90, z), 12)
    widths = np.array([0.02, 0.07, 0.11, 0.135, 0.145, 0.142, 0.132, 0.115, 0.095, 0.070, 0.045, 0.012])
    s.add(tube(spine, widths, sides=10, flat_axis=(0, 0, 1), flat=0.08), LEAF, FOLIAGE)
    s.add(tube([p + v3(0, 0, 0.016) for p in spine], 0.008, sides=5), LEAF_DARK)
    return s


def lamp_post(at) -> Soup:
    """a tall brass lamp with its flame"""
    s = Soup()
    x, y, z = at
    s.add(lathe([(0.085, 0.0), (0.075, 0.025), (0.020, 0.060), (0.016, 0.400), (0.028, 0.430), (0.016, 0.460), (0.014, 0.560),
                 (0.070, 0.590), (0.076, 0.615), (0.020, 0.610)], (x, y, z), sides=18, smooth=True), BRASS)
    s.add(ball((x, y + 0.665, z), (0.022, 0.050, 0.022), detail=(10, 8)), rgb(255, 176, 40), FLAT)
    s.add(ball((x, y + 0.650, z + 0.012), (0.011, 0.024, 0.011), detail=(8, 6)), rgb(255, 240, 180), FLAT)
    return s


def kalash(at) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(lathe([(0.050, 0.0), (0.105, 0.060), (0.110, 0.115), (0.060, 0.180), (0.052, 0.210), (0.072, 0.235)], (x, y, z), sides=22,
                smooth=True), BRASS)
    for i in range(7):
        a = i * math.tau / 7
        s.add(ball((x + math.cos(a) * 0.070, y + 0.250, z + math.sin(a) * 0.050), (0.028, 0.072, 0.010), rz(-math.cos(a) * 0.9),
                   detail=(8, 6)), LEAF, FOLIAGE)
    s.add(ball((x, y + 0.290, z), (0.056, 0.066, 0.056)), rgb(124, 84, 46))
    s.add(torus((x, y + 0.230, z), 0.070, 0.006, n=30, k=5), rgb(214, 28, 36))
    return s


def mandapam_set() -> Soup:
    """the wedding pandiri: a red stage under strings of marigold and jasmine, banana leaves and lamps"""
    s = Soup()
    s.extend(ground(rgb(196, 140, 92), rgb(182, 128, 82), seed=41, xs=(-6, 6), zs=(-6, 5), n=40))
    s.add(box((0, STAGE / 2, -0.45), (3.0, STAGE, 1.70)), rgb(188, 36, 52), CLOTH)
    s.add(box((0, STAGE - 0.022, 0.402), (3.02, 0.040, 0.012)), GOLD, FLAT)
    s.add(box((0, 0.055, 0.402), (3.02, 0.020, 0.012)), GOLD, FLAT)
    s.add(box((0, 1.75, -1.56), (8.0, 3.8, 0.10)), rgb(128, 20, 44), CLOTH)
    rng = np.random.default_rng(43)
    for i, x in enumerate(np.linspace(-1.62, 1.62, 29)):  # curtains of flowers
        low = 1.02 + 0.55 * abs(math.sin(i * math.pi / 7)) + float(rng.uniform(-0.05, 0.05))
        colours = ((JASMINE,), (MARIGOLD, MARIGOLD, YELLOW_FLOWER), (JASMINE,), (YELLOW_FLOWER, MARIGOLD))[i % 4]
        size = 0.042 if i % 2 else 0.030  # jasmine strings are finer than marigold ones
        s.extend(flowers([(x, 2.85, -1.46), (x, low, -1.46)], size, colours, size * 1.85))
        s.add(ball((x, low - 0.070, -1.46), (0.034, 0.048, 0.030), detail=(8, 6)), ROSE)
    for u0 in (-1.62, -0.54, 0.54):  # thick swags across the top
        arc = [v3(u0 + 1.08 * u, 2.36 - 0.26 * math.sin(math.pi * u), -1.34) for u in np.linspace(0, 1, 14)]
        s.extend(flowers(arc, 0.064, (MARIGOLD, YELLOW_FLOWER), 0.075))
    for side in (-1, 1):
        x = side * 1.02
        s.add(frustum((x, STAGE, -1.05), (x, 2.55, -1.05), 0.070, 0.062, sides=14), rgb(214, 160, 70))
        spiral = [v3(x + 0.085 * math.cos(u * 26), STAGE + 0.05 + 2.2 * u, -1.05 + 0.085 * math.sin(u * 26)) for u in np.linspace(0, 1, 110)]
        s.extend(flowers(spiral, 0.028, (MARIGOLD, JASMINE, YELLOW_FLOWER), 0.052))
        s.extend(banana_leaf((x + side * 0.06, STAGE, -1.00), side * 0.34, 1.25))
        s.extend(banana_leaf((x + side * 0.02, STAGE, -1.12), -side * 0.14, 1.55))
        s.extend(banana_leaf((x + side * 0.10, STAGE, -0.96), side * 0.55, 0.85))
        s.extend(lamp_post((side * 0.90, STAGE, 0.18)))
    s.extend(kalash((-0.74, STAGE, -0.86)))
    s.extend(kalash((0.80, STAGE, -0.86)))
    for i, u in enumerate(np.linspace(0.02, 0.98, 25)):  # a mango-leaf toran
        x = -1.02 + 2.04 * u
        y = 2.62 - 0.14 * math.sin(math.pi * u * 2) ** 2
        s.add(ball((x, y - 0.075, -1.00), (0.030, 0.080, 0.008), rz(0.15 * math.sin(i * 2.1)), detail=(8, 6)), LEAF, FOLIAGE)
        if i % 3 == 1:
            s.add(bead(v3(x, y - 0.004, -0.99), 0.032), MARIGOLD)
    return s


def akshintalu(u: float, hand_at, heads, n: int = 90) -> Soup:
    """turmeric rice thrown in blessing: grains fly from the hand and fall over the couple"""
    rng = np.random.default_rng(47)
    s = Soup()
    hand_at = np.asarray(hand_at, F32)
    for i in range(n):
        start = i * 0.035
        age = (u - start) % (n * 0.035)
        dx, dz = rng.uniform(-0.17, 0.17), rng.uniform(-0.10, 0.14)
        if u < start or age > 1.25:
            continue
        aim = np.asarray(heads[i % len(heads)], F32) + v3(dx, 0.10, dz)
        k = age / 0.62
        if k <= 1.0:  # thrown
            p = hand_at + (aim - hand_at) * k + v3(0, 0.22 * math.sin(math.pi * k), 0)
        else:  # and falling
            p = aim + v3(dx * 0.25 * (k - 1), -0.72 * (k - 1) ** 1.6 - 0.02, 0.03 * (k - 1))
        s.add(ball(p, (0.011, 0.0055, 0.0065), ry(i * 1.7) @ rz(i * 0.9 + age * 6), detail=(6, 4)),
              rgb(252, 204, 44) if i % 5 else rgb(228, 60, 40), FLAT)
    return s


def wedding_car(at, yaw: float) -> Soup:
    """the car that takes her away, dressed with flowers; its front is towards +z before yaw"""
    s = car(rgb(236, 238, 244))
    for side in (-1, 1):
        s.extend(flowers([(side * 0.52, 0.71, 1.06), (side * 0.20, 0.72, 0.62), (0, 0.73, 0.50)], 0.040, (MARIGOLD, JASMINE, ROSE), 0.066))
        s.extend(flowers([(side * 0.49, 1.05, 0.36), (side * 0.47, 1.09, -0.60)], 0.036, (ROSE, JASMINE, MARIGOLD), 0.064))
        s.extend(flowers([(side * 0.584, 0.69, 0.95), (side * 0.590, 0.55, 0.45), (side * 0.590, 0.69, -0.05),
                          (side * 0.590, 0.55, -0.55), (side * 0.584, 0.69, -0.95)], 0.034, (MARIGOLD, YELLOW_FLOWER), 0.060))
    s.extend(flowers([(-0.46, 1.075, 0.40), (0, 1.110, 0.44), (0.46, 1.075, 0.40)], 0.042, (ROSE, JASMINE), 0.068))
    heart = [v3(0.015 * 16 * math.sin(a) ** 3, 0.55 + 0.012 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)),
                1.085) for a in np.linspace(0, math.tau, 30)]
    s.extend(flowers(heart, 0.030, (ROSE,), 0.042))
    # and on the back, which is what her father sees as it goes
    s.extend(flowers([(-0.47, 1.055, -0.715), (0, 0.985, -0.730), (0.47, 1.055, -0.715)], 0.040, (MARIGOLD, JASMINE, ROSE), 0.062))
    s.extend(flowers([(-0.55, 0.705, -1.070), (0, 0.640, -1.085), (0.55, 0.705, -1.070)], 0.040, (ROSE, MARIGOLD, JASMINE), 0.062))
    back = [v3(0.0085 * 16 * math.sin(a) ** 3, 0.545 + 0.0066 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)),
               -1.075) for a in np.linspace(0, math.tau, 26)]
    s.extend(flowers(back, 0.022, (ROSE,), 0.030))
    return s.moved(place(at, yaw))


def phone(at, yaw: float = 0.0, tilt: float = 0.0) -> Soup:
    """a mobile phone held upright, its screen towards +z"""
    s = Soup()
    m = ry(yaw) @ rz(tilt)
    at = np.asarray(at, F32)
    s.add(box(at, (0.052, 0.108, 0.012), m), rgb(34, 36, 46))
    s.add(box(at + m @ v3(0, 0, 0.0075), (0.044, 0.094, 0.002), m), rgb(196, 226, 255), FLAT)
    return s


def her_home_set() -> Soup:
    """where she lives after the wedding: a sofa, her wedding photo, a lamp, the city night outside"""
    s = Soup()
    s.extend(ground(rgb(164, 112, 76), rgb(150, 102, 70), xs=(-5, 5), zs=(-2.05, 5.0), seed=51, n=40))
    for z in np.arange(-1.9, 3.8, 0.24):
        s.add(box((0, 0.002, z), (7.0, 0.002, 0.006)), rgb(116, 78, 52), FLAT)
    wall = rgb(226, 188, 166)
    s.add(box((0, 1.75, -2.10), (7.4, 3.6, 0.1)), wall, 5)
    s.add(box((0, 0.07, -2.040), (7.4, 0.14, 0.02)), rgb(240, 234, 224))
    for x in (-3.3, 3.3):
        s.add(box((x, 1.75, 0.8), (0.1, 3.6, 6.0)), wall * 0.93, 5)
    s.extend(night_window(-0.62, 1.60, -2.044, 0.86, 0.90, seed=9))
    fx, fy = 0.46, 1.66  # the wedding photo
    s.add(box((fx, fy, -2.036), (0.52, 0.42, 0.028)), GOLD)
    s.add(box((fx, fy, -2.018), (0.44, 0.34, 0.006)), rgb(150, 36, 60), FLAT)
    for dx, body in ((-0.085, rgb(214, 30, 62)), (0.085, rgb(250, 214, 150))):
        s.add(ball((fx + dx, fy - 0.110, -2.010), (0.080, 0.085, 0.004)), body, FLAT)
        s.add(ball((fx + dx, fy + 0.018, -2.006), (0.052, 0.058, 0.004)), rgb(226, 164, 118), FLAT)
        s.add(ball((fx + dx, fy + 0.052, -2.002), (0.054, 0.032, 0.004)), rgb(36, 24, 22), FLAT)
        for i, a in enumerate(np.linspace(0.5, 2.65, 9)):
            s.add(ball((fx + dx + 0.045 * math.cos(a), fy - 0.060 - 0.075 * math.sin(a), -1.998), (0.010, 0.010, 0.004), detail=(6, 4)),
                  (JASMINE, ROSE)[i % 2], FLAT)
    sofa, cushion = rgb(214, 150, 56), rgb(70, 130, 140)
    s.add(box((0, 0.325, -0.52), (1.44, 0.250, 0.58)), sofa, CLOTH)
    s.add(box((0, 0.740, -0.835), (1.44, 0.620, 0.170)), sofa, CLOTH)
    s.add(capsule((-0.64, 1.050, -0.835), (0.64, 1.050, -0.835), 0.090, sides=14), sofa, CLOTH)
    for x in (-0.79, 0.79):
        s.add(box((x, 0.415, -0.54), (0.150, 0.430, 0.640)), sofa * 0.93, CLOTH)
        s.add(capsule((x, 0.640, -0.80), (x, 0.640, -0.27), 0.078, sides=12), sofa * 0.93, CLOTH)
    for x, tip in ((-0.52, 0.28), (0.52, -0.28)):
        s.add(ball((x, 0.660, -0.690), (0.170, 0.170, 0.070), rz(tip)), cushion, CLOTH)
    for x in (-0.62, 0.62):
        for z in (-0.75, -0.30):
            s.add(frustum((x, 0.0, z), (x, 0.210, z), 0.022, 0.030, sides=8), WOOD_DARK)
    s.add(frustum((1.16, 0.02, -1.55), (1.16, 1.36, -1.55), 0.016, 0.016, sides=8), WOOD_DARK)
    s.add(ball((1.16, 0.025, -1.55), (0.130, 0.025, 0.130)), WOOD_DARK)
    s.add(frustum((1.16, 1.32, -1.55), (1.16, 1.60, -1.55), 0.190, 0.115, sides=24), rgb(255, 214, 150), FLAT)
    s.extend(plant(-1.35, -1.60))
    s.add(box((-1.12, 0.23, -0.55), (0.42, 0.46, 0.42)), WOOD, 2)
    s.add(ball((-1.12, 0.52, -0.55), (0.070, 0.085, 0.070)), rgb(70, 140, 180))
    s.extend(flowers([(-1.12, 0.60, -0.55), (-1.16, 0.70, -0.55), (-1.10, 0.72, -0.55)], 0.034, (ROSE, MARIGOLD, JASMINE), 0.040))
    return s
