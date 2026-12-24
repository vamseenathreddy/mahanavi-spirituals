"""Things for the Nanna film's last act: the plate he never touched, the lunch box she opened as a child,
the chocolate he did not forget, the doorway she stood in, and rain on the window."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import CLOTH, FLAT, SNOW, about
from channels.stories.toon.engine import (
    F32,
    Soup,
    ball,
    bead,
    box,
    capsule,
    frustum,
    lathe,
    place,
    rgb,
    rx,
    ry,
    rz,
    torus,
    tube,
    v3,
)

STEEL, STEEL_DARK = rgb(206, 212, 222), rgb(150, 156, 170)
RICE, GRAIN = rgb(246, 242, 228), rgb(255, 253, 244)
SAMBAR, DAL, PICKLE, PAPAD, GREENS = rgb(214, 96, 30), rgb(240, 180, 40), rgb(196, 40, 30), rgb(232, 196, 130), rgb(86, 130, 50)
WOOD, WOOD_DARK = rgb(150, 100, 60), rgb(104, 66, 40)


def rice_heap(at, wide: float, high: float, seed: int, grains: int = 90) -> Soup:
    """boiled rice, heaped, with its grains showing"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(ball(at, (wide, high, wide * 0.92), detail=(26, 14)), RICE, SNOW)
    rng = np.random.default_rng(seed)
    for _ in range(grains):
        a, r = rng.uniform(0, math.tau), math.sqrt(rng.uniform(0, 0.9))
        p = at + v3(math.cos(a) * r * wide, high * math.sqrt(max(0.05, 1 - r * r)), math.sin(a) * r * wide * 0.92)
        s.add(ball(p, (0.0085, 0.0040, 0.0045), ry(rng.uniform(0, 3.1)), detail=(6, 4)), GRAIN, SNOW)
    return s


def bowl(at, fill, r: float = 0.040) -> Soup:
    s = Soup()
    at = np.asarray(at, F32)
    s.add(lathe([(r * 0.55, 0.0), (r * 0.92, 0.010), (r, 0.034), (r * 0.90, 0.034), (r * 0.82, 0.012)], at, sides=24), STEEL)
    s.add(ball(at + v3(0, 0.027, 0), (r * 0.88, 0.005, r * 0.88), detail=(20, 6)), fill)
    return s


def thali(at) -> Soup:
    """a full meal gone cold: rice, sambar, dal, greens, a papad, pickle and a glass of water"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(lathe([(0.0, 0.002), (0.160, 0.004), (0.176, 0.022), (0.168, 0.024), (0.154, 0.010), (0.0, 0.009)], at, sides=44), STEEL)
    s.extend(rice_heap(at + v3(0.000, 0.016, 0.035), 0.076, 0.050, 4))
    s.extend(bowl(at + v3(-0.086, 0.009, -0.064), SAMBAR))
    s.extend(bowl(at + v3(0.004, 0.009, -0.102), DAL))
    s.extend(bowl(at + v3(0.094, 0.009, -0.060), GREENS))
    s.add(ball(at + v3(-0.108, 0.016, 0.046), (0.042, 0.004, 0.046), detail=(18, 6)), PAPAD)
    s.add(ball(at + v3(0.108, 0.018, 0.042), (0.020, 0.011, 0.018), detail=(10, 8)), PICKLE)
    glass = at + v3(0.225, 0.0, -0.085)
    s.add(frustum(glass + v3(0, 0.004, 0), glass + v3(0, 0.108, 0), 0.030, 0.038, sides=20), STEEL * 1.08)
    s.add(torus(glass + v3(0, 0.108, 0), 0.037, 0.004, n=26, k=5), STEEL_DARK)
    s.add(ball(glass + v3(0, 0.100, 0), (0.034, 0.003, 0.034), detail=(16, 6)), rgb(166, 204, 236), FLAT)
    return s


def morsel(at) -> Soup:
    """one small ball of rice, rolled in the fingers"""
    s = rice_heap(at, 0.024, 0.021, 9, grains=18)
    s.add(ball(np.asarray(at, F32) + v3(0, 0.014, 0.006), (0.012, 0.006, 0.012), detail=(10, 6)), DAL)
    return s


def spectacles(at, yaw: float = 0.0) -> Soup:
    """his glasses, folded and put down"""
    s = Soup()
    frame = rgb(40, 40, 54)
    for sx in (-1, 1):
        s.add(torus((sx * 0.048, 0, 0), 0.036, 0.0052, rx(1.5708), n=28, k=6, squash=(1.12, 0.92)), frame, FLAT)
        s.add(tube([v3(sx * 0.090, 0.004, 0), v3(sx * 0.060, -0.012, -0.030), v3(sx * -0.040, -0.022, -0.040)], 0.0046, sides=5),
              frame, FLAT)
    s.add(tube([v3(-0.012, 0.012, 0), v3(0, 0.020, 0), v3(0.012, 0.012, 0)], 0.0046, sides=5), frame, FLAT)
    return s.moved(place(at, yaw))


def open_box(at, lid: float = 1.0) -> Soup:
    """his steel lunch box, as full as when it was packed; lid 0 (shut) to 1 (lifted off and laid down)"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(lathe([(0.0, 0.002), (0.086, 0.004), (0.092, 0.070), (0.096, 0.074), (0.086, 0.076), (0.082, 0.014), (0.0, 0.012)], at,
                sides=36), STEEL)
    s.extend(rice_heap(at + v3(0, 0.060, 0), 0.080, 0.030, 17))
    rng = np.random.default_rng(8)
    for i in range(16):  # the curry beside the rice: beans and carrot
        x, z = rng.uniform(0.014, 0.060), rng.uniform(-0.040, 0.040)
        s.add(ball(at + v3(x, 0.086 - 0.004 * rng.uniform(0, 1), z), (0.0115, 0.0070, 0.0085), ry(rng.uniform(0, 3)), detail=(8, 6)),
              GREENS if i % 3 else SAMBAR)
    s.add(ball(at + v3(-0.038, 0.084, -0.022), (0.018, 0.008, 0.016), detail=(10, 8)), PICKLE)
    k = min(max(lid, 0.0), 1.0)
    where = at + v3(0.0, 0.078, 0) * (1 - k) + v3(0.175, 0.006, 0.030) * k + v3(0, 0.14 * math.sin(math.pi * k), 0)
    s.add(lathe([(0.0, 0.016), (0.070, 0.015), (0.094, 0.006), (0.098, 0.0), (0.0, 0.002)], where, sides=36), STEEL * 0.96)
    s.add(tube([where + v3(-0.026, 0.018, 0), where + v3(0, 0.032, 0), where + v3(0.026, 0.018, 0)], 0.0055, sides=6), STEEL_DARK)
    return s


def chocolate(at, yaw: float = 0.0, tilt: float = 0.0) -> Soup:
    """a small bar in a purple wrapper, its gold foil showing"""
    s = Soup()
    s.add(box((0, 0, 0), (0.108, 0.052, 0.020)), rgb(246, 196, 62))
    s.add(box((-0.016, 0, 0), (0.070, 0.056, 0.024)), rgb(96, 36, 150))
    s.add(box((-0.016, 0, 0.0125), (0.046, 0.016, 0.001)), rgb(250, 250, 250), FLAT)
    return s.moved(place(at, yaw, roll=tilt))


def doorway_set() -> Soup:
    """the front door seen from inside the room at night, open, with the porch light behind whoever stands there"""
    s = Soup()
    s.add(box((0, -0.050, 0.6), (8.0, 0.10, 6.0)), rgb(150, 104, 70), 5)
    for z in np.arange(-2.2, 3.4, 0.30):
        s.add(box((0, 0.002, z), (8.0, 0.002, 0.007)), rgb(104, 70, 48), FLAT)
    wall = rgb(214, 180, 150)
    for x in (-1.97, 1.97):
        s.add(box((x, 1.70, -0.30), (3.0, 3.5, 0.12)), wall, 5)
    s.add(box((0, 2.86, -0.30), (1.0, 1.20, 0.12)), wall, 5)
    for x in (-0.50, 0.50):
        s.add(box((x, 1.13, -0.27), (0.10, 2.26, 0.16)), WOOD, 2)
    s.add(box((0, 2.25, -0.27), (1.10, 0.11, 0.16)), WOOD, 2)
    # the door itself, swung into the room against the left side
    turn = about((-0.47, 0, -0.24), ry(-1.95))
    door = Soup()
    door.add(box((-0.02, 1.09, -0.24), (0.90, 2.16, 0.055)), WOOD_DARK, 2)
    for y in (0.60, 1.62):
        door.add(box((-0.02, y, -0.208), (0.66, 0.80, 0.012)), WOOD, 2)
    door.add(ball((0.34, 1.08, -0.19), (0.030, 0.030, 0.024)), rgb(230, 190, 80))
    s.extend(door.moved(turn))
    # outside: the night, a porch lamp, a low wall and a few stars
    s.add(box((0, 1.6, -2.6), (7.0, 3.6, 0.05)), rgb(40, 52, 104), FLAT)
    s.add(box((0, 0.42, -2.0), (5.0, 0.84, 0.12)), rgb(92, 82, 104), 5)
    for x, y in ((-0.45, 2.02), (-0.18, 1.72), (0.36, 1.92), (0.52, 1.55), (-0.52, 1.36), (0.14, 2.12)):
        s.add(bead(v3(x, y, -2.55), 0.011), rgb(236, 240, 255), FLAT)
    s.add(ball((0.40, 2.02, -0.55), (0.060, 0.072, 0.060)), rgb(255, 226, 150), FLAT)
    s.add(frustum((0.40, 2.09, -0.55), (0.40, 2.12, -0.55), 0.070, 0.030), WOOD_DARK)
    # mango leaves and marigolds over the door
    s.add(tube([v3(-0.48, 2.14, -0.19), v3(0.0, 2.11, -0.18), v3(0.48, 2.14, -0.19)], 0.006, sides=5), rgb(150, 120, 60))
    for i, x in enumerate(np.linspace(-0.42, 0.42, 10)):
        s.add(ball((x, 2.055, -0.18), (0.028, 0.075, 0.006), rz(0.12 * ((i % 3) - 1)), detail=(8, 6)), rgb(60, 130, 52))
        if i % 2 == 0:
            s.add(ball((x + 0.048, 2.12, -0.17), (0.028, 0.028, 0.020), detail=(8, 6)), rgb(246, 156, 20))
    s.add(box((0, 0.008, 0.02), (0.78, 0.014, 0.40)), rgb(170, 60, 50), CLOTH)  # the doormat
    for sx in (-1, 1):
        s.add(box((0, 0.018, 0.02 + sx * 0.15), (0.70, 0.004, 0.028)), rgb(240, 190, 80), FLAT)
    return s


def bag(at, yaw: float = 0.0) -> Soup:
    """the travel bag she put down"""
    s = Soup()
    s.add(box((0, 0.150, 0), (0.420, 0.270, 0.190)), rgb(132, 52, 74), CLOTH)
    s.add(box((0, 0.150, 0.100), (0.300, 0.140, 0.020)), rgb(160, 72, 92), CLOTH)
    for sx in (-1, 1):
        s.add(capsule((sx * 0.10, 0.285, 0), (sx * 0.05, 0.370, 0), 0.016, 0.016, sides=8), rgb(70, 30, 42))
    s.add(capsule((-0.05, 0.372, 0), (0.05, 0.372, 0), 0.018, 0.018, sides=8), rgb(70, 30, 42))
    return s.moved(place(at, yaw))


def rain(t: float, x0: float = 0.13, x1: float = 1.11, y0: float = 1.17, y1: float = 2.07, z: float = -2.022, n: int = 46) -> Soup:
    """streaks running down past the window"""
    s = Soup()
    rng = np.random.default_rng(12)
    colour = rgb(176, 196, 236)
    for _ in range(n):
        x, phase, speed = rng.uniform(x0, x1), rng.uniform(0, 1), rng.uniform(0.9, 1.4)
        y = y1 - ((t * speed + phase) % 1.0) * (y1 - y0)
        s.add(tube([v3(x, y, z), v3(x - 0.012, min(y + 0.085, y1), z)], 0.0030, sides=4), colour, FLAT)
    return s


def tilt_x(soup: Soup, pivot, angle: float) -> Soup:
    return soup.moved(about(pivot, rx(angle)))
