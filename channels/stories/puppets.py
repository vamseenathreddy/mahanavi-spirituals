"""Flat leather-puppet (tholu bommalata) figures drawn with cairo: coloured translucent skin, dark cut
outlines, rows of punched dots, joint pins and sticks. Every figure is drawn around its own base point
(0, 0), y downwards, so a scene only has to translate and scale it.
"""

from __future__ import annotations

import itertools
import math

import cairocffi as cairo

TAU = math.tau


def rgb(code: str) -> tuple[float, float, float]:
    return tuple(int(code[i:i + 2], 16) / 255 for i in (0, 2, 4))  # type: ignore[return-value]


INK, CREAM, GOLD, HAIR = rgb("2a100a"), rgb("fff0c8"), rgb("f2b233"), rgb("2a1512")
RED, GREEN, TEAL, BLUE = rgb("b3202a"), rgb("2f7a3e"), rgb("1c7f7a"), rgb("1f55a5")
ORANGE, YELLOW, BROWN, PINK = rgb("e07b22"), rgb("f3b51f"), rgb("7a4a22"), rgb("e8707f")
SHIVA_SKIN, FAIR, GANESHA, EAR = rgb("9fcbe0"), rgb("eeb06c"), rgb("ee8450"), rgb("f6b596")


# ---------------------------------------------------------------- basic cuts
def leather(ctx, fill, line: float = 5.0, alpha: float = 0.96) -> None:
    ctx.set_source_rgba(*fill, alpha)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(line)
    ctx.stroke()


def ellipse(ctx, cx, cy, rx, ry, rot: float = 0.0) -> None:
    ctx.save()
    ctx.translate(cx, cy)
    ctx.rotate(rot)
    ctx.scale(rx, ry)
    ctx.new_sub_path()
    ctx.arc(0, 0, 1, 0, TAU)
    ctx.restore()


def circle(ctx, cx, cy, r) -> None:
    ctx.new_sub_path()
    ctx.arc(cx, cy, r, 0, TAU)


def path(ctx, start, *steps) -> None:
    """start point, then (x, y) lines or (x1, y1, x2, y2, x, y) curves; closed"""
    ctx.move_to(*start)
    for s in steps:
        if len(s) == 2:
            ctx.line_to(*s)
        else:
            ctx.curve_to(*s)
    ctx.close_path()


def dots(ctx, points, r: float = 3.2, color=CREAM) -> None:
    ctx.set_source_rgb(*color)
    for x, y in points:
        circle(ctx, x, y, r)
    ctx.fill()


def on_ellipse(cx, cy, rx, ry, n, a0=0.0, a1=TAU):
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / max(1, n - 1)),
             cy + ry * math.sin(a0 + (a1 - a0) * i / max(1, n - 1))) for i in range(n)]


def on_curve(p0, c1, c2, p1, n):
    out = []
    for i in range(n):
        u = i / max(1, n - 1)
        v = 1 - u
        out.append(tuple(v**3 * p0[k] + 3 * v * v * u * c1[k] + 3 * v * u * u * c2[k] + u**3 * p1[k] for k in (0, 1)))
    return out


def stroke_curve(ctx, p0, c1, c2, p1, width, color) -> None:
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*p0)
    ctx.curve_to(*c1, *c2, *p1)
    ctx.set_source_rgb(*color)
    ctx.set_line_width(width)
    ctx.stroke()


def pin(ctx, x, y, r: float = 7.0) -> None:
    circle(ctx, x, y, r)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    circle(ctx, x, y, r * 0.42)
    ctx.set_source_rgb(*CREAM)
    ctx.fill()


def limb(ctx, points, width, fill, pins: bool = True) -> None:
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.move_to(*points[0])
    for p in points[1:]:
        ctx.line_to(*p)
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(width + 9)
    ctx.stroke_preserve()
    ctx.set_source_rgb(*fill)
    ctx.set_line_width(width)
    ctx.stroke()
    if pins:
        for p in points[1:-1]:
            pin(ctx, *p)


def bangle(ctx, a, b, at: float, width: float, color=GOLD) -> None:
    """a ring across the limb from a to b, a fraction `at` of the way along"""
    x, y = a[0] + (b[0] - a[0]) * at, a[1] + (b[1] - a[1]) * at
    d = math.atan2(b[1] - a[1], b[0] - a[0]) + math.pi / 2
    dx, dy = math.cos(d) * width / 2, math.sin(d) * width / 2
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for w, c in ((13, INK), (8, color)):
        ctx.move_to(x - dx, y - dy)
        ctx.line_to(x + dx, y + dy)
        ctx.set_source_rgb(*c)
        ctx.set_line_width(w)
        ctx.stroke()


def stick(ctx, top, bottom, width: float = 6.0) -> None:
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(*top)
    ctx.line_to(*bottom)
    ctx.set_source_rgba(*INK, 0.38)
    ctx.set_line_width(width)
    ctx.stroke()


def hand(ctx, x, y, angle: float, skin, size: float = 24.0) -> None:
    """open palm with fingers, pointing along angle"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(angle)
    for k, spread in enumerate((-0.45, -0.15, 0.15, 0.45)):
        length = size * (1.55 if k in (1, 2) else 1.35)
        limb(ctx, [(0, 0), (math.cos(spread) * length, math.sin(spread) * length)], size * 0.28, skin, pins=False)
    ellipse(ctx, size * 0.25, 0, size * 0.8, size * 0.66)
    leather(ctx, skin, 4)
    circle(ctx, size * 0.25, 0, size * 0.18)
    ctx.set_source_rgb(*RED)
    ctx.fill()
    ctx.restore()


def eye(ctx, x, y, w, closed: bool = False) -> None:
    if closed:
        stroke_curve(ctx, (x - w, y - 1), (x - w * 0.4, y + w * 0.55), (x + w * 0.4, y + w * 0.55), (x + w, y - 1), 4.5, INK)
        return
    path(ctx, (x - w, y), (x - w * 0.4, y - w * 0.75, x + w * 0.4, y - w * 0.75, x + w, y),
         (x + w * 0.4, y + w * 0.6, x - w * 0.4, y + w * 0.6, x - w, y))
    leather(ctx, (1, 1, 1), 3.5, 1.0)
    circle(ctx, x, y - w * 0.04, w * 0.34)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    circle(ctx, x + w * 0.12, y - w * 0.16, w * 0.1)
    ctx.set_source_rgb(1, 1, 1)
    ctx.fill()


def brow(ctx, x, y, w) -> None:
    stroke_curve(ctx, (x - w, y + 4), (x - w * 0.5, y - 7), (x + w * 0.5, y - 7), (x + w, y + 4), 4.5, INK)


def smile(ctx, x, y, w, open_: float = 0.0) -> None:
    if open_ > 0.05:
        path(ctx, (x - w, y), (x - w * 0.4, y + 2, x + w * 0.4, y + 2, x + w, y),
             (x + w * 0.5, y + w * 1.2 * open_ + 4, x - w * 0.5, y + w * 1.2 * open_ + 4, x - w, y))
        leather(ctx, RED, 3.5)
    else:
        stroke_curve(ctx, (x - w, y - 2), (x - w * 0.4, y + 9), (x + w * 0.4, y + 9), (x + w, y - 2), 5, rgb("8e1420"))


def crown(ctx, cx, base_y, w, h) -> None:
    """a tall gold kireetam"""
    path(ctx, (cx - w, base_y), (cx - w * 1.08, base_y - h * 0.34), (cx - w * 0.62, base_y - h * 0.3),
         (cx - w * 0.55, base_y - h * 0.68), (cx - w * 0.22, base_y - h * 0.62), (cx, base_y - h),
         (cx + w * 0.22, base_y - h * 0.62), (cx + w * 0.55, base_y - h * 0.68), (cx + w * 0.62, base_y - h * 0.3),
         (cx + w * 1.08, base_y - h * 0.34), (cx + w, base_y))
    leather(ctx, GOLD, 4.5)
    path(ctx, (cx - w, base_y), (cx - w, base_y - h * 0.17), (cx + w, base_y - h * 0.17), (cx + w, base_y))
    leather(ctx, RED, 4)
    dots(ctx, [(cx - w * 0.75 + i * w * 0.3, base_y - h * 0.085) for i in range(6)], 3.4)
    ellipse(ctx, cx, base_y - h * 0.43, w * 0.16, h * 0.14)
    leather(ctx, GREEN, 3.5)
    dots(ctx, [(cx, base_y - h * 1.02)], 7, RED)
    dots(ctx, [(cx - w * 0.6, base_y - h * 0.45), (cx + w * 0.6, base_y - h * 0.45), (cx, base_y - h * 0.72)], 3.2)


def necklace(ctx, cx, y, w, drop, color=GOLD, r: float = 6.0, n: int = 13) -> None:
    for x, yy in on_curve((cx - w, y), (cx - w * 0.6, y + drop * 1.3), (cx + w * 0.6, y + drop * 1.3), (cx + w, y), n):
        circle(ctx, x, yy, r)
        leather(ctx, color, 2.5)


# ---------------------------------------------------------------- the family
def shiva(ctx, t: float = 0.0, raise_hand: float = 1.0) -> None:
    stick(ctx, (0, -200), (0, 520), 7)
    # trishul
    limb(ctx, [(214, 14), (214, -420)], 10, BROWN, pins=False)
    stroke_curve(ctx, (172, -492), (168, -430), (188, -416), (214, -416), 15, INK)
    stroke_curve(ctx, (256, -492), (260, -430), (240, -416), (214, -416), 15, INK)
    stroke_curve(ctx, (172, -488), (170, -434), (190, -420), (214, -420), 8, GOLD)
    stroke_curve(ctx, (256, -488), (258, -434), (238, -420), (214, -420), 8, GOLD)
    path(ctx, (206, -418), (206, -495), (214, -522), (222, -495), (222, -418))
    leather(ctx, GOLD, 4)
    path(ctx, (214, -396), (252, -384, 252, -356, 238, -340), (232, -366, 224, -372, 214, -376))
    leather(ctx, RED, 3.5)

    # tiger-skin seat
    ellipse(ctx, 0, -8, 188, 46)
    leather(ctx, rgb("e59a2e"))
    for x, y, a in ((-150, -16, 0.5), (-112, 8, 0.9), (-60, 24, 1.4), (62, 24, 1.8), (114, 8, 2.3), (152, -16, 2.7)):
        stroke_curve(ctx, (x, y), (x + 8 * math.cos(a), y - 6), (x + 14 * math.cos(a), y - 10),
                     (x + 26 * math.cos(a), y - 15), 8, INK)
    # crossed legs
    limb(ctx, [(46, -92), (168, -44), (-22, -30)], 56, ORANGE)
    limb(ctx, [(-46, -92), (-168, -44), (22, -30)], 56, ORANGE)
    for sx in (-1, 1):
        ellipse(ctx, sx * 30, -30, 30, 17)
        leather(ctx, SHIVA_SKIN, 4)
        dots(ctx, on_curve((sx * 60, -85), (sx * 110, -70), (sx * 140, -60), (sx * 160, -48), 7), 4, INK)
    # torso
    path(ctx, (-60, -96), (-70, -170, -100, -230, -92, -268), (-70, -308, 70, -308, 92, -268),
         (100, -230, 70, -170, 60, -96))
    leather(ctx, SHIVA_SKIN)
    stroke_curve(ctx, (-30, -218), (-18, -206), (-6, -206), (0, -216), 3.5, INK)
    stroke_curve(ctx, (0, -216), (6, -206), (18, -206), (30, -218), 3.5, INK)
    circle(ctx, 0, -146, 5)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    path(ctx, (-64, -122), (64, -122), (60, -92), (-60, -92))
    leather(ctx, rgb("b5651d"), 4)
    dots(ctx, [(-44 + i * 17.6, -107) for i in range(6)], 3.6)
    necklace(ctx, 0, -282, 46, 46, BROWN, 8, 12)
    necklace(ctx, 0, -274, 62, 88, BROWN, 6, 18)
    # arms
    shoulder, elbow = (-86, -262), (-152, -188)
    wrist = (-136 + 6 * math.sin(t * 2.1), -282 + (1 - raise_hand) * 120)
    limb(ctx, [shoulder, elbow, wrist], 34, SHIVA_SKIN)
    bangle(ctx, shoulder, elbow, 0.45, 42)
    bangle(ctx, elbow, wrist, 0.82, 34, BROWN)
    hand(ctx, wrist[0], wrist[1] - 6, -math.pi / 2, SHIVA_SKIN, 25)
    shoulder, elbow, wrist = (86, -262), (142, -172), (132, -88)
    limb(ctx, [shoulder, elbow, wrist], 34, SHIVA_SKIN)
    bangle(ctx, shoulder, elbow, 0.45, 42)
    bangle(ctx, elbow, wrist, 0.82, 34, BROWN)
    hand(ctx, wrist[0] - 4, wrist[1] + 2, math.pi * 0.72, SHIVA_SKIN, 22)
    # neck and snake
    limb(ctx, [(0, -292), (0, -322)], 46, SHIVA_SKIN, pins=False)
    for w, c in ((25, INK), (17, rgb("5f7d2a"))):
        stroke_curve(ctx, (-58, -300), (-40, -268), (44, -268), (60, -298), w, c)
        stroke_curve(ctx, (60, -298), (78, -330), (112, -308), (104, -352), w, c)
    dots(ctx, on_curve((-52, -296), (-36, -272), (38, -272), (56, -296), 8), 3, YELLOW)
    ellipse(ctx, 104, -362, 17, 23, 0.25)
    leather(ctx, rgb("5f7d2a"), 4)
    dots(ctx, [(100, -368), (112, -366)], 3.4, YELLOW)
    stroke_curve(ctx, (105, -384), (108, -396), (112, -398), (118, -404), 3, RED)
    # hair, head
    ellipse(ctx, 0, -408, 92, 78)
    leather(ctx, HAIR, 5, 1.0)
    for x, y, r in ((0, -484, 36), (-34, -464, 27), (34, -464, 27), (-74, -402, 24), (74, -402, 24),
                    (-82, -362, 18), (82, -362, 18)):
        circle(ctx, x, y, r)
        leather(ctx, HAIR, 4, 1.0)
    dots(ctx, on_ellipse(0, -484, 25, 22, 12), 2.6, rgb("8a5a45"))
    ellipse(ctx, 0, -378, 66, 76)
    leather(ctx, SHIVA_SKIN)
    path(ctx, (-66, -396), (-58, -468, 58, -468, 66, -396), (30, -436, -30, -436, -66, -396))
    leather(ctx, HAIR, 4, 1.0)
    # crescent and Ganga
    path(ctx, (36, -492), (78, -500, 96, -460, 78, -428), (82, -460, 62, -478, 36, -492))
    leather(ctx, rgb("fffbe8"), 3.5, 1.0)
    for k in range(3):
        stroke_curve(ctx, (-8, -516), (-40 - 14 * k, -548 + 6 * k), (-62 - 14 * k, -510),
                     (-78 - 16 * k, -480 + 10 * math.sin(t * 3 + k)), 5, rgb("7fd0f2"))
    for y in (-418, -408, -398):
        stroke_curve(ctx, (-32, y), (-12, y - 3), (12, y - 3), (32, y), 3.6, (1, 1, 1))
    path(ctx, (0, -426), (10, -412, 10, -398, 0, -386), (-10, -398, -10, -412, 0, -426))
    leather(ctx, RED, 3)
    for sx in (-1, 1):
        eye(ctx, sx * 28, -374, 18, closed=True)
        brow(ctx, sx * 29, -392, 20)
        circle(ctx, sx * 70, -350, 14)
        leather(ctx, GOLD, 4)
        dots(ctx, [(sx * 70, -350)], 5, RED)
    stroke_curve(ctx, (0, -368), (-7, -344), (-6, -340), (8, -340), 4, INK)
    smile(ctx, 0, -322, 20)


def parvati(ctx, t: float = 0.0, joy: float = 0.0) -> None:
    stick(ctx, (0, -200), (0, 520), 7)
    # hair behind, braid
    ellipse(ctx, 0, -346, 74, 80)
    leather(ctx, HAIR, 5, 1.0)
    for i, (x, y) in enumerate(on_curve((52, -306), (100, -266), (110, -206), (92, -150), 7)):
        ellipse(ctx, x, y, 20 - i, 17 - i * 0.7, 0.6)
        leather(ctx, HAIR, 3.5, 1.0)
    # saree
    path(ctx, (-60, -170), (-78, -92, -152, -52, -170, 0), (-60, 18, 60, 18, 170, 0), (152, -52, 78, -92, 60, -170))
    leather(ctx, RED)
    ctx.save()
    path(ctx, (-60, -170), (-78, -92, -152, -52, -170, 0), (-60, 18, 60, 18, 170, 0), (152, -52, 78, -92, 60, -170))
    ctx.clip()
    for x in (-90, -45, 0, 45, 90):
        stroke_curve(ctx, (x * 0.35, -165), (x * 0.6, -110), (x, -60), (x * 1.3, 20), 3.5, INK)
    stroke_curve(ctx, (-176, -18), (-60, 2), (60, 2), (176, -18), 34, GOLD)
    stroke_curve(ctx, (-176, -38), (-60, -18), (60, -18), (176, -38), 5, INK)
    ctx.restore()
    dots(ctx, on_curve((-150, -13), (-55, 6), (55, 6), (150, -13), 19), 4, RED)
    for x, y in ((-92, -66), (-40, -48), (20, -68), (74, -46), (-20, -108), (48, -112), (-64, -110)):
        dots(ctx, on_ellipse(x, y, 7, 7, 6, 0, TAU * 5 / 6), 2.8, GOLD)
    # torso and drape
    path(ctx, (-52, -166), (-48, -210, -70, -250, -62, -270), (-40, -292, 40, -292, 62, -270),
         (70, -250, 48, -210, 52, -166))
    leather(ctx, FAIR)
    path(ctx, (-62, -268), (-30, -292, 30, -292, 62, -268), (58, -226), (-58, -226))
    leather(ctx, GREEN, 4)
    path(ctx, (-58, -176), (64, -272), (78, -252), (-20, -164))
    leather(ctx, YELLOW, 4)
    dots(ctx, [(-34 + i * 15.5, -180 - i * 13.6) for i in range(6)], 3.2, RED)
    path(ctx, (-58, -184), (58, -184), (60, -160), (-60, -160))
    leather(ctx, GOLD, 4)
    dots(ctx, [(-42 + i * 14, -172) for i in range(7)], 3.4, RED)
    necklace(ctx, 0, -282, 38, 34, GOLD, 6, 11)
    necklace(ctx, 0, -276, 50, 72, GOLD, 4.5, 19)
    # arms
    for sx in (-1, 1):
        shoulder, elbow = (sx * 62, -258), (sx * 100, -196)
        wrist = (sx * 30, -188 - 26 * joy * abs(math.sin(t * 5)))
        limb(ctx, [shoulder, elbow, wrist], 26, FAIR)
        bangle(ctx, shoulder, elbow, 0.5, 32)
        for at in (0.72, 0.84):
            bangle(ctx, elbow, wrist, at, 28)
        ellipse(ctx, wrist[0] - sx * 6, wrist[1], 18, 14)
        leather(ctx, FAIR, 3.5)
    for a in (-1.15, -0.58, 0.58, 1.15, 0.0):
        ctx.save()
        ctx.translate(0, -190)
        ctx.rotate(a)
        path(ctx, (0, 0), (-18, -16, -14, -36, 0, -48), (14, -36, 18, -16, 0, 0))
        leather(ctx, PINK, 3.5)
        ctx.restore()
    # head
    limb(ctx, [(0, -284), (0, -306)], 34, FAIR, pins=False)
    ellipse(ctx, 0, -342, 56, 64)
    leather(ctx, FAIR)
    path(ctx, (-56, -354), (-52, -412, 52, -412, 56, -354), (24, -392, 4, -386, 0, -378), (-4, -386, -24, -392, -56, -354))
    leather(ctx, HAIR, 3.5, 1.0)
    crown(ctx, 0, -392, 46, 96)
    dots(ctx, [(0, -366)], 7, RED)
    for sx in (-1, 1):
        eye(ctx, sx * 24, -342, 17, closed=joy > 0.5)
        brow(ctx, sx * 25, -362, 18)
        circle(ctx, sx * 58, -332, 7)
        leather(ctx, GOLD, 3)
        path(ctx, (sx * 58, -324), (sx * 72, -300), (sx * 44, -300))
        leather(ctx, GOLD, 3.5)
        dots(ctx, [(sx * 50, -294), (sx * 58, -293), (sx * 66, -294)], 3, RED)
    stroke_curve(ctx, (0, -338), (-6, -320), (-5, -318), (6, -318), 3.5, INK)
    dots(ctx, [(9, -320)], 3.4, GOLD)
    smile(ctx, 0, -300, 17)


def vinayaka(ctx, t: float = 0.0, walk: float = 0.0, folded: bool = False, cheer: float = 0.0,
             holding: bool = False, head_tilt: float = 0.0) -> None:
    stick(ctx, (0, -150), (0, 520), 7)
    lift = 16 * math.sin(walk) if walk else 0.0
    for sx in (-1, 1):
        up = max(0.0, sx * lift)
        limb(ctx, [(sx * 40, -110), (sx * 62, -58 - up * 0.6), (sx * 52, -14 - up)], 50, YELLOW)
        ellipse(ctx, sx * 62, -9 - up, 36, 15)
        leather(ctx, GANESHA, 4)
        bangle(ctx, (sx * 62, -58 - up * 0.6), (sx * 52, -14 - up), 0.72, 52)
    # body
    ellipse(ctx, 0, -172, 98, 94)
    leather(ctx, GANESHA)
    circle(ctx, 4, -136, 6)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    path(ctx, (-88, -128), (-40, -88, 40, -88, 88, -128), (80, -84, 40, -62, 0, -62), (-40, -62, -80, -84, -88, -128))
    leather(ctx, YELLOW, 4.5)
    for x in (-36, -12, 12, 36):
        stroke_curve(ctx, (x, -96), (x * 1.05, -86), (x * 1.1, -76), (x * 1.15, -68), 3.5, INK)
    stroke_curve(ctx, (-88, -128), (-40, -90), (40, -90), (88, -128), 18, GREEN)
    dots(ctx, on_curve((-76, -121), (-38, -92), (38, -92), (76, -121), 11), 3.6)
    stroke_curve(ctx, (-56, -238), (-10, -220), (40, -170), (62, -112), 8, INK)
    stroke_curve(ctx, (-56, -238), (-10, -220), (40, -170), (62, -112), 4, CREAM)
    necklace(ctx, 0, -240, 58, 54, GOLD, 6, 15)
    # ears
    flap = 1.0 + 0.07 * math.sin(t * 6.0)
    ctx.save()
    ctx.translate(0, -300)
    ctx.rotate(head_tilt)
    ctx.translate(0, 300)
    for sx in (-1, 1):
        ctx.save()
        ctx.translate(sx * 56, -310)
        ctx.scale(sx * flap, 1)
        path(ctx, (0, -40), (44, -88, 128, -70, 122, -6), (128, 46, 76, 92, 36, 76), (20, 70, 6, 52, 0, 30))
        leather(ctx, GANESHA)
        path(ctx, (14, -30), (48, -64, 102, -48, 98, -4), (100, 30, 68, 62, 38, 52), (24, 46, 16, 30, 14, 20))
        leather(ctx, EAR, 3)
        dots(ctx, on_curve((26, -46), (70, -66), (112, -34), (104, 16), 8), 3.2, RED)
        circle(ctx, 66, 74, 10)
        leather(ctx, GOLD, 3.5)
        ctx.restore()
    # head and trunk
    ellipse(ctx, 0, -312, 80, 76)
    leather(ctx, GANESHA)
    trunk = [((0, -300), (-2, -262), (-6, -232), (-20, -214)), ((-20, -214), (-38, -192), (-70, -196), (-70, -224))]
    for extra, colour in ((10, INK), (0, GANESHA)):
        for i, seg in enumerate(trunk):
            pts = on_curve(*seg, 14)
            for k, (a, b) in enumerate(itertools.pairwise(pts)):
                width = 50 - (i * 13 + k) * 1.05
                stroke_curve(ctx, a, a, b, b, width + extra, colour)
    for x, y, w in ((-1, -274, 21), (-4, -250, 18), (-11, -228, 16)):
        stroke_curve(ctx, (x - w, y - 3), (x - 6, y + 4), (x + 6, y + 4), (x + w, y - 3), 3.2, INK)
    path(ctx, (-30, -270), (-44, -250, -62, -244, -76, -248), (-60, -226, -36, -236, -18, -262))
    leather(ctx, rgb("fffbe8"), 4, 1.0)
    path(ctx, (22, -268), (30, -254, 40, -250, 50, -252), (46, -238, 26, -242, 14, -262))
    leather(ctx, rgb("fffbe8"), 4, 1.0)
    for sx in (-1, 1):
        eye(ctx, sx * 34, -324, 15, closed=folded or cheer > 0.8)
        brow(ctx, sx * 35, -344, 18)
    stroke_curve(ctx, (-17, -372), (-14, -332), (14, -332), (17, -372), 7, (1, 1, 1))
    stroke_curve(ctx, (0, -368), (0, -358), (0, -350), (0, -342), 6, RED)
    crown(ctx, 0, -376, 50, 98)
    ctx.restore()
    # arms
    if folded:
        for sx in (-1, 1):
            shoulder, elbow, wrist = (sx * 84, -222), (sx * 112, -158), (sx * 22, -168)
            limb(ctx, [shoulder, elbow, wrist], 32, GANESHA)
            bangle(ctx, shoulder, elbow, 0.5, 38)
            bangle(ctx, elbow, wrist, 0.82, 32)
        for sx in (-1, 1):
            path(ctx, (sx * 1, -212), (sx * 22, -196, sx * 26, -170, sx * 20, -152), (sx * 1, -152))
            leather(ctx, GANESHA, 4)
    else:
        for sx in (-1, 1):
            shoulder = (sx * 84, -222)
            elbow = (sx * (136 - 8 * cheer), -176 - 62 * cheer)
            wrist = (sx * (116 + 14 * cheer), -218 - 130 * cheer + 10 * math.sin(t * 9 + sx) * cheer)
            limb(ctx, [shoulder, elbow, wrist], 32, GANESHA)
            bangle(ctx, shoulder, elbow, 0.5, 38)
            bangle(ctx, elbow, wrist, 0.8, 32)
            hand(ctx, wrist[0], wrist[1], -math.pi / 2 + sx * 0.35, GANESHA, 21)
        if holding:
            ctx.save()
            ctx.translate(-118 - 12 * cheer, -256 - 130 * cheer)
            mango(ctx, t, glow=False, scale=0.62)
            ctx.restore()


def kumara(ctx, t: float = 0.0, riding: bool = False, reach: float = 0.0) -> None:
    """Kumaraswamy with his spear; riding=True sits him on the peacock's back"""
    if not riding:
        stick(ctx, (0, -150), (0, 520), 7)
    # spear
    limb(ctx, [(96, 20 if not riding else -20), (112, -330)], 9, BROWN, pins=False)
    path(ctx, (112, -424), (138, -376, 132, -346, 114, -328), (92, -348, 88, -378, 112, -424))
    leather(ctx, rgb("dfe6ee"), 4.5, 1.0)
    stroke_curve(ctx, (112, -410), (114, -390), (114, -364), (113, -340), 3, INK)
    if riding:
        limb(ctx, [(-18, -74), (46, -52), (36, 8)], 34, RED)
    else:
        for sx in (-1, 1):
            limb(ctx, [(sx * 26, -114), (sx * 34, -60), (sx * 32, -12)], 34, RED)
            ellipse(ctx, sx * 40, -7, 26, 12)
            leather(ctx, FAIR, 4)
    path(ctx, (-52, -124), (52, -124), (66, -74), (12, -84), (0, -62), (-12, -84), (-66, -74))
    leather(ctx, RED, 4.5)
    path(ctx, (-42, -118), (-46, -158, -70, -196, -62, -224), (-40, -250, 40, -250, 62, -224), (70, -196, 46, -158, 42, -118))
    leather(ctx, FAIR)
    stroke_curve(ctx, (-54, -230), (-10, -200), (24, -160), (40, -124), 14, GREEN)
    path(ctx, (-44, -134), (44, -134), (44, -112), (-44, -112))
    leather(ctx, GOLD, 4)
    dots(ctx, [(-30 + i * 12, -123) for i in range(6)], 3.2, RED)
    necklace(ctx, 0, -234, 36, 40, GOLD, 5.5, 12)
    # arms: one holds the spear, the other reaches for the fruit
    limb(ctx, [(58, -216), (96, -176), (106, -222)], 24, FAIR)
    bangle(ctx, (58, -216), (96, -176), 0.5, 30)
    ellipse(ctx, 107, -224, 16, 15)
    leather(ctx, FAIR, 3.5)
    elbow = (-104, -176 - 66 * reach)
    wrist = (-96 - 6 * reach, -128 - 180 * reach + 8 * math.sin(t * 8) * reach)
    limb(ctx, [(-58, -216), elbow, wrist], 24, FAIR)
    bangle(ctx, (-58, -216), elbow, 0.5, 30)
    hand(ctx, wrist[0], wrist[1], -math.pi / 2 - 0.2 if reach > 0.3 else math.pi / 2, FAIR, 18)
    # head
    limb(ctx, [(0, -240), (0, -262)], 30, FAIR, pins=False)
    ellipse(ctx, 0, -296, 50, 56)
    leather(ctx, FAIR)
    for sx in (-1, 1):
        ellipse(ctx, sx * 52, -282, 14, 30, sx * -0.2)
        leather(ctx, HAIR, 3.5, 1.0)
        eye(ctx, sx * 21, -298, 15)
        brow(ctx, sx * 22, -316, 16)
        circle(ctx, sx * 52, -268, 9)
        leather(ctx, GOLD, 3)
    path(ctx, (-50, -310), (-44, -356, 44, -356, 50, -310), (20, -338, -20, -338, -50, -310))
    leather(ctx, HAIR, 3.5, 1.0)
    crown(ctx, 0, -338, 40, 84)
    stroke_curve(ctx, (0, -320), (0, -312), (0, -310), (0, -306), 5, RED)
    stroke_curve(ctx, (0, -292), (-5, -278), (-4, -276), (5, -276), 3.2, INK)
    smile(ctx, 0, -262, 15, 0.7 * reach)


def peacock(ctx, t: float = 0.0, flap: float = 0.0, rider: bool = True) -> None:
    """facing right; (0, 0) is the middle of its body"""
    stick(ctx, (0, 30), (-20, 620), 7)
    # train of feathers
    n = 13
    for i in range(n):
        a = math.radians(146 + i * (84 / (n - 1)) + 2.2 * math.sin(t * 7 + i * 0.7))
        length = 300 + 46 * math.sin(math.pi * i / (n - 1))
        ex, ey = -70 + length * math.cos(a), -6 + length * math.sin(a)
        mx, my = -70 + length * 0.55 * math.cos(a + 0.09), -6 + length * 0.55 * math.sin(a + 0.09)
        stroke_curve(ctx, (-70, -6), (mx, my), (mx, my), (ex, ey), 17, INK)
        stroke_curve(ctx, (-70, -6), (mx, my), (mx, my), (ex, ey), 10, GREEN)
        ellipse(ctx, ex, ey, 46, 30, a)
        leather(ctx, TEAL if i % 2 else GREEN, 4.5)
        ellipse(ctx, ex + 7 * math.cos(a), ey + 7 * math.sin(a), 27, 19, a)
        leather(ctx, GOLD, 3)
        ellipse(ctx, ex + 9 * math.cos(a), ey + 9 * math.sin(a), 16, 12, a)
        leather(ctx, BLUE, 2.5, 1.0)
        dots(ctx, [(ex + 11 * math.cos(a), ey + 11 * math.sin(a))], 5.5, INK)
    # legs
    for x in (-6, 36):
        limb(ctx, [(x, 48), (x - 10, 92), (x + 14, 104)], 11, GOLD, pins=False)
    # rider sits behind the wing
    if rider:
        ctx.save()
        ctx.translate(-6, -20)
        ctx.scale(0.66, 0.66)
        kumara(ctx, t, riding=True)
        ctx.restore()
    # body and neck
    ellipse(ctx, 0, 6, 122, 66, -0.08)
    leather(ctx, BLUE)
    for x, y in ((40, 6), (66, 26), (30, 38), (78, -6), (-4, 48)):
        stroke_curve(ctx, (x - 13, y - 6), (x - 8, y + 10), (x + 8, y + 10), (x + 13, y - 6), 3.2, CREAM)
    for w, c in ((56, INK), (46, BLUE)):
        stroke_curve(ctx, (82, -8), (150, -44), (102, -130), (152, -170), w, c)
    dots(ctx, on_curve((86, -6), (150, -44), (102, -130), (146, -160), 8), 4, TEAL)
    circle(ctx, 160, -182, 34)
    leather(ctx, BLUE)
    path(ctx, (188, -190), (232, -176), (188, -164))
    leather(ctx, GOLD, 4)
    eye(ctx, 170, -190, 13)
    for k, (cx, cy) in enumerate(((126, -248), (152, -260), (180, -254))):
        stroke_curve(ctx, (154, -212), (150, -228), (cx, cy + 14), (cx, cy), 4, INK)
        circle(ctx, cx, cy, 9)
        leather(ctx, GOLD if k == 1 else TEAL, 3)
    # wing
    ctx.save()
    ctx.translate(26, -8)
    ctx.rotate(flap)
    path(ctx, (0, -6), (-50, -50, -150, -48, -206, -2), (-168, -2, -166, 18, -148, 22), (-126, 20, -122, 40, -96, 40),
         (-60, 50, -12, 40, 0, -6))
    leather(ctx, TEAL, 5)
    for y, x in ((-2, -168), (14, -132), (28, -90)):
        stroke_curve(ctx, (-14, y * 0.5), (-60, y - 14), (x + 40, y - 10), (x, y), 4, INK)
    dots(ctx, on_curve((-18, -12), (-70, -34), (-130, -30), (-180, -6), 10), 4)
    pin(ctx, -8, 0, 9)
    ctx.restore()


def mouse(ctx, t: float = 0.0) -> None:
    """facing left, towards Vinayaka"""
    ctx.save()
    ctx.scale(-1, 1)
    stick(ctx, (0, -30), (0, 400), 6)
    sway = 14 * math.sin(t * 4)
    for w, c in ((17, INK), (9, rgb("c98d86"))):
        stroke_curve(ctx, (-58, -30), (-128, -14), (-134 + sway, -88), (-88 + sway, -108), w, c)
    for x in (-42, -8, 30):
        ellipse(ctx, x, -6, 17, 9)
        leather(ctx, rgb("c98d86"), 3.5)
    ellipse(ctx, -12, -42, 66, 40)
    leather(ctx, rgb("93806f"))
    path(ctx, (-46, -74), (-12, -90, 12, -84, 26, -72), (20, -30), (-42, -30))
    leather(ctx, RED, 4)
    dots(ctx, [(-32 + i * 12, -40) for i in range(5)], 3.4, GOLD)
    path(ctx, (20, -82), (52, -104, 82, -74, 104, -52), (82, -38, 40, -34, 24, -48))
    leather(ctx, rgb("93806f"))
    circle(ctx, 36, -98, 23)
    leather(ctx, rgb("93806f"), 4.5)
    circle(ctx, 36, -98, 12)
    leather(ctx, PINK, 2.5)
    circle(ctx, 66, -70, 9)
    ctx.set_source_rgb(*INK)
    ctx.fill()
    dots(ctx, [(69, -73)], 3, (1, 1, 1))
    dots(ctx, [(104, -52)], 8, PINK)
    for dy in (-12, 0, 12):
        stroke_curve(ctx, (92, -52), (108, -52 + dy * 0.5), (118, -52 + dy), (130, -52 + dy * 1.4), 2.4, INK)
    ctx.restore()


def mango(ctx, t: float = 0.0, glow: bool = True, scale: float = 1.0) -> None:
    """the divine fruit, centred on (0, 0)"""
    ctx.save()
    ctx.scale(scale, scale)
    if glow:
        r = 150 + 14 * math.sin(t * 4)
        halo = cairo.RadialGradient(0, 0, 20, 0, 0, r)
        halo.add_color_stop_rgba(0, 1, 0.97, 0.7, 0.95)
        halo.add_color_stop_rgba(0.45, 1, 0.86, 0.35, 0.5)
        halo.add_color_stop_rgba(1, 1, 0.8, 0.2, 0)
        ctx.set_source(halo)
        circle(ctx, 0, 0, r)
        ctx.fill()
        for k in range(12):
            a = k * TAU / 12 + t * 0.7
            stroke_curve(ctx, (78 * math.cos(a), 78 * math.sin(a)), (90 * math.cos(a), 90 * math.sin(a)),
                         (100 * math.cos(a), 100 * math.sin(a)), ((112 + 10 * (k % 2)) * math.cos(a), (112 + 10 * (k % 2)) * math.sin(a)),
                         5, rgb("fff6c2"))
    path(ctx, (-4, -50), (38, -62, 66, -20, 54, 16), (44, 52, 14, 66, -8, 58), (-50, 46, -62, 6, -48, -22),
         (-38, -44, -20, -48, -4, -50))
    fill = cairo.LinearGradient(-40, -40, 40, 50)
    fill.add_color_stop_rgb(0, 1.0, 0.86, 0.16)
    fill.add_color_stop_rgb(1, 0.93, 0.42, 0.08)
    ctx.set_source(fill)
    ctx.fill_preserve()
    ctx.set_source_rgb(*INK)
    ctx.set_line_width(5)
    ctx.stroke()
    stroke_curve(ctx, (-4, -50), (-4, -62), (-2, -68), (4, -74), 7, BROWN)
    path(ctx, (2, -66), (22, -96, 56, -90, 66, -74), (46, -58, 18, -56, 2, -66))
    leather(ctx, GREEN, 4)
    stroke_curve(ctx, (-34, -14), (-32, -28), (-22, -36), (-10, -38), 6, (1, 1, 0.9))
    ctx.restore()


# ---------------------------------------------------------------- set pieces
def kailasa(ctx, t: float = 0.0) -> None:
    """snow peaks; (0, 0) is the middle of the base"""
    peaks = [(-330, 250, 330, rgb("8fb0d6")), (320, 230, 300, rgb("8fb0d6")), (0, 340, 470, rgb("a9c4e2"))]
    for x, half, high, colour in peaks:
        path(ctx, (x - half, 0), (x - half * 0.45, -high * 0.6), (x - half * 0.28, -high * 0.55), (x, -high),
             (x + half * 0.3, -high * 0.6), (x + half * 0.5, -high * 0.62), (x + half, 0))
        leather(ctx, colour, 5.5, 0.93)
        path(ctx, (x - half * 0.27, -high * 0.73), (x, -high), (x + half * 0.28, -high * 0.63),
             (x + half * 0.14, -high * 0.68), (x + half * 0.05, -high * 0.6), (x - half * 0.06, -high * 0.71),
             (x - half * 0.16, -high * 0.66))
        leather(ctx, rgb("fbfdff"), 4, 1.0)
        for k in range(3):
            dots(ctx, on_curve((x - half * (0.72 - 0.14 * k), -18 - 46 * k), (x - half * 0.2, -40 - 46 * k),
                               (x + half * 0.2, -40 - 46 * k), (x + half * (0.72 - 0.14 * k), -18 - 46 * k), 13), 4)


def ledge(ctx, width: float = 900.0) -> None:
    """a flat rock to sit on; (0, 0) is the middle of its top"""
    half = width / 2
    path(ctx, (-half, 0), (-half * 0.5, -22, half * 0.5, -22, half, 0), (half * 0.9, 46), (half * 0.55, 66),
         (half * 0.2, 56), (-half * 0.2, 74), (-half * 0.6, 58), (-half * 0.92, 42))
    leather(ctx, rgb("8a5638"), 6)
    stroke_curve(ctx, (-half * 0.94, 8), (-half * 0.4, -8), (half * 0.4, -8), (half * 0.94, 8), 6, rgb("5f3822"))
    dots(ctx, on_curve((-half * 0.84, 28), (-half * 0.3, 40), (half * 0.3, 40), (half * 0.84, 28), 27), 4.2, GOLD)


def cloud(ctx, x, y, s: float = 1.0) -> None:
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    path(ctx, (-120, 20), (-150, -10, -100, -44, -66, -28), (-52, -66, 14, -70, 34, -34), (60, -58, 118, -38, 108, -6),
         (146, -2, 142, 30, 104, 30), (-100, 32))
    leather(ctx, rgb("fff4dd"), 4, 0.85)
    for cx in (-70, -6, 58):
        stroke_curve(ctx, (cx - 26, 10), (cx - 14, -14), (cx + 14, -14), (cx + 20, 4), 4, ORANGE)
    ctx.restore()


def diya(ctx, t: float = 0.0, lit: float = 1.0, phase: float = 0.0) -> None:
    """an oil lamp; (0, 0) is its base"""
    if lit > 0:
        glow = cairo.RadialGradient(0, -70, 4, 0, -70, 150)
        glow.add_color_stop_rgba(0, 1, 0.92, 0.5, 0.75 * lit)
        glow.add_color_stop_rgba(1, 1, 0.75, 0.2, 0)
        ctx.set_source(glow)
        circle(ctx, 0, -70, 150)
        ctx.fill()
        f = lit * (1 + 0.1 * math.sin(t * 11 + phase) + 0.05 * math.sin(t * 23 + phase * 2))
        lean = 5 * math.sin(t * 7 + phase)
        path(ctx, (0, -44), (-26 * f, -60, -10 * f, -86 * f, lean, -44 - 74 * f), (10 * f, -86 * f, 26 * f, -60, 0, -44))
        leather(ctx, rgb("ffab17"), 3, 1.0)
        path(ctx, (0, -48), (-12 * f, -58, -5 * f, -72 * f, lean * 0.6, -48 - 40 * f), (5 * f, -72 * f, 12 * f, -58, 0, -48))
        ctx.set_source_rgb(1, 0.97, 0.75)
        ctx.fill()
    path(ctx, (-58, -42), (58, -42), (46, -8, 24, 2, 0, 2), (-24, 2, -46, -8, -58, -42))
    leather(ctx, rgb("b56a24"), 4.5, 1.0)
    dots(ctx, [(-30 + i * 15, -24) for i in range(5)], 3.6, GOLD)
    ellipse(ctx, 0, 6, 34, 9)
    leather(ctx, rgb("8a4f1c"), 3.5, 1.0)


def torana(ctx, width: float = 1080.0) -> None:
    """mango leaves and marigolds across the top of the screen"""
    stroke_curve(ctx, (0, 66), (width * 0.3, 86), (width * 0.7, 86), (width, 66), 8, BROWN)
    n = 19
    for i in range(n):
        u = (i + 0.5) / n
        x, y = width * u, 66 + 15 * math.sin(math.pi * u)
        ctx.save()
        ctx.translate(x, y)
        ctx.rotate(0.06 * math.sin(i * 2.3))
        path(ctx, (0, 0), (-34, 30, -30, 80, 0, 132), (30, 80, 34, 30, 0, 0))
        leather(ctx, GREEN if i % 2 else rgb("3f8f35"), 4, 1.0)
        stroke_curve(ctx, (0, 6), (0, 40), (0, 76), (0, 112), 3, rgb("bfe08a"))
        ctx.restore()
    for i in range(n + 1):
        u = i / n
        x, y = width * u, 66 + 15 * math.sin(math.pi * u)
        colour = ORANGE if i % 2 else YELLOW
        for k in range(10):
            circle(ctx, x + 21 * math.cos(k * TAU / 10), y + 21 * math.sin(k * TAU / 10), 11)
        leather(ctx, colour, 3, 1.0)
        circle(ctx, x, y, 19)
        leather(ctx, colour, 3, 1.0)
        dots(ctx, on_ellipse(x, y, 9, 9, 7, 0, TAU * 6 / 7), 3, RED)
