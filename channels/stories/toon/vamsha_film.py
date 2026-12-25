"""Sri Rama's family line, from Brahma to Rama, as a toon cartoon (owner, 2026-12-25): all forty names of
Valmiki Ramayanam, Bala Kanda sarga 70, a scene for each famous ancestor, a male narrator. A sample: nothing
here posts anything.

  python3 -m channels.stories.toon.vamsha_film --audio voice_yt.wav --cues cues_yt.json --stills DIR [--at hook:0.5]
  python3 -m channels.stories.toon.vamsha_film --audio voice_yt.wav --cues cues_yt.json --work DIR --shots 0,2,4
  python3 -m channels.stories.toon.vamsha_film --audio voice_yt.wav --cues cues_yt.json --work DIR --out film.mp4
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import resample_poly

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import Overlay
from channels.stories.toon import cast, homes, ramayana, trance
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    ball,
    bead,
    camera,
    lathe,
    place,
    project,
    rgb,
    rock,
    rx,
    torus,
    tube,
    v3,
)
from channels.stories.toon.film import FPS, Shot, clamp, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY, DUSK
from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920

NAMES = ("బ్రహ్మదేవుడు", "మరీచి", "కశ్యపుడు", "వివస్వంతుడు", "వైవస్వత మనువు", "ఇక్ష్వాకుడు", "కుక్షి", "వికుక్షి", "బాణుడు",
         "అనరణ్యుడు", "పృథువు", "త్రిశంకుడు", "ధుంధుమారుడు", "యువనాశ్వుడు", "మాంధాత", "సుసంధి", "ధ్రువసంధి", "భరతుడు",
         "అసితుడు", "సగరుడు", "అసమంజుడు", "అంశుమంతుడు", "దిలీపుడు", "భగీరథుడు", "కకుత్స్థుడు", "రఘువు", "ప్రవృద్ధుడు",
         "శంఖణుడు", "సుదర్శనుడు", "అగ్నివర్ణుడు", "శీఘ్రగుడు", "మరుడు", "ప్రశుశ్రుకుడు", "అంబరీషుడు", "నహుషుడు", "యయాతి",
         "నాభాగుడు", "అజుడు", "దశరథుడు", "శ్రీరామచంద్రుడు")

ORDER = ("hook", "chain", "brahma", "surya", "manu", "ikshvaku", "three", "anaranya", "trishanku", "dhundhu", "mandhata",
         "four", "sagara", "waiting", "bhagiratha", "raghu", "kalmasha", "ten", "dasharatha", "rama", "subscribe")

WHITE, YELLOW = (255, 255, 255, 255), (255, 216, 50, 255)
INKED, GOLD_T, MAROON_T = (36, 14, 16, 255), (242, 182, 52, 255), (118, 18, 34, 255)


def look(top, low, fog=None, sun=(0.56, 0.50, 0.40), sky=(0.60, 0.66, 0.78), ground=(0.56, 0.47, 0.42), start=12.0,
         scale=40.0) -> dict:
    return {"top": rgb(*top), "low": rgb(*low), "fog": rgb(*(fog or low)), "fog_start": start, "fog_scale": scale,
            "fog_most": 0.8, "sun": v3(*sun), "sky_light": v3(*sky), "ground_light": v3(*ground)}


COSMIC = look((14, 12, 48), (104, 62, 140), (76, 48, 116), sun=(0.60, 0.50, 0.46), sky=(0.62, 0.60, 0.84),
              ground=(0.58, 0.46, 0.60), start=16.0)
BLOOD = look((30, 6, 20), (204, 66, 40), (130, 34, 36), sun=(0.62, 0.40, 0.30), sky=(0.60, 0.42, 0.50),
             ground=(0.56, 0.34, 0.32))
GOLDEN = look((244, 128, 58), (255, 232, 158), (255, 200, 120), sun=(0.58, 0.48, 0.32), sky=(0.70, 0.60, 0.55),
              ground=(0.62, 0.48, 0.36), start=14.0)
STORM = look((40, 52, 80), (138, 160, 180), (110, 130, 154), sun=(0.46, 0.48, 0.50), sky=(0.60, 0.66, 0.80),
             ground=(0.40, 0.46, 0.56))
NIGHT = look((8, 14, 44), (44, 70, 128), (36, 56, 104), sun=(0.44, 0.48, 0.60), sky=(0.58, 0.64, 0.86),
             ground=(0.40, 0.40, 0.56), start=16.0)


# ---------------------------------------------------------------- words on the picture
def layer(paint) -> Overlay:
    image = Image.new("RGBA", (W, H))
    paint(ImageDraw.Draw(image))
    problems = reels.covered(image)
    if problems:
        raise SystemExit(f"words would be covered: {problems}")
    return Overlay.from_image(image)


def fitted(text: str, size: int, width: float, weight: int = 800):
    while size > 30 and font(size, weight).getlength(text) > width:
        size -= 2
    return font(size, weight), size


def stroked(d: ImageDraw.ImageDraw, at, text: str, size: int, fill, width: float = 790, edge=INKED) -> None:
    f, size = fitted(text, size, width)
    d.text(at, text, font=f, fill=fill, anchor="mm", stroke_width=max(5, size // 10), stroke_fill=edge)


def caption(text: str, size: int = 92, fill=WHITE, y: int = 1385) -> Overlay:
    """one or two lines, centred on y, raised if the lowest letter would pass the safe bottom"""
    lines = text.split("\n")
    step = size * 1.25

    def paint(d):
        places = [(540, y + (i - (len(lines) - 1) / 2) * step) for i in range(len(lines))]
        f, fit = fitted(max(lines, key=lambda x: font(size, 800).getlength(x)), size, 790)
        lowest = max(d.textbbox(at, line, font=f, anchor="mm", stroke_width=max(5, fit // 10))[3]
                     for at, line in zip(places, lines, strict=True))
        lift = max(0, lowest - 1496)
        for (x, at), line in zip(places, lines, strict=True):
            d.text((x, at - lift), line, font=f, fill=fill, anchor="mm", stroke_width=max(5, fit // 10), stroke_fill=INKED)

    return layer(paint)


def dots(d: ImageDraw.ImageDraw, upto: int, y: int = 484) -> None:
    """the forty generations as a row of beads, lit up to this one"""
    d.line([(92, y), (988, y)], fill=(255, 226, 150, 150), width=4)
    for i in range(40):
        x = 92 + i * 896 / 39
        r = 13 if i == upto - 1 else 7.5
        fill = YELLOW if i < upto else (96, 62, 62, 255)
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=INKED, width=3)


def badge(num: int, name: str) -> Overlay:
    """the name plate at the top: the generation's number, the name, and how far down the line it is"""

    def paint(d):
        f, _ = fitted(name, 82, 640)
        wide = max(520, f.getlength(name) + 250)
        left, right = 540 - wide / 2, 540 + wide / 2
        d.rounded_rectangle([left, 312, right, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.ellipse([left + 8, 320, left + 128, 440], fill=GOLD_T, outline=INKED, width=4)
        d.text((left + 68, 380), str(num), font=font(70, 900), fill=MAROON_T, anchor="mm")
        d.text(((left + 138 + right - 20) / 2, 378), name, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INKED)
        dots(d, num)

    return layer(paint)


def title(text: str, upto: int = 0, size: int = 84) -> Overlay:
    def paint(d):
        f, _ = fitted(text, size, 780)
        wide = f.getlength(text) + 110
        d.rounded_rectangle([540 - wide / 2, 312, 540 + wide / 2, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.text((540, 378), text, font=f, fill=YELLOW, anchor="mm", stroke_width=3, stroke_fill=INKED)
        if upto:
            dots(d, upto)

    return layer(paint)


# ---------------------------------------------------------------- portraits for the roll calls
def portrait_of(spec: dict) -> Soup:
    return vc.person(0.0, "down", "down", skin=spec["skin"], dhoti=spec["cloth"], sash=spec["sash"], hair=spec["hair"],
                     moustache=spec["hair"], beard=spec["beard"], beard_len=spec["beard_len"], crown_k=spec["crown"],
                     turn=spec["turn"], rudraksha=spec["sage"], jata=False)


def specs() -> dict[int, dict]:
    """a different face for each king shown in a roll call"""
    skins = (rgb(248, 206, 170), rgb(232, 180, 140), rgb(214, 160, 122), rgb(244, 196, 150), rgb(198, 142, 106))
    cloths = (rgb(196, 40, 48), rgb(40, 120, 90), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130), rgb(240, 196, 40))
    black, grey, white = rgb(34, 22, 20), rgb(150, 142, 136), rgb(236, 232, 224)
    beards = (None, black, None, grey, black, white, None, black, grey, None)
    out = {}
    for n, num in enumerate((7, 8, 9, 16, 17, 18, 19, 21, 22, 23, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37)):
        beard = beards[n % len(beards)]
        out[num] = {"skin": skins[(n * 2) % 5], "cloth": cloths[n % 6], "sash": cloths[(n + 3) % 6], "beard": beard,
                    "hair": beard if beard is not None and n % 2 else black, "beard_len": 0.03 + 0.03 * (n % 3),
                    "crown": (1.0, 0.86, 1.1, 0.94)[n % 4], "turn": (-0.22, 0.0, 0.22, -0.10, 0.12)[n % 5], "sage": num == 19}
    return out


def portrait(renderer: Renderer, spec: dict, top, low, size: int) -> np.ndarray:
    """one face in a gold ring, premultiplied BGRA"""
    eye, target = v3(0.0, 1.46, 6.4), v3(0.0, 1.42, 0.0)
    image = renderer.render([portrait_of(spec).arrays()], camera(eye, target, 30), eye, (0, 1.4, 0), 2.0,
                            look(top, low, start=40.0, sun=(0.56, 0.48, 0.42)))
    px = H / (2 * 6.4 * math.tan(math.radians(15)))  # pixels in one unit at the face
    cy, half = int(H / 2 - 0.03 * px), int(0.56 * px)
    return ringed(cv2.resize(image[cy - half: cy + half, 540 - half: 540 + half], (size, size), interpolation=cv2.INTER_AREA))


def medallions(renderer: Renderer, size: int = 360) -> dict[int, np.ndarray]:
    """each king's face in a gold ring, premultiplied BGRA"""
    backs = (((150, 32, 56), (240, 120, 70)), ((20, 80, 120), (110, 190, 200)), ((56, 30, 110), (190, 110, 170)),
             ((20, 90, 62), (170, 200, 110)), ((150, 80, 20), (250, 196, 90)))
    return {num: portrait(renderer, spec, *backs[n % len(backs)], size) for n, (num, spec) in enumerate(specs().items())}


def ringed(crop: np.ndarray) -> np.ndarray:
    size = crop.shape[0]
    big = size * 3
    mask = Image.new("L", (big, big))
    ImageDraw.Draw(mask).ellipse([0, 0, big - 1, big - 1], fill=255)
    ring = Image.new("RGBA", (big, big))
    d = ImageDraw.Draw(ring)
    d.ellipse([0, 0, big - 1, big - 1], outline=INKED, width=int(big * 0.022))
    d.ellipse([big * 0.018, big * 0.018, big * 0.982, big * 0.982], outline=GOLD_T, width=int(big * 0.045))
    d.ellipse([big * 0.062, big * 0.062, big * 0.938, big * 0.938], outline=(120, 64, 16, 255), width=int(big * 0.010))
    mask = np.asarray(mask.resize((size, size), Image.LANCZOS))
    ring = np.asarray(ring.resize((size, size), Image.LANCZOS))
    a = ring[..., 3:].astype(np.float32) / 255
    paint = crop.astype(np.float32) * (1 - a) + ring[..., 2::-1].astype(np.float32) * a
    alpha = np.maximum(mask, ring[..., 3]).astype(np.float32)
    return np.dstack([paint * (alpha[..., None] / 255), alpha]).astype(np.uint8)


def stamp(frame: np.ndarray, picture: np.ndarray, cx: float, cy: float, scale: float = 1.0) -> None:
    """lay a premultiplied BGRA picture over the frame, its middle at (cx, cy)"""
    if scale <= 0.02:
        return
    if abs(scale - 1) > 1e-3:
        picture = cv2.resize(picture, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)
    h, w = picture.shape[:2]
    x, y = round(cx - w / 2), round(cy - h / 2)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    part = picture[y0 - y: y1 - y, x0 - x: x1 - x]
    keep = cv2.cvtColor(cv2.bitwise_not(part[..., 3]), cv2.COLOR_GRAY2BGR)
    under = cv2.multiply(frame[y0:y1, x0:x1], keep, scale=1 / 255)
    frame[y0:y1, x0:x1] = cv2.add(under, part[..., :3])


def pop(x: float) -> float:
    """0 until it comes, then a little past full size and back"""
    if x <= 0:
        return 0.0
    k = min(1.0, x / 0.32)
    return 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2


def label(text: str, size: int = 58, width: float = 330) -> np.ndarray:
    """a name under a medallion, premultiplied BGRA"""
    f, size = fitted(text, size, width)
    w, h = int(f.getlength(text)) + 40, int(size * 1.7)
    image = Image.new("RGBA", (w, h))
    ImageDraw.Draw(image).text((w / 2, h / 2), text, font=f, fill=WHITE, anchor="mm", stroke_width=max(4, size // 10),
                               stroke_fill=INKED)
    rgba = np.asarray(image).astype(np.float32)
    a = rgba[..., 3:] / 255
    return np.dstack([rgba[..., 2::-1] * a, rgba[..., 3]]).astype(np.uint8)


def number_dot(num: int, size: int = 92) -> np.ndarray:
    big = size * 3
    image = Image.new("RGBA", (big, big))
    d = ImageDraw.Draw(image)
    d.ellipse([4, 4, big - 5, big - 5], fill=MAROON_T, outline=GOLD_T, width=big // 12)
    d.text((big / 2, big / 2), str(num), font=font(int(big * 0.46), 900), fill=WHITE, anchor="mm")
    rgba = np.asarray(image.resize((size, size), Image.LANCZOS)).astype(np.float32)
    a = rgba[..., 3:] / 255
    return np.dstack([rgba[..., 2::-1] * a, rgba[..., 3]]).astype(np.uint8)


def sunburst(t: float, inner, outer, ray, centre=(540, 860)) -> np.ndarray:
    """a slowly turning painted sky for the roll calls"""
    w, h = 270, 480
    cx, cy = centre[0] / 4, centre[1] / 4
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    k = np.clip(np.hypot(xx - cx, yy - cy) / 300, 0, 1)[..., None]
    image = (np.array(inner[::-1], np.float32) * (1 - k) + np.array(outer[::-1], np.float32) * k)
    angle = np.arctan2(yy - cy, xx - cx)
    rays = ((np.sin(angle * 14 + t * 0.7) > 0.25)[..., None]) * (1 - k * 0.7)
    image = image + (np.array(ray[::-1], np.float32) - image) * rays * 0.20
    rng = np.random.default_rng(8)
    for x, y, phase in rng.uniform(0, 1, (60, 3)):
        glow = max(0.0, math.sin(t * 2.3 + phase * 12))
        if glow > 0.3:
            cv2.circle(image, (int(x * w), int(y * h)), 1, (200.0, 240.0, 255.0), -1, cv2.LINE_AA)
    return cv2.resize(np.clip(image, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)


def sparks(path, t: float, colour, n: int = 26, size: float = 0.035, speed: float = 1.1) -> Soup:
    """beads of light running along a path"""
    s = Soup()
    path = np.asarray(path, F32)
    for i in range(n):
        u = (t * speed + i / n) % 1.0
        k = u * (len(path) - 1)
        a, f = int(k), k - int(k)
        p = path[a] * (1 - f) + path[min(len(path) - 1, a + 1)] * f
        wob = v3(math.sin(i * 2.4 + t * 9), math.cos(i * 1.7 + t * 8), 0) * 0.05
        s.add(bead(p + wob, size * (0.5 + 0.7 * math.sin(math.pi * u))), colour, 1)
    return s


def burst(at, age: float, colour, n: int = 60, reach: float = 1.0, size: float = 0.04, seed: int = 3) -> Soup:
    s = Soup()
    if not 0 < age < 1.3:
        return s
    rng = np.random.default_rng(seed)
    at = np.asarray(at, F32)
    for _ in range(n):
        d = rng.normal(0, 1, 3)
        d = (d / np.linalg.norm(d)).astype(F32)
        r = reach * (1 - math.exp(-age * 3.2)) * rng.uniform(0.5, 1.2)
        s.add(bead(at + d * r + v3(0, -0.35 * age * age, 0), size * max(0.15, 1 - age / 1.3)), colour, 1)
    return s


# ---------------------------------------------------------------- the film
class Film:
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        starts = cues["starts"]
        self.order = ORDER[: len(starts)]
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.medals = medallions(self.renderer)
        self.words: list = []  # (from, to, overlay, fade)
        self.cache: dict = {}
        self.texts()

    # ------------------------------------------------ timing
    def cut(self, name: str) -> float:
        return self.cuts[self.order.index(name)]

    def mark(self, name: str, i: int) -> float:
        """seconds from the scene's cut to its i-th marked word"""
        return self.cues[name][i] - self.cut(name)

    def span(self, name: str) -> float:
        k = self.order.index(name)
        return self.cuts[k + 1] - self.cuts[k]

    def say(self, name: str, a, b, overlay: Overlay, fade: float = 0.12) -> None:
        """show a layer from a to b, seconds after the scene's cut (None: till its end)"""
        start = self.cut(name)
        self.words.append((start + a, start + (self.span(name) if b is None else b), overlay, fade))

    def chain_of(self, name: str, pieces, start: float = 0.0) -> None:
        """captions one after another: (second it starts, words, size, colour)"""
        ends = [p[0] for p in pieces[1:]] + [None]
        for (a, text, size, fill), b in zip(pieces, ends, strict=True):
            self.say(name, max(start, a), b, caption(text, size, fill))

    def badges(self, name: str, pieces) -> None:
        """name plates one after another: (second it starts, number)"""
        ends = [p[0] for p in pieces[1:]] + [None]
        for (a, num), b in zip(pieces, ends, strict=True):
            self.say(name, a, b, badge(num, NAMES[num - 1]))

    def texts(self) -> None:
        m = self.mark
        self.chain_of("hook", [(0.0, "రాముడు\nపుట్టక ముందే...", 108, WHITE), (m("hook", 1) - 0.1, "రావణుడికి శాపం!", 122, YELLOW),
                               (m("hook", 2) - 0.1, "ఎవరో తెలుసా?", 112, WHITE)])
        self.say("hook", m("hook", 2), None, layer(lambda d: stroked(d, (540, 450), "?", 250, YELLOW)))

        self.say("chain", 0.0, m("chain", 2) - 0.2, title("శ్రీరాముడి వంశం"))
        self.chain_of("chain", [(0.0, "బ్రహ్మదేవుడి నుంచి\nశ్రీరాముడి వరకు", 86, WHITE), (m("chain", 2) - 0.1, "40 తరాలు!", 150, YELLOW)])

        self.badges("brahma", [(0.0, 1), (m("brahma", 1) - 0.1, 2), (m("brahma", 2) - 0.1, 3)])
        self.chain_of("brahma", [(0.0, "సృష్టికర్త", 108, YELLOW), (m("brahma", 1) - 0.1, "బ్రహ్మ కుమారుడు", 90, WHITE),
                                 (m("brahma", 2) - 0.1, "మరీచి కుమారుడు", 90, WHITE),
                                 (m("brahma", 3) - 0.1, "దేవతలకూ దానవులకూ\nతండ్రి", 84, YELLOW)])

        self.badges("surya", [(0.0, 4)])
        self.chain_of("surya", [(0.0, "సూర్యభగవానుడు", 100, WHITE), (m("surya", 1) - 0.35, "అందుకే...\nసూర్యవంశం!", 112, YELLOW)])

        self.badges("manu", [(0.0, 5)])
        self.chain_of("manu", [(0.0, "సూర్యుడి కుమారుడు", 90, WHITE), (m("manu", 1) - 0.1, "మహా ప్రళయం!", 118, YELLOW),
                               (m("manu", 2) - 0.1, "మత్స్యావతారం\nకాపాడింది!", 100, YELLOW)])

        self.badges("ikshvaku", [(0.0, 6)])
        self.chain_of("ikshvaku", [(0.0, "మనువు కుమారుడు", 90, WHITE), (m("ikshvaku", 1) - 0.1, "అయోధ్యకు\nమొదటి రాజు!", 108, YELLOW),
                                   (m("ikshvaku", 2) - 0.1, "ఈయన పేరుతోనే\nఇక్ష్వాకు వంశం", 90, WHITE)])

        self.say("three", 0.0, None, title("7 · 8 · 9 తరాలు", 9))

        self.badges("anaranya", [(0.0, 10)])
        self.chain_of("anaranya", [(0.0, "రావణుడితో యుద్ధం!", 98, WHITE),
                                   (m("anaranya", 2) - 0.15, "“నా వంశంలో పుట్టేవాడే\nనిన్ను సంహరిస్తాడు!”", 82, YELLOW),
                                   (m("anaranya", 3) - 0.1, "శాపం!", 170, YELLOW)])

        self.badges("trishanku", [(0.0, 11), (m("trishanku", 1) - 0.1, 12)])
        self.chain_of("trishanku", [(m("trishanku", 1) - 0.1, "త్రిశంకు స్వర్గం!", 104, YELLOW),
                                    (m("trishanku", 2) - 0.1, "శరీరంతోనే\nస్వర్గానికి...", 92, WHITE),
                                    (m("trishanku", 3) - 0.1, "విశ్వామిత్రుడు\nకొత్త స్వర్గం సృష్టించాడు!", 82, YELLOW)])

        self.badges("dhundhu", [(0.0, 13)])
        self.chain_of("dhundhu", [(0.0, "భయంకర రాక్షసుడు\nధుంధు!", 96, WHITE),
                                  (m("dhundhu", 1) - 0.2, "సంహరించాడు!\nఅందుకే ఆ పేరు", 96, YELLOW)])

        self.badges("mandhata", [(0.0, 14), (m("mandhata", 1) - 0.15, 15)])
        self.chain_of("mandhata", [(m("mandhata", 1) - 0.15, "ఆయన కుమారుడు", 90, WHITE),
                                   (m("mandhata", 2) - 0.2, "భూమండలమంతా\nఏలిన చక్రవర్తి!", 100, YELLOW)])

        self.say("four", 0.0, None, title("16 నుంచి 19 తరాలు", 19))
        self.say("four", m("four", 3) - 0.1, None, caption("రాముడి తమ్ముడు కాదు!", 84, YELLOW, 1440))

        self.badges("sagara", [(0.0, 20)])
        self.chain_of("sagara", [(m("sagara", 1) - 0.1, "విషంతో సహా\nపుట్టాడు!", 100, WHITE),
                                 (m("sagara", 2) - 0.2, "అరవై వేల\nకుమారులు!", 108, YELLOW),
                                 (m("sagara", 3) - 0.1, "కపిల మహర్షి కోపం...", 92, WHITE),
                                 (m("sagara", 4) - 0.1, "భస్మం!", 160, YELLOW)])

        self.say("waiting", 0.0, None, title("21 · 22 · 23 తరాలు", 23))
        self.chain_of("waiting", [(0.0, "మోక్షం కోసం...\nగంగ దిగి రావాలి!", 88, WHITE),
                                  (m("waiting", 2) - 1.3, "తరాలు గడిచాయి...", 96, YELLOW)])

        self.badges("bhagiratha", [(0.0, 24)])
        self.chain_of("bhagiratha", [(0.0, "చివరికి...\nభగీరథుడు!", 104, YELLOW), (m("bhagiratha", 1) - 0.1, "ఘోర తపస్సు!", 108, WHITE),
                                     (m("bhagiratha", 2) - 0.1, "గంగను భూమికి\nతెచ్చాడు!", 104, YELLOW),
                                     (m("bhagiratha", 3) - 0.1, "పట్టువదలని కృషికి\nపేరు...", 90, WHITE),
                                     (m("bhagiratha", 4) - 0.1, "భగీరథ ప్రయత్నం!", 108, YELLOW)])

        self.badges("raghu", [(0.0, 25), (m("raghu", 1) - 0.1, 26)])
        self.chain_of("raghu", [(m("raghu", 2) - 0.1, "రాముడికి\nఆ పేర్లే!", 104, WHITE),
                                (m("raghu", 3) - 0.6, "కాకుత్స్థుడు\nరాఘవుడు", 108, YELLOW)])

        self.badges("kalmasha", [(0.0, 27)])
        self.chain_of("kalmasha", [(0.0, "రఘువు కుమారుడు", 90, WHITE), (m("kalmasha", 1) - 0.1, "శాపం!\nరాక్షసుడయ్యాడు", 100, YELLOW),
                                   (m("kalmasha", 2) - 0.2, "ఆయనే\nకల్మాషపాదుడు", 100, WHITE)])

        self.say("ten", 0.0, None, title("28 నుంచి 37 తరాలు", 37))

        self.badges("dasharatha", [(0.0, 38), (m("dasharatha", 1) - 0.15, 39)])
        self.chain_of("dasharatha", [(m("dasharatha", 1) - 0.15, "దశరథ మహారాజు", 100, YELLOW),
                                     (m("dasharatha", 2) - 0.1, "ఇచ్చిన మాట కోసం...", 92, WHITE),
                                     (m("dasharatha", 3) - 1.0, "ప్రాణంలాంటి కొడుకునే\nఅడవికి పంపాడు", 84, YELLOW)])

        self.badges("rama", [(0.0, 40)])
        self.chain_of("rama", [(0.0, "నలభయ్యో తరం!", 108, WHITE), (m("rama", 2) - 0.1, "రావణ సంహారం!", 112, WHITE),
                               (m("rama", 3) - 0.1, "అనరణ్యుడి శాపం\nనిజమైంది!", 100, YELLOW),
                               (m("rama", 4) - 0.1, "జై శ్రీరామ్!", 150, YELLOW)])

        if "subscribe" in self.order:
            self.say("subscribe", 0.0, None, self.end_card(True), 0.25)
        else:
            end = self.length - 3.0 - self.cut("rama")
            self.words = [(a, min(b, self.cut("rama") + end), o, f) if a < self.cut("rama") + end else (a, b, o, f)
                          for a, b, o, f in self.words]
            self.say("rama", end, None, self.end_card(False), 0.25)

    def end_card(self, youtube: bool) -> Overlay:
        def paint(d):
            d.rounded_rectangle([54, 300, 938, 1496], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
            stroked(d, (496, 370), "శ్రీరాముడి వంశం · 40 తరాలు", 62, YELLOW, 800)
            d.line([(110, 424), (882, 424)], fill=GOLD_T, width=4)
            for i, name in enumerate(NAMES):
                x, y = (96, 462 + i * 42) if i < 20 else (520, 462 + (i - 20) * 42)
                d.text((x + 54, y), f"{i + 1}.", font=font(30, 800), fill=GOLD_T, anchor="rm")
                f, _ = fitted("శ్రీరామచంద్రుడు" if i == 39 else name, 34, 340)
                d.text((x + 66, y), name, font=f, fill=YELLOW if i in (0, 39) else WHITE, anchor="lm")
            d.line([(110, 1308), (882, 1308)], fill=GOLD_T, width=4)
            if youtube:
                stroked(d, (496, 1350), "ఇలాంటి పురాణ విశేషాల కోసం", 44, WHITE, 780)
                d.rounded_rectangle([196, 1388, 796, 1482], radius=47, fill=(214, 24, 32, 255), outline=WHITE, width=5)
                d.text((524, 1434), "సబ్‌స్క్రైబ్ చేయండి", font=font(48, 800), fill=WHITE, anchor="mm")
                d.polygon([(250, 1414), (250, 1456), (288, 1435)], fill=WHITE)
            else:
                stroked(d, (496, 1420), reels.ASK, 48, YELLOW, 790)

        return layer(paint)

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d) -> Shot:
        second, third = self.mark("hook", 1) - 0.25, self.mark("hook", 2) - 0.2
        back = ease((u - second) / 0.7)
        near = ease((u - third) / (d - third))
        eye = mix(mix((0.0, 1.35, 7.6 - 0.45 * clamp(u / second)), (0.9, 2.0, 8.4), back), (0.25, 1.75, 6.8), near)
        target = mix(mix((0.0, 1.95, -0.9), (-0.1, 1.55, -0.2), back), (-0.35, 1.55, 0.3), near)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = BLOOD
        shot.add(self.ground("blood", (112, 46, 36), (84, 34, 32)))
        shake = 0.02 * math.sin(t * 40) if second + 0.8 < u < third else 0.0
        shot.add(put(vc.ravana(t, open_mouth=0.35 + 0.3 * max(0, math.sin(t * 6))), (shake, 0, -0.9), 0.0, 1.34))
        if u > second - 0.1:
            rise = ease((u - second + 0.1) / 0.6)
            king = vc.person(t, "down", "point", hair=vc.GREYHAIR, moustache=vc.GREYHAIR, beard=vc.GREYHAIR, dhoti=rgb(236, 190, 70),
                             sash=rgb(160, 30, 40), cape=rgb(40, 74, 150))
            shot.add(put(king, (-0.75, -1.9 * (1 - rise), 1.6), math.pi - 0.42, 1.0))
            hand = v3(-0.50, 1.20, 1.25)
            if u > second + 0.35:
                path = np.stack([mix(hand, (0.0, 2.3, -0.7), k) + v3(0, 0.5 * math.sin(math.pi * k), 0) for k in np.linspace(0, 1, 20)])
                shot.add(sparks(path, t, rgb(255, 208, 70), 34, 0.05, 0.9))
                shot.glows.append((tuple(hand), 0.35, 1.0))
        return shot

    def shot_chain(self, t, u, d) -> Shot:
        rama_at, count_at = self.mark("chain", 1), self.mark("chain", 2)
        down = ease((u - rama_at + 0.45) / 1.0)
        out = ease((u - count_at + 0.35) / 1.1)
        eye = mix(mix((0.0, 4.2, 3.9), (0.0, 1.45, 5.4), down), (0.0, 2.2, 11.6), out)
        target = mix(mix((0.0, 4.35, -1.4), (0.0, 1.10, 0.0), down), (0.0, 1.45, -0.4), out)
        shot = Shot(eye, target, 40, focus=(0, 1.0, 0), reach=5.0)
        shot.look = COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(put(vc.brahma(t), (0.0, 3.6, -1.6), 0.0, 0.95), vc.halo(t, (0.0, 4.75, -2.1), 0.95))
        shot.add(put(ramayana.rama(t, "bow"), (0, 0, 0)), self.kept("cloud0", lambda: vc.clouds_under(0.0, 0.0, 9, 20, -0.2, 2.0)))
        lit = ease((u - count_at + 0.1) / 1.2) if u > count_at - 0.1 else 0.0
        links = Soup()
        for i in range(40):
            k = i / 39
            p = v3(0.62 * math.sin(k * math.pi * 3.2) * math.sin(math.pi * k) ** 0.5, 3.55 - 1.55 * k, -1.45 + 1.45 * k)
            on = k <= lit or (u < count_at - 0.1 and (k * 2 - t * 0.7) % 1 < 0.25)
            links.add(bead(p, 0.075 if on else 0.045), rgb(255, 214, 80) if on else rgb(150, 120, 140), 1)
        shot.add(links)
        return shot

    def shot_brahma(self, t, u, d) -> Shot:
        second, third = self.mark("brahma", 1), self.mark("brahma", 2)
        wide = ease((u - second + 0.6) / 1.0)
        eye = mix((0.0, 2.05, 5.0 - 0.5 * clamp(u / second)), (0.0, 1.95, 7.6), wide)
        target = mix((0.0, 1.55, -0.9), (0.0, 0.98, -0.2), wide)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(put(vc.brahma(t), (0.0, 0.78, -1.0), 0.0, 1.05), vc.halo(t, (0.0, 2.0, -1.55), 0.98))
        shot.add(self.kept("cloud1", lambda: vc.clouds_under(0.0, 0.0, 12, 26, -0.4, 2.2)))
        for when, x, sage, seed in ((second, -0.68, vc.rishi(t, "bless", "hold"), 1),
                                    (third, 0.68, vc.rishi(t, "fold", "fold", beard=vc.GREYHAIR, dhoti=rgb(196, 70, 36)), 2)):
            if u > when - 0.15:
                k = pop(u - when + 0.15)
                shot.add(put(sage, (x, 0.0, 0.75), -0.22 if x > 0 else 0.22, 0.82 * k))
                shot.add(burst((x, 1.0, 0.9), u - when + 0.15, rgb(255, 224, 130), 46, 0.8, 0.035, seed))
        return shot

    def shot_surya(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-1.3, 1.45, 7.4), (0.55, 1.7, 6.8), k), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0.2), reach=4.0)
        shot.look = GOLDEN
        shot.add(vc.sun_disc(t, (0.0, 1.9, -2.4), 1.05))
        shot.add(self.kept("cloud2", lambda: vc.clouds_under(0.0, -0.05, 14, 30, -0.3, 2.4, (255, 232, 210))))
        bob = 0.035 * math.sin(t * 7)
        car = Soup()
        car.extend(put(vc.chariot(t), (0, bob, 0)))
        surya = vc.person(t, "raise", "bless", skin=rgb(255, 196, 96), dhoti=rgb(204, 36, 36), sash=rgb(255, 190, 40))
        car.extend(put(surya, (0.0, 0.62 + bob, -0.08), 0.0, 1.0))
        car.extend(vc.halo(t, (0.0, 2.02 + bob, -0.35), 0.46))
        for i, x in enumerate((-0.62, 0.0, 0.62)):
            car.extend(put(vc.horse(t, gallop=1.0, phase=i * 2.1, cloth=rgb(200, 30, 40)),
                           (x, 0.04 * abs(math.sin(t * 9 + i)), 1.05 if i == 1 else 0.82), x * 0.25, 0.60))
        shot.add(put(car, (0, 0, 0), 0.0, 0.88))
        return shot

    def shot_manu(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.55, 2.1, 6.9), (-0.35, 1.7, 6.0), k), (0.0, 0.28, 0.0), 40, focus=(0, 0.2, 0.2), reach=4.5)
        shot.look = STORM
        shot.add(vc.flood(t))
        shot.add(vc.rain(t))
        flash = math.sin(t * 2.2) > 0.985
        if flash:
            shot.look = {**STORM, "top": rgb(150, 170, 200), "low": rgb(214, 226, 240)}
        roll = 0.06 * math.sin(t * 1.9)
        boat_at, fish_at = v3(-0.42, 0.10 + 0.05 * math.sin(t * 2.1), -0.25), v3(0.20, 0.10 + 0.07 * math.sin(t * 2.6 + 1), 0.95)
        shot.add(vc.boat(t).moved(place(boat_at, -0.12, 0.92, 0.0, roll)))
        manu = vc.person(t, "raise", "fold", dhoti=rgb(240, 196, 60), sash=rgb(40, 110, 90), moustache=vc.GREYHAIR, beard=vc.GREYHAIR,
                         hair=vc.GREYHAIR)
        shot.add(manu.moved(place(boat_at + v3(0.14, -0.02, 0.02), 0.25, 0.60, 0.0, roll)))
        fish = place(fish_at, -0.20, 0.86, 0.0, 0.05 * math.sin(t * 2.6))
        shot.add(vc.matsya(t).moved(fish))
        horn = (fish @ np.array([0.77, 0.52, 0.0, 1], F32))[:3]
        prow = (place(boat_at, -0.12, 0.92, 0.0, roll) @ np.array([0.70, 0.36, 0.0, 1], F32))[:3]
        rope = [mix(horn, prow, s) + v3(0, -0.10 * math.sin(math.pi * s), 0) for s in np.linspace(0, 1, 12)]
        line = Soup()
        line.add(tube(rope, 0.016, sides=6), rgb(222, 184, 110))
        shot.add(line)
        shot.glows.append((tuple(horn), 0.30, 0.8 if u > self.mark("manu", 2) - 0.2 else 0.3))
        return shot

    def shot_ikshvaku(self, t, u, d) -> Shot:
        k = ease((u - 0.6) / (d - 1.2))
        shot = Shot(mix((0.35, 1.25, 5.0), (-0.3, 1.9, 7.8), k), mix((0.0, 1.22, 0.0), (0.0, 1.55, -2.5), k), 40,
                    focus=(0, 0.8, 0), reach=4.5)
        shot.look = DAY
        shot.add(self.kept("city", vc.city))
        for x, z, c in ((-1.55, -0.9, vc.SAFFRON), (1.55, -0.9, vc.SAFFRON), (-2.6, -3.6, rgb(200, 40, 50)), (2.6, -3.6, rgb(200, 40, 50))):
            shot.add(vc.flag(t, (x, 0, z), 2.0, c, x))
        king = vc.person(t, "raise" if u > self.mark("ikshvaku", 2) - 0.2 else "chest", "bless", dhoti=rgb(236, 140, 30),
                         sash=rgb(150, 24, 40), garland=True)
        shot.add(put(king, (0, 0, 0), 0.05 * math.sin(t * 0.9), 1.08))
        shot.add(cast.petals(u * 0.8))
        return shot

    def roll(self, t, u, spots, nums, times, colours, medal: float, text: int, name_at, name_wide: float):
        """faces popping up one by one, each as its name is said; name_at is where a name sits, from its face"""
        frame = sunburst(t, *colours)
        for (x, y), num, when in zip(spots, nums, times, strict=True):
            k = pop(u - when + 0.12)
            if k <= 0:
                continue
            bob = 4 * math.sin(t * 2.4 + num)
            stamp(frame, self.medals[num], x, y + bob, k * medal / 360 * (1 + 0.012 * math.sin(t * 3 + num)))
            key = ("label", num, text)
            if key not in self.cache:
                self.cache[key] = label(NAMES[num - 1], text, name_wide)
                self.cache[("dot", num, medal)] = number_dot(num, max(56, int(medal * 0.27)))
            stamp(frame, self.cache[("dot", num, medal)], x - medal * 0.37, y - medal * 0.37 + bob, min(1.0, k))
            stamp(frame, self.cache[key], x + name_at[0], y + name_at[1] + bob, min(1.0, k))
        return frame

    def shot_three(self, t, u, d):
        times = [self.mark("three", i) for i in range(3)]
        return self.roll(t, u, ((290, 695), (290, 1000), (290, 1305)), (7, 8, 9), times,
                         ((250, 170, 70), (110, 30, 60), (255, 230, 150)), 290, 80, (380, 0), 440)

    def shot_four(self, t, u, d):
        times = [self.mark("four", 0), self.mark("four", 1), self.mark("four", 2), self.mark("four", 4)]
        frame = self.roll(t, u, ((300, 712), (725, 712), (300, 1122), (725, 1122)), (16, 17, 18, 19), times,
                          ((70, 150, 160), (20, 36, 90), (180, 240, 230)), 300, 58, (0, 190), 380)
        said = self.mark("four", 3)
        if said - 0.1 < u < self.mark("four", 4) - 0.1:
            k = 1 + 0.05 * math.sin(t * 9)
            cv2.circle(frame, (300, 1122), int(172 * k), (50, 216, 255), 11, cv2.LINE_AA)
        return frame

    def shot_ten(self, t, u, d):
        spots = [(x, 632 + row * 188) for row in range(5) for x in (160, 590)]
        times = [self.mark("ten", i) for i in range(10)]
        return self.roll(t, u, spots, tuple(range(28, 38)), times, ((200, 90, 120), (40, 16, 70), (255, 190, 210)), 176, 52,
                         (210, 6), 250)

    def shot_anaranya(self, t, u, d) -> Shot:
        curse = self.mark("anaranya", 2)
        k = ease((u - curse + 0.5) / 0.9)
        eye = mix((0.9 - 0.5 * clamp(u / curse), 1.9, 6.6), (-0.75, 1.35, 5.2), k)
        target = mix((0.0, 1.20, -0.1), (-0.1, 1.05, 0.2), k)
        shot = Shot(eye, target, 40, focus=(0, 0.7, 0), reach=4.0)
        shot.look = BLOOD if u > curse - 0.2 else DUSK
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)))
        shot.add(self.kept("broken", self.broken))
        hit = clamp((u - curse - 1.0) / 0.3)
        shake = 0.025 * math.sin(t * 38) * hit
        shot.add(put(vc.ravana(t, open_mouth=0.5 * (1 - hit) + 0.15, right="raise"), (0.55 + shake, 0, -0.9), -0.30, 1.14))
        pose = "point" if u > curse - 0.2 else "chest"
        king = vc.person(t, "down" if u > curse - 0.2 else "out", pose, hair=vc.GREYHAIR, moustache=vc.GREYHAIR, beard=vc.GREYHAIR,
                         dhoti=rgb(232, 200, 120), sash=rgb(160, 30, 40), open_mouth=0.4 * max(0, math.sin(t * 9)) if u > curse else 0.0)
        shot.add(king.moved(place((-0.52, -0.46, 0.75), 0.55, 1.0, -0.10, 0.10)), self.kept("rubble", self.rubble))
        if u > curse:
            hand = v3(-0.02, 0.72, 0.98)
            path = np.stack([mix(hand, (0.55, 2.1, -0.8), s) + v3(0, 0.45 * math.sin(math.pi * s), 0) for s in np.linspace(0, 1, 20)])
            shot.add(sparks(path, t, rgb(255, 200, 60), 40, 0.055, 0.85))
            shot.glows.append((tuple(hand), 0.32, 1.0))
            shot.glows.append(((0.55, 2.0, -0.85), 0.8, 0.8 * hit))
        return shot

    def rubble(self) -> Soup:
        s = Soup()
        rng = np.random.default_rng(29)
        for i in range(14):
            x, z = -0.52 + rng.uniform(-0.45, 0.45), 1.02 + rng.uniform(-0.12, 0.22)
            size = rng.uniform(0.07, 0.16)
            s.add(rock(v3(x, size * 0.25, z), (size * 1.5, size * 0.75, size), rng, rough=0.3, levels=1),
                  rgb(*((150, 88, 66), (124, 72, 56), (170, 104, 72))[i % 3]), 4)
        return s

    def broken(self) -> Soup:
        """spears and arrows left in the battlefield, and the far rocks"""
        s = Soup()
        rng = np.random.default_rng(17)
        for _ in range(17):
            x, z = rng.uniform(-3.4, 3.4), rng.uniform(-6.0, -2.0)
            lean = v3(rng.uniform(-0.8, 0.8), rng.uniform(0.25, 0.95), rng.uniform(-0.3, 0.3))
            s.add(tube([v3(x, 0, z), v3(x, 0, z) + lean], 0.018, sides=6), rgb(120, 76, 46))
            s.add(ball(v3(x, 0, z) + lean, (0.035, 0.09, 0.035)), rgb(190, 196, 206))
        s.extend(homes.hills(-22.0, 4, (120, 56, 60)))
        return s

    def shot_trishanku(self, t, u, d) -> Shot:
        rise_at, ask, made = self.mark("trishanku", 1), self.mark("trishanku", 2), self.mark("trishanku", 3)
        up = ease((u - rise_at + 0.1) / 1.2)
        wide = ease((u - made + 0.6) / 1.0)
        eye = mix(mix((0.0, 1.35, 4.9), (0.35, 1.7, 7.6), up), (-0.2, 1.5, 8.8), wide)
        target = mix(mix((0.0, 1.12, 0.0), (0.1, 2.05, -0.3), up), (0.0, 1.85, -0.3), wide)
        shot = Shot(eye, target, 40, focus=(0, 0.6, 0), reach=4.0)
        shot.look = NIGHT
        shot.add(self.kept("stars2", lambda: vc.stars(9, 360, -9.0, 9.0, -2.0, 12.0)))
        shot.add(self.kept("cloud3", lambda: vc.clouds_under(0.0, -0.1, 30, 22, -0.3, 2.2, (168, 180, 224))))
        if u < rise_at - 0.1:
            prithu = vc.person(t, "down", "bless", dhoti=rgb(40, 120, 90), sash=rgb(250, 196, 60))
            shot.add(put(prithu, (0, 0, 0), 0.0, 1.05))
            return shot
        lift = ease((u - rise_at + 0.1) / 1.5)
        flip = ease((u - ask - 1.2) / 0.8) * (1 - 0.0)
        trishanku = vc.person(t, "raise", "raise", dhoti=rgb(120, 46, 140), sash=rgb(250, 196, 60), open_mouth=0.5 * flip)
        centre = v3(0.32, 1.05 + 1.38 * lift + 0.08 * math.sin(t * 2.2), -0.45)
        turn = place(centre, 0.0, 1.0, 0.0, math.pi * flip + 0.06 * math.sin(t * 1.7))
        middle = np.eye(4, dtype=F32)
        middle[1, 3] = -0.95
        shot.add(trishanku.moved((turn @ middle).astype(F32)))
        if u > ask - 0.2:
            calm = vc.rishi(t, "raise" if u > made - 0.3 else "bless", "hold", dhoti=rgb(214, 96, 30), beard=vc.GREYHAIR)
            k = pop(u - ask + 0.2)
            shot.add(put(calm, (-0.78, 0.72, 0.45), 0.35, 0.86 * k))
            shot.add(self.kept("perch", lambda: vc.clouds_under(0.0, 0.74, 3, 6, 0.3, 0.3, (168, 180, 224)).moved(place((-0.78, 0, 0.15)))))
        if u > made - 0.2:
            grow = ease((u - made + 0.2) / 1.0)
            ring = Soup()
            for i in range(46):
                a = i * math.tau / 46 + t * 0.6
                r = (1.05 + 0.18 * (i % 3)) * grow
                ring.add(bead(centre + v3(math.cos(a) * r, math.sin(a) * r, -0.2), 0.035 if i % 4 else 0.065),
                         rgb(255, 236, 140) if i % 2 else rgb(190, 222, 255), 1)
            ring.add(torus(centre + v3(0, 0, -0.25), 1.05 * grow + 0.01, 0.012, rx(math.pi / 2), n=60, k=5), rgb(255, 216, 100), 1)
            shot.add(ring)
            shot.add(burst(centre, u - made + 0.2, rgb(255, 236, 150), 70, 1.6, 0.05, 5))
        return shot

    def shot_dhundhu(self, t, u, d) -> Shot:
        strike = max(1.6, self.mark("dhundhu", 1) - 0.25)
        k = ease(u / d)
        shot = Shot(mix((0.9, 2.0, 7.4), (0.2, 1.75, 6.5), k), (0.0, 1.45, -0.3), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = look((16, 30, 30), (96, 130, 92), (66, 92, 74), sun=(0.50, 0.50, 0.40), ground=(0.40, 0.44, 0.40))
        shot.add(self.ground("marsh", (100, 90, 62), (72, 74, 54)))
        shot.add(self.kept("rocks", lambda: homes.hills(-20.0, 6, (54, 72, 62))))
        fallen = ease((u - strike - 0.15) / 0.8)
        roar = 0.9 if u < strike else 0.3
        demon = vc.demon(t, open_mouth=roar + 0.1 * math.sin(t * 8))
        shot.add(demon.moved(place((0.32 + 0.3 * fallen, -1.6 * fallen, -1.0 - 0.5 * fallen), -0.15, 1.45, -1.1 * fallen)))
        hero = vc.person(t, "point", "hold" if u < strike - 0.3 else "out", dhoti=rgb(236, 150, 36), sash=rgb(30, 100, 130))
        hero.extend(put(vc.bow(t, (0, 0, 0)), (-0.50, 0.40, 0.42), -0.3, 0.80))
        shot.add(put(hero, (-0.62, 0, 1.15), math.pi - 0.75, 0.95))
        flight = clamp((u - strike + 0.55) / 0.55)
        if 0 < flight < 1:
            a, b = v3(-0.55, 1.30, 0.95), v3(0.30, 2.05, -0.75)
            tip = mix(a, b, flight)
            back = (a - b) / np.linalg.norm(a - b)
            arrow = Soup()
            arrow.add(tube([tip + back * 0.55, tip], 0.018, sides=6), rgb(255, 214, 90), 1)
            arrow.add(ball(tip, 0.055), rgb(255, 246, 200), 1)
            shot.add(arrow)
            shot.glows.append((tuple(tip), 0.25, 1.0))
        if u > strike:
            shot.add(burst((0.30, 2.0, -0.7), u - strike, rgb(255, 214, 90), 90, 1.6, 0.06, 7))
            shot.glows.append(((0.30, 2.0, -0.7), 0.9, max(0.0, 1 - (u - strike) / 0.9)))
        return shot

    def shot_mandhata(self, t, u, d) -> Shot:
        second, world = self.mark("mandhata", 1), self.mark("mandhata", 2)
        if u < second - 0.15:
            k = ease(u / second)
            shot = Shot(mix((0.6, 1.45, 5.6), (0.1, 1.35, 5.0), k), (0.0, 1.12, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = DAY
            shot.add(self.kept("city", vc.city))
            shot.add(put(vc.person(t, "bless", "down", dhoti=rgb(46, 96, 170), sash=rgb(250, 196, 60)), (0, 0, 0), 0.0, 1.05))
            return shot
        v = u - second + 0.15
        k = ease(v / (d - second))
        eye = mix((-0.5, 1.6, 6.0), (0.35, 2.0, 7.4), k)
        shot = Shot(eye, mix((0.0, 1.30, -0.5), (0.0, 1.55, -0.7), k), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud4", lambda: vc.clouds_under(0.0, -0.05, 41, 24, -0.2, 2.2)))
        shot.add(put(vc.globe(t), (0.0, 1.95, -1.9), 0.0, 2.15 * pop(v) if v < 0.4 else 2.15))
        king = vc.person(t, "raise" if u > world - 0.3 else "chest", "bless", dhoti=rgb(196, 30, 44), sash=rgb(250, 196, 60), garland=True)
        shot.add(put(king, (0, 0, 0.45), 0.0, 1.02 * min(1.0, pop(v) + 0.02)))
        shot.add(burst((0.0, 1.2, 0.6), v, rgb(255, 224, 130), 50, 1.1, 0.04, 9))
        return shot

    def shot_sagara(self, t, u, d) -> Shot:
        sons, anger, ash = self.mark("sagara", 2), self.mark("sagara", 3), self.mark("sagara", 4)
        many = ease((u - sons + 0.4) / 0.8)
        angry = ease((u - anger + 0.3) / 0.7)
        eye = mix(mix((0.3, 1.45, 5.4), (0.0, 3.0, 8.2), many), (-0.4, 2.3, 7.4), angry)
        target = mix(mix((0.0, 1.05, 0.0), (0.0, 0.85, -1.3), many), (0.0, 1.15, -1.6), angry)
        shot = Shot(eye, target, 40, focus=(0, 0.5, -0.8), reach=5.0)
        shot.look = DAY if u < anger - 0.2 else BLOOD
        shot.add(self.ground("sand", (228, 190, 128), (206, 162, 108)))
        shot.add(self.kept("far", lambda: homes.hills(-24.0, 9, (150, 130, 110))))
        if u < sons - 0.3:
            king = vc.person(t, "chest", "bless", dhoti=rgb(40, 100, 170), sash=rgb(250, 196, 60), garland=True)
            shot.add(put(king, (-0.45, 0, 0.45), 0.25, 1.0))
            steed = vc.horse(t, cloth=rgb(206, 30, 44))
            shot.add(put(steed, (0.55, 0, -0.1), -0.75, 1.02))
        elif u < ash - 0.1:
            crowd = self.kept("sons", self.sons)
            shot.add(put(crowd, (0, 0.015 * abs(math.sin(t * 7)), 0.4 * (1 - many))))
        else:
            v = u - ash + 0.1
            sink = ease(v / 0.5)
            if sink < 1:
                shot.add(put(self.kept("sons", self.sons), (0, -1.1 * sink, 0)))
            shot.add(self.kept("ashes", self.ashes))
            shot.add(burst((0.0, 0.5, -0.9), v, rgb(255, 150, 50), 110, 2.0, 0.07, 11))
        if u > anger - 0.25:
            sage = vc.rishi(t, "raise", "point", beard=vc.WHITEHAIR, dhoti=rgb(196, 90, 30), angry=True)
            k = pop(u - anger + 0.25)
            shot.add(put(sage, (0.0, 0.62, -3.5), 0.0, 1.55 * k), vc.halo(t, (0.0, 2.75, -3.9), 0.85 * max(0.1, min(k, 1)), 36, (255, 110, 40)))
            for sx in (-1, 1):
                shot.glows.append(((sx * 0.10, 2.70, -3.22), 0.16, 1.0))
        return shot

    def sons(self) -> Soup:
        """a crowd of young princes: sixty thousand of them, as many as the eye can take in"""
        s = Soup()
        rng = np.random.default_rng(6)
        shirts = (rgb(196, 40, 48), rgb(40, 120, 90), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130))
        for row in range(7):
            z = -0.1 - row * 0.52
            for i in range(9):
                x = (i - 4) * 0.36 + (row % 2) * 0.18 + rng.uniform(-0.04, 0.04)
                one = homes.person_far((0, -0.42, 0), shirts[(i + row) % 5], rgb(236, 186, 146), rgb(34, 22, 20), 0.0, seated=False)
                crown = Soup()
                crown.add(lathe([(0.10, 0.0), (0.11, 0.04), (0.07, 0.06), (0.05, 0.12), (0.0, 0.16)], (0, 1.07, -0.02), sides=12),
                          cast.GOLD)
                one.extend(crown)
                one.add(lathe([(0.15, 0.0), (0.13, 0.20), (0.15, 0.41)], sides=12, scale=(1, 1, 0.7)), rgb(240, 196, 60), cast.CLOTH)
                s.extend(one.moved(place((x, 0, z), 0.0, 0.62)))
        return s

    def ashes(self) -> Soup:
        s = Soup()
        rng = np.random.default_rng(12)
        for row in range(5):
            for i in range(6):
                x = (i - 2.5) * 0.55 + rng.uniform(-0.12, 0.12)
                s.extend(vc.mound((x, 0, -0.1 - row * 0.62 + rng.uniform(-0.1, 0.1)), row * 7 + i, rng.uniform(0.17, 0.27)))
        return s

    def shot_waiting(self, t, u, d):
        k = ease(u / d)
        shot = Shot((0.3 - 0.6 * k, 1.9, 6.4), (0.0, 1.35, -0.8), 40, focus=(0, 0.3, -0.6), reach=4.5)
        shot.look = DUSK
        shot.add(self.ground("sand", (228, 190, 128), (206, 162, 108)))
        shot.add(self.kept("far", lambda: homes.hills(-24.0, 9, (150, 130, 110))), self.kept("ashes", self.ashes))
        return shot

    def over_waiting(self, frame, t, u, d) -> None:
        for (x, y), num, i in (((198, 718), 21, 2), ((540, 718), 22, 3), ((882, 718), 23, 4)):
            when = self.mark("waiting", i)
            k = pop(u - when + 0.12)
            if k <= 0:
                continue
            stamp(frame, self.medals[num], x, y, k * 306 / 360)
            key = ("label", num, 56)
            if key not in self.cache:
                self.cache[key] = label(NAMES[num - 1], 56, 330)
                self.cache[("dot", num, "w")] = number_dot(num, 84)
            stamp(frame, self.cache[("dot", num, "w")], x - 112, y - 112, min(1.0, k))
            stamp(frame, self.cache[key], x, y + 200, min(1.0, k))

    def shot_bhagiratha(self, t, u, d) -> Shot:
        penance, ganga = self.mark("bhagiratha", 1), self.mark("bhagiratha", 2)
        come = ease((u - ganga + 0.5) / 1.2)
        settle = ease((u - ganga - 2.2) / 1.5)
        eye = mix(mix((-1.0, 1.35, 4.6 - 0.3 * clamp(u / penance)), (0.1, 1.9, 7.6), come), (0.35, 1.6, 5.8), settle)
        target = mix(mix((-0.45, 0.95, 0.5), (0.05, 1.85, -0.2), come), (-0.1, 1.35, 0.0), settle)
        shot = Shot(eye, target, 40, focus=(0, 0.6, 0.1), reach=4.0)
        shot.look = look((60, 110, 190), (214, 234, 250), (180, 208, 236), sky=(0.62, 0.70, 0.86))
        shot.add(self.kept("kailasa", lambda: cast.kailasa()))
        shot.add(put(cast.shiva(t, closed=u < ganga + 1.0, pose="bless"), (0.18, 0.0, -0.35), 0.0, 1.0))
        king = vc.person(t, "fold", "fold", crown_k=0, dhoti=rgb(214, 130, 50), sash=rgb(180, 100, 40), rudraksha=True, jata=True,
                         closed=u < ganga + 0.6, beard=rgb(46, 30, 24), beard_len=0.02, tilak=False)
        shot.add(put(king, (-0.70, 0.0, 0.72), 0.55, 0.92))
        if u > ganga - 0.35:
            flow = clamp((u - ganga + 0.35) / 1.3)
            river = vc.ganga(t, (0.18, 1.50, -0.37))
            if flow < 1:
                river.items = [item for item in river.items if item[0][:, 1].mean() > 4.2 - 2.9 * flow]
            shot.add(river)
            shot.glows.append(((0.18, 1.55, -0.3), 0.7, 0.55 * flow))
        return shot

    def shot_raghu(self, t, u, d) -> Shot:
        second, rama_at = self.mark("raghu", 1), self.mark("raghu", 2)
        wide = ease((u - rama_at + 0.4) / 1.0)
        eye = mix((-0.45 + 0.9 * ease((u - second + 0.4) / 0.8), 1.5, 5.6), (0.0, 1.85, 7.0), wide)
        target = mix((-0.3 + 0.6 * ease((u - second + 0.4) / 0.8), 1.05, 0.3), (0.0, 1.18, -0.2), wide)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = GOLDEN
        shot.add(self.kept("city", vc.city))
        first = vc.person(t, "bless", "down", dhoti=rgb(40, 110, 90), sash=rgb(250, 196, 60), moustache=vc.GREYHAIR, beard=vc.GREYHAIR,
                          hair=vc.GREYHAIR)
        shot.add(put(first, (-0.56, 0, 0.55), 0.20, 0.98))
        if u > second - 0.3:
            raghu = vc.person(t, "out", "bless", dhoti=rgb(196, 40, 48), sash=rgb(250, 196, 60), garland=True)
            raghu.extend(vc.bow(t, (-0.50, 0.12, 0.30)))
            shot.add(put(raghu, (0.56, 0, 0.55), -0.20, 0.98 * min(1.04, pop(u - second + 0.3))))
        if u > rama_at - 0.25:
            k = pop(u - rama_at + 0.25)
            shot.add(put(ramayana.rama(t, "bless"), (0.0, 0.46, -1.1), 0.0, 1.08 * k), vc.halo(t, (0.0, 2.05, -1.55), 0.62 * min(1, k)))
            shot.add(burst((0.0, 1.8, -0.9), u - rama_at + 0.25, rgb(255, 232, 140), 60, 1.4, 0.045, 13))
        return shot

    def shot_kalmasha(self, t, u, d) -> Shot:
        curse, feet = self.mark("kalmasha", 1), self.mark("kalmasha", 2)
        low = ease((u - feet + 0.5) / 0.9)
        eye = mix((0.4 - 0.8 * clamp(u / d), 1.55, 5.8), (0.15, 1.05, 4.6), low)
        target = mix((0.0, 1.12, 0.0), (0.0, 0.62, 0.1), low)
        shot = Shot(eye, target, 40, focus=(0, 0.6, 0), reach=3.5)
        turned = u > curse + 0.35
        shot.look = BLOOD if u > curse - 0.1 else DUSK
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)))
        shot.add(self.kept("broken", self.broken))
        if not turned:
            king = vc.person(t, "chest" if u > curse else "down", "bless" if u < curse else "out", dhoti=rgb(120, 46, 140),
                             sash=rgb(250, 196, 60))
            shot.add(put(king, (0, 0, 0), 0.0, 1.08))
        else:
            dark = vc.demon(t, open_mouth=0.45 + 0.25 * max(0, math.sin(t * 7)))
            shot.add(put(dark, (0, 0, 0), 0.0, 1.12))
            spots = Soup()
            rng = np.random.default_rng(23)
            for sx in (-1, 1):
                for _ in range(22):
                    p = v3(sx * 0.14 + rng.uniform(-0.075, 0.075), rng.uniform(0.05, 0.30), rng.uniform(0.06, 0.20))
                    spots.add(bead(p, rng.uniform(0.012, 0.026)), rgb(20, 12, 10), 1)
            shot.add(spots)
            if u > feet - 0.2:
                for sx in (-1, 1):
                    shot.glows.append(((sx * 0.14, 0.12, 0.12), 0.22, 0.9))
        swirl = clamp((u - curse + 0.2) / 0.4) * (1 - clamp((u - curse - 1.1) / 0.5))
        if swirl > 0:
            ring = Soup()
            for i in range(90):
                a = i * 0.42 + t * 9
                y = (i / 90) * 2.2
                r = 0.55 + 0.18 * math.sin(i * 0.7)
                ring.add(bead(v3(math.cos(a) * r, y, math.sin(a) * r), 0.075 * swirl), rgb(48, 16, 60) if i % 3 else rgb(150, 30, 40), 1)
            shot.add(ring)
        return shot

    def shot_dasharatha(self, t, u, d) -> Shot:
        second, word, forest = self.mark("dasharatha", 1), self.mark("dasharatha", 2), self.mark("dasharatha", 3)
        leave = ease((u - word + 0.3) / 1.2)
        if u < second - 0.15:
            shot = Shot((0.5 - 0.5 * u / second, 1.5, 5.4), (0.0, 1.12, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = DAY
            shot.add(self.kept("city", vc.city))
            aja = vc.person(t, "bless", "chest", dhoti=rgb(40, 110, 90), sash=rgb(236, 90, 60))
            shot.add(put(aja, (0, 0, 0), 0.0, 1.06))
            return shot
        eye = mix((0.25, 1.5, 5.3), (-0.15, 2.15, 6.8), leave)
        target = mix((0.0, 1.14, 0.2), (0.05, 1.0, -0.6), leave)
        shot = Shot(eye, target, 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = DUSK
        shot.add(self.kept("forest", self.forest))
        old = vc.person(t, "chest", "out" if u > word else "bless", hair=vc.WHITEHAIR, moustache=vc.WHITEHAIR, beard=vc.WHITEHAIR,
                        dhoti=rgb(186, 40, 52), sash=rgb(250, 196, 60), nod=0.22 * leave, garland=False,
                        closed=leave > 0.6)
        shot.add(put(old, mix((0.0, 0, 0.5), (-0.62, 0, 1.15), leave), 0.0 + 0.42 * leave, 1.05))
        if u > word - 0.4:
            away = clamp((u - word + 0.4) / (d - word + 0.4))
            step = abs(math.sin(t * 6)) * 0.035
            son = ramayana.rama(t, "bow")
            shot.add(put(son, (0.42 + 0.35 * away, step, -0.2 - 3.3 * away), math.pi + 0.18, 0.96))
        if u > forest - 0.3:
            for sx in (-1, 1):
                p = v3(-0.62 + sx * 0.07, 1.28 - ((t * 0.9 + sx * 0.3) % 1.0) * 0.3, 1.40)
                drop = Soup()
                drop.add(ball(p, (0.016, 0.028, 0.016)), rgb(150, 214, 255), 1)
                shot.add(drop)
        return shot

    def forest(self) -> Soup:
        s = Soup()
        s.extend(homes.ground(rgb(170, 132, 90), rgb(120, 122, 74), seed=31))
        rng = np.random.default_rng(31)
        for side in (-1, 1):
            for i in range(9):
                x = side * rng.uniform(1.0, 2.8) + 0.4
                z = -1.6 - i * 0.95 + rng.uniform(-0.3, 0.3)
                high = rng.uniform(1.5, 2.6)
                s.add(tube([v3(x, 0, z), v3(x + rng.uniform(-0.1, 0.1), high * 0.6, z), v3(x, high, z)], [0.11, 0.08, 0.05],
                           sides=10), rgb(108, 74, 50), 2)
                for _ in range(7):
                    off = rng.uniform((-0.45, -0.25, -0.3), (0.45, 0.35, 0.3))
                    s.add(ball(v3(x, high, z) + off.astype(F32), rng.uniform(0.26, 0.44), detail=(16, 10)),
                          rgb(*((70, 122, 58), (96, 142, 62), (52, 104, 60))[rng.integers(3)]), 7)
        s.extend(homes.hills(-24.0, 12, (130, 100, 110)))
        return s

    def shot_rama(self, t, u, d) -> Shot:
        slay, proof, hail = self.mark("rama", 2), self.mark("rama", 3), self.mark("rama", 4)
        k = ease(u / d)
        push = ease((u - hail + 0.4) / 1.0)
        eye = mix(mix((-0.7, 1.35, 5.6), (0.45, 1.7, 6.4), k), (0.0, 1.55, 5.3), push)
        target = mix((0.0, 1.22, 0.0), (0.0, 1.30, 0.0), push)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = GOLDEN
        shot.add(self.kept("city", vc.city))
        for x, z in ((-1.7, -1.0), (1.7, -1.0), (-2.7, -3.4), (2.7, -3.4)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(ramayana.rama(t, "bless" if u > hail - 0.3 else "bow", smile=0.0), (0, 0, 0.2), 0.0, 1.14),
                 vc.halo(t, (0.0, 1.70, -0.55), 0.80))
        for i, x in enumerate((-0.95, -0.62, 0.62, 0.95)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 1.05 - 0.2 * (abs(x) > 0.8)), 0.0, 1.1))
        if slay - 0.2 < u < proof + 0.4:
            fade = ease((u - slay + 0.2) / 0.4)
            gone = ease((u - slay - 0.9) / 0.8)
            size = 0.62 * fade * (1 - gone)
            if size > 0.02:  # a model of no size has no surface directions to light
                shot.add(vc.ravana(t, open_mouth=0.6).moved(place((1.05 + 0.7 * gone, 1.05 - 0.9 * gone, -1.8), -0.25, size, 0.0, -0.9 * gone)))
            shot.add(burst((1.05, 2.0, -1.6), u - slay - 0.55, rgb(255, 208, 70), 80, 1.3, 0.05, 17))
        shot.add(cast.petals(u * 0.9))
        if u > hail - 0.3:
            shot.add(burst((0.0, 2.3, -0.4), u - hail + 0.3, rgb(255, 236, 150), 110, 2.2, 0.055, 19))
        return shot

    def over_rama(self, frame, t, u, d) -> None:
        proof, hail = self.mark("rama", 3), self.mark("rama", 4)
        if proof - 0.1 < u < hail - 0.15:
            if ("anaranya",) not in self.cache:
                spec = {"skin": rgb(232, 180, 140), "cloth": rgb(232, 200, 120), "sash": rgb(160, 30, 40), "beard": vc.GREYHAIR,
                        "hair": vc.GREYHAIR, "beard_len": 0.06, "crown": 1.0, "turn": 0.12, "sage": False}
                self.cache[("anaranya",)] = portrait(self.renderer, spec, (150, 32, 56), (240, 120, 70), 300)
                self.cache[("anaranya", "name")] = label("10. అనరణ్యుడు", 44, 320)
            k = pop(u - proof + 0.1)
            stamp(frame, self.cache[("anaranya",)], 215, 700, k * 0.86)
            stamp(frame, self.cache[("anaranya", "name")], 215, 858, min(1.0, k))

    def shot_subscribe(self, t, u, d):
        if "backdrop" not in self.cache:  # behind the list of names: the last picture, held
            made = self.shot_rama(self.cuts[-2] - 0.01, self.span("rama"), self.span("rama"))
            vp = camera(made.eye, made.target, made.fov)
            batches = [s.arrays() for s in made.soups if s.items]
            self.cache["backdrop"] = self.renderer.render(batches, vp, made.eye, made.focus, made.reach, made.look)
        frame = self.cache["backdrop"].copy()
        rng = np.random.default_rng(31)
        for x, y, phase in rng.uniform(0, 1, (90, 3)):  # marigold petals falling past the list
            px = int(x * W + 24 * math.sin(t * 2 + phase * 7))
            py = int((y * H + u * (150 + 120 * phase)) % H)
            cv2.ellipse(frame, (px, py), (13, 7), math.degrees(t * 2 + phase * 6), 0, 360,
                        (30, 160 + int(70 * phase), 252), -1, cv2.LINE_AA)
        return frame

    # ------------------------------------------------ pictures
    def kept(self, key: str, build) -> Soup:
        """a set that does not move, built once"""
        if key not in self.cache:
            self.cache[key] = build()
        return self.cache[key]

    def ground(self, key: str, a, b) -> Soup:
        return self.kept(f"ground {key}", lambda: homes.ground(rgb(*a), rgb(*b), seed=len(key) + 3))

    def shine(self, image, vp, shot) -> None:
        for point, radius, strength in shot.glows:
            x, y, dist = project(vp, point)
            if dist <= 0 or strength <= 0.02:
                continue
            r = int(radius / math.tan(math.radians(shot.fov) / 2) * H / 2 / dist * 1.5)
            x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r), max(0, int(y) - r), min(H, int(y) + r)
            if r < 8 or x1 - x0 < 4 or y1 - y0 < 4:
                continue
            gx = (np.arange(x0, x1, 4, dtype=F32) - x) / r
            gy = (np.arange(y0, y1, 4, dtype=F32) - y) / r
            fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
            light = np.clip(fall[..., None] * np.array([60, 170, 235], F32) * strength, 0, 255).astype(np.uint8)
            image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], cv2.resize(light, (x1 - x0, y1 - y0)))

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.order)) if t >= self.cuts[i] - 1e-6)
        name = self.order[k]
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        made = getattr(self, f"shot_{name}")(t, u, d)
        if isinstance(made, Shot):
            vp = camera(made.eye, made.target, made.fov)
            batches = [s.arrays() for s in made.soups if s.items]
            image = self.renderer.render(batches, vp, made.eye, made.focus, made.reach, made.look)
            self.shine(image, vp, made)
        else:
            image = made
        over = getattr(self, f"over_{name}", None)
        if over:
            over(image, t, u, d)
        for start, end, words, fade in self.words:
            if start <= t < end:
                words.over(image, ease((t - start) / fade) if fade else 1.0)
        if k and u < 0.16:  # a flash of light across each cut
            image = cv2.addWeighted(image, 1.0, np.full_like(image, 255), 0.55 * (1 - u / 0.16), 0)
        return image


# ---------------------------------------------------------------- sound
def score(film: Film, seconds: float) -> np.ndarray:
    """a soft trance-like devotional bed that follows the story"""

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    def at(name: str, i: int) -> float:
        return film.cues[name][i]

    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    part = trance.Part
    theme, lift = trance.THEME, trance.LIFT
    end = seconds
    parts = [
        part(0.0, cut("chain"), ("Dm",), pad=1.0, bright=(0.14, 0.34), arp=0.45, step=2, kick=0.55, beat="half"),
        part(cut("chain"), at("chain", 2), ("Gm", "A"), pad=0.9, bright=(0.3, 0.85), arp=0.65, kick=0.75, beat="build"),
        part(at("chain", 2), cut("manu"), bright, pad=1.1, bright=(0.45, 0.7), arp=0.45, step=2, tune=theme, lead=0.45),
        part(cut("manu"), cut("ikshvaku"), dark, pad=1.0, bright=(0.2, 0.55), arp=0.6, bass=0.6, kick=0.65),
        part(cut("ikshvaku"), cut("anaranya"), bright, pad=0.9, bright=(0.4, 0.65), arp=0.5, bass=0.5, kick=0.55, beat="half",
             tune=lift, lead=0.3),
        part(cut("anaranya"), at("anaranya", 2), ("Dm",), pad=1.0, bright=(0.14, 0.6), arp=0.55, kick=0.75, beat="build"),
        part(at("anaranya", 2), cut("trishanku"), dark, pad=1.2, bright=(0.3, 0.7), tune=(("D5", 2), ("F5", 2), ("A5", 4)), lead=0.6,
             kick=0.6, beat="half"),
        part(cut("trishanku"), cut("sagara"), bright, pad=0.8, bright=(0.35, 0.6), arp=0.65, bass=0.55, kick=0.6, beat="half",
             hats=0.35),
        part(cut("sagara"), at("sagara", 3), minor, pad=0.9, bright=(0.3, 0.6), arp=0.55, bass=0.6, kick=0.7),
        part(at("sagara", 3), cut("waiting"), ("Dm",), pad=1.0, bright=(0.15, 0.9), arp=0.7, kick=0.85, beat="build"),
        part(cut("waiting"), cut("bhagiratha"), ("Gm", "Dm"), pad=1.1, bright=(0.10, 0.25), tune=theme, keys=0.9),
        part(cut("bhagiratha"), at("bhagiratha", 2), ("Bb", "C"), pad=1.0, bright=(0.2, 0.8), arp=0.6, kick=0.7, beat="build"),
        part(at("bhagiratha", 2), cut("raghu"), ("F", "C", "Bb", "F"), pad=1.2, bright=(0.55, 0.85), arp=0.7, bass=0.7, kick=0.75,
             hats=0.5, tune=lift, lead=0.6),
        part(cut("raghu"), cut("kalmasha"), bright, pad=1.0, bright=(0.4, 0.65), arp=0.45, step=2, tune=theme, lead=0.4),
        part(cut("kalmasha"), cut("ten"), dark, pad=0.9, bright=(0.14, 0.45), arp=0.55, bass=0.5, kick=0.65, beat="half"),
        part(cut("ten"), cut("dasharatha"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.8, kick=0.8, hats=0.6, clap=0.4),
        part(cut("dasharatha"), cut("rama"), minor, pad=1.1, bright=(0.14, 0.30), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.95),
        part(cut("rama"), at("rama", 4), ("Bb", "C", "Dm", "C"), pad=1.0, bright=(0.35, 0.95), arp=0.75, bass=0.7, kick=0.8,
             beat="build"),
        part(at("rama", 4), end, ("D",), pad=1.3, bright=(0.75, 1.0), arp=0.9, bass=0.9, kick=0.85, hats=0.7, clap=0.5,
             tune=(("D5", 1.5), ("F#5", 1.5), ("A5", 1), ("B5", 1), ("A5", 3)), lead=0.9),
    ]
    hits = [("impact", 0.02, 0.5), ("impact", at("hook", 1), 0.6), ("swell", cut("chain"), 1.4), ("crash", at("chain", 2), 0.7),
            ("impact", at("chain", 2), 0.5), ("swell", cut("manu"), 1.6), ("crash", cut("manu"), 0.6),
            ("impact", at("anaranya", 2), 0.55), ("impact", at("anaranya", 3), 0.7), ("swell", cut("trishanku"), 1.4),
            ("impact", at("dhundhu", 1), 0.6), ("swell", cut("sagara"), 1.4), ("crash", at("sagara", 4), 0.8),
            ("impact", at("sagara", 4), 0.8), ("riser", at("bhagiratha", 2) - 2.0, 2.0), ("crash", at("bhagiratha", 2), 0.9),
            ("impact", at("kalmasha", 1), 0.55), ("swell", cut("rama"), 1.8), ("crash", cut("rama"), 0.6),
            ("impact", at("rama", 4), 0.6), ("crash", at("rama", 4), 1.0)]
    return trance.render(seconds, parts, hits, [(at("anaranya", 2) - 0.4, at("anaranya", 2) - 0.02)])


def chime(rate: int, pitch: float) -> np.ndarray:
    n = int(0.9 * rate)
    x = np.arange(n) / rate
    tone = sum(a * np.sin(2 * np.pi * pitch * f * x) for f, a in ((1.0, 1.0), (2.76, 0.4), (5.4, 0.16)))
    out = (tone * np.exp(-x * 6.5)).astype(np.float32)
    out[: int(0.004 * rate)] *= np.linspace(0, 1, int(0.004 * rate))
    return out / 1.5


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= ducking(tune, voice, rate, under=10.0)[:, None]
    bells = np.zeros(n, np.float32)
    names = [("brahma", (0, 1, 2)), ("three", (0, 1, 2)), ("four", (0, 1, 2, 4)), ("waiting", (2, 3, 4)), ("ten", tuple(range(10)))]
    scale = (587.33, 659.25, 739.99, 880.0, 987.77, 1174.66, 1318.5, 1479.98, 1760.0, 1975.5)
    for scene, marks in names:
        for order, i in enumerate(marks):
            a = int(max(0.0, film.cues[scene][i] - 0.12) * rate)
            piece = chime(rate, scale[order % len(scale)])[: n - a]
            bells[a: a + len(piece)] += piece * 0.075
    both = voice + bells * 0.8
    track = tune + np.stack([both + 0.10 * room(voice, rate, 41), both + 0.10 * room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


def write_stereo(path: Path, track: np.ndarray, rate: int) -> None:
    import wave

    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(track, -1, 1) * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of name:share, or seconds, for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.audio))
    cues = json.loads(args.cues.read_text(encoding="utf-8"))
    cues["starts"] = cues["starts"] if args.audio.stem.endswith("_yt") else cues["starts"][: len(ORDER) - 1]
    film = Film(voice, rate, cues, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            t = film.cut(name) + float(share) * film.span(name) if share else float(name)
            cv2.imwrite(str(args.stills / (f"{name}_{share or 'at'}.png")), film.frame(t))
        print("cuts", {name: round(c, 2) for name, c in zip(film.order, film.cuts, strict=False)})
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="vamsha_"))
    work.mkdir(parents=True, exist_ok=True)
    frames = [round(c * FPS) for c in film.cuts[:-1]] + [math.ceil(film.length * FPS)]
    again = {int(x) for x in args.only.split(",") if x}
    mine = {int(x) for x in args.shots.split(",") if x}
    parts = []
    for k, (first, last) in enumerate(itertools.pairwise(frames)):
        parts.append(work / f"shot{k:02d}.mp4")
        if mine and k not in mine:
            continue
        if not parts[-1].exists() or k in again:
            encode(film, first, last, parts[-1])
            print(f"shot {k} {film.order[k]}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    write_stereo(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
