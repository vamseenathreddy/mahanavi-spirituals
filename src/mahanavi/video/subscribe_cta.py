"""Animated subscribe reminder for Reddy Linux videos: a mouse pointer clicks Subscribe, then the bell, which rings.
Includes the matching click and ding sounds (synthesized with numpy, so no copyright issues)."""
from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from mahanavi.video import tech_long as T

SECONDS = 6.0
CLICK_SUB, CLICK_BELL = 1.6, 3.0
BW, BH = 440, 96                      # card size
SR = 44100


def _ease(a: float, b: float, u: float, t0: float, t1: float) -> float:
    k = max(0.0, min(1.0, (u - t0) / (t1 - t0)))
    return a + (b - a) * (0.5 - 0.5 * math.cos(math.pi * k))


def _bell(angle: float, on: bool) -> Image.Image:
    im = Image.new("RGBA", (72, 72), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    col = (255, 205, 60, 255) if on else (255, 255, 255, 255)
    d.pieslice([20, 14, 52, 50], 180, 360, fill=col)
    d.rectangle([20, 32, 52, 46], fill=col)
    d.polygon([(20, 44), (52, 44), (59, 53), (13, 53)], fill=col)
    d.ellipse([31, 54, 41, 63], fill=col)
    d.ellipse([32, 9, 40, 17], fill=col)
    return im.rotate(angle, resample=Image.BICUBIC, center=(36, 14))


def _pointer(d: ImageDraw.ImageDraw, x: float, y: float, pressed: bool) -> None:
    k = 0.85 if pressed else 1.0
    pts = [(0, 0), (0, 36), (9, 28), (15, 42), (22, 39), (16, 25), (27, 25)]
    d.polygon([(x + a * k, y + b * k) for a, b in pts], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=2)


def draw(img: Image.Image, x: int, y: int, u: float, hold: bool = False) -> None:
    """Draw the reminder on img at (x, y), u seconds after it starts. hold=True keeps it on screen (end card)."""
    if u < 0 or (not hold and u >= SECONDS):
        return
    lay = Image.new("RGBA", (BW + 40, BH + 70), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    rise = int(_ease(40, 0, u, 0.0, 0.4))
    top = 10 + rise
    d.rounded_rectangle([0, top, BW, top + BH], radius=24, fill=(14, 20, 38, 245), outline=(90, 105, 150, 255), width=2)
    done, rung = u >= CLICK_SUB, u >= CLICK_BELL
    press = 4 if CLICK_SUB <= u < CLICK_SUB + 0.15 else 0
    bx0, bx1, by0, by1 = 24 + press, 300 - press, top + 18 + press, top + BH - 18 - press
    d.rounded_rectangle([bx0, by0, bx1, by1], radius=(by1 - by0) // 2, fill=(78, 86, 110, 255) if done else (235, 0, 0, 255))
    label = "Subscribed" if done else "Subscribe"
    f = T.font(T.BOLD, 30)
    d.text(((bx0 + bx1) / 2 - d.textlength(label, font=f) / 2, top + BH / 2 - 21), label, font=f, fill=(255, 255, 255, 255))
    ring = u - CLICK_BELL
    angle = 24 * math.sin(ring * 24) * math.exp(-ring * 1.4) if 0 <= ring else 0.0
    lay.alpha_composite(_bell(angle, rung), (330, top + 12))
    if 0 <= ring < 1.6:
        for n in range(2):
            r = 36 + n * 11 + int(ring * 12) % 8
            box = [366 - r, top + 48 - r, 366 + r, top + 48 + r]
            for a0, a1 in ((150, 210), (-30, 30)):
                d.arc(box, a0, a1, fill=(255, 205, 60, max(0, int(255 * (1 - ring / 1.6)))), width=3)
    for t0, cx, cy in ((CLICK_SUB, 200, top + 48), (CLICK_BELL, 366, top + 48)):
        k = (u - t0) / 0.45
        if 0 <= k < 1:
            r = 10 + 40 * k
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255, int(255 * (1 - k))), width=4)
    if u < 4.6:
        px = _ease(420, 200, u, 0.4, CLICK_SUB) if u < 2.1 else _ease(200, 366, u, 2.1, CLICK_BELL - 0.1)
        py = _ease(BH + 60, top + 48, u, 0.4, CLICK_SUB) if u < 2.1 else top + 48
        if u > 3.7:
            px, py = _ease(366, 430, u, 3.7, 4.6), _ease(top + 48, BH + 60, u, 3.7, 4.6)
        _pointer(d, px, py, any(0 <= u - t < 0.18 for t in (CLICK_SUB, CLICK_BELL)))
    if not hold and u > SECONDS - 0.4:
        fade = max(0.0, (SECONDS - u) / 0.4)
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * fade)))
    img.alpha_composite(lay, (x, y))


def sounds(path: Path, seconds: float, starts: list[float]) -> Path:
    """Write a mono WAV of the whole video length with click and ding sounds for every reminder start time."""
    out = np.zeros(int(seconds * SR) + SR, np.float32)
    rng = np.random.default_rng(3)
    t = np.arange(int(0.05 * SR)) / SR
    click = (rng.uniform(-1, 1, len(t)) * np.exp(-t / 0.004) + np.sin(2 * np.pi * 1800 * t) * np.exp(-t / 0.008)) * 0.35
    t = np.arange(int(1.4 * SR)) / SR
    ding = sum(np.sin(2 * np.pi * f * t) * a for f, a in ((1568, 1.0), (2093, 0.5), (3136, 0.25))) * np.exp(-t / 0.35) * 0.22
    for s in starts:
        for at, x in ((s + CLICK_SUB, click), (s + CLICK_BELL, click), (s + CLICK_BELL + 0.06, ding)):
            i = int(at * SR)
            n = max(0, min(len(x), len(out) - i))
            out[i:i + n] += x[:n]
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype("<i2").tobytes())
    return path
