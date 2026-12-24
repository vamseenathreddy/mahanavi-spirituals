"""The holiday card as an 11 second Short: the kites fly, and the muggu opens out over the whole background, turning.

The words stay still and are all there from the first frame. The music is the Mahanavi bed (owner 2026-12-18),
and the muggu's rings light up on its beats.

  python3 -m channels.holiday_short --out holidays.mp4
  python3 -m channels.holiday_short --stills DIR --at 0,1.5,6
"""

from __future__ import annotations

import argparse
import math
import subprocess
import tempfile
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
from PIL import Image

from channels import holiday_card as card
from mahanavi.video import rashi_business_anim as anim
from mahanavi.video.rashi_percent_card import BEATS

W, H, FPS, SECONDS = card.W, card.H, 30, 11.0
MUSIC = Path(__file__).resolve().parents[1] / "assets" / "music" / "alert_bgm.mp3"
CREAM = card.CREAM

# the muggu from the middle outwards: kind, inner radius, outer radius, how many, colour, inner colour,
# degrees a second, opacity, when it opens (s)
RINGS = (
    ("leaf", 188, 302, 22, (60, 150, 66), (150, 200, 70), -9.0, 0.96, 0.30),
    ("dots", 328, 9, 48, CREAM, None, 7.0, 0.90, 0.52),
    ("petal", 346, 524, 24, (222, 44, 96), (255, 128, 160), 5.0, 0.86, 0.74),
    ("scallop", 548, 7, 40, CREAM, None, -4.0, 0.74, 0.96),
    ("petal", 590, 800, 28, (250, 130, 24), (255, 206, 60), 3.6, 0.68, 1.18),
    ("dots", 838, 12, 60, (255, 214, 70), None, -3.0, 0.70, 1.40),
    ("drop", 872, 1092, 30, (26, 164, 170), (130, 226, 212), 2.6, 0.56, 1.62),
    ("scallop", 1130, 8, 56, CREAM, None, -2.2, 0.46, 1.84),
    ("petal", 1172, 1450, 32, (196, 52, 170), (255, 128, 208), 1.9, 0.46, 2.06),
    ("dots", 1496, 15, 64, (255, 214, 70), None, -1.6, 0.66, 2.28),
    ("petal", 1530, 1880, 36, (30, 178, 190), (140, 232, 222), 1.3, 0.48, 2.50),
)

# kites that take off or hover: start x, y; end x, y; from, until (s); sway x, y (px); size; colours; where its string is held
FLIERS = (
    (56, 1560, 140, 128, 0.0, 2.6, 34, 16, 70, (250, 190, 30), (224, 50, 60), (-40, 2100)),
    (1026, 1470, 930, 132, 0.2, 3.2, 30, 18, 68, (40, 170, 190), (250, 120, 30), (1120, 2100)),
    (500, 96, 590, 74, 0.0, 11.0, 46, 12, 46, (90, 200, 90), (250, 230, 90), None),
    (262, 212, 430, 178, 0.0, 11.0, 18, 14, 34, (236, 70, 150), (110, 90, 220), None),
    (840, 236, 690, 196, 0.0, 11.0, 18, 14, 31, (250, 90, 60), (255, 210, 60), None),
    (52, 980, 74, 486, 0.0, 11.0, 12, 26, 42, (40, 170, 190), (250, 230, 90), (-160, 1800)),
    (1028, 540, 1004, 980, 0.0, 11.0, 12, 26, 42, (236, 70, 150), (250, 190, 30), (1240, 1900)),
)
# kites that sweep across the bottom: start x, y; end x, y; from, until (s); size; colours
CROSSERS = (
    (-190, 1648, 1270, 1546, 0.8, 8.6, 54, (110, 90, 220), (250, 230, 90)),
    (1260, 1832, -200, 1690, 3.4, 11.4, 42, (250, 90, 60), (90, 200, 90)),
)


def _ease(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def _back(x: float) -> float:
    """out with a small overshoot"""
    x = min(1.0, max(0.0, x)) - 1
    return 1 + x * x * (2.2 * x + 1.2)


def _pulse(t: float, delay: float) -> float:
    """a light that starts in the middle on each beat and runs outwards"""
    last = max((b for b in BEATS if b + delay <= t), default=None)
    return math.exp(-(t - last - delay) / 0.22) if last is not None else 0.0


def _shape(ctx, kind: str, r0: float, r1: float, half: float) -> None:
    """one petal of a ring, pointing along +x from r0 to r1"""
    length = r1 - r0
    ctx.move_to(r0, 0)
    if kind == "drop":
        ctx.curve_to(r0 + length * 0.45, -half * 0.25, r1 + length * 0.06, -half * 1.35, r1, 0)
        ctx.curve_to(r1 + length * 0.06, half * 1.35, r0 + length * 0.45, half * 0.25, r0, 0)
    else:
        ctx.curve_to(r0 + length * 0.2, -half * 1.3, r0 + length * 0.62, -half * 1.1, r1, 0)
        ctx.curve_to(r0 + length * 0.62, half * 1.1, r0 + length * 0.2, half * 1.3, r0, 0)


def _ring(ctx, t: float, k: int, ring) -> None:
    kind, r0, r1, count, colour, inner, speed, opacity, opens = ring
    p = (t - opens) / 0.7
    if p <= 0:
        return
    beat = _pulse(t, 0.05 * k)
    scale = (0.58 + 0.42 * _back(p)) * (1 + 0.012 * beat)
    alpha = min(1.0, opacity * min(1.0, p * 1.5) * (1 + 0.22 * beat))
    ctx.save()
    ctx.scale(scale, scale)
    ctx.rotate(math.radians(speed) * t + 0.13 * k)
    step = math.tau / count
    if kind == "dots":
        for i in range(count):
            ctx.new_sub_path()
            ctx.arc(math.cos(i * step) * r0, math.sin(i * step) * r0, r1, 0, math.tau)
        card._c(ctx, colour, alpha)
        ctx.fill()
    elif kind == "scallop":
        half = math.pi * r0 / count
        for i in range(count):
            a = i * step
            ctx.new_sub_path()
            ctx.arc(math.cos(a) * r0, math.sin(a) * r0, half, a - math.pi / 2, a + math.pi / 2)
        card._c(ctx, colour, alpha)
        ctx.set_line_width(r1)
        ctx.stroke()
    else:
        half = min(0.43 * math.tau * (r0 + r1) / 2 / count, 0.5 * (r1 - r0))
        for i in range(count):
            ctx.save()
            ctx.rotate(i * step)
            _shape(ctx, kind, r0, r1, half)
            card._c(ctx, colour, alpha)
            ctx.fill_preserve()
            card._c(ctx, CREAM, alpha * 0.9)
            ctx.set_line_width(4)
            ctx.stroke()
            _shape(ctx, kind, r0 + (r1 - r0) * 0.2, r1 - (r1 - r0) * 0.24, half * 0.5)
            card._c(ctx, inner, alpha)
            ctx.fill()
            ctx.restore()
    ctx.restore()


def muggu(ctx, t: float) -> None:
    ctx.save()
    ctx.translate(*card.MUGGU)
    for k, ring in reversed(list(enumerate(RINGS, 1))):  # outer rings first, so each one nearer the middle sits on top
        _ring(ctx, t, k, ring)
    ctx.restore()
    grow = 0.78 + 0.22 * _back(t / 0.6)
    card.rangoli(ctx, *card.MUGGU, 152 * grow * (1 + 0.03 * _pulse(t, 0.0)), math.radians(14) * t)


def _string(ctx, x, y, hold) -> None:
    hx, hy = hold
    ctx.move_to(x, y)
    ctx.curve_to(x + (hx - x) * 0.3, y + (hy - y) * 0.45, x + (hx - x) * 0.6, y + (hy - y) * 0.8, hx, hy)
    card._c(ctx, CREAM, 0.5)
    ctx.set_line_width(2.2)
    ctx.stroke()


def _hover(t: float, k: int, f) -> tuple[float, float]:
    x0, y0, x1, y1, a, b, sx, sy = f[:8]
    p = (t - a) / (b - a)
    p = _ease(p) if b - a < SECONDS - 1 else min(1.0, max(0.0, p))  # a take-off slows as it arrives; a drift keeps its pace
    return (x0 + (x1 - x0) * p + sx * math.sin(math.tau * t / 3.1 + k * 1.7),
            y0 + (y1 - y0) * p + sy * math.sin(math.tau * t / 2.3 + k * 2.9))


def kites(ctx, t: float) -> None:
    for k, f in enumerate(FLIERS):
        (x, y), (px, _py) = _hover(t, k, f), _hover(t - 0.1, k, f)
        size, first, second, hold = f[8:]
        turn = max(-0.55, min(0.55, (x - px) * 0.03)) + 0.22 * math.sin(math.tau * t / 1.9 + k * 2.2)
        if hold:
            _string(ctx, x, y, hold)
        card.kite(ctx, x, y, size, turn, first, second, wave=t * 6.5 + k)
    for k, (x0, y0, x1, y1, a, b, size, first, second) in enumerate(CROSSERS):
        p = (t - a) / (b - a)
        if not 0 <= p <= 1:
            continue
        x = x0 + (x1 - x0) * p
        y = y0 + (y1 - y0) * p + 34 * math.sin(math.tau * p * 2.5 + k)
        turn = (0.5 if x1 > x0 else -0.5) + 0.16 * math.sin(math.tau * t / 1.4 + k)
        _string(ctx, x, y, (x - (x1 - x0) * 0.2, 2150))
        card.kite(ctx, x, y, size, turn, first, second, wave=t * 8 + k)


class Scene:
    """the sky and the words are drawn once; only the muggu and the kites are drawn for each frame"""

    def __init__(self) -> None:
        self.buf = np.zeros((H, W, 4), np.uint8)
        self.surface = cairo.ImageSurface.create_for_data(self.buf, cairo.FORMAT_ARGB32, W, H, W * 4)
        self.ctx = cairo.Context(self.surface)
        card.sky(self.ctx)
        self.surface.flush()
        self.sky = self.buf.copy()

        over = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(over)
        shade = cairo.RadialGradient(0, 0, 0, 0, 0, 1)  # a soft dusk behind the title, so the rings never fight it
        shade.add_color_stop_rgba(0, 0.05, 0.03, 0.2, 0.62)
        shade.add_color_stop_rgba(0.6, 0.05, 0.03, 0.2, 0.42)
        shade.add_color_stop_rgba(1, 0.05, 0.03, 0.2, 0.0)
        ctx.save()
        ctx.translate(540, 342)
        ctx.scale(640, 130)
        ctx.set_source(shade)
        ctx.arc(0, 0, 1, 0, math.tau)
        ctx.fill()
        ctx.restore()
        card.sugarcane(ctx)
        card.panels(ctx)
        layer = card.image(over)
        layer.alpha_composite(card.words())
        rgba = np.asarray(layer).astype(np.uint16)
        alpha = rgba[:, :, 3:4]
        self.front_buf = np.dstack([(rgba[:, :, 2::-1] * alpha + 127) // 255, alpha]).astype(np.uint8)  # premultiplied BGRA
        self.front = cairo.ImageSurface.create_for_data(self.front_buf, cairo.FORMAT_ARGB32, W, H, W * 4)

    def frame(self, t: float) -> np.ndarray:
        self.surface.flush()
        np.copyto(self.buf, self.sky)
        self.surface.mark_dirty()
        muggu(self.ctx, t)
        kites(self.ctx, t)
        self.ctx.set_source_surface(self.front, 0, 0)
        self.ctx.paint()
        self.surface.flush()
        return cv2.cvtColor(self.buf, cv2.COLOR_BGRA2RGB)


def render(out: Path) -> Path:
    scene = Scene()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wav, part = Path(tmp) / "bed.wav", out.with_name(out.stem + ".part.mp4")
        anim._write_wav(wav, anim._mix([], MUSIC, SECONDS, False))
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(wav), "-map", "0:v", "-map", "1:a", "-t", f"{SECONDS:.3f}", "-c:v", "libx264", "-preset", "veryfast",
               "-crf", "20", "-maxrate", "11M", "-bufsize", "22M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
               "-movflags", "+faststart", str(part)]
        with subprocess.Popen(cmd, stdin=subprocess.PIPE) as ff:
            for n in range(round(SECONDS * FPS)):
                ff.stdin.write(scene.frame(n / FPS).tobytes())
        if ff.returncode != 0:
            raise SystemExit("ffmpeg failed")
        part.replace(out)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--stills")
    ap.add_argument("--at", default="0,1.2,5.5")
    args = ap.parse_args()
    if args.stills:
        scene = Scene()
        for at in args.at.split(","):
            Image.fromarray(scene.frame(float(at))).save(Path(args.stills) / f"t{float(at):05.2f}.png")
    if args.out:
        print(render(Path(args.out)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
