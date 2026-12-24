"""The places and things of the software-job Nanna story: the flat at night, the office, the morning
traffic, and the laptop that is in all of it. Sets stand on y = 0."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import CLOTH, FLAT, FOLIAGE, about
from channels.stories.toon.engine import F32, Soup, ball, bead, bezier, box, capsule, frustum, lathe, place, rgb, rx, ry, rz, torus, tube, v3
from channels.stories.toon.homes import bush, ground

WOOD, WOOD_DARK = rgb(176, 122, 76), rgb(122, 82, 52)
STEEL, STEEL_DARK = rgb(206, 212, 222), rgb(130, 138, 152)
METAL, PLASTIC = rgb(156, 162, 178), rgb(46, 48, 60)
WHITE = rgb(250, 248, 242)
SCREEN = rgb(196, 226, 255)
CODE = (rgb(110, 220, 140), rgb(110, 180, 250), rgb(250, 180, 90), rgb(230, 232, 240), rgb(220, 120, 220))


# ---------------------------------------------------------------- things on a desk
def laptop(open_deg: float = 102.0, *, glow: bool = True) -> Soup:
    """sits on y = 0, its keys towards -z (the one typing), the lid hinged at the +z edge"""
    s = Soup()
    body = rgb(164, 170, 184)
    oid = s.add(box((0, 0.009, 0.0), (0.340, 0.018, 0.232)), body)
    for row in range(4):
        for col in range(11):
            s.add(box((-0.125 + col * 0.025, 0.0188, -0.012 + row * 0.028), (0.020, 0.002, 0.021)), PLASTIC, FLAT, oid=oid)
    s.add(box((0, 0.0188, -0.064), (0.100, 0.002, 0.052)), rgb(128, 134, 150), FLAT, oid=oid)
    lid = Soup()
    long = 0.228
    lid.add(box((0, 0.006, -long / 2), (0.340, 0.012, long)), body)
    lid.add(box((0, -0.0006, -long / 2), (0.308, 0.0012, long - 0.030)), SCREEN if glow else rgb(30, 34, 48), FLAT)
    lid.add(ball((0, 0.0128, -long / 2), (0.024, 0.0016, 0.024)), rgb(226, 242, 255) if glow else STEEL, FLAT)
    turn = place((0, 0.020, 0.114)) @ about((0, 0, 0), rx(math.radians(open_deg)))
    s.extend(lid.moved(turn))
    return s


def monitor(at, yaw: float = 0.0, seed: int = 4) -> Soup:
    """a screen on a stand, full of code, facing +z before it is turned"""
    rng = np.random.default_rng(seed)
    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.110, 0.004), (0.100, 0.018), (0.020, 0.024)], sides=22), PLASTIC)
    s.add(box((0, 0.090, -0.012), (0.040, 0.160, 0.022)), PLASTIC)
    s.add(box((0, 0.300, 0.0), (0.520, 0.320, 0.028)), PLASTIC)
    s.add(box((0, 0.300, 0.0148), (0.492, 0.292, 0.002)), rgb(24, 30, 52), FLAT)
    for row in range(11):
        x = -0.225 + 0.035 * int(rng.integers(0, 3))
        for _ in range(int(rng.integers(1, 4))):
            wide = float(rng.uniform(0.030, 0.115))
            if x + wide > 0.225:
                break
            s.add(box((x + wide / 2, 0.420 - row * 0.024, 0.0165), (wide, 0.009, 0.001)), CODE[int(rng.integers(len(CODE)))], FLAT)
            x += wide + 0.014
    return s.moved(place(at, yaw))


def mug(at, colour=None) -> Soup:
    s = Soup()
    colour = rgb(214, 70, 60) if colour is None else colour
    s.add(lathe([(0.0, 0.0), (0.040, 0.002), (0.044, 0.092), (0.037, 0.092), (0.035, 0.022), (0.0, 0.020)], sides=22), colour)
    s.add(torus((0.052, 0.048, 0), 0.022, 0.0075, rx(math.pi / 2), n=20, k=6), colour)
    s.add(ball((0, 0.078, 0), (0.035, 0.004, 0.035)), rgb(96, 56, 36), FLAT)
    return s.moved(place(at))


def tiffin(at) -> Soup:
    """the lunch box, still shut"""
    s = Soup()
    for i in range(3):
        y = i * 0.062
        s.add(lathe([(0.0, y), (0.082, y + 0.002), (0.084, y + 0.055), (0.088, y + 0.058), (0.0, y + 0.062)], sides=26), STEEL)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.094, 0.004, 0), v3(sx * 0.096, 0.190, 0), v3(sx * 0.05, 0.228, 0), v3(0, 0.235, 0)], 0.0065, sides=6),
              STEEL_DARK)
    return s.moved(place(at))


def paper(at, yaw: float = 0.0, lines: int = 5, head=None) -> Soup:
    s = Soup()
    s.add(box((0, 0, 0), (0.170, 0.220, 0.006)), WHITE)
    s.add(box((0, 0.082, 0.0042), (0.140, 0.030, 0.002)), rgb(36, 96, 186) if head is None else head, FLAT)
    for i in range(lines):
        s.add(box((-0.008 * (i % 2), 0.040 - i * 0.026, 0.0042), (0.130 - 0.016 * (i % 2), 0.007, 0.002)), rgb(96, 100, 126), FLAT)
    return s.moved(place(at, yaw))


def spectacles(at, yaw: float = 0.0) -> Soup:
    """taken off and lying on the desk"""
    s = Soup()
    dark = rgb(40, 40, 54)
    for sx in (-1, 1):
        s.add(torus((sx * 0.040, 0, 0), 0.032, 0.0055, n=24, k=6, squash=(1.12, 0.9)), dark)
        s.add(tube([v3(sx * 0.074, 0, 0), v3(sx * 0.070, 0.004, -0.085)], 0.0048, sides=5), dark)
    s.add(tube([v3(-0.008, 0.004, 0), v3(0, 0.012, 0), v3(0.008, 0.004, 0)], 0.0048, sides=5), dark)
    return s.moved(place(at, yaw))


def pills(at, yaw: float = 0.0) -> Soup:
    s = Soup()
    s.add(box((0, 0, 0), (0.090, 0.055, 0.006)), STEEL)
    for i in range(3):
        for j in range(2):
            s.add(ball((-0.026 + 0.026 * i, -0.012 + 0.024 * j, 0.006), (0.010, 0.008, 0.006)), rgb(232, 70, 70), FLAT)
    return s.moved(place(at, yaw))


def teddy(at, yaw: float = 0.0) -> Soup:
    s = Soup()
    fur, pale = rgb(174, 112, 64), rgb(232, 196, 150)
    s.add(ball((0, 0.062, 0), (0.052, 0.064, 0.044)), fur, CLOTH)
    s.add(ball((0, 0.158, 0.004), (0.050, 0.048, 0.044)), fur, CLOTH)
    s.add(ball((0, 0.145, 0.042), (0.022, 0.018, 0.014)), pale)
    for sx in (-1, 1):
        s.add(ball((sx * 0.040, 0.202, 0), (0.020, 0.020, 0.013)), fur, CLOTH)
        s.add(bead(v3(sx * 0.017, 0.168, 0.046), 0.0068), rgb(30, 22, 22), FLAT)
        s.add(capsule((sx * 0.040, 0.095, 0.01), (sx * 0.084, 0.052, 0.030), 0.019, 0.017, sides=8), fur, CLOTH)
        s.add(capsule((sx * 0.026, 0.028, 0.02), (sx * 0.052, 0.004, 0.064), 0.021, 0.019, sides=8), fur, CLOTH)
    s.add(bead(v3(0, 0.150, 0.056), 0.006), rgb(40, 26, 22), FLAT)
    return s.moved(place(at, yaw))


# ---------------------------------------------------------------- furniture
def desk(at, wide: float = 1.15, deep: float = 0.55, top: float = 0.74) -> Soup:
    s = Soup()
    x, _, z = at
    s.add(box((x, top - 0.022, z), (wide, 0.044, deep)), WOOD, 2)
    s.add(box((x, top - 0.090, z + deep / 2 - 0.030), (wide - 0.10, 0.092, 0.022)), WOOD_DARK, 2)
    for dx in (-wide / 2 + 0.045, wide / 2 - 0.045):
        for dz in (-deep / 2 + 0.045, deep / 2 - 0.045):
            s.add(box((x + dx, (top - 0.044) / 2, z + dz), (0.052, top - 0.044, 0.052)), WOOD_DARK, 2)
    return s


def office_chair(at, yaw: float = 0.0) -> Soup:
    """the seat at y 0.45, its back towards -z"""
    s = Soup()
    dark = rgb(44, 48, 66)
    s.add(box((0, 0.420, -0.030), (0.440, 0.066, 0.400)), dark, CLOTH)
    s.add(box((0, 0.800, -0.252), (0.400, 0.480, 0.064)), dark, CLOTH)
    s.add(ball((0, 1.040, -0.252), (0.200, 0.050, 0.032)), dark, CLOTH)
    s.add(box((0, 0.500, -0.250), (0.070, 0.200, 0.040)), METAL)
    s.add(frustum((0, 0.100, -0.03), (0, 0.390, -0.03), 0.028, 0.028, sides=10), METAL)
    for i in range(5):
        a = i * math.tau / 5 + 0.3
        end = v3(math.cos(a) * 0.230, 0.050, -0.03 + math.sin(a) * 0.230)
        s.add(capsule((0, 0.100, -0.03), end, 0.022, 0.016, sides=8), METAL)
        s.add(ball(end + v3(0, -0.022, 0), (0.030, 0.028, 0.030)), PLASTIC)
    return s.moved(place(at, yaw))


def bed(at) -> Soup:
    """a small cot with a headboard at its -x end; the mattress top is at y 0.46"""
    s = Soup()
    x, _, z = at
    s.add(box((x, 0.335, z), (1.36, 0.110, 0.72)), WOOD, 2)
    s.add(box((x, 0.420, z), (1.30, 0.084, 0.66)), rgb(238, 232, 220), CLOTH)
    for dx in (-0.66, 0.66):
        for dz in (-0.33, 0.33):
            s.add(box((x + dx, 0.140, z + dz), (0.064, 0.280, 0.064)), WOOD_DARK, 2)
    s.add(box((x - 0.700, 0.580, z), (0.052, 0.560, 0.74)), WOOD_DARK, 2)
    s.add(ball((x - 0.700, 0.870, z), (0.040, 0.050, 0.340)), WOOD_DARK, 2)
    return s


def clock(at, hours: float, size: float = 0.17) -> Soup:
    """a round wall clock facing +z, showing `hours` (1.5 is half past one)"""
    s = Soup()
    at = np.asarray(at, F32)
    s.add(ball(at, (size, size, 0.018)), WHITE, FLAT)
    s.add(torus(at + v3(0, 0, 0.010), size, size * 0.11, rx(math.pi / 2), n=48, k=8), rgb(40, 60, 100))
    for i in range(12):
        a = i * math.tau / 12
        d = v3(math.sin(a), math.cos(a), 0)
        s.add(tube([at + d * size * 0.72 + v3(0, 0, 0.022), at + d * size * 0.84 + v3(0, 0, 0.022)], size * 0.028, sides=4),
              rgb(60, 64, 86), FLAT)
    for turn, long, thick in ((math.tau * (hours % 12) / 12, 0.48, 0.062), (math.tau * (hours % 1.0), 0.72, 0.040)):
        d = v3(math.sin(turn), math.cos(turn), 0)
        s.add(tube([at + v3(0, 0, 0.028), at + d * size * long + v3(0, 0, 0.028)], size * thick, sides=5), rgb(30, 30, 44), FLAT)
    s.add(bead(at + v3(0, 0, 0.032), size * 0.09), rgb(214, 60, 50), FLAT)
    return s


def plant(x: float, z: float, k: float = 1.0) -> Soup:
    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.120, 0.004), (0.165, 0.280), (0.185, 0.290), (0.160, 0.320), (0.0, 0.300)], (x, 0, z), sides=26),
          rgb(196, 98, 60), 5)
    rng = np.random.default_rng(12)
    for i in range(16):
        a = i * math.tau / 16 + float(rng.uniform(-0.2, 0.2))
        reach, high = float(rng.uniform(0.14, 0.30)) * k, float(rng.uniform(0.55, 0.92)) * k
        path = bezier((x, 0.28, z), (x + math.cos(a) * reach * 0.3, high, z + math.sin(a) * reach * 0.3),
                      (x + math.cos(a) * reach * 0.8, high, z + math.sin(a) * reach * 0.8),
                      (x + math.cos(a) * reach, high - 0.16, z + math.sin(a) * reach), 10)
        s.add(tube(path, 0.045 * np.sin(np.linspace(0.15, math.pi - 0.05, 10)) + 0.003, sides=6, flat_axis=(0, 1, 0), flat=0.14),
              (rgb(72, 140, 62), rgb(96, 160, 66), rgb(54, 116, 60))[i % 3], FOLIAGE)
    return s


# ---------------------------------------------------------------- the flat at night
def night_window(cx: float, cy: float, z: float, wide: float, high: float, seed: int = 5) -> Soup:
    """the city after dark, seen through a window on the back wall"""
    rng = np.random.default_rng(seed)
    s = Soup()
    s.add(box((cx, cy, z), (wide, high, 0.006)), rgb(24, 38, 90), FLAT)
    s.add(ball((cx + wide * 0.30, cy + high * 0.30, z + 0.008), (0.062, 0.062, 0.004)), rgb(250, 244, 212), FLAT)
    for dx, dy in ((-0.38, 0.38), (-0.12, 0.30), (0.06, 0.42), (-0.30, 0.18), (0.18, 0.22), (0.42, 0.08)):
        s.add(bead(v3(cx + dx * wide, cy + dy * high, z + 0.008), 0.0065), rgb(226, 232, 255), FLAT)
    x = cx - wide / 2
    while x < cx + wide / 2 - 0.02:
        w = float(min(rng.uniform(0.10, 0.19), cx + wide / 2 - x))
        h = float(rng.uniform(0.22, 0.56)) * high
        s.add(box((x + w / 2, cy - high / 2 + h / 2, z + 0.010), (w - 0.006, h, 0.004)), rgb(14, 20, 48), FLAT)
        for wy in np.arange(cy - high / 2 + 0.050, cy - high / 2 + h - 0.030, 0.060):
            for wx in np.arange(x + 0.026, x + w - 0.020, 0.040):
                if rng.uniform() < 0.46:
                    s.add(box((wx, wy, z + 0.014), (0.018, 0.026, 0.002)),
                          (rgb(255, 214, 120), rgb(255, 236, 180), rgb(170, 214, 255))[int(rng.integers(3))], FLAT)
        x += w
    frame = rgb(232, 230, 224)
    for dx, dy, fw, fh in ((0, high / 2, wide + 0.09, 0.06), (0, -high / 2, wide + 0.12, 0.06), (-wide / 2, 0, 0.06, high),
                           (wide / 2, 0, 0.06, high), (0, 0, 0.030, high)):
        s.add(box((cx + dx, cy + dy, z + 0.030), (fw, fh, 0.050)), frame)
    return s


def flat_set() -> Soup:
    """their home: desk and chair in the middle, the little one's cot at the back right"""
    s = Soup()
    s.extend(ground(rgb(150, 104, 70), rgb(138, 94, 62), xs=(-5, 5), zs=(-2.05, 5.0), seed=21, n=40))
    for z in np.arange(-1.9, 3.8, 0.24):
        s.add(box((0, 0.002, z), (7.0, 0.002, 0.006)), rgb(104, 70, 48), FLAT)
    wall = rgb(176, 188, 214)
    s.add(box((0, 1.75, -2.10), (7.4, 3.6, 0.1)), wall, 5)
    s.add(box((0, 0.07, -2.040), (7.4, 0.14, 0.02)), rgb(236, 232, 224))
    for x in (-3.3, 3.3):
        s.add(box((x, 1.75, 0.8), (0.1, 3.6, 6.0)), wall * 0.93, 5)
    s.extend(night_window(0.62, 1.62, -2.044, 1.00, 0.92))
    for side in (-1, 1):  # curtains
        for i in range(4):
            x = 0.62 + side * (0.58 + 0.055 * i)
            s.add(tube([v3(x, 0.55, -1.975 + 0.02 * (i % 2)), v3(x, 1.40, -1.960 + 0.02 * (i % 2)), v3(x, 2.20, -1.975 + 0.02 * (i % 2))],
                       0.040, sides=8), rgb(46, 120, 128) * (1.0 if i % 2 else 0.85), CLOTH)
    s.add(tube([v3(-0.10, 2.22, -1.97), v3(1.40, 2.22, -1.97)], 0.014, sides=8), WOOD_DARK)
    # the family photo: father and daughter
    fx, fy = -0.60, 1.74
    s.add(box((fx, fy, -2.036), (0.46, 0.36, 0.026)), WOOD)
    s.add(box((fx, fy, -2.020), (0.39, 0.29, 0.006)), rgb(168, 214, 240), FLAT)
    for dx, dy, r, body in ((-0.075, 0.020, 0.052, rgb(96, 140, 176)), (0.085, -0.030, 0.040, rgb(222, 64, 110))):
        s.add(ball((fx + dx, fy - 0.100, -2.012), (r * 1.3, 0.070, 0.004)), body, FLAT)
        s.add(ball((fx + dx, fy + dy, -2.008), (r, r * 1.1, 0.004)), rgb(226, 164, 118), FLAT)
        s.add(ball((fx + dx, fy + dy + r * 0.62, -2.004), (r * 1.02, r * 0.62, 0.004)), rgb(36, 24, 22), FLAT)
    # a shelf of books
    s.add(box((-1.28, 1.30, -1.96), (0.80, 0.036, 0.20)), WOOD, 2)
    x = -1.62
    rng = np.random.default_rng(31)
    for i in range(14):
        w = float(rng.uniform(0.032, 0.055))
        h = float(rng.uniform(0.16, 0.26))
        if x + w > -0.95:
            break
        s.add(box((x + w / 2, 1.318 + h / 2, -1.96), (w - 0.004, h, 0.15)),
              (rgb(206, 68, 56), rgb(56, 110, 180), rgb(232, 176, 60), rgb(70, 140, 92), rgb(140, 90, 160))[i % 5])
        x += w
    s.extend(plant(-1.45, -1.55))
    s.extend(desk((0.0, 0, 0.02), 1.06, 0.50))
    s.extend(office_chair((0.0, 0, -0.45)))
    s.extend(bed((1.02, 0, -1.42)))
    return s


# ---------------------------------------------------------------- the office
def office_set() -> Soup:
    s = Soup()
    s.extend(ground(rgb(122, 134, 156), rgb(112, 124, 146), xs=(-6, 6), zs=(-5, 6), seed=22, n=40))
    wall = rgb(228, 224, 214)
    s.add(box((0, 3.10, -3.30), (9.0, 0.90, 0.1)), wall, 5)
    s.add(box((0, 0.45, -3.30), (9.0, 0.90, 0.1)), wall, 5)
    for x in (-2.6, -0.9, 0.9, 2.6):
        s.add(box((x, 1.78, -3.28), (0.09, 1.80, 0.08)), rgb(96, 104, 122))
    s.add(box((-3.55, 1.78, -3.30), (1.9, 1.80, 0.1)), wall, 5)
    s.add(box((3.55, 1.78, -3.30), (1.9, 1.80, 0.1)), wall, 5)
    for x in (-3.7, 3.7):  # the side walls, with a notice board each
        s.add(box((x, 1.75, 0.6), (0.1, 3.6, 8.0)), wall * 0.93, 5)
        inside = x - math.copysign(0.062, x)
        s.add(box((inside, 1.55, -0.40), (0.014, 0.90, 1.40)), rgb(150, 110, 80))
        for i, (dy, dz) in enumerate(((0.22, -0.45), (0.20, 0.05), (-0.18, -0.20), (-0.16, 0.42), (0.18, 0.48))):
            s.add(box((inside - math.copysign(0.010, x), 1.55 + dy, -0.40 + dz), (0.006, 0.24, 0.26)),
                  (rgb(250, 226, 120), rgb(180, 220, 250), WHITE, rgb(250, 190, 200), rgb(190, 240, 180))[i], FLAT)
    # the desks behind, each with its screen, and the glass walls between
    for i, (x, z) in enumerate(((-1.20, -1.55), (1.20, -1.55), (-1.35, -2.55), (1.35, -2.55), (0.0, -2.60))):
        s.extend(desk((x, 0, z), 0.86, 0.46))
        s.extend(monitor((x + 0.04, 0.74, z + 0.02), 0.20 * (1 if x < 0 else -1), seed=7 + i))
        s.extend(office_chair((x, 0, z - 0.40)))
    for x in (-0.62, 0.62):
        s.add(box((x, 0.92, -1.55), (0.030, 0.56, 0.90)), rgb(150, 200, 214))
        s.add(box((x, 1.21, -1.55), (0.042, 0.030, 0.92)), METAL)
    s.extend(plant(-1.85, -0.75, 1.1))
    s.extend(plant(2.00, -1.00, 1.0))
    s.extend(desk((0.0, 0, 0.02), 1.06, 0.50))
    s.extend(office_chair((0.0, 0, -0.45)))
    return s


def city_view(day: float) -> Soup:
    """what is outside the office windows: day runs 0 (morning) to 1 (night)"""
    s = Soup()
    morning, evening, night = rgb(166, 214, 250), rgb(250, 164, 100), rgb(26, 38, 92)
    sky = morning + (evening - morning) * min(1.0, day * 2) if day < 0.5 else evening + (night - evening) * min(1.0, day * 2 - 1)
    s.add(box((0, 1.78, -3.62), (6.6, 2.0, 0.02)), sky, FLAT)
    rng = np.random.default_rng(44)
    x = -3.0
    dim = 1.0 - 0.62 * day
    while x < 3.0:
        w = float(rng.uniform(0.34, 0.62))
        h = float(rng.uniform(0.35, 1.25))
        tone = (rgb(150, 170, 200), rgb(176, 160, 180), rgb(130, 156, 178))[int(rng.integers(3))] * dim
        s.add(box((x + w / 2, 0.88 + h / 2, -3.56), (w - 0.04, h, 0.02)), tone, FLAT)
        for wy in np.arange(1.00, 0.88 + h - 0.08, 0.15):
            for wx in np.arange(x + 0.08, x + w - 0.07, 0.11):
                lit = rng.uniform() < day - 0.25
                s.add(box((wx, wy, -3.54), (0.056, 0.078, 0.004)), rgb(255, 220, 130) if lit else tone * 1.22, FLAT)
        x += w
    return s


# ---------------------------------------------------------------- the morning road
def scooter(spin: float = 0.0, colour=None) -> Soup:
    """his scooter, front towards +z; the seat top is at y 0.62"""
    s = Soup()
    colour = rgb(40, 100, 160) if colour is None else colour
    for z in (-0.46, 0.52):
        hub = v3(0, 0.205, z)
        s.add(torus(hub, 0.150, 0.056, rz(math.pi / 2), n=40, k=10), rgb(32, 30, 36))
        s.add(torus(hub, 0.082, 0.016, rz(math.pi / 2), n=30, k=6), STEEL)
        for i in range(5):
            a = spin + i * math.tau / 5
            s.add(tube([hub, hub + v3(0, math.sin(a) * 0.09, math.cos(a) * 0.09)], 0.008, sides=4), STEEL_DARK)
        s.add(bead(hub, 0.030), STEEL)
    s.add(box((0, 0.255, 0.170), (0.250, 0.052, 0.420)), colour)  # footboard
    s.add(ball((0, 0.430, -0.300), (0.175, 0.175, 0.330)), colour)  # the body behind
    s.add(box((0, 0.596, -0.170), (0.190, 0.060, 0.520)), rgb(34, 30, 36), CLOTH)  # seat
    s.add(ball((0, 0.596, -0.430), (0.096, 0.036, 0.070)), rgb(34, 30, 36), CLOTH)
    s.add(box((0, 0.560, 0.445), (0.270, 0.520, 0.060), rx(-0.22)), colour)  # front shield
    s.add(ball((0, 0.405, 0.520), (0.085, 0.095, 0.150)), colour)  # front mudguard
    s.add(tube([v3(0, 0.40, 0.50), v3(0, 0.78, 0.40), v3(0, 0.92, 0.355)], 0.036, sides=10), colour)
    s.add(ball((0, 0.935, 0.350), (0.105, 0.078, 0.080)), colour)
    s.add(ball((0, 0.935, 0.425), (0.052, 0.046, 0.026)), rgb(255, 244, 196), FLAT)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.08, 0.935, 0.345), v3(sx * 0.215, 0.930, 0.305)], 0.015, sides=8), STEEL_DARK)
        s.add(capsule((sx * 0.185, 0.930, 0.314), (sx * 0.250, 0.927, 0.295), 0.022, sides=8), PLASTIC)
        s.add(tube([v3(sx * 0.12, 0.945, 0.340), v3(sx * 0.230, 1.080, 0.330)], 0.007, sides=5), STEEL_DARK)
        s.add(ball((sx * 0.238, 1.095, 0.330), (0.048, 0.034, 0.014)), STEEL)
    s.add(box((0, 0.520, -0.630), (0.090, 0.045, 0.030)), rgb(232, 40, 40), FLAT)
    s.add(box((0, 0.400, -0.632), (0.170, 0.090, 0.006)), rgb(250, 220, 70), FLAT)
    return s


def car(colour, *, taxi: bool = False) -> Soup:
    """a small car, front towards +z, standing on the road"""
    s = Soup()
    colour = np.asarray(colour, F32)
    s.add(box((0, 0.500, 0.0), (1.140, 0.380, 2.100)), colour)
    for x in (-0.570, 0.570):
        s.add(capsule((x * 0.965, 0.665, -1.02), (x * 0.965, 0.665, 1.02), 0.030, sides=8), colour)
    for z in (-1.050, 1.050):
        s.add(capsule((-0.54, 0.665, z * 0.972), (0.54, 0.665, z * 0.972), 0.030, sides=8), colour)
    s.add(box((0, 0.860, -0.130), (1.020, 0.360, 1.120)), colour)
    s.add(ball((0, 1.040, -0.130), (0.500, 0.070, 0.540)), colour)
    glass = rgb(150, 196, 226)
    s.add(box((0, 0.875, 0.434), (0.900, 0.250, 0.006)), glass, FLAT)
    s.add(box((0, 0.875, -0.694), (0.900, 0.250, 0.006)), glass * 0.85, FLAT)
    for x in (-0.512, 0.512):
        for z in (-0.405, 0.135):
            s.add(box((x, 0.875, z), (0.006, 0.250, 0.460)), glass * 0.92, FLAT)
    for x in (-0.575, 0.575):
        for z in (-0.700, 0.700):
            hub = v3(x, 0.215, z)
            s.add(torus(hub, 0.155, 0.062, rz(math.pi / 2), n=30, k=8), rgb(30, 28, 34))
            s.add(ball(hub, (0.040, 0.095, 0.095)), STEEL)
    for x in (-0.40, 0.40):
        s.add(box((x, 0.540, 1.052), (0.180, 0.100, 0.006)), rgb(255, 244, 196), FLAT)
        s.add(box((x, 0.560, -1.052), (0.150, 0.100, 0.006)), rgb(226, 44, 40), FLAT)
    s.add(box((0, 0.430, -1.054), (0.300, 0.095, 0.006)), WHITE, FLAT)
    if taxi:
        s.add(box((0, 1.135, -0.13), (0.260, 0.090, 0.150)), rgb(250, 190, 40))
    return s


def bus(colour=None) -> Soup:
    s = Soup()
    colour = rgb(206, 60, 52) if colour is None else colour
    s.add(box((0, 1.160, 0.0), (1.500, 1.720, 3.600)), colour)
    s.add(box((0, 2.050, 0.0), (1.440, 0.080, 3.500)), WHITE)
    glass = rgb(160, 204, 232)
    for x in (-0.753, 0.753):
        for z in np.linspace(-1.35, 1.35, 6):
            s.add(box((x, 1.480, z), (0.006, 0.500, 0.400)), glass, FLAT)
    s.add(box((0, 1.470, 1.803), (1.280, 0.620, 0.006)), glass, FLAT)
    s.add(box((0, 1.920, 1.806), (0.700, 0.130, 0.006)), rgb(30, 30, 40), FLAT)
    for x in (-0.75, 0.75):
        for z in (-1.20, 1.20):
            s.add(torus((x, 0.290, z), 0.215, 0.085, rz(math.pi / 2), n=34, k=8), rgb(30, 28, 34))
    for x in (-0.55, 0.55):
        s.add(box((x, 0.640, 1.805), (0.190, 0.120, 0.006)), rgb(255, 244, 196), FLAT)
    return s


def tower(x: float, z: float, wide: float, high: float, colour, seed: int) -> Soup:
    rng = np.random.default_rng(seed)
    s = Soup()
    s.add(box((x, high / 2, z), (wide, high, wide * 0.8)), colour, 5)
    for wy in np.arange(0.55, high - 0.25, 0.44):
        for wx in np.linspace(-wide / 2 + 0.22, wide / 2 - 0.22, max(2, int(wide / 0.36))):
            s.add(box((x + wx, wy, z + wide * 0.4 + 0.006), (0.200, 0.260, 0.004)),
                  rgb(196, 224, 246) if rng.uniform() < 0.8 else rgb(255, 232, 170), FLAT)
    s.add(box((x, high + 0.05, z), (wide + 0.08, 0.10, wide * 0.8 + 0.08)), rgb(236, 232, 224))
    return s


def signal(x: float, z: float) -> Soup:
    s = Soup()
    s.add(frustum((x, 0.0, z), (x, 2.05, z), 0.045, 0.040, sides=10), STEEL_DARK)
    s.add(box((x, 2.30, z), (0.190, 0.520, 0.120)), rgb(40, 40, 50))
    for y, colour in ((2.46, rgb(255, 56, 46)), (2.30, rgb(104, 84, 30)), (2.14, rgb(30, 84, 50))):
        s.add(ball((x, y, z + 0.066), (0.056, 0.056, 0.010)), colour, FLAT)
    return s


def traffic_set() -> Soup:
    s = Soup()
    s.extend(ground(rgb(92, 92, 104), rgb(84, 84, 96), xs=(-9, 9), zs=(-24, 8), seed=23, n=60))
    for x in (-1.02, 1.02):
        for z in np.arange(-22.0, 7.0, 1.3):
            s.add(box((x, 0.004, z), (0.070, 0.004, 0.650)), rgb(236, 232, 214), FLAT)
    for x in (-3.55, 3.55):
        s.add(box((x, 0.070, -8.0), (1.10, 0.140, 32.0)), rgb(186, 176, 164), 5)
        s.add(box((x - math.copysign(0.57, x), 0.075, -8.0), (0.070, 0.150, 32.0)), rgb(250, 220, 70))
    colours = (rgb(214, 170, 130), rgb(150, 178, 204), rgb(196, 150, 160), rgb(160, 186, 160), rgb(206, 194, 164))
    for i, (x, z, w, h) in enumerate(((-5.2, -3.0, 1.9, 4.2), (5.3, -4.5, 2.0, 5.0), (-5.0, -7.5, 1.7, 5.6), (4.9, -9.5, 1.8, 4.0),
                                      (-5.6, -13.0, 2.4, 4.6), (5.6, -15.0, 2.3, 6.2), (-3.2, -21.0, 2.6, 5.4), (0.2, -23.0, 3.0, 7.0),
                                      (3.6, -21.0, 2.4, 4.8), (-5.4, 1.4, 1.6, 3.4))):
        s.extend(tower(x, z, w, h, colours[i % len(colours)], 50 + i))
    for x, z, k in ((-3.6, -1.4, 0.42), (3.6, -2.2, 0.46), (-3.7, -6.0, 0.50), (3.7, -7.4, 0.44), (-3.6, -11.0, 0.52)):
        s.extend(bush(x, z, k, seed=int(-z * 3)))
    s.extend(signal(-1.62, -2.20))
    return s


# ---------------------------------------------------------------- the things he carries
def house_model(at, k: float = 1.0, yaw: float = 0.35) -> Soup:
    s = Soup()
    s.add(box((0, 0.070, 0), (0.200, 0.140, 0.170)), rgb(250, 222, 160))
    for sx in (-1, 1):
        s.add(box((sx * 0.060, 0.176, 0), (0.160, 0.026, 0.200), rz(-sx * 0.68)), rgb(206, 80, 56))
    s.add(box((0, 0.045, 0.087), (0.050, 0.090, 0.004)), rgb(110, 70, 48), FLAT)
    for sx in (-1, 1):
        s.add(box((sx * 0.062, 0.078, 0.087), (0.036, 0.036, 0.004)), rgb(150, 200, 240), FLAT)
    return s.moved(place(at, yaw, k))


def school_bag(at, k: float = 1.0, yaw: float = -0.3) -> Soup:
    s = Soup()
    s.add(box((0, 0.095, 0), (0.160, 0.190, 0.095)), rgb(232, 112, 36), CLOTH)
    s.add(box((0, 0.062, 0.052), (0.110, 0.078, 0.022)), rgb(250, 182, 40), CLOTH)
    s.add(torus((0, 0.196, 0), 0.040, 0.010, rx(math.pi / 2), arc=math.pi, start=math.pi, n=20, k=6), rgb(196, 80, 28))
    return s.moved(place(at, yaw, k))


def coin_stack(at, k: float = 1.0) -> Soup:
    s = Soup()
    for i, (dx, n) in enumerate(((-0.055, 4), (0.012, 7), (0.078, 3))):
        for j in range(n):
            s.add(lathe([(0.0, 0.0), (0.033, 0.001), (0.033, 0.014), (0.0, 0.016)], (dx, j * 0.019, 0.01 * i), sides=18), rgb(246, 196, 66))
    return s.moved(place(at, 0.0, k))
