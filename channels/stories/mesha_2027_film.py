"""A voiced 2027 rashi Short, Mesha sample (2026-12-24). Draws the film; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.mesha_2027_film --audio voice.wav --cues cues.json --out film.mp4
    ... --ask subscribe                  (YouTube; the default asks to follow, for Instagram and Facebook)
    ... --stills DIR --at 1,8,15        (frames to look at instead of a video)

cues.json holds "total", the second each scene starts ("starts") and the second each phrase is spoken.
The gods are the channel's own pictures (assets/images/deities); everything else is drawn here.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import re
import subprocess
import tempfile
import wave
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from channels.engine import reels
from mahanavi.video.rashi_2027_table import font
from mahanavi.video.rashi_business_anim import SR, _mix

ROOT = Path(__file__).resolve().parents[2]
W, H, FPS = 1080, 1920, 30
IMG = ROOT / "assets" / "images" / "deities"
BGM = ROOT / "assets" / "music" / "alert_bgm.mp3"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

GOLD = ((255, 244, 196), (240, 166, 26))
CREAM = ((255, 252, 244), (248, 224, 186))
AMBER = ((255, 222, 164), (246, 116, 40))
MONTHS = ["జనవరి", "ఫిబ్రవరి", "మార్చి", "ఏప్రిల్", "మే", "జూన్", "జూలై", "ఆగస్టు", "సెప్టెంబర్", "అక్టోబర్", "నవంబర్", "డిసెంబర్"]


def clamp(x: float) -> float:
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def ease(p: float) -> float:
    return 1 - (1 - clamp(p)) ** 3


def pop(t: float, at: float, dur: float = 0.42) -> tuple[float, float]:
    """(scale, opacity) of something that springs in at `at`"""
    p = clamp((t - at) / dur)
    if p <= 0:
        return 0.0, 0.0
    back = 1 + 2.70158 * (p - 1) ** 3 + 1.70158 * (p - 1) ** 2
    return 0.62 + 0.38 * back, clamp(p * 2.5)


def bump(t: float, at: float, dur: float = 0.5) -> float:
    p = (t - at) / dur
    return math.sin(math.pi * p) if 0 < p < 1 else 0.0


# ---------------------------------------------------------------- sprites

class Sprite:
    """premultiplied pixels ready to lay on a frame; words=True ones are checked against the safe areas"""

    def __init__(self, rgb: np.ndarray, alpha: np.ndarray, words: bool = False):
        self.rgb, self.a, self.words = np.ascontiguousarray(rgb), np.ascontiguousarray(alpha), words
        ys, xs = np.nonzero(self.a >= reels.SOLID)
        self.ink = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())) if len(ys) else (0, 0, 0, 0)

    @classmethod
    def pil(cls, im: Image.Image, words: bool = False) -> Sprite:
        a = np.asarray(im.convert("RGBA"))
        al = a[..., 3]
        return cls(cv2.multiply(np.ascontiguousarray(a[..., :3]), cv2.merge([al, al, al]), scale=1 / 255), al.copy(), words)

    @classmethod
    def of(cls, surface) -> Sprite:
        surface.flush()
        h, w, stride = surface.get_height(), surface.get_width(), surface.get_stride()
        a = np.frombuffer(surface.get_data(), np.uint8).reshape(h, stride // 4, 4)[:, :w]
        return cls(a[..., 2::-1].copy(), a[..., 3].copy())


class Frame:
    def __init__(self, base: np.ndarray):
        self.img = base.copy()
        self.boxes: list[tuple[float, float, float, float]] = []

    def put(self, s: Sprite, cx: float, cy: float, scale: float = 1.0, opacity: float = 1.0) -> None:
        if opacity <= 0.01 or scale <= 0.05:
            return
        rgb, al = s.rgb, s.a
        if abs(scale - 1) > 0.003:
            size = (max(1, round(al.shape[1] * scale)), max(1, round(al.shape[0] * scale)))
            rgb = cv2.resize(rgb, size, interpolation=cv2.INTER_LINEAR)
            al = cv2.resize(al, size, interpolation=cv2.INTER_LINEAR)
        h, w = al.shape
        x0, y0 = round(cx - w / 2), round(cy - h / 2)
        if s.words and opacity > 0.6:
            ix0, iy0, ix1, iy1 = s.ink
            self.boxes.append((x0 + ix0 * scale, y0 + iy0 * scale, x0 + ix1 * scale, y0 + iy1 * scale))
        ax, ay, bx, by = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
        if bx <= ax or by <= ay:
            return
        rgb = rgb[ay - y0: by - y0, ax - x0: bx - x0]
        al = al[ay - y0: by - y0, ax - x0: bx - x0]
        if opacity < 0.995:
            rgb = cv2.convertScaleAbs(rgb, alpha=opacity)
            al = cv2.convertScaleAbs(al, alpha=opacity)
        roi = self.img[ay:by, ax:bx]
        inv = cv2.cvtColor(255 - al, cv2.COLOR_GRAY2BGR)
        roi[:] = cv2.add(cv2.multiply(roi, inv, scale=1 / 255), rgb)

    def left(self, s: Sprite, x: float, cy: float, opacity: float = 1.0) -> None:
        """lay words so that their first letter starts at x"""
        self.put(s, x - s.ink[0] + s.a.shape[1] / 2, cy, 1.0, opacity)


# ---------------------------------------------------------------- words

def words(text: str, size: int, colours=GOLD, maxw: float = 900, edge=(78, 24, 0)) -> Sprite:
    """embossed lettering: soft shadow, dark rim, a light top edge and a two-tone fill"""
    while size > 24 and font(size, 900).getlength(text) > maxw:
        size -= 2
    f = font(size, 900)
    left, top, right, bottom = f.getbbox(text)
    px = max(2, size // 32)
    pad = px * 3 + 14
    w, h = right - left + 2 * pad, bottom - top + 2 * pad
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((pad - left, pad - top), text, font=f, fill=255)
    m = np.asarray(mask)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))

    def layer(rgb, a):
        im = Image.new("RGBA", (w, h), (*rgb, 0))
        im.putalpha(Image.fromarray(a))
        out.alpha_composite(im)

    grown = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * px + 1, 2 * px + 1)))
    soft = cv2.GaussianBlur(np.roll(grown, px * 2 + 2, axis=0), (0, 0), px + 1.5)
    layer((0, 0, 0), (soft * 0.8).astype(np.uint8))
    layer(edge, grown)
    layer((255, 255, 240), np.roll(np.roll(m, -2, axis=0), -1, axis=1))
    a, b = np.array(colours[0], float), np.array(colours[1], float)
    grad = np.clip((np.arange(h) - pad) / max(1, h - 2 * pad), 0, 1)[:, None, None]
    fill = Image.fromarray(np.repeat((a + (b - a) * grad).astype(np.uint8), w, axis=1), "RGB").convert("RGBA")
    fill.putalpha(mask)
    out.alpha_composite(fill)
    return Sprite.pil(out, words=True)


def plain(text: str, size: int, colour, maxw: float) -> Sprite:
    while size > 20 and font(size, 900).getlength(text) > maxw:
        size -= 1
    f = font(size, 900)
    left, top, right, bottom = f.getbbox(text)
    im = Image.new("RGBA", (right - left + 8, bottom - top + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - left, 4 - top), text, font=f, fill=(*colour, 255))
    return Sprite.pil(im, words=True)


# ---------------------------------------------------------------- shapes

def canvas(w: int, h: int):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    return s, cairo.Context(s)


def rounded(c, x, y, w, h, r) -> None:
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    c.close_path()


def gilt(h: float):
    g = cairo.LinearGradient(0, 0, 0, h)
    g.add_color_stop_rgb(0, 1.0, 0.93, 0.62)
    g.add_color_stop_rgb(0.5, 0.84, 0.58, 0.14)
    g.add_color_stop_rgb(1, 1.0, 0.85, 0.46)
    return g


def panel(w: int, h: int, fill=(0.13, 0.03, 0.06, 0.88), r: int = 34, line: float = 5) -> Sprite:
    s, c = canvas(w + 24, h + 24)
    rounded(c, 12, 18, w, h, r)
    c.set_source_rgba(0, 0, 0, 0.40)
    c.fill()
    rounded(c, 12, 12, w, h, r)
    c.set_source_rgba(*fill)
    c.fill_preserve()
    c.set_source(gilt(h + 24))
    c.set_line_width(line)
    c.stroke()
    rounded(c, 22, 22, w - 20, h - 20, max(4, r - 9))
    c.set_source_rgba(1, 0.86, 0.46, 0.35)
    c.set_line_width(1.6)
    c.stroke()
    return Sprite.of(s)


def border(w: int, h: int, r: int = 30) -> Sprite:
    s, c = canvas(w + 40, h + 40)
    for i in range(16, 0, -2):
        rounded(c, 20 - i, 20 - i, w + 2 * i, h + 2 * i, r + i)
        c.set_source_rgba(1, 0.68, 0.18, 0.045)
        c.set_line_width(3)
        c.stroke()
    rounded(c, 20, 20, w, h, r)
    c.set_source(gilt(h + 40))
    c.set_line_width(9)
    c.stroke()
    rounded(c, 30, 30, w - 20, h - 20, r - 8)
    c.set_source_rgba(1, 0.9, 0.6, 0.55)
    c.set_line_width(2)
    c.stroke()
    return Sprite.of(s)


class Picture:
    """a god picture in a gold frame that moves slowly closer"""

    def __init__(self, name: str, w: int, h: int, crop, zoom: float = 1.10, r: int = 30):
        im = Image.open(IMG / f"{name}.jpg").convert("RGB").crop(crop)
        scale = max(w / im.width, h / im.height) * zoom
        big = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        self.big = np.ascontiguousarray(np.asarray(big.filter(ImageFilter.UnsharpMask(2, 55, 2))))
        self.w, self.h, self.zoom = w, h, zoom
        s, c = canvas(w, h)
        rounded(c, 0, 0, w, h, r)
        c.set_source_rgba(1, 1, 1, 1)
        c.fill()
        self.mask = Sprite.of(s).a
        self.mask3 = cv2.cvtColor(self.mask, cv2.COLOR_GRAY2BGR)
        self.frame = border(w, h, r)

    def put(self, f: Frame, cx: float, cy: float, progress: float, opacity: float = 1.0) -> None:
        if opacity <= 0.01:
            return
        z = 1 + (self.zoom - 1) * clamp(progress)
        vw, vh = self.w * self.zoom / z, self.h * self.zoom / z
        x0, y0 = (self.big.shape[1] - vw) / 2, (self.big.shape[0] - vh) * 0.42
        m = np.float32([[self.w / vw, 0, -x0 * self.w / vw], [0, self.h / vh, -y0 * self.h / vh]])
        view = cv2.warpAffine(self.big, m, (self.w, self.h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        f.put(_Raw(cv2.multiply(view, self.mask3, scale=1 / 255), self.mask), cx, cy, 1.0, opacity)
        f.put(self.frame, cx, cy, 1.0, opacity)


class _Raw(Sprite):
    """a sprite made every frame: no ink search"""

    def __init__(self, rgb: np.ndarray, alpha: np.ndarray):
        self.rgb, self.a, self.words, self.ink = rgb, alpha, False, (0, 0, 0, 0)


def subscribe_button() -> Sprite:
    """a red pill with a white bell, for the YouTube end card"""
    w, h = 690, 96
    s, c = canvas(w + 24, h + 24)
    rounded(c, 12, 18, w, h, h / 2)
    c.set_source_rgba(0, 0, 0, 0.45)
    c.fill()
    g = cairo.LinearGradient(0, 12, 0, 12 + h)
    g.add_color_stop_rgb(0, 0.96, 0.18, 0.12)
    g.add_color_stop_rgb(1, 0.72, 0.04, 0.04)
    rounded(c, 12, 12, w, h, h / 2)
    c.set_source(g)
    c.fill_preserve()
    c.set_source_rgba(1, 0.90, 0.66, 0.95)
    c.set_line_width(4)
    c.stroke()
    x, y = 90, 12 + h / 2
    c.set_source_rgb(1, 1, 1)
    c.move_to(x - 28, y + 17)
    c.curve_to(x - 14, y + 7, x - 24, y - 30, x, y - 30)
    c.curve_to(x + 24, y - 30, x + 14, y + 7, x + 28, y + 17)
    c.close_path()
    c.fill()
    c.arc(x, y - 32, 5.5, 0, 2 * math.pi)
    c.fill()
    c.arc(x, y + 22, 8.5, 0, math.pi)
    c.fill()
    return Sprite.of(s)


def glow(radius: int, colour) -> Sprite:
    y, x = np.mgrid[-radius:radius + 1, -radius:radius + 1]
    d = np.sqrt(x * x + y * y) / radius
    a = np.clip((1 - d), 0, 1) ** 2.2
    core = np.clip(1 - d * 3.2, 0, 1)
    al = (np.clip(a + core, 0, 1) * 255).astype(np.uint8)
    rgb = np.empty((*al.shape, 3), np.uint8)
    rgb[:] = colour
    return Sprite(cv2.multiply(rgb, cv2.merge([al, al, al]), scale=1 / 255), al)


# ---------------------------------------------------------------- icons

def icon(kind: str) -> Sprite:
    s, c = canvas(160, 140)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    gold, cream, dark = (1.0, 0.79, 0.27), (1.0, 0.95, 0.83), (0.24, 0.07, 0.04)

    def paint(colour, line=0.0, keep=False):
        if line:
            c.set_source_rgb(*colour)
            c.set_line_width(line)
            c.stroke_preserve() if keep else c.stroke()
        else:
            c.set_source_rgb(*colour)
            c.fill_preserve() if keep else c.fill()

    if kind == "book":
        for side in (-1, 1):
            c.move_to(80, 36)
            c.curve_to(80 + side * 18, 20, 80 + side * 50, 18, 80 + side * 66, 28)
            c.line_to(80 + side * 66, 108)
            c.curve_to(80 + side * 48, 98, 80 + side * 18, 100, 80, 116)
            c.close_path()
            paint(cream, keep=True)
            paint(gold, 7)
            for k in range(4):
                c.move_to(80 + side * 12, 50 + k * 14)
                c.curve_to(80 + side * 26, 42 + k * 14, 80 + side * 42, 42 + k * 14, 80 + side * 54, 46 + k * 14)
                paint((0.55, 0.32, 0.14), 4)
    elif kind == "work":
        rounded(c, 54, 16, 52, 34, 10)
        paint(gold, 10)
        rounded(c, 14, 40, 132, 86, 16)
        paint((0.62, 0.30, 0.10), keep=True)
        paint(gold, 7)
        c.move_to(16, 74)
        c.curve_to(50, 96, 110, 96, 144, 74)
        paint(gold, 6)
        rounded(c, 66, 76, 28, 24, 6)
        paint(cream, keep=True)
        paint(gold, 4)
    elif kind == "rings":
        for x, y in ((60, 84), (100, 84)):
            c.arc(x, y, 38, 0, 2 * math.pi)
            paint(dark, 17)
            c.arc(x, y, 38, 0, 2 * math.pi)
            paint(gold, 11)
        c.move_to(100, 46)
        c.line_to(84, 26)
        c.line_to(92, 14)
        c.line_to(108, 14)
        c.line_to(116, 26)
        c.close_path()
        paint((0.72, 0.93, 1.0), keep=True)
        paint((1, 1, 1), 3)
    elif kind == "child":
        c.arc(80, 74, 54, 0, 2 * math.pi)
        paint((1.0, 0.82, 0.62), keep=True)
        paint(gold, 6)
        c.move_to(78, 22)
        c.curve_to(66, 4, 98, 0, 96, 18)
        c.curve_to(95, 28, 82, 26, 86, 18)
        paint((0.30, 0.14, 0.06), 7)
        for x in (60, 100):
            c.arc(x, 70, 7, 0, 2 * math.pi)
            paint(dark)
            c.arc(x - 2, 68, 2.5, 0, 2 * math.pi)
            paint((1, 1, 1))
        for x in (46, 114):
            c.arc(x, 92, 9, 0, 2 * math.pi)
            c.set_source_rgba(0.95, 0.42, 0.38, 0.55)
            c.fill()
        c.arc(80, 88, 20, 0.2 * math.pi, 0.8 * math.pi)
        paint(dark, 6)
    elif kind == "money":
        for k in (2, 1, 0):
            c.save()
            c.translate(80, 74 + k * 14)
            c.scale(1, 0.46)
            c.arc(0, 0, 60, 0, 2 * math.pi)
            c.restore()
            paint((0.86, 0.56, 0.10), keep=True)
            paint((1.0, 0.90, 0.52), 4)
        c.arc(80, 52, 40, 0, 2 * math.pi)
        paint(gold, keep=True)
        paint((1.0, 0.94, 0.66), 6)
        im = Image.new("RGBA", (160, 140), (0, 0, 0, 0))
        f = ImageFont.truetype(DEJAVU, 52)
        ImageDraw.Draw(im).text((80, 53), "₹", font=f, fill=(96, 40, 4, 255), anchor="mm")
        base, mark = Sprite.of(s), Sprite.pil(im)
        inv = cv2.cvtColor(255 - mark.a, cv2.COLOR_GRAY2BGR)
        rgb = cv2.add(cv2.multiply(base.rgb, inv, scale=1 / 255), mark.rgb)
        return Sprite(rgb, cv2.max(base.a, mark.a))
    elif kind == "health":
        c.move_to(80, 124)
        c.curve_to(10, 84, 6, 42, 36, 24)
        c.curve_to(56, 12, 74, 22, 80, 40)
        c.curve_to(86, 22, 104, 12, 124, 24)
        c.curve_to(154, 42, 150, 84, 80, 124)
        c.close_path()
        paint((0.90, 0.22, 0.20), keep=True)
        paint(gold, 6)
        c.move_to(24, 70)
        for x, y in ((52, 70), (64, 48), (80, 96), (94, 58), (104, 70), (136, 70)):
            c.line_to(x, y)
        paint((1, 1, 1), 7)
    elif kind == "speech":
        rounded(c, 14, 20, 132, 82, 36)
        paint(cream, keep=True)
        paint(gold, 7)
        c.move_to(46, 100)
        c.line_to(34, 128)
        c.line_to(76, 102)
        c.close_path()
        paint(cream, keep=True)
        paint(gold, 4)
        for x in (52, 80, 108):
            c.arc(x, 61, 9, 0, 2 * math.pi)
            paint((0.55, 0.20, 0.08))
    return Sprite.of(s)


def diya(frame_no: int) -> Sprite:
    s, c = canvas(200, 230)
    sway = math.sin(frame_no * math.pi / 4) * 5
    tall = 1 + 0.09 * math.sin(frame_no * math.pi / 2 + 1)
    halo = cairo.RadialGradient(100, 90, 4, 100, 90, 96)
    halo.add_color_stop_rgba(0, 1.0, 0.72, 0.20, 0.55)
    halo.add_color_stop_rgba(1, 1.0, 0.55, 0.10, 0.0)
    c.set_source(halo)
    c.arc(100, 90, 96, 0, 2 * math.pi)
    c.fill()
    for size, colour in ((1.0, (1.0, 0.52, 0.06)), (0.66, (1.0, 0.82, 0.20)), (0.34, (1.0, 0.98, 0.86))):
        top = 136 - 104 * size * tall
        c.move_to(100, 138)
        c.curve_to(100 - 40 * size, 128, 100 - 30 * size, 136 - 56 * size, 100 + sway * size, top)
        c.curve_to(100 + 30 * size, 136 - 56 * size, 100 + 40 * size, 128, 100, 138)
        c.set_source_rgb(*colour)
        c.fill()
    c.move_to(18, 144)
    c.curve_to(40, 220, 160, 220, 182, 144)
    c.curve_to(130, 162, 70, 162, 18, 144)
    c.close_path()
    body = cairo.LinearGradient(0, 144, 0, 210)
    body.add_color_stop_rgb(0, 0.90, 0.46, 0.16)
    body.add_color_stop_rgb(1, 0.46, 0.16, 0.05)
    c.set_source(body)
    c.fill_preserve()
    c.set_source_rgb(1.0, 0.80, 0.30)
    c.set_line_width(5)
    c.stroke()
    return Sprite.of(s)


# ---------------------------------------------------------------- the sky behind everything

def background() -> np.ndarray:
    y = np.linspace(0, 1, H)
    stops = [(0.0, (58, 8, 22)), (0.45, (40, 7, 34)), (1.0, (10, 4, 18))]
    col = np.stack([np.interp(y, [p for p, _ in stops], [c[i] for _, c in stops]) for i in range(3)], axis=1)
    img = np.repeat(col[:, None, :], W, axis=1).astype(np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for (cx, cy, rad, colour) in ((540, 760, 760, (96, 34, 6)), (540, 1700, 640, (46, 6, 30))):
        d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / rad
        img += (np.clip(1 - d, 0, 1) ** 1.8)[..., None] * np.array(colour, np.float32)
    img += np.random.default_rng(7).normal(0, 1.1, img.shape[:2])[..., None]
    return np.clip(img, 0, 255).astype(np.uint8)


def zodiac() -> np.ndarray:
    n = 1400
    im = Image.new("L", (n * 2, n * 2), 0)
    d = ImageDraw.Draw(im)
    c = n
    for r, width in ((1320, 10), (1090, 7), (1030, 3)):
        d.ellipse([c - r, c - r, c + r, c + r], outline=255, width=width)
    glyph = ImageFont.truetype(DEJAVU, 150)
    for k in range(12):
        a = math.radians(k * 30)
        d.line([(c + 1090 * math.cos(a), c + 1090 * math.sin(a)), (c + 1320 * math.cos(a), c + 1320 * math.sin(a))], fill=255, width=6)
        mid = a + math.radians(15)
        d.text((c + 1205 * math.cos(mid), c + 1205 * math.sin(mid)), chr(0x2648 + k), font=glyph, fill=255, anchor="mm")
    return np.asarray(im.resize((n, n), Image.LANCZOS)).copy()


class Film:
    def __init__(self, cues: dict, ask: str = "follow"):
        self.cue, self.ask = cues, ask
        self.total = float(cues["total"])
        s = cues["starts"]
        self.edges = [0.0] + [x - 0.12 for x in s[1:]] + [self.total]
        self.base = background()
        self.ring = zodiac()
        rnd = random.Random(2027)
        self.stars = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.2, 3.4), rnd.uniform(0, 6.3)) for _ in range(130)]
        self.embers = [(rnd.uniform(0, W), rnd.uniform(34, 96), rnd.random(), rnd.uniform(0.35, 1.0)) for _ in range(42)]
        self.star = glow(8, (255, 246, 220))
        self.ember = glow(11, (255, 176, 58))
        self.petal = [self._petal(a) for a in range(0, 180, 15)]
        self.petals = [(rnd.uniform(20, W - 20), rnd.uniform(120, 260), rnd.random(), rnd.uniform(0, 6.3), rnd.uniform(0.55, 1.15))
                       for _ in range(46)]
        self.build()

    @staticmethod
    def _petal(angle: int) -> Sprite:
        s, c = canvas(46, 46)
        c.translate(23, 23)
        c.rotate(math.radians(angle))
        c.move_to(0, -18)
        c.curve_to(16, -10, 13, 12, 0, 18)
        c.curve_to(-13, 12, -16, -10, 0, -18)
        g = cairo.LinearGradient(0, -18, 0, 18)
        g.add_color_stop_rgb(0, 1.0, 0.78, 0.20)
        g.add_color_stop_rgb(1, 0.96, 0.38, 0.08)
        c.set_source(g)
        c.fill()
        return Sprite.of(s)

    def build(self) -> None:
        self.title = words("మేష రాశి 2027", 146, GOLD, 900)
        self.hero = Picture("graha_mangala", 1000, 556, (0, 0, 549, 288))
        self.good = [words(t, 136, GOLD, 820) for t in ("మంచి రోజులు", "వస్తున్నాయి!")]
        self.question = [words("అదృష్టం ఎప్పుడు?", 122, GOLD, 790), words("జాగ్రత్త ఎక్కడ?", 122, AMBER, 790)]
        # who
        self.h_who = words("మీ జన్మ నక్షత్రం ఇదేనా?", 72, CREAM, 860)
        self.chip = panel(800, 178)
        self.stars_te = [words(n, 100, GOLD, 440) for n in ("అశ్విని", "భరణి", "కృత్తిక")]
        self.padas = [words(n, 54, CREAM, 290) for n in ("4 పాదాలు", "4 పాదాలు", "1వ పాదం")]
        self.yours = words("మీది మేష రాశి!", 118, GOLD, 820)
        # sky
        self.h_sky = words("2027లో పెద్ద మార్పు", 80, CREAM, 860)
        self.shani = Picture("graha_shani", 900, 398, (0, 4, 549, 249))
        self.guru = Picture("graha_guru", 900, 398, (0, 4, 549, 249))
        self.ribbon = panel(820, 92, (0.11, 0.02, 0.05, 0.93), 26, 4)
        self.shani_t = words("జూన్ 3 · శని మేష రాశిలోకి", 56, GOLD, 760)
        self.guru_t = words("జూన్ 26 · గురువు 5వ ఇంట్లోకి", 56, GOLD, 760)
        self.balam = words("గురుబలం!", 120, GOLD, 620)
        # lucky
        self.h_lucky = words("అదృష్టం మీ వైపే", 108, GOLD, 860)
        self.range = words("జూలై – నవంబర్", 84, CREAM, 820)
        self.tiles = {state: [self._tile(m, state) for m in MONTHS] for state in ("off", "luck", "care")}
        self.card = panel(398, 262)
        self.guru_peek = Picture("graha_guru", 860, 446, (0, 4, 549, 288))
        self.cards = [(icon(k), words(t, 58, CREAM, 350)) for k, t in
                      (("book", "చదువు"), ("work", "ఉద్యోగం"), ("rings", "పెళ్లి సంబంధం"), ("child", "సంతానం"))]
        # careful
        self.h_care = words("జాగ్రత్త!", 130, AMBER, 700)
        self.sade = words("ఏలినాటి శని నడుస్తోంది", 66, CREAM, 860)
        self.row = panel(818, 146, r=30)
        self.rows = [(icon(k), words(a, 66, AMBER, 580), words(b, 54, CREAM, 590)) for k, a, b in
                     (("money", "అప్పులు", "రెండుసార్లు ఆలోచించండి"),
                      ("health", "ఆరోగ్యం", "శ్రద్ధ పెట్టండి"),
                      ("speech", "మాట", "మెత్తగా ఉంచండి"))]
        self.patience = words("ఈ నెలల్లో ఓపిక పట్టండి", 56, AMBER, 820)
        # remedy
        self.h_rem = words("ఇలా చేయండి", 84, CREAM, 820)
        self.hanuman = Picture("hanuman_1", 760, 610, (0, 0, 1254, 1040), 1.09)
        self.tue = words("మంగళవారం: హనుమాన్ చాలీసా", 58, CREAM, 690)
        self.sat = words("శనివారం: నువ్వుల నూనె దీపం", 58, CREAM, 690)
        self.mantra = words("ఓం హనుమతే నమః", 128, GOLD, 756)
        self.lamps = [diya(k) for k in range(8)]
        # close
        self.hero_small = Picture("graha_mangala", 880, 488, (0, 0, 549, 288))
        self.shubham = words("శుభం!", 230, GOLD, 800)
        self.brave = words("ధైర్యంగా ముందుకు వెళ్లండి", 70, CREAM, 820)
        self.follow = words(reels.ASK, 46, CREAM, 790)
        self.plate = panel(820, 96, (0.16, 0.04, 0.06, 0.92), 40, 3)
        self.more = words("మరిన్ని రాశి ఫలితాల కోసం", 52, CREAM, 790)
        self.button = subscribe_button()
        self.press = plain("సబ్\u200cస్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)

    def _tile(self, name: str, state: str) -> tuple[Sprite, Sprite]:
        fill = {"off": (0.20, 0.07, 0.10, 0.85), "luck": (0.98, 0.74, 0.16, 1.0), "care": (0.86, 0.29, 0.10, 1.0)}[state]
        ink = {"off": (196, 164, 140), "luck": (70, 20, 0), "care": (255, 246, 230)}[state]
        return panel(190, 62, fill, 18, 3), plain(name, 40, ink, 170)

    # ------------------------------------------------------------ pieces

    def sky(self, f: Frame, t: float) -> None:
        m = cv2.getRotationMatrix2D((700, 700), -t * 2.4, 1.0)
        m[:, 2] += (540 - 700, 780 - 700)
        a = cv2.warpAffine(self.ring, m, (W, 1560), flags=cv2.INTER_LINEAR)
        a = cv2.convertScaleAbs(a, alpha=0.17)
        roi = f.img[:1560]
        inv = cv2.cvtColor(255 - a, cv2.COLOR_GRAY2BGR)
        tint = cv2.merge([a, cv2.convertScaleAbs(a, alpha=0.76), cv2.convertScaleAbs(a, alpha=0.34)])
        roi[:] = cv2.add(cv2.multiply(roi, inv, scale=1 / 255), tint)
        for x, y, r, p in self.stars:
            f.put(self.star, x, y, r / 4.2, 0.22 + 0.68 * max(0.0, math.sin(t * 1.7 + p * 3)) ** 2)
        for x, speed, phase, size in self.embers:
            y = H + 40 - ((phase * (H + 80) + speed * t) % (H + 80))
            f.put(self.ember, x + 20 * math.sin(t * 0.7 + phase * 9), y, size, (0.30 + 0.35 * math.sin(t * 2.6 + phase * 20) ** 2))

    def header(self, f: Frame, t: float) -> None:
        go = ease((t - (self.edges[1] - 0.1)) / 0.55)
        if t < self.edges[6]:
            scale = 1 - 0.36 * go + 0.07 * bump(t, self.cue["hook"][0], 0.6)
            f.put(self.title, 540, 402 + (346 - 402) * go, scale)

    def hook(self, f: Frame, t: float, out: float) -> None:
        good = self.cue["hook"][1]
        self.hero.put(f, 540, 802, t / self.edges[1], out)
        ask = 1 - ease((t - good + 0.22) / 0.2)
        for k, line in enumerate(self.question):
            f.put(line, 540, 1190 + 156 * k, 1 + 0.035 * bump(t, self.cue["hook"][0] + 0.2 * k), ask)
        for k, line in enumerate(self.good):
            s, o = pop(t, good + 0.28 * k)
            f.put(line, 540, 1196 + 164 * k, s, o * out)

    def who(self, f: Frame, t: float, out: float) -> None:
        a, b, c, mine = self.cue["who"]
        begin = self.edges[1]
        f.put(self.h_who, 540, 484, 1.0, ease((t - begin) / 0.3) * out)
        for k, at in enumerate((a, b, c)):
            y = 660 + k * 214
            lit = ease((t - at) / 0.3)
            slide = (1 - ease((t - begin - 0.08 * k) / 0.45)) * 90
            f.put(self.chip, 540 + slide, y, 1 + 0.045 * bump(t, at), (0.45 + 0.55 * lit) * ease((t - begin) / 0.3) * out)
            f.put(self.stars_te[k], 390 + slide, y - 4, 1 + 0.09 * bump(t, at), lit * out)
            f.put(self.padas[k], 755 + slide, y, 1.0, lit * out)
        s, o = pop(t, mine)
        f.put(self.yours, 540, 1345, s, o * out)

    def change(self, f: Frame, t: float, out: float) -> None:
        shani, guru, balam = self.cue["sky"]
        begin, end = self.edges[2], self.edges[3]
        f.put(self.h_sky, 540, 478, 1.0, ease((t - begin) / 0.3) * out)
        for pic, label, y, at, side in ((self.shani, self.shani_t, 752, shani, -1), (self.guru, self.guru_t, 1172, guru, 1)):
            p = ease((t - at + 0.12) / 0.5)
            if p <= 0:
                continue
            x, y = (540 - 220 * (1 - p), y) if side < 0 else (540, y + 110 * (1 - p))  # nothing passes under the buttons
            pic.put(f, x, y, (t - at) / (end - at), p * out)
            f.put(self.ribbon, x, y + 152, 1.0, p * out)
            f.put(label, x, y + 152, 1 + 0.035 * bump(t, at + 0.55), p * out)
        s, o = pop(t, balam, 0.5)
        f.put(self.balam, 540, 1442, s * (1 + 0.03 * math.sin(t * 9)), o * out)

    def months(self, f: Frame, top: float, t: float, lit: dict, state: str, seen: float) -> None:
        for k in range(12):
            x, y = 228 + (k % 4) * 208, top + (k // 4) * 76
            at = lit.get(k + 1)
            on = at is not None and t >= at
            tile, name = self.tiles[state if on else "off"][k]
            s = 1 + (0.18 * bump(t, at, 0.45) if on else 0)
            f.put(tile, x, y, s, seen)
            f.put(name, x, y, s, seen)

    def lucky(self, f: Frame, t: float, out: float) -> None:
        rng, study, job, marry, child, everyone = self.cue["lucky"]
        begin = self.edges[3]
        s, o = pop(t, begin + 0.12)
        f.put(self.h_lucky, 540, 470, s, o * out)
        s, o = pop(t, rng)
        f.put(self.range, 540, 588, s, o * out)
        lit = {m: rng + 0.34 * i for i, m in enumerate((7, 8, 9, 10, 11))}
        self.months(f, 688, t, lit, "luck", ease((t - begin) / 0.35) * out)
        peek = ease((t - begin - 0.3) / 0.4) * (1 - ease((t - study + 0.3) / 0.25))
        self.guru_peek.put(f, 540, 1166, (t - begin) / (study - begin), peek * out)
        places = ((332, 1052), (748, 1052), (332, 1336), (748, 1336))
        for (x, y), (pic, label), at in zip(places, self.cards, (study, job, marry, child), strict=True):
            s, o = pop(t, at)
            if o <= 0:
                continue
            s *= 1 + 0.055 * bump(t, everyone, 0.55)
            f.put(self.card, x, y, s, o * out)
            f.put(pic, x, y - 40 * s, s * (1 + 0.04 * math.sin(t * 4 + x)), o * out)
            f.put(label, x, y + 82 * s, s, o * out)

    def careful(self, f: Frame, t: float, out: float) -> None:
        sade, money, health, word, mar, apr, may, dec, patience = self.cue["careful"]
        begin = self.edges[4]
        s, o = pop(t, begin + 0.1)
        f.put(self.h_care, 540, 470, s * (1 + 0.025 * math.sin(t * 5)), o * out)
        f.put(self.sade, 540, 588, 1.0, ease((t - sade) / 0.3) * out)
        for k, ((pic, big, small), at) in enumerate(zip(self.rows, (money, health, word), strict=True)):
            p = ease((t - at + 0.1) / 0.42)
            if p <= 0:
                continue
            y, x = 726 + k * 164, (1 - p) * -520
            f.put(self.row, 540 + x, y, 1 + 0.04 * bump(t, at + 0.35), p * out)
            f.put(pic, 226 + x, y, 0.82, p * out)
            f.left(big, 326 + x, y - 30, p * out)
            f.left(small, 326 + x, y + 36, p * out)
        f.put(self.patience, 540, 1183, 1 + 0.07 * bump(t, patience, 0.6), ease((t - mar + 0.2) / 0.3) * out)
        lit = {3: mar, 4: apr, 5: may, 12: dec}
        self.months(f, 1260, t, lit, "care", ease((t - sade) / 0.35) * out)

    def remedy(self, f: Frame, t: float, out: float) -> None:
        tue, sat, mantra = self.cue["remedy"]
        begin, end = self.edges[5], self.edges[6]
        seen = ease((t - begin) / 0.4) * out
        self.hanuman.put(f, 540, 748, (t - begin) / (end - begin), seen)
        for line, y, at in ((self.tue, 1130, tue), (self.sat, 1224, sat)):
            p = ease((t - at + 0.1) / 0.4)
            f.put(line, 540, y + 26 * (1 - p), 1.0, p * out)
        k = int(t * 12)
        for x, shift in ((112, 0), (968, 3)):
            f.put(self.lamps[(k + shift) % 8], x, 1178, 0.66, seen)
        s, o = pop(t, mantra, 0.55)
        f.put(self.mantra, 540, 1372, s * (1 + 0.035 * math.sin((t - mantra) * 4)), o * out)

    def close(self, f: Frame, t: float, out: float) -> None:
        brave, shubham = self.cue["close"]
        begin = self.edges[6]
        seen = ease((t - begin) / 0.35)
        self.hero_small.put(f, 540, 656, (t - begin) / (self.total - begin), seen)
        for x, speed, phase, turn, size in self.petals:
            y = -40 + ((phase * 900 + speed * (t - begin) * 2.1) % (H + 60))
            if t - begin > 0.2:
                f.put(self.petal[int((turn + t * 2.2) * 3) % len(self.petal)], x + 26 * math.sin(t * 1.6 + turn), y, size, 0.92 * seen)
        high = self.ask == "subscribe"  # YouTube gets a line and a button, so the blessing sits a little higher
        s, o = pop(t, shubham, 0.55)
        f.put(self.shubham, 540, 1052 if high else 1078, s if o else 1.0, o)
        p = ease((t - brave + 0.1) / 0.4)
        f.put(self.brave, 540, 1228 if high else 1262, 1.0, p)
        if high:
            p = ease((t - brave - 0.15) / 0.35)
            beat = 1 + 0.035 * math.sin((t - brave) * 7)
            f.put(self.more, 540, 1330, 1.0, p)
            f.put(self.button, 540, 1436, beat, p)
            f.put(self.press, 588, 1438, beat, p)
        else:
            p = ease((t - brave - 0.5) / 0.4)
            f.put(self.plate, 540, 1412, 1.0, p)
            f.put(self.follow, 540, 1412, 1.0, p)

    def draw(self, t: float) -> Frame:
        f = Frame(self.base)
        self.sky(f, t)
        k = max(i for i in range(7) if t >= self.edges[i])
        out = 1.0 if k == 6 else clamp((self.edges[k + 1] - t) / 0.2)
        self.header(f, t)
        (self.hook, self.who, self.change, self.lucky, self.careful, self.remedy, self.close)[k](f, t, out)
        return f


def unsafe(boxes) -> list[str]:
    """words that would sit under the app's own header, caption or buttons"""
    bad = []
    for x0, y0, x1, y1 in boxes:
        if y0 < reels.TOP - 2 or y1 > reels.BOTTOM + 2 or x0 < reels.LEFT - 2 or x1 > reels.RIGHT + 2:
            bad.append(f"words at {x0:.0f},{y0:.0f} to {x1:.0f},{y1:.0f}")
        elif y1 > reels.BUTTONS_TOP and x1 > reels.BUTTONS_LEFT + 2:
            bad.append(f"under the buttons: {x0:.0f},{y0:.0f} to {x1:.0f},{y1:.0f}")
    return bad


# ---------------------------------------------------------------- sound

def bell(f0: float = 1046.5, seconds: float = 2.4) -> np.ndarray:
    t = np.arange(int(SR * seconds)) / SR
    x = sum(a * np.sin(2 * np.pi * f0 * m * t) * np.exp(-t * d) for m, a, d in
            ((1, 1.0, 1.9), (2.0, 0.45, 2.8), (2.76, 0.3, 3.8), (5.4, 0.12, 6.0)))
    return (x * np.minimum(1, t / 0.004) / np.abs(x).max()).astype(np.float32)


def soundtrack(voice: Path, cues: dict, out: Path, work: Path) -> float:
    """the voice on top, the Mahanavi music well under it, a bell at the mantra and the blessing"""
    total = float(cues["total"])
    hi = work / "voice_hi.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(voice), "-ar", str(SR), "-ac", "1", "-c:a", "pcm_s16le", str(hi)], check=True)
    with wave.open(str(hi)) as w:
        v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    n = round(total * SR)
    v = np.pad(v[:n], (0, max(0, n - len(v))))
    blocks = v[: n // 2205 * 2205].reshape(-1, 2205)
    level = np.sqrt((blocks ** 2).mean(axis=1))
    speech = float(np.sqrt((level[level > 0.02] ** 2).mean()))
    v = v * (0.135 / speech)
    music = _mix([], BGM, total, False)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music = music * (0.135 / 6.6 / float(np.sqrt((music ** 2).mean())))
    mix = music + v[:, None]
    for at, gain, f0 in ((cues["remedy"][2] - 0.05, 0.11, 1046.5), (cues["close"][1] - 0.05, 0.11, 1318.5)):
        chime = bell(f0) * gain
        i = int(at * SR)
        j = min(n, i + len(chime))
        mix[i:j] += chime[: j - i, None]
    mix = np.where(np.abs(mix) > 0.6, np.sign(mix) * (0.6 + 0.28 * np.tanh((np.abs(mix) - 0.6) / 0.28)), mix)

    def save(x):
        with wave.open(str(out), "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())

    save(mix)
    report = subprocess.run(["ffmpeg", "-nostats", "-i", str(out), "-af", "ebur128", "-f", "null", "-"],
                            capture_output=True, text=True, check=True).stderr
    loud = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", report)[-1])
    gain = min(10 ** ((-15.0 - loud) / 20), 0.89 / float(np.abs(mix).max()))
    save(mix * gain)
    return loud + 20 * math.log10(gain)


# ---------------------------------------------------------------- render

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--audio", required=True)
    ap.add_argument("--cues", required=True)
    ap.add_argument("--out")
    ap.add_argument("--stills")
    ap.add_argument("--ask", default="follow", choices=("follow", "subscribe"))
    ap.add_argument("--at", default="1,8,18,31,46,54,58")
    args = ap.parse_args(argv)
    cues = json.loads(Path(args.cues).read_text(encoding="utf-8"))
    film = Film(cues, args.ask)
    if args.stills:
        d = Path(args.stills)
        d.mkdir(parents=True, exist_ok=True)
        for t in (float(x) for x in args.at.split(",")):
            f = film.draw(t)
            Image.fromarray(f.img).save(d / f"t{t:05.2f}.jpg", quality=90)
            for line in unsafe(f.boxes):
                print(f"t={t}: {line}")
        return 0
    n = round(film.total * FPS)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        audio = work / "mix.wav"
        print(f"sound: {soundtrack(Path(args.audio), cues, audio, work):.1f} LUFS")
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(audio), "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M",
               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest", "-movflags", "+faststart", args.out]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        hidden: dict[str, float] = {}
        for i in range(n):
            f = film.draw(i / FPS)
            for line in unsafe(f.boxes):
                hidden.setdefault(line, i / FPS)
            enc.stdin.write(f.img.data)
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg failed")
    for line, t in list(hidden.items())[:8]:
        print(f"check t={t:.2f}: {line}")
    print(f"{args.out}: {n} frames, {film.total:.2f} s, {len(hidden)} word positions outside the safe area")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
