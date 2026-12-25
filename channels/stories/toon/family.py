"""The people of the Nanna story: a father, his little daughter and the same daughter grown up.
Like cast.py, every figure stands on y = 0, faces +z, and is moved into place by the scene."""

from __future__ import annotations

import math

import numpy as np

from channels.stories.toon.cast import (
    BROWN,
    CLOTH,
    FLAT,
    HAIR,
    INK,
    MAROON,
    PINK,
    RED,
    WHITE,
    about,
    face,
    hand,
    surface,
)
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
    unit,
    v3,
)

SKIN, SKIN_OLD, SKIN_GIRL = rgb(198, 134, 92), rgb(186, 128, 92), rgb(230, 170, 124)
SKIN_BABY = rgb(236, 180, 138)
SHIRT, SHIRT_BEST = rgb(96, 140, 176), rgb(238, 228, 208)
TROUSERS, BELT = rgb(94, 80, 70), rgb(70, 46, 30)
TOWEL, TOWEL_EDGE = rgb(246, 242, 232), rgb(190, 46, 40)
GREY = rgb(188, 186, 182)
PINAFORE, BLOUSE, RIBBON = rgb(42, 80, 164), rgb(248, 248, 244), rgb(216, 40, 46)
KURTA, DUPATTA, LEGGINGS = rgb(206, 64, 106), rgb(250, 190, 48), rgb(40, 92, 116)
GOWN, STOLE = rgb(36, 32, 50), rgb(236, 176, 44)
SHIRT_OFFICE, TROUSERS_OFFICE = rgb(176, 204, 236), rgb(52, 58, 78)
TEE, TRACK = rgb(52, 124, 108), rgb(44, 50, 74)
NIGHTIE, SKIRT, CHOLI = rgb(238, 140, 176), rgb(208, 36, 64), rgb(250, 188, 40)
GOLDLINE = rgb(250, 200, 70)
SLIPPER_OLD, STRAP_OLD = rgb(128, 138, 150), rgb(52, 76, 128)
SLIPPER_NEW, STRAP_NEW = rgb(150, 92, 52), rgb(98, 54, 30)
SHOE, TEAR = rgb(32, 26, 30), rgb(170, 222, 252)
HOSPITAL = rgb(176, 206, 222)  # the gown they give him
SAREE_PLAIN, BLOUSE_PLAIN, TRIM_PLAIN = rgb(226, 218, 204), rgb(132, 122, 138), rgb(146, 142, 150)  # what she wears after
SILK, DHOTI = rgb(246, 232, 200), rgb(246, 244, 236)
SILK_GROOM, MAROON_SILK = rgb(250, 208, 128), rgb(164, 28, 52)
SAREE_BRIDE, BLOUSE_BRIDE = rgb(204, 24, 58), rgb(146, 16, 56)
SAREE_MARRIED, BLOUSE_MARRIED = rgb(22, 128, 120), rgb(204, 58, 96)
GOLD, PEARL, JASMINE, KUMKUM = rgb(246, 192, 56), rgb(250, 246, 232), rgb(250, 250, 242), rgb(214, 28, 36)
TOWELS = {"shoulder": (TOWEL, TOWEL_EDGE), "kanduva": (rgb(250, 242, 218), GOLD), "maroon": (MAROON_SILK, GOLD)}


def knee_of(hip, foot, thigh: float, shin: float, forward=(0.0, 0.0, 1.0)) -> np.ndarray:
    """where the knee goes between a hip and a foot, bending towards forward"""
    hip, foot = np.asarray(hip, F32), np.asarray(foot, F32)
    d = foot - hip
    dist = float(np.linalg.norm(d)) + 1e-9
    u = d / dist
    reach = min(dist, thigh + shin - 1e-3)
    f = np.asarray(forward, F32)
    f = unit(f - u * np.dot(f, u))
    a = (thigh**2 - shin**2 + reach**2) / (2 * reach)
    return (hip + u * a + f * math.sqrt(max(thigh**2 - a * a, 0.0))).astype(F32)


def _moved(soup: Soup, m: np.ndarray) -> Soup:
    return soup.moved(m)


def _shift(soup: Soup, by) -> None:
    by = np.asarray(by, F32)
    soup.items = [((p + by).astype(F32), n, c, i, k) for p, n, c, i, k in soup.items]


def _features(h: Soup, centre, radii, *, spread, ey, size, mouth_y, mouth_w, smile=0.6, sad=0.0, open_=0.0, closed=False,
              kajal=False, brow=HAIR, tears=0.0, t=0.0, skin=SKIN, blush=0.0) -> None:
    """eyes, brows, nose, mouth and tears on an egg-shaped head"""
    face(h, centre, radii, spread, ey, size, closed=closed, kajal=kajal, brows=False)
    for sx in (-1, 1):
        x = sx * spread
        pts = [surface(centre, radii, x - sx * size * 1.2, ey + size * (2.0 + 0.8 * sad), 0.012),
               surface(centre, radii, x, ey + size * (2.3 + 0.2 * sad), 0.012),
               surface(centre, radii, x + sx * size * 1.35, ey + size * (1.9 - 0.45 * sad), 0.012)]
        h.add(tube(pts, size * 0.22, sides=6), brow, FLAT)
        if blush > 0:
            h.add(ball(surface(centre, radii, sx * spread * 1.55, ey - size * 1.9, -0.006), (size * 0.62, size * 0.38, 0.008)),
                  rgb(236, 112, 108))
        if tears > 0:
            _tear_track(h, centre, radii, x, sx, ey, size, mouth_y, tears, t, skin)
    h.add(ball(surface(centre, radii, 0, ey - size * 1.55, -0.002), (size * 0.55, size * 0.68, size * 0.62)), skin * 0.9)
    if open_ > 0.08:
        inside = surface(centre, radii, 0, mouth_y, -0.004)
        h.add(ball(inside, (mouth_w * 0.66, mouth_w * 0.62 * open_ + 0.003, 0.012)), MAROON, FLAT)
        if open_ > 0.35:
            h.add(box(inside + v3(0, mouth_w * 0.36 * open_, 0.010), (mouth_w * 0.82, mouth_w * 0.16, 0.004)), WHITE, FLAT)
    else:
        curve = smile - 1.2 * sad
        shake = mouth_w * 0.075 * tears if sad > 0.3 and tears > 0.5 else 0.0  # lips that will not stay still
        pts = [surface(centre, radii, mouth_w * a, mouth_y + mouth_w * 0.55 * curve * (a * a - 0.4) + shake * math.sin(t * 23 + a * 7), 0.008)
               for a in (-1, -0.5, 0, 0.5, 1)]
        h.add(tube(pts, mouth_w * 0.12, sides=6), MAROON, FLAT)


def _tear_track(h: Soup, centre, radii, x: float, sx: int, ey: float, size: float, mouth_y: float, tears: float, t: float, skin) -> None:
    """tears that well under the eye, then roll down the cheek leaving it wet"""
    def on_cheek(k: float, out: float = 0.010):
        return surface(centre, radii, x + sx * size * (0.35 + 0.55 * math.sin(k * 2.2)), ey - size * 1.0 + (mouth_y - ey + size * 0.4) * k, out)

    wet = skin * 0.45 + TEAR * 0.55
    h.add(bead(surface(centre, radii, x - sx * size * 0.30, ey - size * 0.42, size * 0.012 + 0.030), size * 0.13 * tears), WHITE, FLAT)
    h.add(ball(surface(centre, radii, x + sx * size * 0.30, ey - size * 0.98, 0.016), (size * 0.42 * tears, size * 0.24 * tears, 0.006)),
          TEAR, FLAT)
    fall = ((t * 0.36 + (0.47 if sx > 0 else 0.0)) % 1.0) ** 1.5
    if tears > 0.3:
        trail = [on_cheek(fall * i / 7, 0.007) for i in range(8)]
        if fall > 0.04:
            h.add(tube(trail, size * 0.085 * tears, sides=6), wet, FLAT)
        h.add(ball(on_cheek(fall, 0.013), (size * 0.25 * tears, size * 0.36 * tears, 0.008)), TEAR, FLAT)
        h.add(bead(on_cheek(fall, 0.022), size * 0.075 * tears), WHITE, FLAT)


def _turn_head(h: Soup, pivot_y: float, turn: float, nod: float, tilt: float) -> Soup:
    return h.moved(about((0, pivot_y, 0), ry(turn) @ rz(tilt) @ rx(nod)))


def _limb(s: Soup, a, b, c, r: float, upper, lower, cuff=None) -> None:
    """upper arm (or thigh) a to b, forearm (or shin) b to c, outlined as one"""
    a, b, c = (np.asarray(p, F32) for p in (a, b, c))
    oid = s.add(capsule(a, b, r, r * 0.84, sides=12), upper, CLOTH)
    s.add(capsule(b, c, r * 0.84, r * 0.66, sides=12), lower, oid=oid)
    if cuff is not None:
        d = unit(c - b)
        s.add(frustum(b - d * 0.022, b + d * 0.022, r * 0.99, r * 0.99, sides=12), cuff, CLOTH)


def slipper(at, *, new: bool, broken: bool = False) -> Soup:
    """one chappal lying on y = at[1], toe towards +z"""
    s = Soup()
    at = np.asarray(at, F32)
    base, strap = (SLIPPER_NEW, STRAP_NEW) if new else (SLIPPER_OLD, STRAP_OLD)
    oid = s.add(ball(at + v3(0, 0.017, 0), (0.064, 0.018, 0.128), detail=(20, 10)), base)
    s.add(ball(at + v3(0, 0.030, 0), (0.054, 0.008, 0.116), detail=(20, 8)), base * (1.12 if new else 0.9), oid=oid)
    if not new:  # worn right through at the heel
        s.add(ball(at + v3(0.006, 0.0375, -0.066), (0.026, 0.004, 0.030), detail=(12, 6)), rgb(70, 64, 66), FLAT)
    post = at + v3(0, 0.040, 0.066)
    for sx in (-1, 1):
        end = at + v3(sx * 0.054, 0.034, -0.012)
        if broken and sx > 0:  # the strap has snapped and hangs loose
            s.add(tube(bezier(post, at + v3(0.03, 0.094, 0.05), at + v3(0.07, 0.08, 0.02), at + v3(0.095, 0.02, 0.03), 10),
                       0.010, sides=6), strap)
            continue
        s.add(tube(bezier(post, at + v3(sx * 0.012, 0.098, 0.052), at + v3(sx * 0.050, 0.092, 0.006), end, 10), 0.011, sides=6), strap)
    s.add(bead(post + v3(0, 0.004, 0), 0.013), strap)
    if broken:  # a safety pin holds what is left
        s.add(torus(post + v3(0.012, 0.012, -0.004), 0.016, 0.0036, rx(math.pi / 2), n=18, k=5), rgb(226, 232, 240), FLAT)
    return s


def formal_shoe(at) -> Soup:
    """a black leather shoe for office, toe towards +z"""
    s = Soup()
    at = np.asarray(at, F32)
    dark = rgb(36, 28, 30)
    oid = s.add(ball(at + v3(0, 0.040, 0.026), (0.056, 0.040, 0.105), detail=(20, 12)), dark)
    s.add(ball(at + v3(0, 0.062, -0.030), (0.046, 0.040, 0.046), detail=(14, 10)), dark, oid=oid)
    s.add(box(at + v3(0, 0.008, 0.016), (0.104, 0.016, 0.200)), rgb(20, 16, 18))
    s.add(ball(at + v3(0.014, 0.073, 0.074), (0.016, 0.006, 0.012), detail=(8, 6)), rgb(190, 190, 206), FLAT)
    return s


def shoe(at) -> Soup:
    """one shiny school shoe, toe towards +z"""
    s = Soup()
    at = np.asarray(at, F32)
    oid = s.add(ball(at + v3(0, 0.032, 0.016), (0.048, 0.034, 0.080), detail=(18, 12)), SHOE)
    s.add(ball(at + v3(0, 0.050, -0.024), (0.040, 0.032, 0.040), detail=(14, 10)), SHOE, oid=oid)
    s.add(tube([at + v3(-0.04, 0.052, 0.0), at + v3(0, 0.074, 0.006), at + v3(0.04, 0.052, 0.0)], 0.007, sides=6), rgb(70, 62, 66))
    s.add(ball(at + v3(0.012, 0.060, 0.060), (0.014, 0.005, 0.010), detail=(8, 6)), rgb(170, 170, 190), FLAT)
    return s


# ---------------------------------------------------------------- what is worn at a wedding
def bashingam(h: Soup, centre, radii, y: float) -> None:
    """the Telugu wedding ornament tied across the forehead of bride and groom"""
    pts = [surface(centre, radii, x, y - 0.6 * x * x, 0.014) for x in np.linspace(-0.082, 0.082, 9)]
    h.add(tube(pts, 0.0062, sides=6), GOLD, FLAT)
    for i, p in enumerate(pts[1:-1]):
        h.add(bead(p + v3(0, -0.010, 0.004), 0.0062), PEARL if i % 2 else KUMKUM, FLAT)
    h.add(ball(surface(centre, radii, 0, y - 0.030, 0.016), (0.012, 0.017, 0.006)), GOLD, FLAT)


def garland(s: Soup, neck_y: float, low_y: float, front, wide: float = 0.078) -> None:
    """the wedding garland of jasmine and roses, hanging from the neck to the waist"""
    path = []
    for u in np.linspace(0, 1, 30):
        a = math.pi * u
        x = wide * math.cos(a) * (1 + 0.55 * math.sin(a))
        y = neck_y - (neck_y - low_y) * math.sin(a) ** 0.8
        path.append(v3(x, y, max(front(y), 0.05) + 0.026 - 0.030 * abs(math.cos(a)) ** 3))
    colours = (JASMINE, JASMINE, rgb(236, 62, 96), JASMINE, JASMINE, rgb(250, 168, 40))
    for i, p in enumerate(path):
        s.add(ball(p, (0.022, 0.022, 0.020), detail=(8, 6)), colours[i % len(colours)])
    s.add(ball((path[15] + path[14]) / 2 + v3(0, -0.035, 0.004), (0.034, 0.042, 0.028), detail=(10, 8)), rgb(236, 62, 96))


# ---------------------------------------------------------------- Nanna
ARMS = {  # elbow, wrist for the +x arm; mirrored for the other
    "down": ((0.255, 0.885, 0.015), (0.262, 0.700, 0.060)),
    "bars": ((0.235, 0.950, 0.215), (0.200, 0.925, 0.430)),
    "sack": ((0.385, 1.335, 0.070), (0.272, 1.590, 0.040)),
    "wave": ((0.345, 1.150, 0.065), (0.330, 1.385, 0.105)),
    "umbrella": ((0.285, 0.945, 0.140), (0.245, 1.085, 0.300)),
    "drink": ((0.235, 1.000, 0.190), (0.070, 1.215, 0.235)),
    "tummy": ((0.262, 0.905, 0.075), (0.055, 0.845, 0.170)),
    "eye": ((0.300, 1.085, 0.160), (0.085, 1.345, 0.200)),
    "pat": ((0.335, 1.000, 0.150), (0.420, 0.930, 0.330)),
    "hug": ((0.335, 0.985, 0.155), (0.085, 1.000, 0.365)),
    "chest": ((0.245, 0.945, 0.140), (0.030, 1.000, 0.230)),
    "give": ((0.245, 0.915, 0.135), (0.150, 0.925, 0.370)),
    "bless": ((0.300, 1.175, 0.190), (0.228, 1.432, 0.308)),
    "cradle": ((0.255, 0.880, 0.110), (0.082, 0.905, 0.262)),
    "phone": ((0.285, 1.030, 0.140), (0.180, 1.290, 0.075)),
    "feed": ((0.235, 0.975, 0.230), (0.110, 1.030, 0.400)),
    "lap": ((0.270, 0.905, 0.085), (0.130, 0.770, 0.270)),
    "pocket": ((0.280, 0.900, -0.030), (0.155, 0.745, 0.075)),
    "clap": ((0.260, 0.930, 0.140), (0.045, 1.030, 0.300)),
    "type": ((0.262, 0.920, 0.110), (0.105, 1.058, 0.365)),
    "back": ((0.335, 0.955, -0.075), (0.095, 0.850, -0.165)),
    "watch": ((0.272, 0.930, 0.140), (0.060, 1.075, 0.255)),
    "mouth": ((0.240, 1.020, 0.175), (0.040, 1.238, 0.212)),
    "tie": ((0.230, 0.940, 0.140), (0.035, 1.100, 0.200)),
    "head": ((0.270, 1.015, 0.285), (0.168, 1.385, 0.125)),  # elbows on the table, holding his head
}


def _nanna_head(t, *, old, mouth, smile, sad, closed, tears, glasses=None, headset=False, helmet=False, tired=0.0,
                mustache=True, skin=None, wedding=False) -> Soup:
    h = Soup()
    skin = skin if skin is not None else SKIN_OLD if old else SKIN
    centre, radii = v3(0, 1.385, 0.012), (0.150, 0.170, 0.148)
    h.add(ball(centre, radii, detail=(36, 26)), skin)
    for sx in (-1, 1):
        h.add(ball((sx * 0.150, 1.372, -0.004), (0.026, 0.040, 0.020), detail=(12, 10)), skin)
    hair = GREY if old else HAIR
    cap = h.add(ball((0, 1.442, -0.038), (0.163, 0.138, 0.162), detail=(30, 20)), hair)
    for sx in (-1, 1):
        h.add(capsule((sx * 0.138, 1.445, 0.030), (sx * 0.142, 1.375, 0.038), 0.024, 0.016, sides=8), hair, oid=cap)
    if old:  # thinning on top: only a soft sweep
        h.add(tube(bezier((-0.090, 1.515, 0.080), (-0.04, 1.552, 0.092), (0.03, 1.554, 0.088), (0.092, 1.512, 0.078), 10),
                   np.linspace(0.020, 0.012, 10), sides=8), hair, oid=cap)
    else:  # a side parting, swept across
        h.add(tube(bezier((-0.105, 1.490, 0.092), (-0.09, 1.560, 0.130), (0.02, 1.566, 0.122), (0.128, 1.496, 0.070), 14),
                   np.linspace(0.038, 0.020, 14), sides=10), hair, oid=cap)
    _features(h, centre, radii, spread=0.057, ey=1.402, size=0.026, mouth_y=1.300, mouth_w=0.046, smile=smile, sad=sad,
              open_=mouth, closed=closed, tears=tears, t=t, skin=skin, brow=GREY * 0.8 if old else HAIR)
    if mustache:
        pts = [surface(centre, radii, 0.064 * a, 1.329 - 0.018 * a * a, 0.014) for a in (-1, -0.55, 0, 0.55, 1)]
        h.add(tube(pts, [0.006, 0.0125, 0.0110, 0.0125, 0.006], sides=8), hair)
    if wedding:
        bashingam(h, centre, radii, 1.487)
    if tired > 0:  # dark under the eyes, heavy lids
        for sx in (-1, 1):
            h.add(ball(surface(centre, radii, sx * 0.057, 1.367, -0.004), (0.029, 0.009 * tired + 0.001, 0.008)),
                  skin * (1 - 0.20 * tired))
            pts = [surface(centre, radii, sx * 0.057 + 0.027 * a, 1.385 - 0.004 * (1 - a * a), 0.014) for a in (-1, 0, 1)]
            h.add(tube(pts, 0.0024 * tired, sides=4), rgb(196, 104, 96), FLAT)
            if not closed and tired > 0.45:  # the upper lid hangs half over the eye
                top = [surface(centre, radii, sx * 0.057 + 0.031 * a, 1.421 - 0.007 * a * a, 0.020) for a in (-1, -0.5, 0, 0.5, 1)]
                h.add(tube(top, 0.0085 * tired, sides=8, flat_axis=(0, 0, 1), flat=0.55), skin * 0.93)
    if glasses if glasses is not None else old:
        frame = rgb(72, 56, 44) if old else rgb(40, 40, 54)
        for sx in (-1, 1):
            c = surface(centre, radii, sx * 0.057, 1.402, 0.025)
            h.add(torus(c, 0.040, 0.0052, rx(math.pi / 2), n=28, k=6, squash=(1.12, 0.92)), frame, FLAT)
            h.add(tube([c + v3(sx * 0.044, 0.004, -0.004), (sx * 0.154, 1.402, 0.040), (sx * 0.154, 1.385, -0.010)], 0.0048, sides=5),
                  frame, FLAT)
        h.add(tube([surface(centre, radii, x, 1.414, 0.027) for x in (-0.014, 0, 0.014)], 0.0048, sides=5), frame, FLAT)
    if old:
        for y in (1.488, 1.508):
            h.add(tube([surface(centre, radii, x, y - 1.4 * x * x, 0.004) for x in (-0.05, -0.02, 0.02, 0.05)], 0.0024, sides=4),
                  skin * 0.72, FLAT)
    if headset:
        dark = rgb(38, 38, 48)
        h.add(tube(bezier((-0.163, 1.385, -0.004), (-0.175, 1.640, -0.004), (0.175, 1.640, -0.004), (0.163, 1.385, -0.004), 20),
                   0.013, sides=8), dark)
        for sx in (-1, 1):
            h.add(ball((sx * 0.166, 1.375, 0.000), (0.028, 0.052, 0.046), detail=(16, 12)), dark)
            h.add(torus((sx * 0.190, 1.375, 0.000), 0.030, 0.006, rz(math.pi / 2), n=24, k=6), rgb(90, 160, 240), FLAT)
        h.add(tube(bezier((-0.176, 1.355, 0.020), (-0.180, 1.290, 0.110), (-0.120, 1.275, 0.170), (-0.060, 1.278, 0.175), 12),
                   0.006, sides=6), dark)
        h.add(ball((-0.052, 1.278, 0.175), (0.020, 0.014, 0.014)), dark)
    if helmet:
        shell = rgb(206, 54, 48)
        h.add(lathe([(0.190, 1.440), (0.188, 1.500), (0.160, 1.565), (0.105, 1.608), (0.0, 1.628)], (0, 0, -0.012), sides=30,
                    smooth=True), shell)
        h.add(torus((0, 1.442, -0.012), 0.188, 0.012, n=44, k=6), rgb(40, 34, 38))
        h.add(tube([v3(-0.150, 1.488, 0.118), v3(0, 1.512, 0.178), v3(0.150, 1.488, 0.118)], 0.014, sides=8), rgb(196, 222, 246))
        for sx in (-1, 1):
            h.add(tube([v3(sx * 0.176, 1.440, 0.000), v3(sx * 0.130, 1.290, 0.060), v3(0, 1.214, 0.105)], 0.007, sides=5),
                  rgb(40, 34, 38))
    return h


def _flap(s: Soup, outline, facing, colour, thick: float = 0.006) -> None:
    """a thin flat piece of cloth: `outline` goes round it in order, and it faces `facing`"""
    front = np.array(outline, F32)
    out = unit(np.asarray(facing, F32))
    if np.dot(sum(np.cross(a, b) for a, b in zip(front, np.roll(front, -1, axis=0), strict=True)), out) < 0:
        front = front[::-1]
    back, n = front - out * thick, len(front)
    pts = [front.mean(axis=0), *front, back.mean(axis=0), *back]
    nrm = [out] * (n + 1) + [-out] * (n + 1)
    faces = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    faces += [(n + 1, n + 2 + (i + 1) % n, n + 2 + i) for i in range(n)]
    for i in range(n):
        j, k = (i + 1) % n, len(pts)
        pts += [front[i], back[i], back[j], front[j]]
        nrm += [unit(np.cross(front[j] - front[i], out))] * 4
        faces += [(k, k + 1, k + 2), (k, k + 2, k + 3)]
    s.add((np.array(pts, F32), np.array(nrm, F32), np.array(faces)), colour, CLOTH)


def _torn_collar(u: Soup, shirt, profile) -> None:
    def on(x: float, y: float, lift: float) -> np.ndarray:  # a point lying on the shirt, or against the neck
        r = float(np.interp(y, [p[1] for p in profile], [p[0] for p in profile]))
        z = max(0.74 * math.sqrt(max(r * r - x * x, 0.0)), math.sqrt(max(0.056**2 - x * x, 0.0)))
        return v3(x, y, z + lift)

    cloth_, thread = shirt * 1.12, shirt * 0.45
    points = []  # neck, lower tip, outer point and side of the neck, for the collar at -x and then at +x
    for sx in (-1, 1):
        points.append((on(sx * 0.004, 1.180, 0.016), on(sx * 0.040, 1.104, 0.014),
                       on(sx * 0.104, 1.138, 0.012), on(sx * 0.054, 1.198, 0.016)))
    _flap(u, points[0], (-0.2, 0.62, 0.76), cloth_)  # the whole one
    neck, tip, point, side = points[1]
    top, hinge = neck + (side - neck) * 0.45, tip + (point - tip) * 0.30
    edge = [top + (hinge - top) * f + v3(w, 0, 0) for f, w in ((0.2, 0.009), (0.4, -0.006), (0.6, 0.008), (0.8, -0.005))]
    _flap(u, [neck, tip, hinge, *edge[::-1], top], (0.2, 0.62, 0.76), cloth_)
    c, sn = math.cos(-1.45), math.sin(-1.45)

    def fallen(p: np.ndarray) -> np.ndarray:  # swung out and down about the corner that still holds
        x, y = p[0] - hinge[0], p[1] - hinge[1]
        return on(hinge[0] + x * c - y * sn, hinge[1] + x * sn + y * c - 0.004, 0.026)

    loose = [fallen(p) for p in edge]
    _flap(u, [fallen(top), *loose, hinge + v3(0, -0.004, 0.012), fallen(point), fallen(side)], (0.25, 0.3, 0.92), cloth_)
    for a, b in zip(edge[1:], loose[1:], strict=True):  # the threads still holding
        u.add(tube([a, (a + b) / 2 + v3(0, -0.009, 0.012), b], 0.0017, sides=4), thread, FLAT)
    for k, p in enumerate(edge):  # and the frayed ends
        u.add(tube([p, p + v3(0.014, -0.005 - 0.004 * (k % 2), 0.008)], 0.0015, sides=4), thread, FLAT)
    for k, p in enumerate(loose):
        u.add(tube([p, p + v3(-0.011, 0.008 - 0.005 * (k % 2), 0.006)], 0.0015, sides=4), thread, FLAT)


def nanna(t: float = 0.0, left="down", right="down", *, legs="stand", walk=0.0, pedal=0.0, mouth=0.0, smile=0.6, sad=0.0,
          closed=False, tears=0.0, old=False, slippers="torn", towel="shoulder", nod=0.0, turn=0.0, tilt=0.0, lean=0.0,
          wet=0.0, best=False, left_at=None, right_at=None, outfit="village", glasses=None, headset=False, helmet=False,
          bag=False, tired=0.0, wreath=False, left_elbow=None, right_elbow=None, torn=False, mustache=None) -> Soup:
    """about 1.6 tall. legs "stand" (walks when walk runs), "ride" (on the bicycle), "sit" (cross-legged on
    the floor) or "step" (sitting on a step, feet down in front). left is the arm at -x, right the arm at +x.
    slippers "torn", "new", "formal" (office shoes) or None (bare feet). legs "scooter" sits on the scooter.
    outfit "village" (his old shirt and towel), "office" (formal shirt and ID card) or "tee" (at home)"""
    s = Soup()
    skin = SKIN_OLD if old else SKIN
    shirt = (SHIRT_BEST if best else SHIRT) * (1 - 0.24 * wet)
    trousers = TROUSERS * (1 - 0.2 * wet)
    if outfit == "office":
        shirt, trousers, towel = (SHIRT_BEST if best else SHIRT_OFFICE), TROUSERS_OFFICE, None
    elif outfit == "tee":
        shirt, trousers, towel = TEE, TRACK, None
    elif outfit == "gown":
        shirt, trousers, towel = HOSPITAL, HOSPITAL, None
    elif outfit == "doctor":  # the white coat
        shirt, trousers, towel = rgb(246, 248, 250), TROUSERS_OFFICE, None
    elif outfit == "wedding":  # her father, in silk
        shirt, trousers, towel = SILK, DHOTI, "kanduva"
    elif outfit == "groom":
        shirt, trousers, towel = SILK_GROOM, DHOTI, "maroon"
        skin = rgb(214, 152, 108)
    silk = outfit in ("wedding", "groom")
    feet, hips, shoes_on = [], [], slippers
    for sx in (-1, 1):
        if legs == "ride":
            hip = v3(sx * 0.085, 0.800, -0.200)
            a = pedal + (0 if sx > 0 else math.pi)
            ankle = v3(sx * 0.115, 0.330 + 0.135 * math.sin(a) + 0.072, 0.040 + 0.135 * math.cos(a) - 0.030)
            knee = knee_of(hip, ankle, 0.345, 0.345)
        elif legs == "sit":
            hip = v3(sx * 0.090, 0.165, -0.020)
            knee = v3(sx * 0.335, 0.095, 0.150)
            ankle = v3(-sx * 0.060, 0.070 + 0.020 * (sx > 0), 0.250)
        elif legs == "step":
            hip = v3(sx * 0.092, 0.462, -0.040)
            knee = v3(sx * 0.118, 0.480, 0.300)
            ankle = v3(sx * 0.118, 0.110, 0.335)
        elif legs == "scooter":
            hip = v3(sx * 0.090, 0.660, -0.130)
            knee = v3(sx * 0.130, 0.685, 0.190)
            ankle = v3(sx * 0.105, 0.378, 0.280)
        else:
            stride = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
            lift, ahead = max(0.0, stride) * 0.075, stride * 0.150
            hip = v3(sx * 0.085, 0.720, 0)
            knee = v3(sx * 0.098, 0.410 + lift * 0.6, 0.022 + ahead * 0.55)
            ankle = v3(sx * 0.103, 0.100 + lift, ahead)
        hips.append(hip)
        _limb(s, hip, knee, ankle + v3(0, 0.012, 0), 0.078, trousers, trousers)
        feet.append(ankle)
        if legs == "sit":
            s.add(ball(ankle + v3(-sx * 0.055, -0.006, 0.006), (0.085, 0.038, 0.044), detail=(14, 10)), skin)
            continue
        s.add(frustum(ankle + v3(0, 0.030, 0), ankle + v3(0, -0.030, 0), 0.038, 0.036, sides=10), skin)
        foot = s.add(ball(ankle + v3(0, -0.050, 0.046), (0.047, 0.028, 0.092), detail=(16, 10)), skin)
        for k in (-1, 0, 1):
            s.add(bead(ankle + v3(k * 0.022, -0.058, 0.130), 0.014), skin, oid=foot)
        if shoes_on == "formal":
            s.extend(formal_shoe(ankle + v3(0, -0.098, 0.022)))
        elif shoes_on:
            s.extend(slipper(ankle + v3(0, -0.098, 0.046), new=shoes_on == "new", broken=shoes_on == "torn" and sx > 0))
    s.add(ball((hips[0] + hips[1]) / 2 + v3(0, 0.002, 0), (0.158, 0.092, 0.122)), trousers, CLOTH)
    if silk and legs == "stand":  # the dhoti, with its gold border
        s.add(lathe([(0.176, 0.200), (0.170, 0.420), (0.160, 0.600), (0.152, 0.760)], scale=(1, 1, 0.74), smooth=True, sides=32),
              DHOTI, CLOTH)
        for y in (0.222, 0.262):
            s.add(torus((0, y, 0), 0.176 - (y - 0.2) * 0.03, 0.009, squash=(1, 0.74), n=44, k=5), GOLD)

    u = Soup()  # everything above the hips, built standing
    profile = [(0.150, 0.730), (0.153, 0.840), (0.176, 0.960), (0.200, 1.070), (0.178, 1.140), (0.070, 1.185)]
    u.add(lathe(profile, scale=(1, 1, 0.74), smooth=True), shirt, CLOTH)

    def front(y: float) -> float:
        return float(np.interp(y, [p[1] for p in profile], [p[0] for p in profile])) * 0.74

    if outfit in ("tee", "gown"):
        u.add(torus((0, 1.182, 0.004), 0.064, 0.012, rx(0.30), n=30, k=6), shirt * 0.82)
    elif silk:
        u.add(torus((0, 1.182, 0.004), 0.062, 0.011, rx(0.30), n=30, k=6), GOLD)
        for y in (1.085, 0.995, 0.905):
            u.add(bead(v3(0, y, front(y) + 0.004), 0.0095), GOLD)
    else:
        u.add(torus((0, 0.742, 0), 0.152, 0.017, squash=(1, 0.76)), BELT if outfit == "village" else rgb(30, 24, 26))
        for y in (1.085, 0.995, 0.905, 0.815):
            u.add(bead(v3(0, y, front(y) + 0.003), 0.0095), WHITE * 0.85)
        for sx in (-1, 1):
            if not torn:
                u.add(box((sx * 0.048, 1.158, 0.096), (0.074, 0.026, 0.060), rz(-sx * 0.55) @ rx(0.5)), shirt * 1.12, CLOTH)
        u.add(box((0.085, 1.015, front(1.015) - 0.002), (0.072, 0.074, 0.012), ry(0.45)), shirt * 0.86, CLOTH)
    if torn:  # one point of his collar has ripped away and hangs by its corner
        _torn_collar(u, shirt, profile)
    if outfit == "doctor":  # the stethoscope round his neck
        dark = rgb(52, 58, 72)
        u.add(tube(bezier((-0.070, 1.180, 0.040), (-0.120, 1.020, 0.190), (-0.060, 0.900, 0.175), (-0.020, 0.905, 0.150), 16),
                   0.010, sides=6), dark)
        u.add(tube(bezier((0.070, 1.180, 0.040), (0.090, 1.080, 0.170), (0.085, 1.030, 0.172), (0.070, 0.995, 0.170), 12),
                   0.010, sides=6), dark)
        u.add(ball((-0.020, 0.900, 0.150), (0.034, 0.034, 0.014)), rgb(196, 204, 216))
    if outfit == "office":  # the company ID on its ribbon
        ribbon = rgb(32, 92, 190)
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.052, 1.175, 0.060), (sx * 0.075, 1.090, front(1.09) + 0.014),
                              (sx * 0.040, 0.990, front(0.99) + 0.018), (sx * 0.006, 0.940, front(0.94) + 0.018), 12),
                       0.010, sides=6, flat_axis=(0, 0, 1), flat=0.3), ribbon)
        u.add(box((0, 0.892, front(0.892) + 0.012), (0.078, 0.100, 0.008)), WHITE)
        u.add(box((0, 0.920, front(0.920) + 0.018), (0.060, 0.022, 0.004)), ribbon, FLAT)
        u.add(ball((0, 0.882, front(0.882) + 0.020), (0.017, 0.019, 0.004)), skin, FLAT)
        u.add(box((0, 0.856, front(0.856) + 0.019), (0.046, 0.006, 0.003)), rgb(80, 80, 96), FLAT)
    if bag:  # the laptop bag on his back
        dark = rgb(46, 48, 62)
        u.add(box((0, 0.970, -0.190), (0.250, 0.330, 0.110)), dark, CLOTH)
        u.add(box((0, 0.900, -0.252), (0.180, 0.150, 0.030)), dark * 1.3, CLOTH)
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.100, 1.110, -0.140), (sx * 0.150, 1.230, 0.030), (sx * 0.140, 1.040, 0.150),
                              (sx * 0.110, 0.880, -0.100), 14), 0.022, sides=6, flat_axis=(1, 0, 0), flat=0.35), dark * 0.8, CLOTH)
    if not best and outfit == "village":  # a patch that was stitched on long ago
        u.add(box((-0.095, 0.860, front(0.86) - 0.010), (0.062, 0.056, 0.012), ry(-0.6) @ rz(0.2)), rgb(146, 122, 92) * (1 - 0.2 * wet),
              CLOTH)
    u.add(frustum((0, 1.170, 0), (0, 1.245, 0), 0.056, 0.054), skin)
    if towel in TOWELS:
        cloth_, edge = TOWELS[towel]
        path = bezier((-0.140, 0.860, 0.145), (-0.185, 1.200, 0.150), (-0.175, 1.220, -0.150), (-0.150, 0.900, -0.150), 22)
        u.add(tube(path, 0.060, sides=12, flat_axis=(0, 0, 1), flat=0.22), cloth_, CLOTH)
        for i in (2, 19):
            u.add(tube(path[i - 1: i + 2], 0.062, sides=12, flat_axis=(0, 0, 1), flat=0.26), edge, CLOTH)
    if wreath:
        garland(u, 1.190, 0.800, front)

    wrists = {}
    for sx, pose, at, bend in ((-1, left, left_at, left_elbow), (1, right, right_at, right_elbow)):
        elbow, wrist = ARMS[pose]
        elbow, wrist = v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1], wrist[2])
        if at is not None:
            wrist = np.asarray(at, F32)
        if bend is not None:
            elbow = np.asarray(bend, F32)
        shoulder = v3(sx * 0.196, 1.092, 0)
        if pose == "wave":
            wrist = wrist + v3(0.055 * math.sin(t * 8), 0.012 * math.sin(t * 16), 0)
        long_ = outfit in ("office", "doctor") or silk
        _limb(u, shoulder, elbow, wrist, 0.056, shirt, shirt if long_ else skin, cuff=None if long_ else shirt * 0.9)
        if long_:
            d = unit(wrist - elbow)
            u.add(torus(wrist - d * 0.020, 0.040, 0.011, _axis_frame(d), n=20, k=6), GOLD if silk else shirt * 0.86)
        hand(u, wrist, unit(wrist - elbow), skin, 0.044)
        wrists[sx] = wrist
    if towel == "hand":
        w = wrists[1]
        u.add(tube(bezier(w + v3(-0.04, 0.02, 0.03), w + v3(0.02, 0.03, 0.06), w + v3(0.03, -0.08, 0.05), w + v3(0.02, -0.22, 0.02), 10),
                   np.linspace(0.042, 0.062, 10), sides=8, flat_axis=(0, 0, 1), flat=0.3), TOWEL, CLOTH)

    groom = outfit == "groom"
    head = _nanna_head(t, old=old, mouth=mouth, smile=smile, sad=sad, closed=closed, tears=tears, glasses=glasses,
                       headset=headset, helmet=helmet, tired=tired, mustache=not groom if mustache is None else mustache,
                       skin=skin if groom else None,
                       wedding=groom)
    u.extend(_turn_head(head, 1.22, turn, nod, tilt))

    if legs == "ride":
        u = _moved(u, about((0, 0.72, 0), rx(0.30)))
        _shift(u, (0, 0.085, -0.200))
    elif legs == "sit":
        if lean:
            u = _moved(u, about((0, 0.72, 0), rx(lean)))
        _shift(u, (0, -0.560, -0.015))
    elif legs == "step":
        if lean:
            u = _moved(u, about((0, 0.72, 0), rx(lean)))
        _shift(u, (0, -0.262, -0.040))
    elif legs == "scooter":
        u = _moved(u, about((0, 0.72, 0), rx(0.14 + lean)))
        _shift(u, (0, -0.066, -0.128))
    elif lean:
        u = _moved(u, about((0, 0.72, 0), rx(lean)))
    s.extend(u)
    return s


def bust(smile: float = 0.9, *, young: bool = False) -> Soup:
    """his head and shoulders as a studio photograph has them: best shirt, glasses, a calm smile.
    young: as a father of a small child, in his office shirt"""
    s = Soup()
    shirt = SHIRT_OFFICE if young else SHIRT  # else the old blue one
    s.add(lathe([(0.0, 0.900), (0.205, 0.905), (0.215, 0.985), (0.206, 1.070), (0.180, 1.140), (0.070, 1.185)], scale=(1, 1, 0.74),
                smooth=True, sides=36), shirt, CLOTH)
    for sx in (-1, 1):  # the collar
        s.add(box((sx * 0.048, 1.158, 0.096), (0.074, 0.026, 0.060), rz(-sx * 0.55) @ rx(0.5)), shirt * 1.10, CLOTH)
    for y in (1.085, 0.995):
        s.add(bead(v3(0, y, 0.162 if y < 1.05 else 0.150), 0.0100), WHITE)
    s.add(frustum((0, 1.170, 0), (0, 1.245, 0), 0.056, 0.054), SKIN_OLD)
    s.extend(_nanna_head(0.0, old=not young, mouth=0.0, smile=smile, sad=0.0, closed=False, tears=0.0, glasses=True))
    return s


def amma_bust(smile: float = 0.9) -> Soup:
    """her mother's head and shoulders as a wedding photograph has them"""
    s = Soup()
    s.add(lathe([(0.0, 0.900), (0.190, 0.905), (0.196, 0.985), (0.178, 1.060), (0.140, 1.105), (0.055, 1.140)], scale=(1, 1, 0.72),
                smooth=True, sides=32), BLOUSE_BRIDE, CLOTH)
    drape = bezier((-0.140, 0.900, 0.130), (-0.050, 0.990, 0.150), (0.090, 1.070, 0.120), (0.128, 1.115, 0.020), 14)
    s.add(tube(drape, 0.060, sides=12, flat_axis=(0, 0, 1), flat=0.22), SAREE_BRIDE, CLOTH)
    s.add(tube([p + v3(-0.038, 0.030, 0.014) for p in drape], 0.0070, sides=5), GOLD)
    s.add(tube(bezier((-0.045, 1.135, 0.040), (-0.060, 1.010, 0.140), (0.060, 1.010, 0.140), (0.045, 1.135, 0.040), 18), 0.0070,
               sides=6), GOLD)
    s.add(frustum((0, 1.130, 0), (0, 1.200, 0), 0.044, 0.042), SKIN_GIRL)
    centre, radii = v3(0, 1.335, 0.012), (0.138, 0.160, 0.138)
    s.add(ball(centre, radii, detail=(34, 24)), SKIN_GIRL)
    for sx in (-1, 1):
        s.add(ball((sx * 0.136, 1.322, -0.006), (0.020, 0.033, 0.017), detail=(10, 8)), SKIN_GIRL)
        s.add(frustum((sx * 0.143, 1.278, 0.004), (sx * 0.146, 1.246, 0.004), 0.006, 0.022, sides=10), GOLD)
    cap = s.add(ball((0, 1.385, -0.032), (0.152, 0.135, 0.152), detail=(30, 20)), HAIR)
    for sx in (-1, 1):
        s.add(tube(bezier((0.012 * sx, 1.502, 0.070), (sx * 0.070, 1.470, 0.130), (sx * 0.140, 1.420, 0.080), (sx * 0.135, 1.280, 0.020), 14),
                   np.linspace(0.026, 0.018, 14), sides=8), HAIR, oid=cap)
        for i in range(5):  # jasmine over each ear
            s.add(ball((sx * (0.150 - 0.004 * i), 1.300 - 0.035 * i, -0.030), (0.016, 0.016, 0.016), detail=(8, 6)), JASMINE)
    _features(s, centre, radii, spread=0.052, ey=1.344, size=0.025, mouth_y=1.262, mouth_w=0.034, smile=smile, sad=0.0,
              open_=0.0, closed=False, kajal=True, tears=0.0, t=0.0, skin=SKIN_GIRL, blush=0.8)
    s.add(bead(surface(centre, radii, 0, 1.412, 0.006), 0.0095), RED, FLAT)
    s.add(tube([surface(centre, radii, 0, y, 0.022) for y in (1.452, 1.480, 1.500)], 0.0042, sides=4), KUMKUM, FLAT)
    return s


# ---------------------------------------------------------------- the little one
FROCK = rgb(236, 72, 140)
CHILD_ARMS = {
    "down": ((0.165, 0.535, 0.012), (0.182, 0.420, 0.040)),
    "lap": ((0.165, 0.540, 0.060), (0.090, 0.450, 0.170)),
    "eat": ((0.170, 0.560, 0.090), (0.045, 0.745, 0.165)),
    "desk": ((0.185, 0.650, 0.160), (0.110, 0.775, 0.290)),
    "up": ((0.235, 0.660, 0.030), (0.300, 0.840, 0.050)),
    "hold": ((0.170, 0.545, 0.085), (0.060, 0.555, 0.200)),
    "straps": ((0.190, 0.560, 0.045), (0.085, 0.610, 0.120)),
    "reach": ((0.190, 0.620, 0.120), (0.200, 0.660, 0.260)),
    "book": ((0.170, 0.520, 0.110), (0.075, 0.500, 0.230)),
    "rub": ((0.195, 0.645, 0.095), (0.062, 0.862, 0.155)),
    "namaste": ((0.150, 0.520, 0.100), (0.012, 0.590, 0.165)),
    "face": ((0.140, 0.600, 0.170), (0.052, 0.815, 0.185)),  # crying into her hands
}


def _child_head(t, *, mouth, smile, sad, closed, tears=0.0, crooked=0.0, loose=False) -> Soup:
    h = Soup()
    centre, radii = v3(0, 0.872, 0.012), (0.152, 0.150, 0.142)
    h.add(ball(centre, radii, detail=(34, 24)), SKIN_GIRL)
    for sx in (-1, 1):
        h.add(ball((sx * 0.150, 0.860, -0.004), (0.022, 0.032, 0.018), detail=(10, 8)), SKIN_GIRL)
        h.add(bead(v3(sx * 0.156, 0.830, 0.004), 0.012), rgb(250, 196, 60))
    cap = h.add(ball((0, 0.920, -0.032), (0.165, 0.130, 0.158), detail=(30, 20)), HAIR)
    for sx in (-1, 1):
        h.add(tube(bezier((sx * 0.006, 1.020, 0.078), (sx * 0.055, 1.000, 0.135), (sx * 0.125, 0.975, 0.095), (sx * 0.142, 0.880, 0.040), 12),
                   np.linspace(0.026, 0.016, 12), sides=8), HAIR, oid=cap)
        sway = 0.012 * math.sin(t * 3.1 + sx)
        if loose:  # nobody has tied it today: it hangs over her shoulders
            for dx, dz, long_ in ((0.135, -0.045, 0.66), (0.160, 0.000, 0.69), (0.118, -0.095, 0.64), (0.065, -0.128, 0.63)):
                lock = bezier((sx * dx * 0.85, 0.960, dz - 0.010), (sx * (dx + 0.040), 0.880, dz - 0.012),
                              (sx * (dx + 0.022 + sway), 0.760, dz), (sx * (dx + 0.040 + sway * 2), long_, dz + 0.020), 9)
                h.add(tube(lock, np.linspace(0.040, 0.012, 9), sides=8), HAIR, oid=cap)
            continue
        braid = bezier((sx * 0.150, 0.880, -0.040), (sx * 0.205, 0.830, -0.045), (sx * (0.200 + sway), 0.720, -0.010),
                       (sx * (0.185 + sway), 0.650, 0.020), 7)
        if crooked and sx > 0:  # this one sticks out sideways, as Nanna tied it
            up = bezier((0.155, 0.900, -0.035), (0.250, 0.955, -0.030), (0.305, 0.940, -0.010), (0.330 + sway, 0.880, 0.010), 7)
            braid = [a * (1 - crooked) + b * crooked for a, b in zip(braid, up, strict=True)]
        for i, p in enumerate(braid):
            h.add(ball(p, 0.036 - 0.0028 * i, detail=(10, 8)), HAIR)
        for where, big in ((braid[0], 0.026), (braid[-1] + v3(0, -0.012, 0), 0.018)):
            h.add(ball(where + v3(sx * 0.022, 0.014, 0.018), (big, big * 0.7, big * 0.6), rz(0.6 * sx), detail=(10, 8)), RIBBON)
            h.add(ball(where + v3(-sx * 0.004, 0.028, 0.022), (big, big * 0.7, big * 0.6), rz(-0.5 * sx), detail=(10, 8)), RIBBON)
    _features(h, centre, radii, spread=0.058, ey=0.874, size=0.030, mouth_y=0.783, mouth_w=0.033, smile=smile, sad=sad,
              open_=mouth * 0.7, closed=closed, t=t, skin=SKIN_GIRL, blush=0.3 if loose else 1.0, tears=tears)
    h.add(bead(surface(centre, radii, 0, 0.962, 0.006), 0.0095), RED, FLAT)
    return h


def child_asleep(t: float, at, *, closed=True, smile=0.7, sad=0.0, tears=0.0, wet_cloth=False) -> Soup:
    """the little one asleep on her side, her head at `at`, covered up to the chin, lying towards +x.
    closed "peek" opens one eye; wet_cloth lays a folded cloth on her forehead for a fever"""
    s = Soup()
    at = np.asarray(at, F32)
    head = _child_head(t, mouth=0.0, smile=smile, sad=sad, closed=closed, tears=tears)
    if wet_cloth:
        head.add(box((0.0, 0.962, 0.138), (0.150, 0.046, 0.030), rx(-0.42)), rgb(238, 244, 250), CLOTH)
        head.add(box((0.0, 0.962, 0.155), (0.150, 0.008, 0.004), rx(-0.42)), rgb(120, 170, 230), CLOTH)
    _shift(head, (0.0, -0.872, -0.012))
    s.extend(head.moved(place(at, 0.0, 1.0, 0.0, 1.22)))
    x, y, z = at
    s.add(ball((x - 0.03, 0.042, z - 0.02), (0.215, 0.058, 0.215), detail=(26, 14)), rgb(240, 226, 206), CLOTH)
    s.add(ball((x + 0.125, y - 0.075, z + 0.10), (0.040, 0.030, 0.035)), SKIN_GIRL)
    rise = 0.008 * math.sin(t * 1.7)
    cloth = rgb(62, 120, 170)
    oid = s.add(ball((x + 0.47, 0.085, z - 0.01), (0.355, 0.150 + rise, 0.205), detail=(36, 22)), cloth, CLOTH)
    s.add(ball((x + 0.74, 0.060, z - 0.01), (0.255, 0.100, 0.170), detail=(26, 16)), cloth, CLOTH, oid=oid)
    for dx, big in ((0.30, 0.135), (0.47, 0.152), (0.64, 0.128)):
        s.add(torus((x + dx, 0.085, z - 0.01), big + rise, 0.008, rz(math.pi / 2), n=44, k=5, squash=(1.0, 1.36)),
              rgb(246, 196, 70))
    return s


def baby(t: float = 0.0, *, smile: float = 0.8) -> Soup:
    """a newborn asleep in a cream swaddle: the head at the origin looking towards +z, the body lying down -y, with
    the black dot on the cheek that a mother puts against the evil eye"""
    s = Soup()
    centre, radii = v3(0, 0.0, 0.0), (0.150, 0.145, 0.140)
    s.add(ball(centre, radii, detail=(34, 24)), SKIN_BABY)
    for sx in (-1, 1):
        s.add(ball((sx * 0.146, -0.010, -0.004), (0.024, 0.032, 0.018), detail=(10, 8)), SKIN_BABY)
    _features(s, centre, radii, spread=0.056, ey=-0.004, size=0.028, mouth_y=-0.074, mouth_w=0.024, smile=smile, closed=True,
              brow=SKIN_BABY * 0.78, t=t, skin=SKIN_BABY, blush=1.0)
    s.add(bead(surface(centre, radii, 0.082, -0.052, 0.004), 0.0095), rgb(28, 20, 20), FLAT)
    for x in (-0.042, 0.004, 0.046):  # a few soft curls
        s.add(tube(bezier((x - 0.012, 0.130, 0.062), (x, 0.166, 0.084), (x + 0.030, 0.158, 0.106), (x + 0.018, 0.128, 0.112), 8),
                   np.linspace(0.011, 0.004, 8), sides=6), HAIR, FLAT)
    wrap, band = rgb(250, 232, 180), rgb(236, 112, 92)
    s.add(ball((0, 0.012, -0.040), (0.186, 0.184, 0.150), detail=(34, 24)), wrap, CLOTH)  # the hood behind the head
    s.add(torus((0, -0.002, 0.040), 0.166, 0.013, rx(math.pi / 2), n=56, k=6, squash=(1.0, 0.99)), band)
    s.add(lathe([(0.030, -0.600), (0.085, -0.560), (0.128, -0.430), (0.158, -0.300), (0.150, -0.200), (0.105, -0.120)],
                scale=(1, 1, 0.82), smooth=True, sides=36), wrap, CLOTH)
    for y, r in ((-0.265, 0.158), (-0.420, 0.131)):
        s.add(torus((0, y, 0), r, 0.009, n=56, k=5, squash=(1.0, 0.82)), band)
    s.add(tube([v3(-0.105, -0.128, 0.092), v3(0.020, -0.215, 0.142), v3(0.118, -0.330, 0.112)], 0.013, sides=8), band)  # the fold
    return s


def child(t: float = 0.0, left="down", right="down", *, legs="stand", walk=0.0, mouth=0.0, smile=0.8, sad=0.0,
          closed=False, nod=0.0, turn=0.0, tilt=0.0, shoes=True, bag=False, outfit="school", tears=0.0, left_at=None,
          right_at=None, crooked=0.0, loose=False) -> Soup:
    """about 1.0 tall: a six year old in her school dress, hair in two plaits with red ribbons.
    legs "stand", "sit" (cross-legged) or "lie" is done by the scene"""
    s = Soup()
    for sx in (-1, 1):
        if legs == "sit":
            hip, knee, ankle = v3(sx * 0.055, 0.105, -0.01), v3(sx * 0.215, 0.065, 0.095), v3(-sx * 0.040, 0.048, 0.165)
        else:
            stride = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
            lift, ahead = max(0.0, stride) * 0.05, stride * 0.085
            hip, knee, ankle = v3(sx * 0.052, 0.400, 0), v3(sx * 0.058, 0.240 + lift * 0.6, 0.012 + ahead * 0.55), v3(sx * 0.062, 0.070 + lift, ahead)
        _limb(s, hip, knee, ankle, 0.040, SKIN_GIRL, SKIN_GIRL)
        if legs == "sit":
            s.add(ball(ankle, (0.055, 0.028, 0.032), detail=(12, 8)), SKIN_GIRL)
            continue
        if outfit != "school":  # bare feet, with anklets
            s.add(ball(ankle + v3(0, -0.040, 0.028), (0.032, 0.024, 0.060), detail=(12, 8)), SKIN_GIRL)
            s.add(torus(ankle + v3(0, -0.006, 0), 0.036, 0.006, n=16, k=5), rgb(226, 230, 236))
            continue
        s.add(frustum(ankle + v3(0, 0.050, 0), ankle + v3(0, -0.010, 0), 0.033, 0.033, sides=10), WHITE, CLOTH)
        if shoes:
            s.extend(shoe(ankle + v3(0, -0.070, 0.008)))
        else:
            s.add(ball(ankle + v3(0, -0.040, 0.028), (0.032, 0.024, 0.060), detail=(12, 8)), SKIN_GIRL)

    u = Soup()
    blouse = BLOUSE
    if outfit == "night":  # a long nightdress
        blouse = NIGHTIE
        u.add(lathe([(0.190, 0.215), (0.160, 0.330), (0.118, 0.470), (0.108, 0.540)], scale=(1, 1, 0.82), smooth=True, sides=32),
              NIGHTIE, CLOTH)
        u.add(torus((0, 0.228, 0), 0.184, 0.010, squash=(1, 0.82)), WHITE * 0.95)
        u.add(torus((0, 0.690, 0.004), 0.050, 0.008, rx(0.25), n=24, k=5), WHITE * 0.95)
    elif outfit == "dance":  # a little dance costume: a flared red skirt with gold borders
        blouse = CHOLI
        sway = 0.012 * math.sin(t * 9)
        u.add(lathe([(0.265, 0.215), (0.205, 0.330), (0.135, 0.470), (0.104, 0.545)], (sway, 0, 0), scale=(1, 1, 0.86), smooth=True,
                    sides=36), SKIRT, CLOTH)
        for y, r in ((0.232, 0.258), (0.290, 0.228)):
            u.add(torus((sway * 0.8, y, 0), r, 0.011, squash=(1, 0.86), n=44, k=5), GOLDLINE)
        u.add(torus((0, 0.545, 0), 0.106, 0.016, squash=(1, 0.78)), GOLDLINE)
    elif outfit == "frock":  # the new one: rose pink, puffed sleeves, a white collar and a yellow sash
        blouse = FROCK
        sway = 0.014 * math.sin(t * 8)
        u.add(lathe([(0.262, 0.225), (0.214, 0.320), (0.138, 0.450), (0.106, 0.545)], (sway, 0, 0), scale=(1, 1, 0.86), smooth=True,
                    sides=40), FROCK, CLOTH)
        u.add(torus((sway, 0.238, 0), 0.254, 0.014, squash=(1, 0.86), n=48, k=5), WHITE)
        u.add(torus((0, 0.540, 0), 0.108, 0.018, squash=(1, 0.80)), rgb(252, 208, 60))
        u.add(torus((0, 0.690, 0.004), 0.058, 0.014, rx(0.25), n=24, k=6), WHITE)
        for sx in (-1, 1):
            u.add(ball((sx * 0.122, 0.652, 0.0), (0.058, 0.050, 0.052)), FROCK, CLOTH)
    else:
        u.add(lathe([(0.200, 0.350), (0.150, 0.430), (0.108, 0.500), (0.104, 0.540)], scale=(1, 1, 0.82), smooth=True, sides=32),
              PINAFORE, CLOTH)
    u.add(lathe([(0.104, 0.535), (0.110, 0.610), (0.112, 0.660), (0.090, 0.690), (0.040, 0.705)], scale=(1, 1, 0.76), smooth=True),
          blouse, CLOTH)
    if outfit == "school":
        u.add(torus((0, 0.538, 0), 0.105, 0.012, squash=(1, 0.78)), PINAFORE * 0.7)
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.062, 0.535, 0.082), (sx * 0.072, 0.640, 0.100), (sx * 0.080, 0.705, 0.030),
                              (sx * 0.070, 0.660, -0.080), 12), 0.022, sides=8, flat_axis=(1, 0, 0), flat=0.3), PINAFORE, CLOTH)
    u.add(frustum((0, 0.695, 0), (0, 0.740, 0), 0.036, 0.034), SKIN_GIRL)
    if bag:
        u.add(box((0, 0.545, -0.150), (0.200, 0.225, 0.110)), rgb(232, 112, 36), CLOTH)
        u.add(box((0, 0.500, -0.212), (0.130, 0.095, 0.030)), rgb(250, 182, 40), CLOTH)
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.070, 0.660, -0.095), (sx * 0.110, 0.760, 0.040), (sx * 0.112, 0.620, 0.120), (sx * 0.095, 0.520, -0.040), 12),
                       0.016, sides=6, flat_axis=(1, 0, 0), flat=0.4), rgb(196, 80, 28), CLOTH)
    for sx, pose in ((-1, left), (1, right)):
        elbow, wrist = CHILD_ARMS[pose]
        elbow, wrist = v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1], wrist[2])
        if pose == "eat":
            wrist = wrist + v3(0, 0.030 * max(0.0, math.sin(t * 5.5)), 0)
        at = left_at if sx < 0 else right_at
        if at is not None:
            wrist = np.asarray(at, F32)
        shoulder = v3(sx * 0.118, 0.660, 0)
        mid = shoulder + (elbow - shoulder) * 0.62
        u.add(capsule(shoulder, mid, 0.044, 0.038, sides=10), blouse, CLOTH)
        _limb(u, mid, elbow, wrist, 0.031, SKIN_GIRL, SKIN_GIRL)
        if outfit == "dance":
            d = unit(wrist - elbow)
            for k, colour in ((0.020, GOLDLINE), (0.036, rgb(226, 40, 60)), (0.052, GOLDLINE)):
                u.add(torus(wrist - d * k, 0.025, 0.0052, _axis_frame(d), n=18, k=5), colour)
        hand(u, wrist, unit(wrist - elbow), SKIN_GIRL, 0.030)

    h = _child_head(t, mouth=mouth, smile=smile, sad=sad, closed=closed, tears=tears, crooked=crooked, loose=loose)
    u.extend(_turn_head(h, 0.74, turn, nod, tilt))
    if legs == "sit":
        _shift(u, (0, -0.296, -0.008))
    s.extend(u)
    return s


# ---------------------------------------------------------------- the grown daughter
WOMAN_ARMS = {
    "down": ((0.195, 0.850, 0.010), (0.198, 0.665, 0.050)),
    "hold": ((0.205, 0.875, 0.090), (0.075, 0.915, 0.225)),
    "raise": ((0.300, 1.140, 0.080), (0.260, 1.360, 0.150)),
    "give": ((0.200, 0.885, 0.135), (0.110, 0.860, 0.345)),
    "low": ((0.180, 0.800, 0.200), (0.100, 0.620, 0.380)),
    "hug": ((0.300, 1.000, 0.180), (0.110, 1.040, 0.400)),
    "lap": ((0.210, 0.860, 0.070), (0.080, 0.770, 0.240)),
    "chest": ((0.200, 0.890, 0.120), (0.025, 0.960, 0.205)),
    "phone": ((0.235, 0.985, 0.150), (0.168, 1.232, 0.078)),
    "feed": ((0.215, 0.975, 0.170), (0.110, 1.060, 0.330)),
}


def woman(t: float = 0.0, left="down", right="down", *, legs="stand", walk=0.0, mouth=0.0, smile=0.8, sad=0.0,
          closed=False, tears=0.0, nod=0.0, turn=0.0, tilt=0.0, lean=0.0, gown=False, left_at=None, right_at=None,
          lanyard=False, outfit="kurta", wreath=False, toe=0.0, left_elbow=None, right_elbow=None, colours=None,
          sindoor=True, bindi=True) -> Soup:
    """about 1.55 tall: the grown daughter in a kurta, or in her graduation gown and cap.
    legs "stand", "step" (sitting on a step) or "kneel" (one knee down).
    outfit "bride" (red silk saree and her wedding jewels), "married" (a saree, mangalsutra and sindoor) or
    "plain" (the same, in a pale saree with no flowers and no shine: a daughter in mourning)"""
    s = Soup()
    saree = outfit in ("bride", "married", "plain")
    plain = outfit == "plain"
    cloth = GOWN if gown else {"bride": SAREE_BRIDE, "married": SAREE_MARRIED, "plain": SAREE_PLAIN}.get(outfit, KURTA)
    blouse = {"bride": BLOUSE_BRIDE, "plain": BLOUSE_PLAIN}.get(outfit, BLOUSE_MARRIED)
    trim = TRIM_PLAIN if plain else GOLD
    if colours is not None:  # (saree, blouse)
        cloth, blouse = colours
    for sx in (-1, 1):
        if legs == "step":
            hip, knee, ankle = v3(sx * 0.075, 0.450, -0.040), v3(sx * 0.095, 0.470, 0.270), v3(sx * 0.095, 0.095, 0.305)
        elif legs == "kneel":
            if sx > 0:  # this knee is on the ground
                hip, knee, ankle = v3(0.078, 0.400, -0.020), v3(0.100, 0.075, 0.085), v3(0.105, 0.085, -0.270)
            else:  # this foot stays planted
                hip, knee, ankle = v3(-0.078, 0.400, -0.020), v3(-0.150, 0.415, 0.215), v3(-0.150, 0.095, 0.190)
        else:
            stride = math.sin(walk + (0 if sx > 0 else math.pi)) if walk else 0.0
            lift, ahead = max(0.0, stride) * 0.06, stride * 0.130
            if sx > 0 and toe:  # one foot lifts to go forward
                lift, ahead = lift + toe * 0.085, ahead + toe * 0.180
            hip, knee, ankle = v3(sx * 0.072, 0.700, 0), v3(sx * 0.080, 0.400 + lift * 0.6, 0.015 + ahead * 0.55), v3(sx * 0.082, 0.095 + lift, ahead)
        _limb(s, hip, knee, ankle, 0.064, cloth if saree else LEGGINGS, cloth if saree else LEGGINGS)
        foot = s.add(ball(ankle + v3(0, -0.048, 0.040), (0.038, 0.026, 0.078), detail=(14, 10)), SKIN_GIRL)
        if saree:  # bare feet, edged with red paarani, silver anklets and toe rings
            s.add(ball(ankle + v3(0, -0.064, 0.042), (0.042, 0.014, 0.084), detail=(16, 8)), rgb(212, 34, 44), oid=foot)
            for k in (-1, 0, 1):
                s.add(bead(ankle + v3(k * 0.017, -0.052, 0.112), 0.012), SKIN_GIRL, oid=foot)
                s.add(bead(ankle + v3(k * 0.017, -0.050, 0.121), 0.0052), KUMKUM, FLAT)
            s.add(torus(ankle + v3(0, -0.010, 0.004), 0.042, 0.009, n=20, k=5), rgb(226, 230, 238))
            for a in np.linspace(-1.2, 1.2, 7):
                s.add(bead(ankle + v3(0.046 * math.sin(a), -0.022, 0.004 + 0.046 * math.cos(a)), 0.0072), rgb(226, 230, 238))
        else:
            s.add(ball(ankle + v3(0, -0.080, 0.042), (0.048, 0.014, 0.098), detail=(16, 8)), rgb(170, 96, 56))
            s.add(tube([ankle + v3(-0.042, -0.058, 0.070), ankle + v3(0, -0.018, 0.078), ankle + v3(0.042, -0.058, 0.070)], 0.008,
                       sides=6), rgb(236, 180, 60), oid=foot)
            s.add(torus(ankle + v3(0, -0.012, 0), 0.040, 0.006, n=16, k=5), rgb(220, 224, 232))
    if saree and legs == "stand":  # the saree falls to the ankles, pleated in front
        s.add(lathe([(0.182, 0.108), (0.166, 0.200), (0.140, 0.420), (0.130, 0.600), (0.126, 0.760)], scale=(1, 1, 0.74),
                    smooth=True, sides=36), cloth, CLOTH)
        for y, r, k in ((0.116, 0.182, 0.010), (0.160, 0.173, 0.006)):
            s.add(torus((0, y, 0), r, k, squash=(1, 0.74), n=48, k=5), trim)
        for i in range(-3, 4):
            x = i * 0.022
            s.add(tube([v3(x * 0.7, 0.720, 0.094), v3(x, 0.420, 0.104), v3(x * 1.5, 0.185, 0.126)], 0.0042, sides=4),
                  cloth * 0.72, FLAT)
    if legs in ("step", "kneel"):
        seat = 0.450 if legs == "step" else 0.400
        s.add(ball((0, seat + 0.010, -0.030), (0.150, 0.092, 0.130)), cloth, CLOTH)
        for sx in (-1, 1):  # the kurta lies over the knees
            end = v3(sx * 0.095, 0.490, 0.200) if legs == "step" else v3(0.100, 0.150, 0.060) if sx > 0 else v3(-0.138, 0.430, 0.150)
            s.add(capsule((sx * 0.075, seat, -0.030), end, 0.088, 0.070, sides=14), cloth, CLOTH)

    u = Soup()
    if gown:
        profile = [(0.245, 0.260), (0.215, 0.480), (0.160, 0.800), (0.165, 0.940), (0.178, 1.050), (0.150, 1.105), (0.055, 1.140)]
    else:
        profile = [(0.205, 0.500), (0.170, 0.620), (0.126, 0.780), (0.122, 0.860), (0.150, 0.970), (0.158, 1.050), (0.125, 1.105),
                   (0.050, 1.140)]
    if saree:
        profile = [(0.126, 0.740), (0.120, 0.800), (0.122, 0.860), (0.150, 0.970), (0.156, 1.050), (0.124, 1.105), (0.050, 1.140)]
    if legs != "stand":
        profile = [p for p in profile if p[1] >= 0.74]
        profile = [(0.150, 0.690), *profile]
    u.add(lathe(profile, scale=(1, 1, 0.72), smooth=True, sides=32), blouse if saree else cloth, CLOTH)

    def front(y: float) -> float:
        return float(np.interp(y, [p[1] for p in profile], [p[0] for p in profile])) * 0.72

    u.add(torus((0, profile[0][1] + 0.012, 0), profile[0][0] - 0.002, 0.012, squash=(1, 0.72)), STOLE)
    u.add(frustum((0, 1.130, 0), (0, 1.200, 0), 0.044, 0.042), SKIN_GIRL)
    if gown:
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.050, 1.148, 0.040), (sx * 0.075, 1.060, front(1.06) + 0.02), (sx * 0.070, 0.920, front(0.92) + 0.02),
                              (sx * 0.060, 0.760, front(0.76) + 0.022), 14), 0.032, sides=8, flat_axis=(0, 0, 1), flat=0.25), STOLE, CLOTH)
    elif saree:
        drape = bezier((-0.100, 0.760, front(0.76) + 0.004), (-0.040, 0.900, front(0.90) + 0.040), (0.090, 1.040, front(1.04) + 0.030),
                       (0.124, 1.112, 0.016), 18)
        fall = bezier((0.124, 1.112, 0.016), (0.150, 1.130, -0.090), (0.120, 0.920, -0.150), (0.100, 0.640, -0.140), 18)
        for path, wide in ((drape, 0.062), (fall, 0.070)):
            u.add(tube(path, wide, sides=12, flat_axis=(0, 0, 1), flat=0.20), cloth, CLOTH)
        u.add(tube([p + v3(-0.040, 0.030, 0.014) for p in drape], 0.0070, sides=5), trim)
        u.add(tube([p + v3(0.040, -0.030, 0.012) for p in drape], 0.0050, sides=5), trim)
        if not plain:  # the waist belt
            u.add(torus((0, 0.752, 0), 0.127, 0.015 if outfit == "bride" else 0.006, squash=(1, 0.72), n=40, k=6), GOLD)
        married = outfit in ("married", "plain")
        chain = [(0.050, 0.022, 1.085)] if married else [(0.048, 0.010, 1.100), (0.070, 0.0, 1.000), (0.090, 0.0, 0.900)]
        for spread, _, low in chain:
            path = bezier((-spread * 0.85, 1.140, 0.040), (-spread * 0.9, low, front(low) + 0.034), (spread * 0.9, low, front(low) + 0.034),
                          (spread * 0.85, 1.140, 0.040), 20)
            if married:  # the mangalsutra: black beads and gold
                for i, p in enumerate(path):
                    u.add(bead(p, 0.0078), GOLD if i % 4 == 0 else rgb(26, 22, 24), FLAT)
                for dx in (-0.016, 0.016):
                    u.add(ball((dx, float(path[10][1]) - 0.012, float(path[10][2]) + 0.004), (0.015, 0.017, 0.007)), GOLD)
            else:
                u.add(tube(path, 0.0065, sides=6), GOLD)
                u.add(ball((0, float(path[10][1]) - 0.010, float(path[10][2]) + 0.006), (0.020, 0.024, 0.008)), GOLD)
    else:
        for sx in (-1, 1):
            u.add(tube(bezier((sx * 0.040, 1.130, -0.070), (sx * 0.160, 1.170, 0.010), (sx * 0.120, 0.990, front(0.99) + 0.030),
                              (sx * 0.085, 0.700, front(0.70) + 0.024), 18), 0.040, sides=8, flat_axis=(0, 0, 1), flat=0.24),
                  DUPATTA, CLOTH)
        u.add(tube([v3(-0.040, 1.128, -0.070), v3(0, 1.140, -0.078), v3(0.040, 1.128, -0.070)], 0.022, sides=8), DUPATTA, CLOTH)
        for y in (0.93, 0.86, 0.79):
            u.add(bead(v3(0, y, front(y) + 0.004), 0.008), STOLE)
        if lanyard:
            for sx in (-1, 1):
                u.add(tube(bezier((sx * 0.040, 1.120, 0.050), (sx * 0.055, 1.040, front(1.04) + 0.020),
                                  (sx * 0.030, 0.960, front(0.96) + 0.028), (sx * 0.004, 0.920, front(0.92) + 0.030), 10),
                           0.008, sides=6), rgb(32, 92, 190))
            u.add(box((0, 0.878, front(0.878) + 0.034), (0.068, 0.088, 0.007)), WHITE)
            u.add(box((0, 0.903, front(0.903) + 0.039), (0.052, 0.018, 0.004)), rgb(32, 92, 190), FLAT)
    for sx, pose, at, bend in ((-1, left, left_at, left_elbow), (1, right, right_at, right_elbow)):
        elbow, wrist = WOMAN_ARMS[pose]
        elbow, wrist = v3(sx * elbow[0], elbow[1], elbow[2]), v3(sx * wrist[0], wrist[1], wrist[2])
        if at is not None:
            wrist = np.asarray(at, F32)
        if bend is not None:
            elbow = np.asarray(bend, F32)
        shoulder = v3(sx * 0.152, 1.060, 0)
        if gown:  # wide black sleeves
            oid = u.add(capsule(shoulder, elbow, 0.050, 0.060, sides=12), GOWN, CLOTH)
            u.add(capsule(elbow, wrist - unit(wrist - elbow) * 0.05, 0.060, 0.058, sides=12), GOWN, CLOTH, oid=oid)
            u.add(capsule(wrist - unit(wrist - elbow) * 0.07, wrist, 0.026, 0.024, sides=10), SKIN_GIRL)
        else:
            mid = shoulder + (elbow - shoulder) * 0.75
            u.add(capsule(shoulder, mid, 0.045, 0.039, sides=10), blouse if saree else KURTA, CLOTH)
            if saree:
                u.add(torus(mid, 0.040, 0.008, _axis_frame(elbow - shoulder), n=18, k=5), trim)
            _limb(u, mid, elbow, wrist, 0.033, SKIN_GIRL, SKIN_GIRL)
            d = unit(wrist - elbow)
            bangles = ((0.045, GOLD),) if plain else ((0.035, rgb(230, 40, 60)), (0.052, rgb(250, 196, 60)), (0.069, rgb(40, 150, 90)))
            for k, colour in bangles:
                u.add(torus(wrist - d * k, 0.027, 0.0055, _axis_frame(d), n=18, k=5), colour)
        hand(u, wrist, unit(wrist - elbow), SKIN_GIRL, 0.036)

    h = Soup()
    centre, radii = v3(0, 1.335, 0.012), (0.138, 0.160, 0.138)
    h.add(ball(centre, radii, detail=(34, 24)), SKIN_GIRL)
    for sx in (-1, 1):
        h.add(ball((sx * 0.136, 1.322, -0.006), (0.020, 0.033, 0.017), detail=(10, 8)), SKIN_GIRL)
        h.add(bead(v3(sx * 0.142, 1.288, 0.004), 0.011), STOLE)
        h.add(frustum((sx * 0.143, 1.278, 0.004), (sx * 0.146, 1.246, 0.004), 0.006, 0.022, sides=10), STOLE)
    cap = h.add(ball((0, 1.385, -0.032), (0.152, 0.135, 0.152), detail=(30, 20)), HAIR)
    for sx in (-1, 1):
        h.add(tube(bezier((0.012 * sx, 1.502, 0.070), (sx * 0.070, 1.470, 0.130), (sx * 0.140, 1.420, 0.080), (sx * 0.135, 1.280, 0.020), 14),
                   np.linspace(0.026, 0.018, 14), sides=8), HAIR, oid=cap)
    braid = bezier((0.0, 1.300, -0.135), (0.02, 1.130, -0.210), (0.06, 0.980, -0.180), (0.10, 0.860, -0.150), 10)
    for i, p in enumerate(braid):
        h.add(ball(p, (0.052 - 0.0030 * i, 0.048 - 0.0022 * i, 0.048 - 0.0026 * i), detail=(12, 9)), HAIR)
    h.add(ball(braid[-1] + v3(0.004, -0.030, 0.004), (0.022, 0.016, 0.018), detail=(10, 8)), RIBBON)
    _features(h, centre, radii, spread=0.052, ey=1.344, size=0.025, mouth_y=1.262, mouth_w=0.034, smile=smile, sad=sad,
              open_=mouth, closed=closed, kajal=not plain, tears=tears, t=t, skin=SKIN_GIRL,
              blush=0.2 if plain else 0.9 if saree else 0.6)
    if bindi:
        h.add(bead(surface(centre, radii, 0, 1.412, 0.006), 0.0085), RED, FLAT)
    if saree:
        if not plain:  # jasmine threaded along the plait
            for i, p in enumerate(braid[:8]):
                for dx, dz in ((-0.045, -0.012), (0.045, -0.012), (0.0, -0.046)):
                    h.add(ball(p + v3(dx * (1 - i * 0.06), 0.012 * (i % 2), dz * (1 - i * 0.05)), (0.013, 0.013, 0.013), detail=(7, 5)),
                          JASMINE)
        if sindoor:
            h.add(tube([surface(centre, radii, 0, y, 0.022) for y in (1.452, 1.480, 1.500)], 0.0042, sides=4), KUMKUM, FLAT)
    if outfit == "bride":
        bashingam(h, centre, radii, 1.452)
        h.add(torus(surface(centre, radii, -0.020, 1.310, 0.020), 0.0085, 0.0022, rx(math.pi / 2), n=16, k=4), GOLD, FLAT)
    if gown:
        h.add(lathe([(0.138, 1.428), (0.130, 1.478), (0.105, 1.510)], sides=22), GOWN, CLOTH)
        h.add(box((0, 1.522, -0.012), (0.300, 0.020, 0.300), ry(0.55) @ rx(-0.10)), GOWN, CLOTH)
        h.add(bead(v3(0, 1.540, -0.012), 0.016), STOLE)
        swing = 0.014 * math.sin(t * 3.4)
        h.add(tube([v3(0, 1.540, -0.012), v3(0.11, 1.535, 0.05), v3(0.150 + swing, 1.470, 0.070), v3(0.155 + swing, 1.385, 0.072)],
                   0.0055, sides=6), STOLE)
        h.add(frustum((0.155 + swing, 1.395, 0.072), (0.155 + swing, 1.338, 0.072), 0.008, 0.022, sides=10), STOLE)
    u.extend(_turn_head(h, 1.18, turn, nod, tilt))
    if wreath:
        garland(u, 1.140, 0.800, front)
    if legs == "step":
        if lean:
            u = _moved(u, about((0, 0.70, 0), rx(lean)))
        _shift(u, (0, -0.240, -0.040))
    elif legs == "kneel":
        u = _moved(u, about((0, 0.70, 0), rx(0.20 + lean)))
        _shift(u, (0, -0.300, -0.030))
    elif lean:
        u = _moved(u, about((0, 0.70, 0), rx(lean)))
    s.extend(u)
    return s


def _axis_frame(d) -> np.ndarray:
    """turns a ring lying flat so that it goes round an arm pointing along d"""
    d = unit(np.asarray(d, F32))
    helper = v3(0, 0, 1) if abs(d[2]) < 0.9 else v3(1, 0, 0)
    side = unit(np.cross(d, helper))
    return np.stack([side, d, np.cross(side, d)], axis=1).astype(F32)


__all__ = ["BROWN", "INK", "PINK", "amma_bust", "bust", "child", "child_asleep", "knee_of", "nanna", "shoe", "slipper", "woman"]
