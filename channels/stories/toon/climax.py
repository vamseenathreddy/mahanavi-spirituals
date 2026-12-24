"""Things for the Nanna film's last act: the plate he never touched, the lunch box she opened as a child,
the chocolate he did not forget, the doorway she stood in, rain on the window, the hospital bed, and the
table where his photograph stands."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import family, office
from channels.stories.toon.cast import CLOTH, FLAT, SNOW, about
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


def doorway_set(sky: np.ndarray | None = None) -> Soup:
    """the front door seen from inside the room at night (or under `sky`), open, with the porch light behind
    whoever stands there"""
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
    s.add(box((0, 1.6, -2.6), (7.0, 3.6, 0.05)), rgb(40, 52, 104) if sky is None else sky, FLAT)
    s.add(box((0, 0.42, -2.0), (5.0, 0.84, 0.12)), rgb(92, 82, 104), 5)
    if sky is None:
        for x, y in ((-0.45, 2.02), (-0.18, 1.72), (0.36, 1.92), (0.52, 1.55), (-0.52, 1.36), (0.14, 2.12)):
            s.add(bead(v3(x, y, -2.55), 0.011), rgb(236, 240, 255), FLAT)
    else:  # evening: the sun going down behind the houses across the lane
        for y, high, colour in ((1.02, 0.34, rgb(255, 196, 120)), (1.36, 0.34, rgb(250, 164, 104)), (2.06, 0.50, rgb(170, 100, 130))):
            s.add(box((0, y, -2.56), (7.0, high, 0.02)), colour, FLAT)
        s.add(ball((0.20, 1.16, -2.52), (0.150, 0.150, 0.01)), rgb(255, 226, 140), FLAT)
        for x, w, h_ in ((-0.62, 0.44, 1.10), (-0.20, 0.30, 0.90), (0.56, 0.40, 1.02), (0.98, 0.36, 1.24)):
            s.add(box((x, h_ / 2, -2.34), (w, h_, 0.10)), rgb(94, 60, 92), FLAT)
            s.add(box((x, h_ + 0.035, -2.34), (w + 0.07, 0.07, 0.12)), rgb(70, 42, 72), FLAT)
            s.add(box((x - w * 0.20, h_ - 0.24, -2.285), (0.075, 0.090, 0.01)), rgb(255, 214, 120), FLAT)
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


def stool(at, high: float = 0.43) -> Soup:
    """a small wooden stool, its seat at y `high`"""
    s = Soup()
    x, _, z = at
    s.add(box((x, high - 0.022, z), (0.30, 0.044, 0.28)), WOOD, 2)
    for dx in (-0.12, 0.12):
        for dz in (-0.11, 0.11):
            s.add(box((x + dx, (high - 0.044) / 2, z + dz), (0.040, high - 0.044, 0.040)), WOOD_DARK, 2)
    return s


# ---------------------------------------------------------------- the hospital
MATTRESS = 0.60  # the top of it
MONITOR = (0.52, 1.50, -1.72)


def ward_set() -> Soup:
    """one bed in a quiet ward at night, lengthways towards the camera, its head by the back wall"""
    s = Soup()
    s.add(box((0, -0.050, 0.4), (8.0, 0.10, 6.0)), rgb(176, 184, 196), 5)
    for z in np.arange(-2.0, 3.4, 0.36):
        s.add(box((0, 0.002, z), (8.0, 0.002, 0.006)), rgb(146, 156, 170), FLAT)
    wall = rgb(196, 214, 210)
    s.add(box((0, 1.75, -2.10), (7.4, 3.6, 0.1)), wall, 5)
    s.add(box((0, 0.96, -2.04), (7.4, 0.10, 0.02)), rgb(120, 170, 170))  # the band along the wall
    for x in (-3.3, 3.3):
        s.add(box((x, 1.75, 0.8), (0.1, 3.6, 6.0)), wall * 0.93, 5)
    s.extend(office.night_window(-0.78, 1.62, -2.044, 0.70, 0.72, seed=17))
    metal, linen = rgb(188, 196, 210), rgb(244, 244, 240)
    s.add(box((0, 0.440, -0.72), (0.98, 0.090, 1.96)), metal)
    for x in (-0.44, 0.44):
        for z in (-1.62, 0.18):
            s.add(frustum((x, 0.0, z), (x, 0.42, z), 0.028, 0.028, sides=10), metal * 0.9)
    s.add(box((0, MATTRESS - 0.055, -0.72), (0.92, 0.110, 1.92)), linen, CLOTH)
    s.add(box((0, 0.93, -1.72), (0.98, 0.62, 0.050)), rgb(150, 170, 196), 5)  # the headboard
    s.add(box((0, 0.81, -1.23), (0.86, 0.80, 0.090), rx(-0.8)), linen * 0.97, CLOTH)  # the raised backrest
    s.add(ball((0, 1.075, -1.455), (0.290, 0.120, 0.110), rx(-0.8)), linen, CLOTH)  # the pillow
    cover, fold = rgb(150, 176, 206), rgb(236, 238, 244)
    s.add(box((0, 0.668, -0.40), (0.900, 0.140, 1.120)), cover, CLOTH)
    s.add(capsule((-0.385, 0.690, -0.40), (-0.385, 0.690, 0.130), 0.078, sides=12), cover, CLOTH)
    s.add(capsule((0.385, 0.690, -0.40), (0.385, 0.690, 0.130), 0.078, sides=12), cover, CLOTH)
    s.add(capsule((-0.400, 0.700, -0.955), (0.400, 0.700, -0.955), 0.058, sides=12), fold, CLOTH)  # the turned-down sheet
    s.add(box((0, 0.70, 0.27), (0.98, 0.34, 0.040)), metal)  # the foot of the bed
    for x in (-0.485, 0.485):  # side rails, lowered
        s.add(tube([v3(x, 0.56, -1.30), v3(x, 0.56, -0.95)], 0.016, sides=8), metal)
    # the drip
    s.add(frustum((-0.30, 0.0, -1.66), (-0.30, 1.80, -1.66), 0.014, 0.014, sides=8), metal)
    s.add(tube([v3(-0.36, 1.80, -1.66), v3(-0.24, 1.80, -1.66)], 0.009, sides=6), metal)
    s.add(box((-0.245, 1.635, -1.655), (0.100, 0.190, 0.040)), rgb(196, 226, 246))
    s.add(box((-0.245, 1.600, -1.632), (0.080, 0.100, 0.006)), rgb(140, 196, 236), FLAT)
    s.add(tube(bezier((-0.245, 1.54, -1.65), (-0.27, 1.02, -1.55), (-0.42, 0.86, -1.08), (-0.265, 0.805, -0.800), 26), 0.0042,
               sides=5), rgb(226, 238, 250), FLAT)
    # the monitor on its arm
    mx, my, mz = MONITOR
    s.add(frustum((mx, 0.0, mz - 0.06), (mx, my - 0.14, mz - 0.06), 0.022, 0.022, sides=8), metal)
    s.add(box((mx, my, mz), (0.420, 0.300, 0.080)), rgb(214, 218, 228))
    s.add(box((mx, my + 0.012, mz + 0.042), (0.360, 0.220, 0.006)), rgb(12, 30, 34), FLAT)
    for i in range(3):
        s.add(bead(v3(mx - 0.13 + 0.05 * i, my - 0.122, mz + 0.043), 0.012), (rgb(90, 220, 130), rgb(250, 190, 60), rgb(240, 90, 90))[i], FLAT)
    # his glasses and a tumbler on the little table
    s.add(box((-0.66, 0.60, -1.10), (0.28, 0.040, 0.28)), rgb(214, 196, 170), 2)
    s.add(frustum((-0.66, 0.0, -1.10), (-0.66, 0.58, -1.10), 0.030, 0.030, sides=8), metal * 0.9)
    s.extend(spectacles((-0.64, 0.646, -1.06), 0.4))
    s.extend(stool((0.60, 0, -1.14)))
    return s


def heartbeat(phase: float, high: float) -> Soup:
    """the line on the monitor, moving; high 1 for a strong beat down to 0 for none"""
    s = Soup()
    mx, my, mz = MONITOR
    pts = []
    for x in np.linspace(-0.165, 0.165, 120):
        p = (x * 5.6 - phase) % 1.0
        y = (0.085 * np.exp(-((p - 0.50) / 0.028) ** 2) - 0.035 * np.exp(-((p - 0.57) / 0.028) ** 2)
             + 0.018 * np.exp(-((p - 0.30) / 0.05) ** 2))
        pts.append(v3(mx + x, my - 0.005 + y * high, mz + 0.050))
    s.add(tube(pts, 0.0045, sides=5), rgb(96, 240, 140), FLAT)
    return s


# ---------------------------------------------------------------- the table with his photograph
TABLE = 0.74
FRAME = (0.0, 1.14, -0.62)  # the middle of the photograph
MARIGOLD, JASMINE, ROSE = rgb(250, 160, 30), rgb(250, 250, 240), rgb(222, 50, 86)
BRASS = rgb(214, 168, 66)


def memorial_set(picture: Soup | None = None, forehead: float = 1.470) -> Soup:
    """a photograph with its garland (his, unless `picture` gives another head and shoulders whose forehead
    is at y `forehead`), on a table with a white cloth, against a warm dim wall"""
    s = Soup()
    s.add(box((0, -0.050, 0.4), (8.0, 0.10, 6.0)), rgb(120, 82, 60), 5)
    wall = rgb(150, 106, 96)
    s.add(box((0, 1.75, -0.86), (7.4, 3.6, 0.1)), wall, 5)
    s.add(box((0, TABLE - 0.025, -0.50), (1.16, 0.050, 0.52)), WOOD_DARK, 2)
    s.add(box((0, TABLE + 0.004, -0.50), (1.18, 0.010, 0.54)), rgb(244, 238, 224), CLOTH)
    s.add(box((0, TABLE - 0.19, -0.233), (1.18, 0.390, 0.012)), rgb(244, 238, 224), CLOTH)
    for y, high in ((TABLE - 0.345, 0.030), (TABLE - 0.300, 0.008)):
        s.add(box((0, y, -0.224), (1.18, high, 0.004)), BRASS, FLAT)
    fx, fy, fz = FRAME
    s.add(box((fx, fy, fz - 0.050), (0.560, 0.700, 0.040)), rgb(120, 76, 40), 2)
    s.add(box((fx, fy, fz - 0.030), (0.510, 0.650, 0.020)), BRASS)
    s.add(box((fx, fy, fz - 0.018), (0.455, 0.595, 0.006)), rgb(158, 192, 226), FLAT)
    s.add(box((fx, fy + 0.150, fz - 0.014), (0.455, 0.296, 0.003)), rgb(182, 212, 240), FLAT)
    # him, pressed flat into the picture
    picture = family.bust() if picture is None else picture
    k, flat = 0.86, 0.16
    m = np.eye(4, dtype=F32)
    m[:3, :3] = np.diag([k, k, flat * k])
    m[:3, 3] = v3(fx, fy - 0.2975 - 0.900 * k, fz + 0.030)
    s.extend(picture.moved(m))
    head_y = fy - 0.2975 + (forehead - 0.900) * k
    s.add(ball((fx, head_y, fz + 0.062), (0.0095, 0.0130, 0.004)), rgb(226, 70, 40), FLAT)  # the kumkum on the glass
    s.add(ball((fx, head_y + 0.020, fz + 0.062), (0.0150, 0.0060, 0.004)), rgb(248, 214, 110), FLAT)
    # the garland, hanging round the frame and never across his face
    path = bezier((-0.262, fy + 0.335, fz + 0.030), (-0.345, fy - 0.10, fz + 0.080), (-0.210, fy - 0.360, fz + 0.110),
                  (0.0, fy - 0.352, fz + 0.110), 17)
    for sx in (1, -1):
        for i, p in enumerate(path[:: 1 if sx > 0 else -1]):
            at = v3(sx * p[0], p[1], p[2])
            colour = (MARIGOLD, MARIGOLD, JASMINE, MARIGOLD, ROSE)[i % 5]
            s.add(ball(at, (0.030, 0.030, 0.026), detail=(10, 8)), colour)
            s.add(ball(at + v3(0, 0.004, 0.022), (0.013, 0.013, 0.008), detail=(7, 5)), colour * 0.86)
    for i in range(4):  # the tassel at the bottom
        s.add(ball((0.0, fy - 0.392 - 0.030 * i, fz + 0.112), (0.026 - 0.004 * i,) * 3, detail=(10, 8)), (ROSE, JASMINE)[i % 2])
    # the lamp, the incense and fallen petals
    lx, lz = -0.02, -0.30
    s.add(lathe([(0.0, 0.0), (0.050, 0.002), (0.030, 0.012), (0.020, 0.030), (0.064, 0.048), (0.070, 0.062), (0.056, 0.060),
                 (0.0, 0.050)], (lx, TABLE + 0.008, lz), sides=30), BRASS)
    s.add(capsule((lx, TABLE + 0.060, lz), (lx, TABLE + 0.082, lz), 0.006, sides=6), rgb(240, 232, 210))
    holder = v3(0.300, TABLE + 0.010, -0.36)
    s.add(lathe([(0.0, 0.0), (0.040, 0.002), (0.030, 0.020), (0.0, 0.022)], holder, sides=18), BRASS)
    for lean in (-0.028, 0.004, 0.030):
        s.add(tube([holder + v3(0, 0.018, 0), holder + v3(lean, 0.205, -0.006)], 0.0028, sides=4), rgb(96, 62, 44), FLAT)
        s.add(bead(holder + v3(lean, 0.208, -0.006), 0.0052), rgb(255, 120, 40), FLAT)
    rng = np.random.default_rng(41)
    for i in range(34):
        x, z = rng.uniform(-0.52, 0.52), rng.uniform(-0.42, -0.25)
        if abs(x - lx) < 0.085 or abs(x - holder[0]) < 0.055:
            continue
        s.add(ball((x, TABLE + 0.015, z), (0.020, 0.005, 0.013), ry(rng.uniform(0, 3.1)), detail=(8, 5)),
              (MARIGOLD, ROSE, JASMINE)[i % 3])
    return s


def flame(t: float) -> tuple[Soup, np.ndarray]:
    """the lamp's flame, never quite still, and the point it lights from"""
    s = Soup()
    flick = math.sin(t * 13.0) * 0.5 + math.sin(t * 7.3 + 1.1) * 0.5
    at = v3(-0.02 + 0.0035 * math.sin(t * 9.1), TABLE + 0.122, -0.30)
    s.add(ball(at, (0.019, 0.044 + 0.006 * flick, 0.019)), rgb(255, 168, 40), FLAT)
    s.add(ball(at + v3(0, -0.012, 0.012), (0.010, 0.022 + 0.003 * flick, 0.010)), rgb(255, 244, 180), FLAT)
    return s, at


def falling(u: float, n: int = 26) -> Soup:
    """a few flower petals drifting down past the photograph"""
    s = Soup()
    rng = np.random.default_rng(23)
    for i in range(n):
        x, z, phase = rng.uniform(-0.48, 0.48), rng.uniform(-0.44, -0.16), rng.uniform(0, 6.3)
        y = 1.70 - ((u * rng.uniform(0.10, 0.17) + rng.uniform(0, 1)) % 1.0) * 0.95
        at = v3(x + 0.030 * math.sin(u * 1.6 + phase), y, z)
        turn = ry(phase + u * 1.3) @ rz(0.8 * math.sin(u * 2.0 + phase))
        s.add(ball(at, (0.017, 0.0045, 0.011), turn, detail=(8, 4)), (MARIGOLD, ROSE, JASMINE)[i % 3])
    return s


def tilt_x(soup: Soup, pivot, angle: float) -> Soup:
    return soup.moved(about(pivot, rx(angle)))
