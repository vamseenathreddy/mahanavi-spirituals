"""Reddy Linux sample Short in the cartoon style of the Mahanavi films: what a LiteLLM gateway does when a
model says "too many requests". Our own characters. A sample for the owner: nothing here posts anything.

Facts (read 27 Dec 2026): docs.litellm.ai/docs/simple_proxy/ (one gateway, 100+ providers),
/docs/proxy/reliability (retries, then fallbacks in order), /docs/proxy/budgets (a key's budget, then refused;
needs a database).

  PYTHONPATH=src:. python3 -m channels.stories.toon.gateway_film --out film.mp4 [--fake] [--stills DIR]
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
from PIL import Image, ImageDraw, ImageFont

from channels.stories.ganesha_fruit_film import Overlay
from channels.stories.toon.engine import (
    F32, Renderer, Soup, ball, bead, box, camera, capsule, frustum, place, project, rgb, torus, tube, v3,
)
from channels.stories.toon.family import nanna
from channels.stories.toon.office import desk, laptop, mug, plant
from mahanavi.video import explainer_3d as ex
from mahanavi.video import explainer_3d_sound as snd

W, H, FPS = 1080, 1920, 30
STORY = Path(__file__).with_name("gateway.json")
FLAT = 1
CLOTH = 10
FONT = next(p for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf") if Path(p).exists())
WHITE, YELLOW, RED, GREEN, TEAL = rgb(250, 248, 242), rgb(255, 208, 60), rgb(234, 66, 56), rgb(70, 196, 110), rgb(26, 150, 150)
INK, STEEL, DARK = rgb(30, 26, 34), rgb(170, 180, 200), rgb(48, 52, 72)
KEYS = {"stopped", "too", "many", "429", "LiteLLM", "100", "retry.", "falls", "back", "order.", "answer.", "budget.",
        "refused.", "backup?", "subscribe", "Reddy", "Linux."}


def clamp(v):
    return min(1.0, max(0.0, v))


def ease(v):
    v = clamp(v)
    return v * v * (3 - 2 * v)


def mix(a, b, k):
    return np.asarray(a, F32) * (1 - k) + np.asarray(b, F32) * k


def put(soup, pos, yaw=0.0, scale=1.0, pitch=0.0, roll=0.0):
    return soup.moved(place(pos, yaw, scale, pitch, roll))


# ---------------------------------------------------------------- our characters and things
def robot(t: float, colour, *, gate: bool = False, happy: float = 1.0, wave: float = 0.0, point: int = 0,
          phase: float = 0.0) -> Soup:
    """about 1.1 tall, facing +z. gate: the gateway, with a cap and a lamp. point: -1/+1 stretches that arm out"""
    s = Soup()
    bob = 0.018 * math.sin(t * 2.6 + phase)
    for sx in (-1, 1):
        s.add(capsule((sx * 0.11, 0.30, 0), (sx * 0.12, 0.08, 0), 0.055, 0.045), DARK)
        s.add(ball((sx * 0.12, 0.045, 0.04), (0.09, 0.05, 0.13)), colour * 0.7)
    body = s.add(ball((0, 0.47 + bob, 0), (0.25, 0.24, 0.20), detail=(28, 20)), colour)
    s.add(ball((0, 0.47 + bob, 0.185), (0.12, 0.11, 0.035)), WHITE, oid=body)
    s.add(bead(v3(0, 0.47 + bob, 0.225), 0.035), GREEN if happy > 0.4 else RED, FLAT)
    head_y = 0.86 + bob * 1.6
    s.add(ball((0, head_y, 0), (0.27, 0.21, 0.21), detail=(30, 22)), WHITE)
    s.add(ball((0, head_y, 0.165), (0.205, 0.140, 0.065), detail=(28, 18)), INK, FLAT)
    blink = 0.12 if (t * 0.9 + phase) % 3.1 < 0.12 else 1.0
    eye = rgb(120, 240, 255) if happy > 0.4 else rgb(255, 120, 100)
    for sx in (-1, 1):
        s.add(ball((sx * 0.078, head_y + 0.022, 0.232), (0.033, 0.040 * blink, 0.012)), eye, FLAT)
        s.add(ball((sx * 0.27, head_y, 0), (0.045, 0.075, 0.075)), colour)
    bend = (happy - 0.5) * 0.07
    mouth = [v3(a * 0.065, head_y - 0.062 + bend * (a * a - 0.5), 0.234) for a in (-1, -0.5, 0, 0.5, 1)]
    s.add(tube(mouth, 0.008, sides=6), eye, FLAT)
    for sx in (-1, 1):
        shoulder = v3(sx * 0.23, 0.55 + bob, 0)
        if point == sx:
            elbow, hand = v3(sx * 0.42, 0.66, 0.06), v3(sx * 0.62, 0.80, 0.10)
        elif wave and sx > 0:
            elbow, hand = v3(0.44, 0.66, 0.05), v3(0.46 + 0.07 * math.sin(t * 9) * wave, 0.92, 0.08)
        else:
            elbow, hand = v3(sx * 0.33, 0.43 + bob, 0.02), v3(sx * 0.34, 0.30 + bob, 0.09)
        arm = s.add(capsule(shoulder, elbow, 0.045, 0.038), STEEL)
        s.add(capsule(elbow, hand, 0.038, 0.032), STEEL, oid=arm)
        s.add(ball(hand, 0.058), colour)
    if gate:
        s.add(ball((0, head_y + 0.165, -0.005), (0.225, 0.095, 0.19)), colour * 0.75)
        s.add(box((0, head_y + 0.135, 0.155), (0.30, 0.022, 0.13)), colour * 0.55)
        s.add(tube([v3(0, head_y + 0.24, 0), v3(0, head_y + 0.34, 0)], 0.012, sides=8), STEEL)
        s.add(bead(v3(0, head_y + 0.37, 0), 0.045), YELLOW, FLAT)
        s.add(torus((0, 0.685 + bob, 0), 0.13, 0.030), YELLOW)
    else:
        s.add(tube([v3(0, head_y + 0.20, 0), v3(0.03, head_y + 0.31, 0)], 0.010, sides=8), STEEL)
        s.add(bead(v3(0.03, head_y + 0.33, 0), 0.034), colour, FLAT)
    return s


def door(colour, light, open_: float) -> Soup:
    """a booth for one model: frame, a sliding shutter and a lamp on top"""
    s = Soup()
    for sx in (-1, 1):
        s.add(box((sx * 0.46, 0.80, 0), (0.12, 1.60, 0.34)), colour)
    s.add(box((0, 1.66, 0), (1.06, 0.20, 0.36)), colour)
    s.add(box((0, 0.80, -0.20), (0.82, 1.52, 0.04)), DARK)
    up = 1.45 * ease(open_)
    for i in range(10):
        y = 0.10 + i * 0.145 + up
        if y < 1.54:
            s.add(box((0, y, 0.10), (0.80, 0.130, 0.04)), colour * (1.18 if i % 2 else 1.05))
    s.add(ball((0, 1.89, 0.02), (0.115, 0.115, 0.115)), light, FLAT)
    s.add(frustum((0, 1.76, 0.02), (0, 1.81, 0.02), 0.11, 0.10), DARK)
    return s


def envelope(colour=None) -> Soup:
    s = Soup()
    c = WHITE if colour is None else colour
    s.add(box((0, 0, 0), (0.30, 0.20, 0.04)), c)
    for a, b in (((-0.15, 0.10, 0.026), (0, -0.01, 0.026)), ((0, -0.01, 0.026), (0.15, 0.10, 0.026))):
        s.add(tube([v3(*a), v3(*b)], 0.010, sides=6), TEAL, FLAT)
    return s


def key_and_coins(t: float, spent: float) -> Soup:
    """a big key, and the coins of its budget going one by one"""
    s = Soup()
    gold = rgb(250, 190, 50)
    s.add(torus((-0.42, 0, 0), 0.20, 0.060, m=np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], F32)), gold)
    s.add(capsule((-0.22, 0, 0), (0.45, 0, 0), 0.055), gold)
    for x, h in ((0.24, 0.17), (0.40, 0.12)):
        s.add(box((x, -h / 2 - 0.02, 0), (0.07, h, 0.08)), gold)
    left = int(round(8 * (1 - spent)))
    for i in range(left):
        s.add(frustum((0.02, -0.78 + i * 0.065, 0), (0.02, -0.78 + i * 0.065 + 0.048, 0), 0.19, 0.19, sides=24), gold * (1.0 if i % 2 else 0.86))
        s.add(box((0.02, -0.756 + i * 0.065, 0.195), (0.06, 0.024, 0.01)), WHITE, FLAT)
    return s


def floor_wall(floor, wall, seam) -> Soup:
    s = Soup()
    s.add(box((0, -0.05, 1.0), (14, 0.10, 12)), floor)
    for k in range(-9, 10):
        s.add(box((k * 0.7, 0.003, 1.0), (0.012, 0.002, 12)), seam, FLAT)
    s.add(box((0, 2.8, -2.4), (14, 5.8, 0.1)), wall, 5)
    return s


def room_set() -> Soup:
    s = floor_wall(rgb(96, 78, 108), rgb(58, 66, 112), rgb(70, 56, 82))
    s.add(box((-1.15, 2.30, -2.33), (1.10, 1.00, 0.02)), rgb(20, 28, 62), FLAT)
    s.add(ball((-0.95, 2.55, -2.31), (0.13, 0.13, 0.01)), rgb(255, 240, 190), FLAT)
    rng = np.random.default_rng(4)
    for _ in range(22):
        s.add(bead(v3(rng.uniform(-1.66, -0.64), rng.uniform(1.85, 2.75), -2.31), 0.012), WHITE, FLAT)
    for x, y, a, b in ((-1.15, 2.82, 1.20, 0.06), (-1.15, 1.78, 1.20, 0.06), (-1.71, 2.30, 0.06, 1.10), (-0.59, 2.30, 0.06, 1.10)):
        s.add(box((x, y, -2.31), (a, b, 0.05)), rgb(206, 172, 130))
    s.extend(desk((0.30, 0, 0.45), 1.10, 0.55))
    s.extend(put(laptop(104), (0.48, 0.78, 0.42), -2.45))
    s.extend(mug((-0.06, 0.78, 0.55), rgb(234, 96, 70)))
    s.extend(plant(1.55, -1.6, 1.5))
    return s


def hall_set() -> Soup:
    s = floor_wall(rgb(132, 148, 190), rgb(86, 100, 158), rgb(108, 122, 166))
    for x in (-2.6, -1.3, 0.0, 1.3, 2.6):
        s.add(ball((x, 3.55, -2.3), (0.09, 0.09, 0.04)), rgb(255, 244, 200), FLAT)
    return s


# ---------------------------------------------------------------- words
def font(size):
    return ImageFont.truetype(FONT, size)


_cache: dict = {}


def words_layer(text: str, size: int, fill, y: int, width: int = 800, box_fill=None, x: int = 540) -> Overlay:
    key = (text, size, fill, y, width, box_fill, x)
    if key not in _cache:
        while size > 34 and font(size).getlength(text) > width:
            size -= 2
        image = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(image)
        if box_fill:
            l, t, r, b = d.textbbox((x, y), text, font=font(size), anchor="mm")
            d.rounded_rectangle((l - 26, t - 18, r + 26, b + 18), 24, fill=box_fill)
            d.text((x, y), text, font=font(size), fill=fill, anchor="mm")
        else:
            d.text((x, y), text, font=font(size), fill=fill, anchor="mm", stroke_width=max(5, size // 11),
                   stroke_fill=(26, 18, 34, 255))
        _cache[key] = Overlay.from_image(image)
    return _cache[key]


def code_card() -> Overlay:
    image = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(image)
    d.rounded_rectangle((110, 210, 910, 520), 30, fill=(22, 24, 38, 245), outline=(255, 208, 60, 255), width=5)
    mono = ImageFont.truetype(FONT.replace("DejaVuSans-Bold", "DejaVuSansMono-Bold"), 36)
    d.text((150, 245), "config.yaml", font=font(30), fill=(150, 160, 190, 255))
    for i, line in enumerate(("litellm_settings:", "  num_retries: 2", "  fallbacks:", '  - {"main": ["backup"]}')):
        d.text((150, 305 + i * 50), line, font=mono, fill=(150, 240, 170, 255) if i > 1 else (235, 238, 250, 255))
    return Overlay.from_image(image)


# ---------------------------------------------------------------- the film
class Film:
    def __init__(self, work: Path, fake: bool, ss: float = 1.5):
        story = json.loads(STORY.read_text(encoding="utf-8"))
        story["length"] = "reel"
        self.g = ex.voice(story, work, fake)
        self.length = self.g["total"]
        self.cuts = [s["start"] for s in self.g["scenes"]] + [self.length]
        self.beats = [s["beats"] for s in self.g["scenes"]]
        self.words = []
        for b in (b for s in self.beats for b in s):
            caps = ex._caption_words(b)
            i = 0
            while i < len(caps):
                two = i + 1 < len(caps) and len(caps[i][0]) + len(caps[i + 1][0]) <= 12 and caps[i][0][-1] not in ".?!:,"
                group = caps[i:i + 2] if two else caps[i:i + 1]
                i += len(group)
                self.words.append((group[0][1], " ".join(w[0] for w in group).strip(",:"), any(w[0].strip(",:") in KEYS for w in group)))
        ends = [w[0] for w in self.words[1:]] + [self.length]
        self.words = [(a, b, text, key) for (a, text, key), b in zip(self.words, ends, strict=True)]
        self.renderer = Renderer(ss=ss)
        self.room, self.hall = room_set().arrays(), hall_set().arrays()
        self.card = code_card()

    def beat(self, k: int, j: int) -> float:
        """seconds from the start of scene k to its beat j"""
        return self.beats[k][j]["start"] - self.cuts[k]

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.beats)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        p = ease(u / d)
        soups: list = []
        labels: list = []  # (world point, text, size, fill, box)
        still, focus = self.hall, (0, 0.6, 0.2)
        fov = 40.0
        doors = (-1.16, 0.0, 1.16)
        cols = (rgb(226, 122, 70), rgb(120, 104, 214), rgb(64, 168, 110))

        def booths(states, happy, names=True):
            for i, x in enumerate(doors):
                open_, light = states[i]
                soups.append(put(door(cols[i], light, open_), (x, 0, -1.15)))
                soups.append(put(robot(t, cols[i], happy=happy[i], phase=i * 1.7, wave=1.0 if happy[i] > 1.2 else 0.0),
                                 (x, 0.0, -1.14), 0.0, 0.78))
                if names:
                    labels.append(((x, 2.15, -1.1), f"Model {'ABC'[i]}", 40, (255, 255, 255, 255), (30, 34, 60, 235)))

        def letter(a, b, k_, arc=0.45):
            q = ease(k_)
            at = mix(a, b, q) + v3(0, arc * math.sin(math.pi * q), 0)
            soups.append(put(envelope(), tuple(at), 0.3 * math.sin(t * 6), 1.15, roll=0.2 * math.sin(t * 8)))

        if k == 0:
            still, focus = self.room, (0, 0.8, 0.3)
            stop = self.beat(0, 1)
            shock = ease((u - 0.9) / 0.3)
            soups.append(put(nanna(t, outfit="tee", glasses=True, mustache=False, towel=None, slippers=None,
                                   left="down", right="down", smile=0.8 - 0.8 * shock, sad=0.8 * shock,
                                   mouth=0.7 * clamp((u - 0.9) / 0.2) * (u < stop + 0.3), lean=-0.06 * shock),
                             (-0.42, 0.0, 0.35), 0.28, 1.18))
            eye = mix((0.4, 1.85, 5.2), (-0.1, 1.65, 4.0), p)
            target = mix((0.05, 1.3, 0), (-0.02, 1.32, 0), p)
            if u > 0.9:
                bad = u > stop
                shake = 6 * math.sin(t * 40) * clamp(1 - (u - 0.9) / 0.5)
                labels.append(((0.62 + shake * 0.002, 2.20, -0.3), "Too Many Requests" if bad else "Request failed", 58,
                               (255, 255, 255, 255), (214, 48, 44, 250)))
        elif k == 1:
            booths([(1, RED), (0, STEEL), (0, STEEL)], [0.0, 1, 1], names=False)
            for i in (1, 2):
                labels.append(((doors[i], 1.0, -0.9), "?", 90, (255, 208, 60, 255), None))
            labels.append(((doors[0], 2.20, -1.0), "429", 100 + int(10 * math.sin(t * 8)), (255, 255, 255, 255), (214, 48, 44, 250)))
            soups.append(put(nanna(t, outfit="tee", glasses=True, mustache=False, towel=None, slippers=None, smile=0.0,
                                   sad=0.9, nod=0.18), (0.35, 0, 0.7), math.pi - 0.5, 1.0))
            letter((0.1, 1.0, 0.55), (-1.05, 0.95, -0.75), (u * 1.4) % 1.6 if u < d * 0.6 else 0.55, 0.5)
            eye = mix((-0.9, 1.8, 4.2), (0.2, 2.1, 6.2), p)
            target = mix((-0.85, 1.35, -1), (0.0, 1.2, -0.6), p)
        elif k == 2:
            came = ease(u / 0.9)
            booths([(1, RED), (0, STEEL), (0, STEEL)], [0.0, 1, 1])
            hop = 0.22 * abs(math.sin(u * 7)) * (1 - came)
            soups.append(put(robot(t, TEAL, gate=True, happy=1.0, wave=1.0 if u > 0.9 else 0.0),
                             (mix((2.6, 0, 1.0), (0.0, 0, 0.55), came)[0], hop, 0.55 + 0.45 * (1 - came)), -0.7 * (1 - came), 1.18))
            eye = mix((0.6, 1.9, 6.6), (-0.3, 1.7, 5.5), p)
            target = (0.0, 1.15, -0.2)
            if u > 0.8:
                labels.append(((0, 0.22, 1.05), "LiteLLM gateway", 62, (26, 20, 30, 255), (255, 208, 60, 250)))
            if u > self.beat(2, 1) + 0.9:
                labels.append(((0, 2.85, -1.0), "100+ providers", 74, (255, 208, 60, 255), None))
        elif k == 3:
            knock = (u * 1.25) % 1.0
            booths([(1, RED), (0, STEEL), (0, STEEL)], [0.0, 1, 1])
            soups.append(put(robot(t, TEAL, gate=True, happy=0.8, point=-1), (-0.20, 0, 0.35), -0.55, 1.05))
            letter((-0.45, 0.95, 0.3), (-1.08, 0.95, -0.85), knock * 2 if knock < 0.5 else 2 - knock * 2, 0.3)
            labels.append(((-1.16, 1.28, -0.7), "✕", 130 if knock > 0.4 else 90, (255, 90, 76, 255), None))
            labels.append(((0.35, 0.18, 1.0), "Retry 1" if u < d * 0.55 else "Retry 2", 66, (26, 20, 30, 255), (255, 208, 60, 250)))
            eye = mix((0.5, 1.9, 5.6), (-0.6, 1.6, 4.6), p)
            target = (-0.55, 1.1, -0.5)
        elif k == 4:
            go = self.beat(4, 1)
            opened = ease((u - go - 0.7) / 0.6)
            booths([(1, RED), (opened, GREEN if opened > 0.3 else STEEL), (0, STEEL)], [0.0, 1.0 if opened < 0.6 else 1.4, 1])
            turn = ease((u - go) / 0.4)
            soups.append(put(robot(t, TEAL, gate=True, happy=1.0, point=1 if turn > 0.5 else -1), (-0.45, 0, 0.5), -0.5 + 1.0 * turn, 1.05))
            if go + 0.3 < u:
                letter((-0.2, 0.95, 0.5), (0.0, 0.95, -0.8), (u - go - 0.3) / 0.9, 0.55)
            eye = mix((-0.8, 1.9, 5.8), (0.35, 2.0, 6.5), p)
            target = mix((-0.6, 1.2, -0.6), (0.0, 1.35, -0.6), p)
        elif k == 5:
            back = ease((u - 0.25) / 1.3)
            booths([(1, RED), (1, GREEN), (0, STEEL)], [0.0, 1.4, 1], names=False)
            soups.append(put(robot(t, TEAL, gate=True, happy=1.0, wave=1.0), (-0.75, 0, 0.25), 0.3, 1.0))
            got = back > 0.95
            hop = 0.16 * abs(math.sin(u * 8)) * got
            soups.append(put(nanna(t, outfit="tee", glasses=True, mustache=False, towel=None, slippers=None,
                                   smile=1.0 if got else 0.4, mouth=0.5 if got else 0.0, left="sack" if got else "down",
                                   right="sack" if got else "down"), (0.68, hop, 0.95), -0.25, 1.0))
            if not got:
                letter((0.0, 1.0, -0.8), (0.65, 1.45, 1.05), back, 0.7)
            else:
                labels.append(((0.68, 2.05, 1.0), "✓ Answer received", 50, (255, 255, 255, 255), (36, 150, 80, 250)))
            eye = mix((0.9, 1.9, 5.9), (0.3, 1.8, 5.2), p)
            target = (0.05, 1.15, 0.0)
        elif k == 6:
            stop = self.beat(6, 1)
            spent = ease((u - stop + 0.2) / 1.1)
            empty = spent > 0.96
            soups.append(put(key_and_coins(t, spent), (0.0, 1.75 + 0.03 * math.sin(t * 2), 0.2), 0.25 * math.sin(t * 1.1), 1.15))
            soups.append(put(robot(t, TEAL, gate=True, happy=0.0 if empty else 1.0, point=0), (-0.62, -0.05, 0.5), 0.35, 0.9))
            if u > stop + 0.2:
                letter((1.9, 0.9, 0.7), (0.55, 0.75, 0.6), (u - stop - 0.2) / 0.8, 0.3)
            if empty:
                labels.append(((0.35, 0.55, 0.9), "REFUSED", 92 + int(6 * math.sin(t * 10)), (255, 255, 255, 255), (214, 48, 44, 250)))
            labels.append(((0.0, 2.45, 0.2), "Budget per key", 56, (26, 20, 30, 255), (255, 208, 60, 250)))
            eye = mix((0.35, 1.9, 6.0), (-0.2, 1.75, 5.5), p)
            target = (0.0, 1.3, 0.1)
        else:
            booths([(1, GREEN), (1, GREEN), (1, GREEN)], [1.4, 1.0, 1.4], names=False)
            soups.append(put(robot(t, TEAL, gate=True, happy=1.0, wave=1.0), (-0.48, 0, 0.6), 0.18, 1.12))
            soups.append(put(nanna(t, outfit="tee", glasses=True, mustache=False, towel=None, slippers=None, smile=1.0,
                                   right="wave"), (0.62, 0, 0.6), -0.2, 0.95))
            eye = mix((-0.3, 1.8, 5.6), (0.3, 2.0, 6.4), p)
            target = (0.0, 1.2, -0.2)

        eye, target = np.asarray(eye, F32), np.asarray(target, F32)
        vp = camera(eye, target, fov)
        image = self.renderer.render([s.arrays() for s in soups if s.items], vp, eye, focus, 5.5,
                                     {"top": rgb(40, 46, 90), "low": rgb(96, 100, 160), "fog": rgb(90, 98, 150),
                                      "fog_start": 12.0}, still=still)
        for point, text, size, fill, boxed in labels:
            x, y, dist = project(vp, point)
            if dist > 0:
                edge = 115 if text.startswith("Model ") else 240  # the small name tags stay over their own doors
                x, y = int(round(min(max(x, edge), 1020 - edge) / 4) * 4), int(round(min(max(y, 260), 1310) / 4) * 4)
                words_layer(text, size, fill, y, 560, boxed, x).over(image)
        if k == 0:  # the promise, on screen from the first frame
            words_layer("Your AI hit a limit?", 74, (255, 214, 46, 255), 300, 860).over(image)
        if k == 4 and u > self.beat(4, 1) + 0.6:
            self.card.over(image, ease((u - self.beat(4, 1) - 0.6) / 0.3))
        for a, b, text, key in self.words:
            if a <= t < b:
                pop = ease((t - a) / 0.09)
                words_layer(text, int((104 if key else 92) * (0.86 + 0.14 * pop)),
                            (255, 214, 46, 255) if key else (255, 255, 255, 255), 1450).over(image)
        if k == len(self.beats) - 1 and u > self.beat(k, 1) + 0.5:
            self.subscribe(image, u - self.beat(k, 1) - 0.5)
        return image

    def subscribe(self, image, u: float) -> None:
        """the button, a mouse pointer that clicks it, and the bell ringing"""
        clicked = u > 0.75
        words_layer("✓ SUBSCRIBED" if clicked else "SUBSCRIBE", 62, (255, 255, 255, 255), 520, 560,
                    (90, 96, 112, 255) if clicked else (224, 36, 36, 255), 470).over(image, ease(u / 0.25))
        bx, by = 800, 520
        swing = 16 * math.sin(u * 18) * clamp(1.9 - u) if clicked else 0
        bell = np.array([(-34, 22), (-24, 8), (-22, -16), (-10, -32), (0, -36), (10, -32), (22, -16), (24, 8), (34, 22)], float)
        a = math.radians(swing)
        rot = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]])
        cv2.circle(image, (bx, by), 56, (250, 250, 250), -1, cv2.LINE_AA)
        cv2.fillPoly(image, [(bell @ rot.T + (bx, by + 2)).astype(np.int32)], (30, 170, 255), cv2.LINE_AA)
        clap = (np.array([0, 34.0]) @ rot.T + (bx, by + 2)).astype(int)
        cv2.circle(image, tuple(int(v) for v in clap), 9, (30, 170, 255), -1, cv2.LINE_AA)
        q = ease(u / 0.7)
        px, py = int(700 - 200 * q), int(700 - 165 * q)
        press = 0.86 if 0.7 < u < 0.85 else 1.0
        arrow = np.array([(0, 0), (0, 76), (19, 59), (33, 90), (48, 83), (34, 53), (58, 52)], float) * press + (px, py)
        cv2.fillPoly(image, [arrow.astype(np.int32)], (255, 255, 255), cv2.LINE_AA)
        cv2.polylines(image, [arrow.astype(np.int32)], True, (30, 20, 30), 4, cv2.LINE_AA)


def sound(film: Film, work: Path) -> Path:
    c, b = film.cuts, film.beat
    cues = [(c[0] + 0.9, "blip", 1.0), (c[0] + b(0, 1), "click", 1.0)]
    cues += [(x - 0.3, "whoosh", 0.5) for x in c[1:-1]]
    cues += [(c[2] + 0.85, "ding", 0.8), (c[3] + 0.4, "clack", 1.0), (c[3] + 1.2, "clack", 1.0),
             (c[4] + b(4, 1) + 0.8, "swipe", 1.0), (c[4] + b(4, 1) + 1.2, "ding", 0.9), (c[5] + 1.5, "chime", 0.7),
             (c[6] + b(6, 1) + 1.0, "clack", 1.0), (c[7] + b(7, 1) + 1.2, "click", 1.0), (c[7] + b(7, 1) + 1.3, "ding", 0.8)]
    cues += [(c[6] + b(6, 1) - 0.1 + i * 0.13, "tick", 0.8) for i in range(8)]
    energy = [(a, z, 0.55 if i in (0, 1) else 0.8) for i, (a, z) in enumerate(itertools.pairwise(c))]
    snd.mix(work / "voice.wav", cues, film.length, energy, work / "sound.wav", seed=41, fade=(0.3, 0.12))
    return work / "sound.wav"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path)
    ap.add_argument("--fake", action="store_true", help="silent stand-in voice, for layout tests")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    work = args.work or Path(tempfile.mkdtemp(prefix="gateway_"))
    work.mkdir(parents=True, exist_ok=True)
    film = Film(work, args.fake, args.ss)
    print(f"length {film.length:.1f} s, cuts {[round(c, 2) for c in film.cuts]}")
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for k, (a, b) in enumerate(itertools.pairwise(film.cuts)):
            for n, q in enumerate((0.3, 0.88)):
                cv2.imwrite(str(args.stills / f"s{k}{n}.jpg"), film.frame(a + (b - a) * q))
        return 0
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-i", str(sound(film, work)), "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M",
         "-bufsize", "18M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart",
         str(args.out)], stdin=subprocess.PIPE)
    for i in range(int(film.length * FPS)):
        ffmpeg.stdin.write(film.frame(i / FPS).tobytes())
    ffmpeg.stdin.close()
    if ffmpeg.wait():
        raise SystemExit("ffmpeg failed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
