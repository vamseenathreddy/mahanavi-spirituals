"""Space backgrounds for the daily films: a star field, the muhurta clock dial and the twelve rashi star figures (all flat OpenCV drawing)."""
from __future__ import annotations

import functools
import math

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920
INK = (40, 10, 20)


@functools.lru_cache(maxsize=None)
def base(tint: int = 0) -> np.ndarray:
    """deep space: gradient, two soft nebula clouds, far stars and a ringed planet low in one corner (BGR)"""
    rng = np.random.default_rng(21 + tint)
    y = np.linspace(0, 1, H // 4, dtype=np.float32)[:, None, None]
    img = np.array([38, 12, 10], np.float32) * (1 - y) + np.array([60, 14, 30], np.float32) * y
    img = np.repeat(img, W // 4, axis=1)
    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32)
    clouds = (((40, 190), (130, 40, 120)), ((230, 340), (140, 80, 20)), ((220, 80), (70, 30, 90)))
    for (cx, cy), colour in clouds:
        for _ in range(14):
            px, py, r = cx + rng.normal(0, 45), cy + rng.normal(0, 45), rng.uniform(25, 75)
            fall = np.exp(-(((xx - px) ** 2 + (yy - py) ** 2) / (r * r)))
            img += fall[..., None] * np.array(colour, np.float32) * 0.09
    out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_CUBIC)
    for _ in range(900):
        p = (int(rng.integers(0, W)), int(rng.integers(0, H)))
        v = int(rng.integers(90, 230))
        cv2.circle(out, p, 1 if rng.random() < 0.9 else 2, (v, v, v), -1, cv2.LINE_AA)
    planet(out, 950, 1800, 190)
    return out


def planet(img: np.ndarray, cx: int, cy: int, r: int) -> None:
    x0, x1, y0, y1 = max(0, cx - r), min(W, cx + r), max(0, cy - r), min(H, cy + r)
    gx = (np.arange(x0, x1, dtype=np.float32) - cx) / r
    gy = (np.arange(y0, y1, dtype=np.float32) - cy) / r
    d2 = gx[None, :] ** 2 + gy[:, None] ** 2
    light = np.clip(1.05 - np.hypot(gx[None, :] + 0.45, gy[:, None] + 0.5) * 0.7, 0.12, 1.0)
    bands = 1 + 0.12 * np.sin((gy[:, None] * 2 + gx[None, :]) * 6)
    body = np.clip((light * bands)[..., None] * np.array([90, 140, 230], np.float32), 0, 255)
    a = np.clip((1 - d2) * r / 2, 0, 1)[..., None]
    img[y0:y1, x0:x1] = (img[y0:y1, x0:x1] * (1 - a) + body * a).astype(np.uint8)
    cv2.ellipse(img, (cx, cy), (int(r * 1.6), int(r * 0.34)), -18, -8, 188, (140, 200, 235), 7, cv2.LINE_AA)


def glow(image: np.ndarray, x: int, y: int, r: int, colour, strength: float) -> None:
    x0, x1, y0, y1 = max(0, x - r), min(W, x + r), max(0, y - r), min(H, y + r)
    if x1 <= x0 or y1 <= y0:
        return
    gx = (np.arange(x0, x1, dtype=np.float32) - x) / r
    gy = (np.arange(y0, y1, dtype=np.float32) - y) / r
    fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
    image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], (fall[..., None] * np.array(colour, np.float32) * strength).astype(np.uint8))


def sky(t: float, tint: int = 0) -> np.ndarray:
    """the background at second t: a slow drift, twinkling stars and now and then a shooting star"""
    z = 1.03 + 0.03 * math.sin(t * 0.12)
    image = cv2.warpAffine(base(tint), np.float32([[z, 0, 540 * (1 - z)], [0, z, 960 * (1 - z)]]), (W, H),
                           borderMode=cv2.BORDER_REPLICATE)
    rng = np.random.default_rng(5)
    for i in range(34):
        x, y = int(rng.uniform(20, W - 20)), int(rng.uniform(20, H - 20))
        a = 0.5 + 0.5 * math.sin(t * 2.4 + i * 1.7)
        glow(image, x, y, int(7 + 10 * a), (255, 235, 210), 0.3 + 0.6 * a)
    u = (t % 7.0) / 0.9
    if u < 1:
        x, y = 1000 - 620 * u, 60 + 300 * u
        for i in range(10):
            cv2.line(image, (int(x + i * 16), int(y - i * 8)), (int(x + (i + 1) * 16), int(y - (i + 1) * 8)),
                     (255 - i * 18, 250 - i * 20, 235 - i * 20), max(1, 4 - i // 3), cv2.LINE_AA)
    return image


# ---------------------------------------------------------------- muhurtas: a 24-hour clock the sun goes round, only forward
CX, CY, R = 540, 1190, 300
GOOD, BAD = (70, 205, 60), (60, 60, 235)


def minutes(text: str) -> int:
    h, m = text.split(":")
    return int(h) * 60 + int(m)


def angle(m: float) -> float:
    """degrees for cv2.ellipse: 0 at three o'clock, clockwise; one turn is 24 hours, with noon at the top, so the sun
    rises on the left at 6 and sets on the right at 18"""
    return m / 1440 * 360 + 90


def part_of_day(m: int) -> str:
    h = (m // 60) % 24
    return "ఉదయం" if 4 <= h < 12 else "మధ్యాహ్నం" if 12 <= h < 16 else "సాయంత్రం" if 16 <= h < 19 else "రాత్రి"


def at(m: float, r: float) -> tuple[int, int]:
    a = math.radians(angle(m))
    return int(round(CX + r * math.cos(a))), int(round(CY + r * math.sin(a)))


@functools.lru_cache(maxsize=None)
def face() -> np.ndarray:
    """the dial (premultiplied BGRA): dark glass with a lighter day half, gold rim, 24 hours"""
    s = 2
    size = (R + 40) * 2
    img = Image.new("RGBA", (size * s, size * s))
    d = ImageDraw.Draw(img)
    c = size * s // 2

    def box(r):
        return [c - r * s, c - r * s, c + r * s, c + r * s]

    d.ellipse(box(R + 34), fill=(30, 14, 56, 225), outline=(255, 206, 84, 255), width=7 * s)
    day = Image.new("RGBA", img.size)
    ImageDraw.Draw(day).pieslice(box(R + 27), 180, 360, fill=(120, 160, 255, 52))  # 6 to 18
    img.alpha_composite(day)
    d = ImageDraw.Draw(img)
    d.ellipse(box(R - 34), outline=(255, 206, 84, 120), width=2 * s)
    for i in range(96):  # every quarter hour, longer on the hour
        a = math.radians(angle(i * 15))
        r0, r1 = R + 10 if i % 4 == 0 else R + 18, R + 27
        d.line([c + r0 * s * math.cos(a), c + r0 * s * math.sin(a), c + r1 * s * math.cos(a), c + r1 * s * math.sin(a)],
               fill=(255, 225, 150, 255), width=(4 if i % 4 == 0 else 2) * s)
    for h in range(1, 25):
        a = math.radians(angle(h * 60))
        big = h % 6 == 0
        d.text((c + (R - 64) * s * math.cos(a), c + (R - 64) * s * math.sin(a)), str(h),
               font=font((50 if big else 36) * s, 800), fill=(255, 226, 120, 255) if big else (255, 255, 255, 255), anchor="mm")
    rgba = np.asarray(img.resize((size, size), Image.LANCZOS)).astype(np.float32)
    rgba[..., :3] *= rgba[..., 3:] / 255
    return rgba[..., [2, 1, 0, 3]].round().astype(np.uint8)


@functools.lru_cache(maxsize=64)
def digits(text: str, size: int) -> np.ndarray:
    f = font(size, 800)
    wide, tall = int(f.getlength(text)) + 24, int(size * 1.5)
    img = Image.new("RGBA", (wide, tall))
    ImageDraw.Draw(img).text((wide / 2, tall / 2), text, font=f, fill=(255, 226, 120, 255), anchor="mm", stroke_width=5,
                             stroke_fill=(20, 10, 40, 255))
    rgba = np.asarray(img).astype(np.float32)
    rgba[..., :3] *= rgba[..., 3:] / 255
    return rgba[..., [2, 1, 0, 3]].round().astype(np.uint8)


def dial(image: np.ndarray, stamp, t: float, now: float, current, past) -> None:
    """now: minute of the day under the sun. current: (from, to, good) or None. past: earlier periods, shown thin"""
    glow(image, CX, CY, R + 90, (150, 70, 120), 0.6)
    stamp(image, face(), CX, CY, 1.0)
    for a, b, good in past:
        cv2.ellipse(image, (CX, CY), (R - 24, R - 24), 0, angle(a), angle(b), GOOD if good else BAD, 9, cv2.LINE_AA)
    if current:
        a, b, good = current
        colour = GOOD if good else BAD
        cv2.ellipse(image, (CX, CY), (R - 4, R - 4), 0, angle(a), angle(b), (255, 255, 255), 44, cv2.LINE_AA)
        cv2.ellipse(image, (CX, CY), (R - 4, R - 4), 0, angle(a), angle(b), colour, 32, cv2.LINE_AA)
    hx, hy = at(now, R - 112)
    cv2.line(image, (CX, CY), (hx, hy), (90, 210, 255), 12, cv2.LINE_AA)
    cv2.circle(image, (CX, CY), 18, (90, 210, 255), -1, cv2.LINE_AA)
    x, y = at(now, R - 4)
    glow(image, x, y, 130, (60, 190, 255), 0.9)
    for i in range(16):
        a = i * math.tau / 16 + t * 0.6
        out = 50 if i % 2 else 62
        cv2.line(image, (int(x + 34 * math.cos(a)), int(y + 34 * math.sin(a))),
                 (int(x + out * math.cos(a)), int(y + out * math.sin(a))), (40, 180, 255), 6, cv2.LINE_AA)
    cv2.circle(image, (x, y), 30, (40, 170, 255), -1, cv2.LINE_AA)
    cv2.circle(image, (x, y), 21, (130, 235, 255), -1, cv2.LINE_AA)
    m = int(round(now)) % 1440
    stamp(image, digits(f"{m // 60:02d}:{m % 60:02d}", 80), CX, CY + 80, 1.0)
    stamp(image, digits(part_of_day(m), 46), CX, CY + 152, 1.0)


# ---------------------------------------------------------------- rashi phalalu: each sign's stars, changing into the next
FIGURES = (  # schematic star figures in a unit box: points, lines
    (((0.05, 0.35), (0.45, 0.25), (0.78, 0.42), (0.92, 0.70)), ((0, 1), (1, 2), (2, 3))),                                 # mesha
    (((0.02, 0.10), (0.30, 0.38), (0.48, 0.55), (0.62, 0.62), (0.52, 0.72), (0.38, 0.62), (0.80, 0.80), (0.20, 0.02),
      (0.98, 0.95)), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (3, 6), (6, 8))),                                   # vrishabha
    (((0.20, 0.05), (0.62, 0.02), (0.24, 0.35), (0.68, 0.30), (0.18, 0.68), (0.74, 0.62), (0.05, 0.95), (0.42, 0.85),
      (0.90, 0.92)), ((0, 1), (0, 2), (2, 4), (4, 6), (4, 7), (1, 3), (3, 5), (5, 8), (2, 3))),                           # mithuna
    (((0.48, 0.02), (0.50, 0.40), (0.52, 0.55), (0.12, 0.90), (0.90, 0.82)), ((0, 1), (1, 2), (2, 3), (2, 4))),           # karka
    (((0.78, 0.05), (0.62, 0.12), (0.62, 0.35), (0.76, 0.48), (0.80, 0.70), (0.30, 0.62), (0.02, 0.85), (0.28, 0.40)),
     ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 2))),                                                   # simha
    (((0.02, 0.45), (0.25, 0.52), (0.45, 0.45), (0.62, 0.55), (0.95, 0.40), (0.55, 0.20), (0.70, 0.02), (0.50, 0.75),
      (0.62, 0.98)), ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (3, 7), (7, 8))),                                   # kanya
    (((0.50, 0.02), (0.14, 0.34), (0.86, 0.30), (0.10, 0.70), (0.22, 0.95), (0.80, 0.72), (0.66, 0.96)),
     ((0, 1), (0, 2), (1, 2), (1, 3), (3, 4), (2, 5), (5, 6))),                                                           # tula
    (((0.95, 0.12), (0.88, 0.02), (0.80, 0.24), (0.62, 0.30), (0.50, 0.46), (0.42, 0.72), (0.30, 0.90), (0.10, 0.92),
      (0.02, 0.74), (0.14, 0.62)), ((1, 0), (0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9))),             # vrischika
    (((0.10, 0.60), (0.32, 0.48), (0.30, 0.78), (0.52, 0.42), (0.55, 0.74), (0.72, 0.55), (0.95, 0.66), (0.50, 0.14),
      (0.78, 0.05)), ((0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (3, 5), (4, 5), (5, 6), (3, 7), (7, 8))),                   # dhanu
    (((0.02, 0.20), (0.22, 0.26), (0.55, 0.34), (0.96, 0.14), (0.82, 0.48), (0.62, 0.86), (0.48, 0.92), (0.24, 0.55)),
     ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 0))),                                                   # makara
    (((0.02, 0.40), (0.22, 0.20), (0.40, 0.26), (0.52, 0.10), (0.66, 0.30), (0.56, 0.55), (0.78, 0.62), (0.70, 0.90),
      (0.96, 0.80)), ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5), (5, 6), (6, 7), (6, 8))),                                   # kumbha
    (((0.06, 0.06), (0.16, 0.28), (0.30, 0.55), (0.46, 0.92), (0.62, 0.74), (0.78, 0.60), (0.92, 0.52), (0.98, 0.36),
      (0.84, 0.34), (0.00, 0.20)), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 6), (0, 9), (9, 1))),  # meena
)
N = max(len(p) for p, _ in FIGURES)


def stars_of(i: int) -> np.ndarray:
    pts, _ = FIGURES[i]
    return np.array([pts[j % len(pts)] for j in range(N)], np.float32)


@functools.lru_cache(maxsize=None)
def symbol(i: int) -> np.ndarray:
    size = 420
    img = Image.new("RGBA", (size, size))
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 380)
    ImageDraw.Draw(img).text((size / 2, size / 2), chr(0x2648 + i), font=f, fill=(255, 214, 110, 70), anchor="mm")
    rgba = np.asarray(img).astype(np.float32)
    rgba[..., :3] *= rgba[..., 3:] / 255
    return rgba[..., [2, 1, 0, 3]].round().astype(np.uint8)


def constellation(image: np.ndarray, stamp, t: float, was: int, now: int, x: float, box=(260, 1045, 560, 300)) -> None:
    """the figure of rashi `was` changing into `now` (x runs 0..1): the stars travel, the old lines fade, the new ones draw"""
    x0, y0, w, h = box
    e = x * x * (3 - 2 * x)
    pts = stars_of(was) * (1 - e) + stars_of(now) * e
    pts = pts * (w, h) + (x0, y0)
    pts += np.stack([np.sin(t * 1.3 + np.arange(N)) * 3, np.cos(t * 1.1 + np.arange(N) * 2) * 3], axis=1)
    stamp(image, symbol(now), int(x0 + w / 2), int(y0 + h / 2), 0.6 + 0.4 * e)
    lines = np.zeros_like(image)
    for figure, strength in ((was, max(0.0, 1 - x * 2.5)), (now, max(0.0, x * 2 - 1) if was != now else 1.0)):
        for a, b in FIGURES[figure][1]:
            if strength > 0.01:
                cv2.line(lines, tuple(int(v) for v in pts[a]), tuple(int(v) for v in pts[b]),
                         tuple(int(c * strength) for c in (255, 205, 150)), 4, cv2.LINE_AA)
    cv2.add(image, lines, dst=image)
    for i, (px, py) in enumerate(pts):
        a = 0.75 + 0.25 * math.sin(t * 3 + i * 2.1)
        glow(image, int(px), int(py), 46, (120, 200, 255), a)
        cv2.circle(image, (int(px), int(py)), 8, (235, 250, 255), -1, cv2.LINE_AA)
