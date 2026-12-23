"""Shadow-puppet (tholu bommalata) film of the Vinayaka fruit story, cut to the narration.
A sample for the owner to judge (2026-12-23): nothing here posts anything.

  python3 channels/stories/ganesha_fruit_film.py --audio voice.wav --starts starts.json --out film.mp4
  python3 channels/stories/ganesha_fruit_film.py --audio voice.wav --starts starts.json --stills DIR
"""

from __future__ import annotations

import argparse
import contextlib
import itertools
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import cairocffi as cairo
import cv2
import numpy as np
from PIL import Image, ImageDraw

from channels.engine import reels
from channels.stories import puppets as p
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1080, 1920, 24
STORY = Path(__file__).with_name("ganesha_fruit.json")
PANEL_TOP, TEXT_WIDTH = 300, 920


def clamp(v: float) -> float:
    return min(1.0, max(0.0, v))


def smooth(v: float) -> float:
    v = clamp(v)
    return v * v * (3 - 2 * v)


@contextlib.contextmanager
def at(ctx, x, y, s: float = 1.0, flip: bool = False):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(-s if flip else s, s)
    try:
        yield
    finally:
        ctx.restore()


# ---------------------------------------------------------------- the seven scenes
def worlds(ctx, cx, cy, t: float, grow: float) -> None:
    """a turning wheel of worlds: the thing to be circled"""
    if grow <= 0:
        return
    with at(ctx, cx, cy, grow):
        for r, n, speed, size, colour in ((258, 40, 0.5, 7, p.GOLD), (402, 60, -0.35, 8, p.RED)):
            p.dots(ctx, p.on_ellipse(0, 0, r, r, n, t * speed, t * speed + p.TAU * (n - 1) / n), size, colour)
        for i, colour in enumerate((p.BLUE, p.GREEN, p.ORANGE, p.TEAL, p.RED, p.YELLOW, p.PINK, p.BROWN)):
            a = i * p.TAU / 8 + t * 0.55
            x, y = 330 * math.cos(a), 330 * math.sin(a)
            p.circle(ctx, x, y, 44)
            p.leather(ctx, colour, 4)
            p.dots(ctx, p.on_ellipse(x, y, 30, 30, 9, -t, -t + p.TAU * 8 / 9), 3.6)
            p.circle(ctx, x, y, 13)
            p.leather(ctx, p.CREAM, 3)


def scene_fruit(ctx, t, u, d) -> None:
    with at(ctx, 540, 1400, 1.35):
        p.kailasa(ctx, t)
    p.cloud(ctx, 190 + 16 * u, 800, 0.95)
    p.cloud(ctx, 930 - 14 * u, 700, 0.7)
    with at(ctx, 540, 1400):
        p.ledge(ctx, 1010)
    rise = smooth(u / 0.9)
    with at(ctx, 305, 1400 + 40 * (1 - rise), 1.12):
        p.shiva(ctx, t)
    with at(ctx, 795, 1400 + 40 * (1 - rise), 1.1):
        p.parvati(ctx, t)
    with at(ctx, 560, 700 + 12 * math.sin(t * 2.2), 1.18 + 0.07 * smooth((u - 2.6) / 0.8)):
        p.mango(ctx, t)


def scene_claim(ctx, t, u, d) -> None:
    with at(ctx, 540, 1460, 1.3):
        p.kailasa(ctx, t)
    with at(ctx, 540, 1460):
        p.ledge(ctx, 1040)
    enter = smooth(u / 0.55)
    hop, hop2 = abs(math.sin(u * 5.6)) * 30, abs(math.sin(u * 5.6 + 1.6)) * 30
    with at(ctx, 290 - 380 * (1 - enter), 1460 - hop, 1.14):
        p.vinayaka(ctx, t, cheer=0.5 + 0.2 * math.sin(u * 7))
    with at(ctx, 815 + 380 * (1 - enter), 1460 - hop2, 1.17):
        p.kumara(ctx, t, reach=1.0)
    with at(ctx, 550, 740 + 16 * math.sin(t * 2.6), 1.2):
        p.mango(ctx, t)


def scene_test(ctx, t, u, d) -> None:
    worlds(ctx, 540, 930, t, smooth((u - 0.2) / 0.9))
    with at(ctx, 540, 1150):
        p.ledge(ctx, 560)
    with at(ctx, 540, 1150, 0.95):
        p.shiva(ctx, t)
    with at(ctx, 398, 790 + 8 * math.sin(t * 2.5), 0.66):
        p.mango(ctx, t)
    nod = 0.05 * math.sin(u * 4)
    with at(ctx, 228, 1610, 0.86):
        p.vinayaka(ctx, t, head_tilt=nod)
    with at(ctx, 850, 1610, 0.95):
        p.kumara(ctx, t, reach=smooth((u - 2.8) / 0.5) * 0.9)


def scene_peacock(ctx, t, u, d) -> None:
    for y, s, v, x0 in ((720, 0.95, 430, 260), (980, 0.62, 640, 980), (1330, 1.1, 560, 620), (640, 0.5, 340, 1150)):
        p.cloud(ctx, (x0 - v * u) % 1500 - 200, y, s)
    with at(ctx, 215, 1665, 0.7):
        p.vinayaka(ctx, t, head_tilt=0.1 * smooth((u - 1.0) / 0.6))
    lift = smooth(u / 1.0)
    v = clamp((u - 1.05) / (d - 1.45))
    x = 610 - 60 * lift + 1150 * v**2.1
    y = 1365 - 350 * lift - 300 * v + 13 * math.sin(t * 9)
    if v > 0.12:
        for k, dy in enumerate((-190, -90, 30, 120)):
            start = x - 430 - 60 * (k % 2)
            p.stroke_curve(ctx, (start - 260 * v, y + dy), (start - 180 * v, y + dy), (start - 90 * v, y + dy),
                           (start, y + dy), 8, p.CREAM)
    with at(ctx, x, y, 1.12):
        p.peacock(ctx, t, flap=0.42 * math.sin(t * 11) - 0.1)


def scene_mouse(ctx, t, u, d) -> None:
    with at(ctx, 540, 1540, 1.45):
        p.kailasa(ctx, t)
    with at(ctx, 540, 1540):
        p.ledge(ctx, 1050)
    with at(ctx, 345, 1540, 1.5):
        p.vinayaka(ctx, t, head_tilt=0.11 * math.sin(u * 2.4))
    pop = smooth((u - (d - 1.4)) / 0.4)  # in as the words "little mouse" are said
    if pop > 0:
        hop = abs(math.sin((u - (d - 1.0)) * 9)) * 34 if u > d - 1.0 else 0.0
        with at(ctx, 815 + 420 * (1 - pop), 1536 - hop, 2.0):
            p.mouse(ctx, t)


def scene_circle(ctx, t, u, d) -> None:
    turning = min(3.5, d - 2.0)
    progress = clamp(u / turning)
    theta = math.pi / 2 + 3 * p.TAU * progress
    x, y = 540 + 392 * math.cos(theta), 1290 + 190 * math.sin(theta)
    size = 0.68 + 0.17 * math.sin(theta)
    done = u >= turning
    worlds(ctx, 552, 1000, t, 0.92 * smooth((u - turning - 0.1) / 0.8))

    def child() -> None:
        with at(ctx, x, y, size):
            p.vinayaka(ctx, t, walk=0.0 if done else t * 15, folded=done)

    for i, lamp_x in enumerate((300, 540, 780)):  # one lamp lights for each round
        lit = clamp((3 * progress - (i + 1) + 0.12) / 0.12)
        if lit > 0:
            with at(ctx, lamp_x, 1692, 0.92):
                p.diya(ctx, t, lit, i * 2.0)
    behind = math.sin(theta) < 0
    if behind:
        child()
    with at(ctx, 540, 1215):
        p.ledge(ctx, 720)
    with at(ctx, 392, 1215, 0.84):
        p.shiva(ctx, t)
    with at(ctx, 722, 1215, 0.82):
        p.parvati(ctx, t, joy=1.0 if done else 0.0)
    if not behind:
        child()


def petals(ctx, u: float) -> None:
    rng = np.random.default_rng(7)
    for i in range(90):
        x0, phase = rng.uniform(0, W), rng.uniform(0, p.TAU)
        speed, size, head = rng.uniform(260, 460), rng.uniform(11, 19), rng.uniform(0, 1100)
        y = 420 - head + speed * u
        if 240 < y < 1700:
            p.ellipse(ctx, x0 + 42 * math.sin(u * 2.1 + phase), y, size, size * 0.55, phase + u * 3)
            p.leather(ctx, (p.ORANGE, p.YELLOW, p.RED)[i % 3], 1.6)


def scene_win(ctx, t, u, d) -> None:
    with at(ctx, 540, 1110, 1.1):
        p.kailasa(ctx, t)
    with at(ctx, 305, 1110, 0.76):
        p.shiva(ctx, t)
    with at(ctx, 800, 1110, 0.74):
        p.parvati(ctx, t, joy=1.0)
    with at(ctx, 540, 1110):
        p.ledge(ctx, 930)
    hop = abs(math.sin(u * 4.2)) * 22
    with at(ctx, 525, 1540 - hop, 1.2):
        p.vinayaka(ctx, t, cheer=1.0, holding=True)
    with at(ctx, 885, 1575, 1.12):
        p.mouse(ctx, t)
    with at(ctx, 130, 1600, 0.9):
        p.diya(ctx, t, 1.0, 1.0)
    petals(ctx, u)


SCENES = (scene_fruit, scene_claim, scene_test, scene_peacock, scene_mouse, scene_circle, scene_win)


# ---------------------------------------------------------------- words
def fit_lines(text: str) -> tuple[int, list[str]]:
    words = text.split()
    options = [([text], 128)] + [([" ".join(words[:i]), " ".join(words[i:])], 100) for i in range(1, len(words))]
    best = None
    for lines, size in options:
        while size > 48 and max(font(size, 750).getlength(line) for line in lines) > TEXT_WIDTH:
            size -= 2
        score = size * (1.0 if len(lines) == 1 else 0.88)  # two lines only if clearly bigger
        if best is None or score > best[0]:
            best = (score, size, lines)
    return best[1], best[2]


def words_panel(text: str, ask: bool = False) -> Image.Image:
    image = Image.new("RGBA", (W, H))
    draw = ImageDraw.Draw(image)
    size, lines = fit_lines(text)
    face, small = font(size, 750), font(50, 600)
    line_h = round(size * 1.34)
    width = max([face.getlength(line) for line in lines] + ([small.getlength(reels.ASK)] if ask else [])) + 104
    width = min(max(width, 700), 1004)
    height = 40 + line_h * len(lines) + (104 if ask else 0)
    box = [540 - width / 2, PANEL_TOP, 540 + width / 2, PANEL_TOP + height]
    draw.rounded_rectangle(box, 34, fill=(96, 18, 26, 240), outline=(238, 182, 62, 255), width=7)
    draw.rounded_rectangle([box[0] + 15, box[1] + 15, box[2] - 15, box[3] - 15], 22,
                           outline=(238, 182, 62, 215), width=2)
    for i, line in enumerate(lines):
        draw.text((540, PANEL_TOP + 20 + line_h * (i + 0.5)), line, font=face, fill=(255, 241, 204, 255), anchor="mm")
    if ask:
        y = PANEL_TOP + height - 104
        draw.line([(box[0] + 90, y + 4), (box[2] - 90, y + 4)], fill=(238, 182, 62, 230), width=3)
        draw.text((540, y + 52), reels.ASK, font=small, fill=(255, 208, 112, 255), anchor="mm")
    return image


class Overlay:
    """a picture with alpha, laid over a frame: only the part that has something in it is touched"""

    def __init__(self, bgra: np.ndarray):
        """bgra is premultiplied"""
        alpha = cv2.extractChannel(bgra, 3)
        x, y, w, h = cv2.boundingRect(alpha)
        self.box = (slice(y, y + h), slice(x, x + w))
        self.paint = cv2.cvtColor(bgra[self.box], cv2.COLOR_BGRA2BGR)
        self.alpha = alpha[self.box].copy()

    @classmethod
    def from_image(cls, image: Image.Image) -> Overlay:
        rgba = np.asarray(image).copy()
        alpha = cv2.extractChannel(rgba, 3)
        paint = cv2.multiply(cv2.cvtColor(rgba, cv2.COLOR_RGBA2BGR), cv2.cvtColor(alpha, cv2.COLOR_GRAY2BGR),
                             scale=1 / 255)
        return cls(np.dstack([paint, alpha]))

    def over(self, frame: np.ndarray, strength: float = 1.0) -> None:
        if strength <= 0:
            return
        paint, alpha = self.paint, self.alpha
        if strength < 1:
            paint = cv2.convertScaleAbs(paint, alpha=strength)
            alpha = cv2.convertScaleAbs(alpha, alpha=strength)
        keep = cv2.cvtColor(cv2.bitwise_not(alpha), cv2.COLOR_GRAY2BGR)
        under = cv2.multiply(frame[self.box], keep, scale=1 / 255)
        frame[self.box] = cv2.add(under, paint)


# ---------------------------------------------------------------- picture
def canvas(width: int, height: int):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width, height)
    pixels = np.frombuffer(surface.get_data(), np.uint8).reshape(height, width, 4)
    return surface, cairo.Context(surface), pixels


def clear(ctx) -> None:
    ctx.save()
    ctx.set_operator(cairo.OPERATOR_CLEAR)
    ctx.paint()
    ctx.restore()


def backdrop() -> np.ndarray:
    """the cloth screen with the lamp behind it (BGR)"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    far = np.clip(np.hypot((xx - W / 2) / 780.0, (yy - 940) / 1190.0), 0, 1)
    stops = [0.0, 0.4, 0.74, 1.0]
    colours = [(255, 233, 168), (251, 189, 90), (208, 110, 40), (112, 36, 22)]
    image = np.dstack([np.interp(far, stops, [c[k] for c in colours]) for k in (2, 1, 0)]).astype(np.float32)
    rng = np.random.default_rng(3)
    grain = cv2.GaussianBlur(rng.standard_normal((H // 2, W // 2)).astype(np.float32), (0, 0), 0.8)
    rows = cv2.resize(rng.standard_normal((H // 3, 1)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
    columns = cv2.resize(rng.standard_normal((1, W // 3)).astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
    texture = 1 + 0.04 * cv2.resize(grain, (W, H)) + 0.011 * (rows + columns)
    return np.clip(image * texture[..., None], 0, 255).astype(np.uint8)


def proscenium() -> Overlay:
    """the torana above, the stage rail below and the posts at the sides"""
    surface, ctx, pixels = canvas(W, H)
    wood = p.rgb("47120f")
    for x in (0, W - 16):
        ctx.rectangle(x, 0, 16, H)
        ctx.set_source_rgb(*wood)
        ctx.fill()
    ctx.rectangle(0, 1716, W, H - 1716)
    ctx.set_source_rgb(*wood)
    ctx.fill()
    for y, thick in ((1716, 13), (1741, 5)):
        ctx.rectangle(0, y, W, thick)
        ctx.set_source_rgb(*p.GOLD)
        ctx.fill()
    p.dots(ctx, [(x, 1774) for x in range(30, W, 42)], 7, p.GOLD)
    p.torana(ctx, W)
    surface.flush()
    return Overlay(pixels.copy())


class Film:
    def __init__(self, starts: list[float], length: float):
        story = json.loads(STORY.read_text(encoding="utf-8"))
        self.cuts = [0.0] + [s - 0.22 for s in starts[1:]] + [length]
        self.length = length
        self.screen = backdrop()
        self.frame_art = proscenium()
        self.surface, self.ctx, self.art = canvas(W, H)
        self.lamp_surface, self.lamp_ctx, self.lamp_art = canvas(W, 300)
        captions = [scene["caption"] for scene in story["scenes"]]
        self.panels = [words_panel(text) for text in captions]
        self.ask_panel = words_panel(captions[-1], ask=True)
        for panel in [*self.panels, self.ask_panel]:
            problems = reels.covered(panel)
            if problems:
                raise SystemExit(f"words would be covered: {problems}")
        self.words = [Overlay.from_image(panel) for panel in self.panels]
        self.ask_words = Overlay.from_image(self.ask_panel)

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(SCENES)) if t >= self.cuts[i])
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        glow = 1.0 + 0.018 * math.sin(t * 9.1) + 0.012 * math.sin(t * 23.3) + 0.008 * math.sin(t * 3.7)
        image = cv2.convertScaleAbs(self.screen, alpha=glow)

        clear(self.ctx)
        SCENES[k](self.ctx, t, u, d)
        self.surface.flush()
        art = self.art
        fade = 1.0
        if k > 0:
            fade = min(fade, u / 0.22)
        if k < len(SCENES) - 1:
            fade = min(fade, (d - u) / 0.17)
        if fade < 1:
            art = cv2.convertScaleAbs(art, alpha=clamp(fade))

        alpha = cv2.extractChannel(art, 3)
        # the soft shadow a puppet throws where it does not quite touch the cloth
        small = cv2.GaussianBlur(cv2.resize(alpha, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 5)
        shade = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
        shade = cv2.bitwise_not(cv2.convertScaleAbs(shade, alpha=0.3))
        image = cv2.multiply(image, cv2.cvtColor(shade, cv2.COLOR_GRAY2BGR), scale=1 / 255)
        # lamp light comes through the leather, so the paint takes some of the screen's colour
        paint = cv2.cvtColor(art, cv2.COLOR_BGRA2BGR)
        lit = cv2.multiply(paint, image, scale=1.12 / 255)
        paint = cv2.addWeighted(paint, 0.7, lit, 0.3, 0)
        behind = cv2.multiply(image, cv2.cvtColor(cv2.bitwise_not(alpha), cv2.COLOR_GRAY2BGR), scale=1 / 255)
        image = cv2.add(behind, paint)

        self.frame_art.over(image)
        clear(self.lamp_ctx)
        for i, x in enumerate((140, 340, 540, 740, 940)):
            with at(self.lamp_ctx, x, 1868 - 1620, 0.92):
                p.diya(self.lamp_ctx, t, 1.0, i * 1.7)
        self.lamp_surface.flush()
        band = image[1620:1920]
        keep = cv2.cvtColor(cv2.bitwise_not(cv2.extractChannel(self.lamp_art, 3)), cv2.COLOR_GRAY2BGR)
        image[1620:1920] = cv2.add(cv2.multiply(band, keep, scale=1 / 255),
                                   cv2.cvtColor(self.lamp_art, cv2.COLOR_BGRA2BGR))

        shown = 1.0 if k == 0 else smooth((u - 0.08) / 0.25)
        if k == len(SCENES) - 1 and u > 2.0:
            asked = smooth((u - 2.0) / 0.35)
            self.words[k].over(image, 1.0 - asked)
            self.ask_words.over(image, asked)
        else:
            if k < len(SCENES) - 1:
                shown = min(shown, clamp((d - u) / 0.12))
            self.words[k].over(image, shown)
        return image


# ---------------------------------------------------------------- sound
def tone(rate: int, seconds: float, partials, decay: float, attack: float = 0.012) -> np.ndarray:
    t = np.arange(int(seconds * rate)) / rate
    wave_ = sum(level * np.sin(2 * np.pi * f * t + i) * np.exp(-t * decay * (1 + 0.6 * i))
                for i, (f, level) in enumerate(partials))
    return (wave_ * np.minimum(1.0, t / attack)).astype(np.float32)


def add(track: np.ndarray, rate: int, when: float, sound: np.ndarray, level: float) -> None:
    start = int(when * rate)
    if start >= len(track):
        return
    piece = sound[: len(track) - start]
    peak = float(np.max(np.abs(sound))) or 1.0
    track[start : start + len(piece)] += piece * (level / peak)


def bed(n: int, rate: int, cuts: list[float], turning: float | None = None) -> np.ndarray:
    """a quiet tanpura with a few bells and the sound of wings, all made here"""
    drone = np.zeros(n, np.float32)
    strings = (220.0, 293.66, 293.66, 146.83)  # pa, sa, sa, low sa
    plucks = [tone(rate, 3.0, [(f * k, 1 / k**1.2) for k in range(1, 8)], 0.55, 0.05) for f in strings]
    step = 0.0
    i = 0
    while step < n / rate:
        add(drone, rate, step, plucks[i % 4], 0.5)
        step += 0.72
        i += 1
    drone *= 10 ** (-37 / 20) / (float(np.sqrt(np.mean(drone**2))) or 1.0)
    track = drone
    bell = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.45), (f * 5.4, 0.2)], 2.8, 0.004)
            for f in (587.33, 739.99, 880.0, 1174.66)}
    add(track, rate, 0.05, bell[587.33], 0.09)
    for cut in cuts[1:-1]:
        add(track, rate, cut + 0.05, bell[880.0], 0.045)
    # wings as the peacock takes off and leaves
    rng = np.random.default_rng(5)
    for when, seconds in ((cuts[3] + 0.15, 1.0), (cuts[3] + 1.2, 1.5)):
        noise = np.fft.rfft(rng.standard_normal(int(seconds * rate)))
        freqs = np.fft.rfftfreq(int(seconds * rate), 1 / rate)
        noise *= np.exp(-(((freqs - 700) / 500) ** 2))
        rush = np.fft.irfft(noise, int(seconds * rate)).astype(np.float32)
        t = np.arange(len(rush)) / rate
        rush *= (np.sin(np.pi * t / seconds) ** 2) * (0.65 + 0.35 * np.sin(2 * np.pi * 7 * t))
        add(track, rate, when, rush, 0.07)
    # one bell for each round, then the happy end
    turning = turning or min(3.5, cuts[6] - cuts[5] - 2.0)
    for k, f in enumerate((587.33, 739.99, 880.0), start=1):
        add(track, rate, cuts[5] + turning * k / 3, bell[f], 0.08)
    for k, f in enumerate((587.33, 739.99, 880.0, 1174.66)):
        add(track, rate, cuts[6] + 0.05 + 0.13 * k, bell[f], 0.085)
    fade = int(0.9 * rate)
    track[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return track


def read_wav(path: Path) -> tuple[np.ndarray, int]:
    with wave.open(str(path)) as f:
        rate = f.getframerate()
        data = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
        return data.reshape(-1, f.getnchannels()).mean(axis=1), rate


def write_wav(path: Path, data: np.ndarray, rate: int) -> None:
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes((np.clip(data, -0.98, 0.98) * 32767).astype(np.int16).tobytes())


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--starts", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    args = ap.parse_args()
    voice, rate = read_wav(args.audio)
    length = len(voice) / rate
    film = Film(json.loads(args.starts.read_text()), length)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [
            (a + b) / 2 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            cv2.imwrite(str(args.stills / f"at_{t:05.1f}.png"), film.frame(t))
        print("stills", [round(t, 1) for t in times], "cuts", [round(c, 2) for c in film.cuts])
        return 0

    with tempfile.TemporaryDirectory() as tmp:
        mixed = Path(tmp) / "sound.wav"
        write_wav(mixed, voice + bed(len(voice), rate, film.cuts), rate)
        encoder = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-i", str(mixed), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest",
             str(args.out)],
            stdin=subprocess.PIPE)
        total = math.ceil(length * FPS)
        for i in range(total):
            encoder.stdin.write(film.frame(min(i / FPS, length - 1e-3)).data)
        encoder.stdin.close()
        if encoder.wait():
            raise SystemExit("ffmpeg failed")
    print(f"{args.out}: {total} frames, {length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
