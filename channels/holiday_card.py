"""One card for a month's holidays and the leave days worth taking, for people with Saturday and Sunday off.

Source for 2027: Telangana G.O.Rt.No.1743 dated 28-11-2026.
The card is 1080x1920; all words stay clear of the Shorts, Reels and Facebook buttons.
holiday_short.py turns the same card into a video.

  python3 -m channels.holiday_card --out card.png
"""

from __future__ import annotations

import argparse
import calendar
import math

import cairocffi as cairo
import numpy as np
from PIL import Image, ImageDraw

from channels.engine import reels
from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920
YEAR, MONTH = 2027, 1
TITLE = "జనవరి 2027 సెలవులు"
WHO = "శని, ఆది సెలవు ఉన్నవారికి"  # the card is only for a five-day week
# For these offices 1 January is a holiday and 15 January an optional one (owner 2026-12-24); the government list has
# them the other way round. 16 January is a Saturday, so already off.
HOLIDAYS = {1: "న్యూ ఇయర్", 14: "భోగి", 16: "కనుమ", 26: "రిపబ్లిక్ డే"}
OPTIONAL = {15: "సంక్రాంతి"}
LEAVE = {11, 12, 13, 25}  # days worth asking for
BREAKS = ((1, 3), (9, 17), (23, 26))  # days off in a row when those are taken
RED, ORANGE, GREEN, AMBER = (204, 30, 36), (236, 128, 0), (22, 132, 62), (214, 108, 0)
PLANS = (  # what to apply for (label, colour), first day off, last day off, colour of the day count
    ((("లీవ్ లేకుండా", RED),), 1, 3, RED),
    ((("15న ఆప్షనల్", AMBER),), 14, 17, AMBER),
    ((("13న లీవ్", GREEN), ("15న ఆప్షనల్", AMBER)), 13, 17, GREEN),
    ((("11-13 లీవ్", GREEN), ("15న ఆప్షనల్", AMBER)), 9, 17, GREEN),
    ((("25న లీవ్", GREEN),), 23, 26, GREEN),
)
PILLS = {1: (420,), 2: (186, 226)}  # widths of one pill, or of two side by side
WEEKDAYS = ("సోమ", "మంగళ", "బుధ", "గురు", "శుక్ర", "శని", "ఆది")

CREAM, INK, GOLD, WHITE = (255, 248, 230), (58, 24, 20), (255, 212, 64), (255, 255, 255)
LEFT, RIGHT = 134, 946  # inside the button column, and even on both sides
MUGGU = (540, 1716)
BADGE = (420, 76)  # top and height of the "who is this for" pill
CAL_TOP, HEAD, CELL_H = 514, 66, 82
CELL_W = (RIGHT - LEFT - 16) / 7
KEY_Y = 1040
NAMES = (1014, 150)  # top and height of the dark panel that holds the key and the holiday names
ROW_TOP, ROW_H = 1170, 68
KITES = (  # where the still card's kites are: x, y, size, turn, two colours
    (150, 98, 66, -0.35, (250, 190, 30), (224, 50, 60)),
    (932, 100, 66, 0.30, (40, 170, 190), (250, 120, 30)),
    (540, 76, 46, 0.12, (90, 200, 90), (250, 230, 90)),
    (330, 190, 34, -0.2, (236, 70, 150), (110, 90, 220)),
    (742, 214, 30, 0.25, (250, 90, 60), (255, 210, 60)),
    (66, 560, 40, 0.3, (40, 170, 190), (250, 230, 90)),
    (1014, 660, 40, -0.3, (236, 70, 150), (250, 190, 30)),
)


def _c(ctx, colour, alpha: float = 1.0) -> None:
    ctx.set_source_rgba(*(v / 255 for v in colour), alpha)


def _round(ctx, x, y, w, h, r) -> None:
    ctx.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -90), (x + w - r, y + h - r, 0), (x + r, y + h - r, 90), (x + r, y + r, 180)):
        ctx.arc(cx, cy, r, math.radians(a), math.radians(a + 90))
    ctx.close_path()


def cell(day: int) -> tuple[float, float]:
    """centre of a day's box; weeks start on Monday so that a weekend sits together"""
    first = calendar.weekday(YEAR, MONTH, 1)
    row, col = divmod(first + day - 1, 7)
    return LEFT + 8 + col * CELL_W + CELL_W / 2, CAL_TOP + HEAD + row * CELL_H + CELL_H / 2


def sky(ctx) -> None:
    ramp = cairo.LinearGradient(0, 0, 0, H)
    for at, colour in ((0.0, (14, 30, 82)), (0.30, (60, 34, 112)), (0.62, (160, 40, 84)), (0.82, (224, 90, 40)), (1.0, (250, 164, 44))):
        ramp.add_color_stop_rgb(at, *(v / 255 for v in colour))
    ctx.set_source(ramp)
    ctx.paint()


def kite(ctx, x, y, size, turn, first, second, wave: float = 0.0) -> None:
    """one paper kite; `wave` moves its tail"""
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(turn)
    top, side, low = (0, -size), size * 0.78, size * 1.15
    for sx, colour in ((-1, first), (1, second)):
        ctx.move_to(*top)
        ctx.line_to(sx * side, -size * 0.12)
        ctx.line_to(0, low)
        ctx.close_path()
        _c(ctx, colour)
        ctx.fill()
    ctx.set_line_width(max(1.5, size * 0.035))
    _c(ctx, CREAM, 0.9)
    ctx.move_to(*top)
    ctx.line_to(0, low)
    ctx.move_to(-side, -size * 0.12)
    ctx.curve_to(-side * 0.4, -size * 0.55, side * 0.4, -size * 0.55, side, -size * 0.12)
    ctx.stroke()
    swing = math.cos(wave)
    ctx.move_to(0, low)
    ctx.curve_to(size * 0.5 * swing, low + size * 0.5, -size * 0.5 * swing, low + size * 0.9,
                 size * (0.1 + 0.25 * math.sin(wave)), low + size * 1.5)
    ctx.stroke()
    for i, t in enumerate((0.35, 0.7, 1.0)):
        bx, by = size * ((0.22, -0.16, 0.1)[i] * swing + 0.25 * t * t * math.sin(wave)), low + size * 1.5 * t
        for sx in (-1, 1):
            ctx.move_to(bx, by)
            ctx.line_to(bx + sx * size * 0.17, by - size * 0.09)
            ctx.line_to(bx + sx * size * 0.17, by + size * 0.09)
            ctx.close_path()
        _c(ctx, second if i % 2 else first)
        ctx.fill()
    ctx.restore()


def rangoli(ctx, x, y, size, turn: float = 0.0) -> None:
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(turn)
    for radius, count, colour in ((size, 16, (255, 196, 40)), (size * 0.72, 12, (222, 44, 96)), (size * 0.45, 8, (40, 160, 96))):
        for i in range(count):
            ctx.save()
            ctx.rotate(math.tau * i / count)
            ctx.move_to(0, 0)
            ctx.curve_to(radius * 0.35, -radius * 0.24, radius * 0.85, -radius * 0.17, radius, 0)
            ctx.curve_to(radius * 0.85, radius * 0.17, radius * 0.35, radius * 0.24, 0, 0)
            _c(ctx, colour)
            ctx.fill_preserve()
            _c(ctx, CREAM)
            ctx.set_line_width(3)
            ctx.stroke()
            ctx.restore()
    ctx.arc(0, 0, size * 0.14, 0, math.tau)
    _c(ctx, CREAM)
    ctx.fill()
    for i in range(32):
        a = math.tau * i / 32
        ctx.arc(math.cos(a) * size * 1.14, math.sin(a) * size * 1.14, 6, 0, math.tau)
        _c(ctx, CREAM)
        ctx.fill()
    ctx.restore()


def sugarcane(ctx) -> None:
    for x, lean in ((46, 0.06), (104, -0.02), (976, 0.02), (1034, -0.06)):
        ctx.save()
        ctx.translate(x, H)
        ctx.rotate(lean)
        for i in range(6):
            _round(ctx, -15, -(i + 1) * 74, 30, 70, 9)
            _c(ctx, (112, 150, 44) if i % 2 else (132, 168, 52))
            ctx.fill()
        for sx in (-1, 1):
            ctx.move_to(0, -444)
            ctx.curve_to(sx * 20, -520, sx * 70, -545, sx * 105, -520)
            ctx.curve_to(sx * 60, -525, sx * 28, -490, 4, -440)
            _c(ctx, (86, 140, 46))
            ctx.fill()
        ctx.restore()


def panels(ctx) -> None:
    """every box behind the words: the pill, the calendar, the key, the names and the plans"""
    _round(ctx, 540 - 400, BADGE[0], 800, BADGE[1], BADGE[1] / 2)
    _c(ctx, GOLD)
    ctx.fill()

    height = HEAD + 5 * CELL_H + 14
    for dy, alpha in ((12, 0.25), (6, 0.25)):
        _round(ctx, LEFT, CAL_TOP + dy, RIGHT - LEFT, height, 30)
        _c(ctx, (0, 0, 0), alpha)
        ctx.fill()
    _round(ctx, LEFT, CAL_TOP, RIGHT - LEFT, height, 30)
    _c(ctx, CREAM)
    ctx.fill()
    ctx.save()
    _round(ctx, LEFT, CAL_TOP, RIGHT - LEFT, height, 30)
    ctx.clip()
    ctx.rectangle(LEFT, CAL_TOP, RIGHT - LEFT, HEAD - 6)
    _c(ctx, (122, 20, 40))
    ctx.fill()
    ctx.rectangle(LEFT + 8 + 5 * CELL_W, CAL_TOP + HEAD - 6, 2 * CELL_W, height)  # Saturday and Sunday
    _c(ctx, (255, 224, 150), 0.55)
    ctx.fill()
    ctx.restore()

    for a, b in BREAKS:  # one green band over days off in a row
        day = a
        while day <= b:
            row_end = day
            while row_end < b and cell(row_end + 1)[1] == cell(day)[1]:
                row_end += 1
            (x0, y), (x1, _) = cell(day), cell(row_end)
            _round(ctx, x0 - CELL_W / 2 + 4, y - 39, x1 - x0 + CELL_W - 8, 78, 26)
            _c(ctx, (150, 222, 150), 0.55)
            ctx.fill_preserve()
            _c(ctx, GREEN)
            ctx.set_line_width(3)
            ctx.stroke()
            day = row_end + 1

    for day in range(1, calendar.monthrange(YEAR, MONTH)[1] + 1):
        x, y = cell(day)
        if day in HOLIDAYS or day in LEAVE:
            ctx.arc(x, y, 35, 0, math.tau)
            _c(ctx, RED if day in HOLIDAYS else GREEN)
            ctx.fill()
        elif day in OPTIONAL:
            ctx.arc(x, y, 33, 0, math.tau)
            _c(ctx, ORANGE)
            ctx.set_line_width(7)
            ctx.stroke()

    _round(ctx, LEFT, NAMES[0], RIGHT - LEFT, NAMES[1], 22)
    _c(ctx, (24, 8, 40), 0.72)
    ctx.fill()
    for x, colour, ring in ((196, RED, False), (422, ORANGE, True), (702, GREEN, False)):
        ctx.arc(x, KEY_Y - 1, 13 if ring else 15, 0, math.tau)
        _c(ctx, (255, 176, 40) if ring else colour)
        if ring:
            ctx.set_line_width(6)
            ctx.stroke()
        else:
            ctx.fill()
    for i, (pills, _a, _b, _colour) in enumerate(PLANS):
        y = ROW_TOP + i * ROW_H
        _round(ctx, LEFT, y, RIGHT - LEFT, ROW_H - 8, 22)
        _c(ctx, CREAM)
        ctx.fill()
        x = LEFT + 8
        for (_label, colour), width in zip(pills, PILLS[len(pills)], strict=True):
            _round(ctx, x, y + 5, width, ROW_H - 18, 16)
            _c(ctx, colour)
            ctx.fill()
            x += width + 8


def image(surface) -> Image.Image:
    """a cairo surface as a PIL RGBA picture (straight alpha)"""
    surface.flush()
    data = np.frombuffer(surface.get_data(), np.uint8).reshape(H, W, 4)
    alpha = data[:, :, 3:4].astype(np.uint32)
    rgb = (data[:, :, 2::-1].astype(np.uint32) * 255 + alpha // 2) // np.maximum(alpha, 1)
    return Image.fromarray(np.dstack([np.minimum(rgb, 255), alpha]).astype(np.uint8), "RGBA")


def words() -> Image.Image:
    layer = Image.new("RGBA", (W, H))
    draw = ImageDraw.Draw(layer)

    def text(x, y, s, size, fill, weight=800, anchor="mm", limit=None, shadow=0):
        while limit and size > 20 and font(size, weight).getlength(s) > limit:
            size -= 1
        if shadow:  # embossed: a dark edge below, a light one above
            draw.text((x + shadow, y + shadow), s, font=font(size, weight), fill=(20, 4, 30, 235), anchor=anchor)
            draw.text((x - 1.5, y - 1.5), s, font=font(size, weight), fill=(255, 246, 200, 255), anchor=anchor)
        draw.text((x, y), s, font=font(size, weight), fill=(*fill, 255), anchor=anchor)

    text(540, 344, TITLE, 128, GOLD, 900, limit=940, shadow=7)
    text(540, BADGE[0] + BADGE[1] / 2, WHO, 54, INK, 900, limit=750)
    for col, name in enumerate(WEEKDAYS):
        text(LEFT + 8 + col * CELL_W + CELL_W / 2, CAL_TOP + 30, name, 36, CREAM, 800)
    for day in range(1, calendar.monthrange(YEAR, MONTH)[1] + 1):
        x, y = cell(day)
        filled = day in HOLIDAYS or day in LEAVE
        weekend = calendar.weekday(YEAR, MONTH, day) >= 5
        text(x, y + 1, str(day), 49, WHITE if filled else (RED if weekend else INK), 900 if filled or day in OPTIONAL else 700)

    for x, label in ((222, "సెలవు"), (448, "ఆప్షనల్"), (728, "లీవ్")):
        text(x, KEY_Y, label, 40, WHITE, anchor="lm", shadow=2)
    names = [f"{d} {n}" for d, n in HOLIDAYS.items()]
    text(540, 1089, "   ".join(names[:3]), 46, GOLD, 900, limit=790)
    last, optional = "   ".join(names[3:]), "ఆప్షనల్: " + ", ".join(f"{d} {n}" for d, n in OPTIONAL.items())
    gap, wide = 56, font(46, 900).getlength
    x = 540 - (wide(last) + gap + wide(optional)) / 2
    text(x, 1134, last, 46, GOLD, 900, anchor="lm")
    text(x + wide(last) + gap, 1134, optional, 46, (255, 172, 60), 900, anchor="lm")

    for i, (pills, a, b, colour) in enumerate(PLANS):
        y = ROW_TOP + i * ROW_H + (ROW_H - 8) / 2
        x = LEFT + 8
        for (label, _fill), width in zip(pills, PILLS[len(pills)], strict=True):
            text(x + width / 2, y, label, 38, WHITE, 900, limit=width - 14)
            x += width + 8
        text(LEFT + 448, y, f"{a} - {b}", 43, INK, 800, anchor="lm", limit=180)
        text(RIGHT - 22, y, f"{b - a + 1} రోజులు", 47, colour, 900, anchor="rm", limit=200)
    problems = reels.covered(layer)
    if problems:
        raise SystemExit(f"words would be covered: {problems}")
    return layer


def card() -> Image.Image:
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surface)
    sky(ctx)
    for x, y, size, turn, first, second in KITES:
        kite(ctx, x, y, size, turn, first, second)
    sugarcane(ctx)
    rangoli(ctx, *MUGGU, 152)
    panels(ctx)
    base = image(surface)
    base.alpha_composite(words())
    return base.convert("RGB")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    card().save(args.out)
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
