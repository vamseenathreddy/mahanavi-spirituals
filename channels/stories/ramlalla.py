"""An original drawing of Ayodhya's Balak Ram for the Surya Tilak scene (900 x 660, forehead at FOREHEAD)."""
from __future__ import annotations

import math
import random

import cairocffi as cairo

TAU = 2 * math.pi
FOREHEAD = (450, 196)
RED, YELLOW, WHITE, ORANGE = (0.72, 0.05, 0.10), (1.0, 0.74, 0.05), (0.97, 0.93, 0.86), (0.95, 0.38, 0.04)
GOLD = (1.0, 0.80, 0.30)


def gold(x0, y0, x1, y1):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for at, rgb in ((0, (1.0, 0.94, 0.62)), (0.35, (0.93, 0.66, 0.18)), (0.65, (1.0, 0.88, 0.46)), (1, (0.62, 0.38, 0.07))):
        g.add_color_stop_rgb(at, *rgb)
    return g


def stone(x, y, r):
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.4, r * 0.05, x, y, r * 1.2)
    g.add_color_stop_rgb(0, 0.27, 0.25, 0.32)
    g.add_color_stop_rgb(0.5, 0.09, 0.08, 0.12)
    g.add_color_stop_rgb(1, 0.02, 0.02, 0.04)
    return g


def dot(c, x, y, r, rgb):
    c.arc(x, y, r, 0, TAU)
    c.set_source_rgb(*rgb)
    c.fill()


def gem(c, x, y, r, rgb=(0.75, 0.04, 0.12)):
    dot(c, x, y, r + 2.5, GOLD)
    dot(c, x, y, r, rgb)
    dot(c, x - r * 0.3, y - r * 0.3, r * 0.3, (1, 1, 1))


def bez(p, t):
    a, b, d, e = p
    u = 1 - t
    return tuple(u ** 3 * a[i] + 3 * u * u * t * b[i] + 3 * u * t * t * d[i] + t ** 3 * e[i] for i in (0, 1))


def garland(c, pts, width, bands, rnd, n=900):
    """thousands of petals along a curve, coloured in bands"""
    for k in range(n):
        t = k / n
        x, y = bez(pts, t)
        rgb = bands[int(t * len(bands))]
        x += rnd.uniform(-width, width) / 2
        y += rnd.uniform(-width, width) / 3
        f = rnd.uniform(0.55, 1.12)
        dot(c, x, y, rnd.uniform(3.2, 6.4), tuple(min(1.0, v * f) for v in rgb))


def beads(c, pts, n, r, rgb=GOLD):
    for k in range(n + 1):
        x, y = bez(pts, k / n)
        dot(c, x, y, r + 1.4, (0.35, 0.18, 0.02))
        dot(c, x, y, r, rgb)
        dot(c, x - r * 0.3, y - r * 0.3, r * 0.32, (1, 0.97, 0.85))


def stroke(c, src, w):
    c.set_source(src) if isinstance(src, cairo.Pattern) else c.set_source_rgb(*src)
    c.set_line_width(w)
    c.stroke()


def draw() -> cairo.ImageSurface:
    rnd = random.Random(27)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 900, 660)
    c = cairo.Context(s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)

    def niche():
        c.move_to(190, 660)
        c.line_to(190, 290)
        c.curve_to(190, -55, 710, -55, 710, 290)
        c.line_to(710, 660)
        c.close_path()

    niche()
    g = cairo.RadialGradient(450, 230, 20, 450, 300, 400)
    g.add_color_stop_rgb(0, 0.55, 0.27, 0.05)
    g.add_color_stop_rgb(0.45, 0.20, 0.07, 0.03)
    g.add_color_stop_rgb(1, 0.06, 0.02, 0.03)
    c.set_source(g)
    c.fill()
    niche()
    stroke(c, gold(190, 0, 710, 660), 14)
    # outer garlands of the arch
    for side in (-1, 1):
        x = lambda v: 450 + side * v
        garland(c, ((x(70), 40), (x(250), 50), (x(250), 260), (x(232), 650)), 46, [RED, WHITE, RED, YELLOW, RED, WHITE, RED], rnd, 1500)

    # shoulders, arms and body
    c.move_to(450, 300)
    c.curve_to(330, 305, 315, 350, 325, 420)
    c.line_to(370, 660)
    c.line_to(530, 660)
    c.line_to(575, 420)
    c.curve_to(585, 350, 570, 305, 450, 300)
    c.set_source(stone(450, 420, 190))
    c.fill()
    for side in (-1, 1):
        c.move_to(450 + side * 108, 345)
        c.curve_to(450 + side * 160, 390, 450 + side * 165, 440, 450 + side * 158, 476)
        stroke(c, stone(450 + side * 135, 410, 90), 42)
    # yellow dress
    c.move_to(375, 420)
    c.curve_to(420, 450, 480, 450, 525, 420)
    c.line_to(545, 660)
    c.line_to(355, 660)
    c.close_path()
    g = cairo.LinearGradient(355, 0, 545, 0)
    for at, rgb in ((0, (0.70, 0.36, 0.0)), (0.5, (1.0, 0.76, 0.08)), (1, (0.70, 0.36, 0.0))):
        g.add_color_stop_rgb(at, *rgb)
    c.set_source(g)
    c.fill()
    for k in range(-3, 4):
        c.move_to(450 + k * 16, 455)
        c.line_to(450 + k * 28, 660)
    stroke(c, (0.62, 0.30, 0.02), 3)

    # necklaces
    for i, (drop, w, r) in enumerate(((345, 62, 6.5), (400, 76, 5.0), (452, 88, 4.5), (505, 96, 4.0))):
        pts = ((450 - w, 318), (450 - w * 0.7, drop), (450 + w * 0.7, drop), (450 + w, 318))
        beads(c, pts, 26 + i * 4, r)
        mx, my = bez(pts, 0.5)
        gem(c, mx, my + 8, 8 - i * 0.6, (0.05, 0.45, 0.22) if i % 2 else (0.75, 0.04, 0.12))
    beads(c, ((374, 556), (420, 580), (480, 580), (526, 556)), 22, 5)
    # inner garlands
    for side in (-1, 1):
        x = lambda v: 450 + side * v
        garland(c, ((x(100), 180), (x(215), 300), (x(110), 420), (x(118), 660)), 34, [YELLOW, YELLOW, WHITE, ORANGE, RED, ORANGE], rnd, 900)

    # bow on one side, arrow on the other
    c.move_to(612, 232)
    c.curve_to(668, 300, 590, 420, 622, 480)
    c.curve_to(648, 540, 640, 610, 602, 655)
    stroke(c, gold(590, 230, 660, 655), 15)
    c.move_to(612, 232)
    c.line_to(602, 655)
    stroke(c, (0.90, 0.80, 0.55), 2.5)
    c.move_to(288, 300)
    c.line_to(288, 660)
    stroke(c, gold(280, 0, 298, 0), 10)
    c.move_to(288, 250)
    c.curve_to(300, 285, 316, 300, 310, 322)
    c.line_to(288, 310)
    c.line_to(266, 322)
    c.curve_to(260, 300, 276, 285, 288, 250)
    c.set_source(gold(262, 250, 314, 322))
    c.fill()
    for hx, hy in ((292, 478), (608, 478)):
        c.save()
        c.translate(hx, hy)
        c.scale(1.0, 1.15)
        c.arc(0, 0, 27, 0, TAU)
        c.restore()
        c.set_source(stone(hx, hy, 30))
        c.fill()
        for k in (-9, 0, 9):
            c.move_to(hx - 22, hy + k)
            c.line_to(hx + 22, hy + k)
        stroke(c, (0.30, 0.26, 0.34), 2)
        c.arc(hx, hy - 30, 24, 0.25, math.pi - 0.25)
        stroke(c, gold(hx - 24, 0, hx + 24, 0), 11)

    # ears, earrings, face
    for side in (-1, 1):
        ex = 450 + side * 70
        dot(c, ex, 232, 17, (0.07, 0.06, 0.10))
        c.arc(ex + side * 4, 270, 19, 0, TAU)
        stroke(c, gold(ex - 20, 250, ex + 20, 292), 8)
        beads(c, ((ex - 14, 288), (ex - 6, 302), (ex + 14, 302), (ex + 22, 288)), 5, 3.6)
        gem(c, ex + side * 3, 248, 5)
    c.move_to(386, 170)
    c.curve_to(372, 250, 398, 312, 450, 316)
    c.curve_to(502, 312, 528, 250, 514, 170)
    c.close_path()
    c.set_source(stone(450, 225, 80))
    c.fill()
    for side in (-1, 1):
        x = 450 + side * 31
        c.move_to(x - 21, 233)
        c.curve_to(x - 8, 220, x + 10, 220, x + 21, 231)
        c.curve_to(x + 6, 244, x - 10, 244, x - 21, 233)
        c.set_source_rgb(0.95, 0.92, 0.88)
        c.fill()
        dot(c, x, 232, 7.5, (0.20, 0.08, 0.03))
        dot(c, x, 232, 3.6, (0, 0, 0))
        dot(c, x - 2.5, 229, 2.2, (1, 1, 1))
        c.move_to(x - 23, 232)
        c.curve_to(x - 9, 218, x + 11, 218, x + 23, 230)
        stroke(c, (0.01, 0.01, 0.02), 3.5)
        c.move_to(x - 24, 216)
        c.curve_to(x - 8, 203, x + 10, 204, x + 24, 214)
        stroke(c, (0.34, 0.28, 0.36), 4)
    c.move_to(447, 232)
    c.curve_to(443, 258, 436, 266, 450, 268)
    c.curve_to(464, 266, 457, 258, 453, 232)
    stroke(c, (0.30, 0.27, 0.35), 2.5)
    c.move_to(428, 283)
    c.curve_to(440, 277, 446, 282, 450, 281)
    c.curve_to(454, 282, 460, 277, 472, 283)
    c.curve_to(462, 298, 438, 298, 428, 283)
    c.set_source_rgb(0.52, 0.14, 0.18)
    c.fill()
    c.move_to(430, 284)
    c.curve_to(444, 288, 456, 288, 470, 284)
    stroke(c, (0.22, 0.03, 0.05), 2)

    # crown
    def tier(y0, y1, w0, w1):
        c.move_to(450 - w0, y0)
        c.curve_to(450 - w0, (y0 + y1) / 2, 450 - w1 - 8, y1, 450 - w1, y1)
        c.line_to(450 + w1, y1)
        c.curve_to(450 + w1 + 8, y1, 450 + w0, (y0 + y1) / 2, 450 + w0, y0)
        c.close_path()
        c.set_source(gold(450 - w0, y1, 450 + w0, y0))
        c.fill_preserve()
        stroke(c, (0.45, 0.25, 0.03), 2.5)

    tier(172, 112, 80, 60)
    tier(112, 76, 50, 34)
    tier(76, 48, 28, 16)
    dot(c, 450, 40, 11, GOLD)
    dot(c, 450, 24, 6, GOLD)
    for k in range(-4, 5):  # crest of leaves
        x, y = 450 + k * 16, 114 + abs(k) * 4
        c.move_to(x - 9, y)
        c.curve_to(x - 8, y - 16, x, y - 24, x, y - 30)
        c.curve_to(x, y - 24, x + 8, y - 16, x + 9, y)
        c.close_path()
        c.set_source(gold(x - 9, y - 30, x + 9, y))
        c.fill()
    for k in range(16):  # rosette
        a = k * TAU / 16
        dot(c, 450 + 25 * math.cos(a), 128 + 25 * math.sin(a), 5, GOLD)
    dot(c, 450, 128, 20, (0.55, 0.30, 0.04))
    gem(c, 450, 128, 12)
    for k in (-3, -2, -1, 1, 2, 3):
        gem(c, 450 + k * 21, 147 + abs(k) * 1.5, 5.5, (0.05, 0.45, 0.22) if k % 2 else (0.75, 0.04, 0.12))
    beads(c, ((368, 168), (410, 156), (490, 156), (532, 168)), 24, 4.8)
    beads(c, ((372, 178), (415, 170), (485, 170), (528, 178)), 30, 2.8, (0.98, 0.96, 0.92))
    for side in (-1, 1):
        beads(c, ((450 + side * 80, 170), (450 + side * 94, 200), (450 + side * 90, 225), (450 + side * 84, 240)), 9, 3.8)
    c.rectangle(183, 634, 534, 26)  # pedestal
    c.set_source(gold(183, 634, 717, 660))
    c.fill()
    for k in range(27):
        dot(c, 196 + k * 19.5, 647, 5.5, RED if k % 2 else (0.55, 0.30, 0.04))
    return s


def tilak(c: cairo.Context, lit: float, spin: float) -> None:
    """the white and red mark on the forehead; lit 0..1 adds the sunburst"""
    x, y = FOREHEAD
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if lit > 0:
        g = cairo.RadialGradient(x, y, 0, x, y, 95)
        g.add_color_stop_rgba(0, 1, 1, 0.95, 0.95 * lit)
        g.add_color_stop_rgba(0.3, 1, 0.85, 0.4, 0.55 * lit)
        g.add_color_stop_rgba(1, 1, 0.75, 0.2, 0)
        c.set_source(g)
        c.arc(x, y, 95, 0, TAU)
        c.fill()
        for k in range(4):
            a = 0.62 + k * TAU / 4
            n = (135 + 12 * math.sin(spin * 5 + k)) * lit
            c.move_to(x + 4 * math.cos(a + 1.57), y + 4 * math.sin(a + 1.57))
            c.line_to(x + n * math.cos(a), y + n * math.sin(a))
            c.line_to(x + 4 * math.cos(a - 1.57), y + 4 * math.sin(a - 1.57))
            c.close_path()
            c.set_source_rgba(0.92, 0.96, 1.0, 0.9 * lit)
            c.fill()
    for dx in (-13, 13):
        c.move_to(x + dx, y - 22)
        c.curve_to(x + dx, y + 8, x + dx * 0.5, y + 18, x, y + 22)
    c.set_source_rgb(1, 1, 1)
    c.set_line_width(7)
    c.stroke()
    c.move_to(x, y - 20)
    c.line_to(x, y + 16)
    c.set_source_rgb(0.90, 0.10, 0.06)
    c.set_line_width(6)
    c.stroke()


def flow(c: cairo.Context, pts: list, reach: float, t: float) -> None:
    """beads of light running along the ray, from the sun to as far as the ray has come"""
    lengths = [math.dist(a, b) for a, b in zip(pts, pts[1:], strict=False)]
    end = sum(lengths) * reach
    d = (t * 420) % 90
    while d < end:
        left = d
        for a, b, n in zip(pts, pts[1:], lengths, strict=False):
            if left <= n:
                x, y = a[0] + (b[0] - a[0]) * left / n, a[1] + (b[1] - a[1]) * left / n
                g = cairo.RadialGradient(x, y, 0, x, y, 17)
                g.add_color_stop_rgba(0, 1, 1, 0.92, 1)
                g.add_color_stop_rgba(1, 1, 0.8, 0.25, 0)
                c.set_source(g)
                c.arc(x, y, 17, 0, TAU)
                c.fill()
                break
            left -= n
        d += 90


def bless(c: cairo.Context, since: float) -> None:
    """after the ray lands: light pours down from the tilak, rings spread out and gold specks rise"""
    if since <= 0:
        return
    x, y = FOREHEAD
    on = min(1.0, since / 0.6)
    c.save()
    c.move_to(190, 660)  # stay inside the sanctum arch
    c.line_to(190, 290)
    c.curve_to(190, -55, 710, -55, 710, 290)
    c.line_to(710, 660)
    c.close_path()
    c.clip()
    c.set_operator(cairo.OPERATOR_ADD)
    reach = 40 + 520 * min(1.0, since / 1.8)  # the glow flows down over the whole figure
    g = cairo.RadialGradient(x, y, 0, x, y, reach)
    g.add_color_stop_rgba(0, 1.0, 0.82, 0.35, 0.22 * on)
    g.add_color_stop_rgba(0.7, 1.0, 0.65, 0.15, 0.09 * on)
    g.add_color_stop_rgba(1, 1.0, 0.6, 0.1, 0)
    c.set_source(g)
    c.paint()
    for k in range(3):
        p = (since * 0.7 - k / 3) % 1.0
        if since * 0.7 < k / 3:
            continue
        c.arc(x, y, 30 + 430 * p, 0, TAU)
        c.set_source_rgba(1.0, 0.82, 0.35, 0.55 * (1 - p))
        c.set_line_width(10 * (1 - p) + 2)
        c.stroke()
    c.restore()
    for k in range(70):
        a = k * 2.39996
        p = (since * (0.22 + (k % 5) * 0.03) + k / 70) % 1.0
        if since < (k % 14) * 0.08:
            continue
        px = x + math.cos(a) * (30 + 300 * p)
        py = y + math.sin(a) * (20 + 190 * p) - 40 * p
        c.arc(px, py, (2 + k % 4) * (1 - p * 0.6), 0, TAU)
        c.set_source_rgba(1.0, 0.92, 0.55, on * (1 - p))
        c.fill()
