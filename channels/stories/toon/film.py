"""The Vinayaka fruit story as a 3D cartoon: seven shots cut to the narration, with a moving camera
and one or two words at a time. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.film --audio voice.wav --starts starts.json --out film.mp4
  python3 -m channels.stories.toon.film --audio voice.wav --starts starts.json --stills DIR [--at 1,2]
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import os
import re
import subprocess
import tempfile
import unicodedata
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import Overlay, bed, read_wav, write_wav
from channels.stories.toon import cast
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    camera,
    place,
    project,
    ry,
    tube,
    v3,
)
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1080, 1920, 30
STORY = Path(__file__).parents[1] / "ganesha_fruit.json"
SAY_Y, TAG_Y = 1330, 420


def clamp(v):
    return min(1.0, max(0.0, v))


def ease(v):
    v = clamp(v)
    return v * v * (3 - 2 * v)


def mix(a, b, k):
    return np.asarray(a, F32) * (1 - k) + np.asarray(b, F32) * k


def put(soup, pos, yaw=0.0, scale=1.0, pitch=0.0, roll=0.0):
    return soup.moved(place(pos, yaw, scale, pitch, roll))


class Shot:
    """what one frame shows"""

    def __init__(self, eye, target, fov=40.0, focus=(0, 0.5, 0.3), reach=5.5):
        self.eye, self.target, self.fov, self.focus, self.reach = eye, target, fov, focus, reach
        self.soups: list = []
        self.glows: list = []  # (world point, world radius, strength)
        self.look: dict = {}

    def add(self, *soups):
        self.soups.extend(soups)


def parents(shot, t, *, left=(-0.8, 0, -0.1), right=(0.82, 0, -0.1), closed=False, pose="bless", nod=0.0, spear=True):
    """Shiva and Parvati, with the trident standing beside him"""
    shot.add(put(cast.shiva(t, closed=closed, pose=pose, nod=nod), left, 0.22),
             put(cast.parvati(t, nod=nod), right, -0.28))
    if spear:
        shot.add(put(cast.trishul(t), (left[0] - 0.78, 0, left[2] - 0.15), 0.1))


def fruit_at(shot, t, p, scale=1.15, glow=1.0):
    shot.add(put(cast.fruit(t), p, 0.35 * math.sin(t * 1.3), scale))
    shot.glows.append((p, 0.42 * scale, glow))


# ---------------------------------------------------------------- the seven shots
def shot_kailasa(t, u, d) -> Shot:
    k = ease(u / d)
    push = ease((u - d * 0.45) / (d * 0.55))
    shot = Shot(mix((1.5, 2.9, 8.6), (0.05, 1.85, 5.7), ease(u / (d * 0.92))), mix((0, 1.3, 0), (0, 1.17, 0), k), 40 - 2 * push)
    parents(shot, t, left=(-0.66, 0, -0.1), right=(0.7, 0, -0.1), closed=u < d * 0.5, pose="bless")
    fruit_at(shot, t, (0.02, 1.86 + 0.07 * math.sin(t * 2.4), 0.15), 1.1 + 0.18 * push, 1.0 + 0.3 * push)
    return shot


def shot_brothers(t, u, d) -> Shot:
    k = ease(u / d)
    shot = Shot(mix((-0.9, 1.55, 6.9), (0.45, 1.45, 6.3), k), mix((0, 1.2, 0.9), (0, 1.17, 1.0), k), 40)
    parents(shot, t, left=(-1.0, 0, -0.45), right=(1.0, 0, -0.45), spear=False)
    came = ease(u / 1.05)
    hop, hop2 = abs(math.sin(u * 6.2)) * 0.10 * (u > 1.2), abs(math.sin(u * 6.2 + 1.5)) * 0.10 * (u > 1.6)
    shot.add(put(cast.ganesha(t, right="reach" if u > 1.25 else "rest", left="rest", nod=-0.14 * ease((u - 1.1) / 0.4),
                              walk=u * 13 if came < 0.98 else 0.0),
                 (-2.2 + 1.66 * came, hop, 1.2), 0.9 * (1 - came) + 0.12))
    shot.add(put(cast.kumara(t, pose="reach" if u > 1.7 else "spear", smile=1.0 if u > 1.7 else 0.0, look_up=0.16 * ease((u - 1.4) / 0.4)),
                 (2.2 - 1.6 * came, hop2, 1.2), -0.9 * (1 - came) - 0.16))
    fruit_at(shot, t, (0.0, 2.12 + 0.08 * math.sin(t * 2.7), 1.15), 1.0, 0.6)
    return shot


def shot_test(t, u, d) -> Shot:
    k = ease(u / d)
    near = ease((u - d * 0.68) / (d * 0.3))
    eye = mix(mix((0.5, 2.75, 7.4), (-0.15, 2.3, 6.5), k), (-0.45, 1.6, 4.9), near)
    target = mix((-0.15, 1.15, 0.2), (-0.48, 1.18, 0.0), near)
    shot = Shot(eye, target, 40)
    parents(shot, t, left=(-0.5, 0, -0.15), right=(0.85, 0, -0.3), nod=0.05 * math.sin(u * 4.5), spear=False)
    fruit_at(shot, t, (-0.98, 1.03 + 0.03 * math.sin(t * 3), 0.12), 0.72, 0.8)
    shot.add(put(cast.worlds(t, ease((u - 0.15) / 0.9), 0.98), (-0.35, 1.42, -0.55)))
    back = 1 - near * 0.5
    shot.add(put(cast.ganesha(t, left="down", right="down", head_turn=0.2), (-1.42 - near * 0.5, 0, 2.2), math.pi - 0.5, back))
    shot.add(put(cast.kumara(t, pose="spear"), (1.12 + near * 0.6, 0, 2.35), math.pi + 0.5, back * 0.92))
    return shot


def shot_peacock(t, u, d) -> Shot:
    go = clamp((u - 0.85) / (d - 0.85))
    lift = ease(u / 0.95)
    p0, p1, p2, p3 = v3(0.55, 0.12, 0.9), v3(0.35, 1.05, 0.9), v3(-0.7, 2.3, 0.2), v3(-5.6, 4.9, -9.0)
    if u < 0.85:
        pos = mix(p0, (0.45, 0.62, 0.9), ease(u / 0.85))
    else:
        a, g = (0.45, 0.62, 0.9), go**1.25
        pos = mix(mix(mix(a, p1, g), mix(p1, p2, g), g), mix(mix(p1, p2, g), mix(p2, p3, g), g), g)
    follow = 0.62 * ease((u - 0.7) / 1.6)
    target = mix((0.1, 1.05, 0.5), pos + v3(0, 0.3, 0), follow)
    shot = Shot(mix((0.75, 1.3, 6.4), (0.2, 1.6, 6.7), ease(u / d)), target, 42, focus=(0, 0.3, 0.4))
    flap = 0.42 * math.sin(t * 13) + 0.1
    bird = cast.peacock(t, flying=u > 0.3, flap=flap * lift)
    rider = put(cast.kumara(t, pose="ride", seated=True, smile=1.0), (0.0, 0.27, -0.06), 0.0, 0.66)
    bird.extend(rider)
    yaw = -1.25 - 0.55 * go
    shot.add(bird.moved(place(pos, yaw, 1.0, -0.22 * ease((u - 0.8) / 0.5) * (1 - go * 0.6))))
    if go > 0.12:
        lines = Soup()
        back = (ry(yaw) @ v3(0, 0, -1))
        rng = np.random.default_rng(3)
        for _ in range(9):
            off = v3(rng.uniform(-0.3, 0.3), rng.uniform(0.0, 0.95), rng.uniform(-0.4, 0.4))
            start = pos + off + back * (1.2 + rng.uniform(0, 0.5))
            lines.add(tube([start, start + back * (0.35 + 0.9 * go)], [0.011, 0.001], sides=5), (1.0, 1.0, 1.0), 1)
        shot.add(lines)
    watch = ease((u - 1.0) / 0.8)
    shot.add(put(cast.ganesha(t, left="down", right="down", nod=-0.2 * watch), (-0.68, 0, 1.75), math.pi - 0.75 - 0.2 * watch, 0.9))
    parents(shot, t, left=(-1.15, 0, -0.75), right=(1.2, 0, -0.75), spear=False)
    return shot


def shot_mouse(t, u, d, seen) -> Shot:
    """seen: when "little mouse" is said"""
    down = ease((u - seen + 0.4) / 0.55)
    creep = ease(u / d)
    eye = mix(mix((-0.2, 1.45, 5.4), (-0.05, 1.4, 5.0), creep), (0.55, 1.5, 4.9), down)
    target = mix((0.0, 1.0, 1.0), (0.3, 0.62, 1.2), down)
    shot = Shot(eye, target, 33, focus=(0, 0.3, 1.1), reach=3.5)
    looking = ease((u - seen - 0.2) / 0.4)
    shot.add(put(cast.ganesha(t, right="chin" if looking < 0.5 else "rest", left="belly" if False else "rest",
                              head_tilt=0.13 * math.sin(u * 2.3) * (1 - looking) - 0.10 * looking,
                              nod=0.22 * looking, head_turn=0.42 * looking, swing=0.05 * math.sin(t * 2.6)),
                 (-0.1, 0, 1.0), 0.08))
    came = ease((u - seen + 0.55) / 0.55)
    if came > 0:
        hop = abs(math.sin((u - seen) * 11)) * 0.09 * clamp(1.2 - (u - seen))
        shot.add(put(cast.mouse(t, look_up=0.45 * ease((u - seen - 0.3) / 0.3)), (0.72 + 1.3 * (1 - came), hop, 1.45), -0.62, 1.2))
    parents(shot, t, left=(-1.2, 0, -0.9), right=(1.2, 0, -0.9), spear=False)
    return shot


def shot_round(t, u, d, turning) -> Shot:
    """turning: how long the three rounds take, so they end as he speaks"""
    progress = clamp(u / turning)
    done = u >= turning
    settle = ease((u - turning + 0.25) / 1.0)
    orbit = 0.25 * math.sin(u * 0.5)
    eye = mix((orbit, 5.6, 6.2), (0.35, 2.25, 6.9), settle)
    shot = Shot(eye, mix((0, 0.55, 0.3), (0.0, 1.05, 0.5), settle), 40)
    parents(shot, t, left=(-0.55, 0, -0.1), right=(0.58, 0, -0.1), spear=False, closed=done)
    theta = math.pi / 2 + 3 * 2 * math.pi * progress

    def on_path(a):
        return (1.55 * math.cos(a), 0.0, 0.15 + 1.45 * math.sin(a))

    def heading(a):
        return math.atan2(-1.55 * math.sin(a), 1.45 * math.cos(a))

    if done:
        face_front = ease((u - turning) / 0.35)
        yaw = heading(theta) * (1 - face_front)
        shot.add(put(cast.ganesha(t, left="fold", right="fold", closed=True, nod=0.12 * face_front), on_path(theta), yaw))
        shot.add(put(cast.mouse(t, look_up=0.3), (0.72, 0, 1.75), -0.7, 0.95))
    else:
        bob = abs(math.sin(u * 16)) * 0.045
        x, _, z = on_path(theta)
        shot.add(put(cast.ganesha(t, walk=u * 16, left="rest", right="rest"), (x, bob, z), heading(theta), 0.92))
        x, _, z = on_path(theta - 0.62)
        shot.add(put(cast.mouse(t), (x, abs(math.sin(u * 23)) * 0.06, z), heading(theta - 0.62), 0.95))
    shot.add(put(cast.worlds(t, ease((u - turning - 0.15) / 0.9), 1.12), (0.0, 1.38, -0.7)))
    return shot


def shot_win(t, u, d) -> Shot:
    k = ease(u / d)
    shot = Shot(mix((0.85, 1.75, 6.2), (-0.35, 2.7, 8.3), k), mix((0.0, 1.12, 0.8), (0.0, 1.3, 0.3), k), 40)
    parents(shot, t, left=(-1.12, 0, -0.3), right=(1.14, 0, -0.3), closed=False)
    hop = abs(math.sin(u * 5.0)) * 0.11 * clamp(2.6 - u * 0.6)
    shot.add(put(cast.ganesha(t, left="hold", right="up", closed=True, swing=0.05 * math.sin(t * 5)), (0.0, hop, 1.3), 0.02))
    fruit_at(shot, t, (-0.45, 1.17 + hop, 1.66), 0.82, 1.0)
    shot.add(put(cast.mouse(t, look_up=0.35), (0.82, abs(math.sin(u * 8)) * 0.09, 1.75), -0.75, 1.0))
    shot.add(cast.petals(u))
    back = ease((u - 1.3) / (d - 2.1))  # Kumara gets back after the fruit has been given
    bird = cast.peacock(t, flying=True, flap=0.4 * math.sin(t * 11))
    bird.extend(put(cast.kumara(t, pose="ride", seated=True, smile=1.0), (0.0, 0.27, -0.06), 0.0, 0.66))
    if u > 1.3:
        shot.add(bird.moved(place(mix((-5.6, 3.7, -5.0), (-0.9, 2.95, -2.2), back), 1.15, 0.95)))
    return shot


SHOTS = (shot_kailasa, shot_brothers, shot_test, shot_peacock, shot_mouse, shot_round, shot_win)


# ---------------------------------------------------------------- words
def aksharas(word: str) -> int:
    return sum(1 for ch in word if unicodedata.category(ch)[0] not in "MPZ") or 1


def chunks(say: str) -> list[str]:
    words = narration.words_only(say).split()
    out, i = [], 0
    while i < len(words):
        ends = re.search(r"[,!?.…]$", words[i])
        if i + 1 < len(words) and not ends and aksharas(words[i]) + aksharas(words[i + 1]) <= 8:
            out.append(f"{words[i]} {words[i + 1]}")
            i += 2
        else:
            out.append(words[i])
            i += 1
    return [c.rstrip(",") for c in out]


def timed(voice, rate, a: float, b: float, says: list[str]) -> list[tuple[float, float, str]]:
    """spread the chunks over the time in [a, b] in which somebody is speaking"""
    step = int(rate * 0.02)
    seg = voice[int(a * rate): int(b * rate)]
    n = len(seg) // step
    level = np.sqrt((seg[: n * step].reshape(n, step) ** 2).mean(axis=1) + 1e-12)
    spoken = np.concatenate([[0], np.cumsum(20 * np.log10(level) > -40)])
    total = spoken[-1] or 1
    weight = np.array([aksharas(c) + 0.7 for c in says], float)
    first = np.concatenate([[0], np.cumsum(weight)[:-1]]) / weight.sum()
    starts = [a + 0.02 * int(np.searchsorted(spoken, f * total, side="right") - 1) for f in first]
    ends = [*starts[1:], b + 0.3]
    return [(s, e, c) for s, e, c in zip(starts, ends, says, strict=True)]


def speech_runs(voice, rate, a: float, b: float) -> list[list[float]]:
    """the stretches of [a, b] in which somebody is speaking; a tiny blip belongs to what follows it"""
    step = int(rate * 0.02)
    seg = voice[int(a * rate): int(b * rate)]
    n = len(seg) // step
    on = 20 * np.log10(np.sqrt((seg[: n * step].reshape(n, step) ** 2).mean(axis=1) + 1e-12)) > -40
    runs: list[list[float]] = []
    for i in np.flatnonzero(on):
        start, end = a + i * 0.02, a + (i + 1) * 0.02
        if runs and start - runs[-1][1] < 0.14:
            runs[-1][1] = end
        else:
            runs.append([start, end])
    i = 0
    while len(runs) > 1 and i < len(runs):
        if runs[i][1] - runs[i][0] < 0.2:
            j = i if i + 1 < len(runs) else i - 1
            runs[j: j + 2] = [[runs[j][0], runs[j + 1][1]]]
        else:
            i += 1
    return runs


def captions(voice, rate, a: float, b: float, phrases: list[str]) -> list[tuple[float, float, str]]:
    """one phrase for each stretch of speech, and inside it the words in step with their length"""
    runs = speech_runs(voice, rate, a, b)
    while len(runs) > len(phrases):
        j = min(range(len(runs) - 1), key=lambda i: runs[i + 1][0] - runs[i][1])
        runs[j: j + 2] = [[runs[j][0], runs[j + 1][1]]]
    if len(runs) < len(phrases):
        return timed(voice, rate, a, b, [c for p in phrases for c in chunks(p)])
    out = []
    for k, (phrase, (start, end)) in enumerate(zip(phrases, runs, strict=True)):
        upto = runs[k + 1][0] if k + 1 < len(runs) else end + 0.3
        inside = timed(voice, rate, start, end, chunks(phrase))
        out.extend([*inside[:-1], (inside[-1][0], upto, inside[-1][2])])
    return out


def lettering(text: str, y: int, size: int, fill, width: int = 800) -> Overlay:
    while size > 40 and font(size, 800).getlength(text) > width:
        size -= 2
    image = Image.new("RGBA", (W, H))
    ImageDraw.Draw(image).text((540, y), text, font=font(size, 800), fill=fill, anchor="mm",
                               stroke_width=max(5, size // 11), stroke_fill=(30, 20, 18, 255))
    problems = reels.covered(image)
    if problems:
        raise SystemExit(f"{text!r} would be covered: {problems}")
    return Overlay.from_image(image)


WHITE_TEXT, YELLOW_TEXT = (255, 255, 255, 255), (255, 214, 46, 255)
KEY_WORDS = ("దివ్యఫలం", "లోకాలన్నీ", "నెమలి", "ఎలుక", "లోకం")


class Film:
    def __init__(self, voice: np.ndarray, rate: int, starts: list[float], ss: float = 1.5):
        self.length = len(voice) / rate
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.world = cast.kailasa().arrays()
        story = json.loads(STORY.read_text(encoding="utf-8"))
        ends = [*[s - 0.3 for s in starts[1:]], self.length - 1.45]
        self.words, said = [], []
        for scene, a, b in zip(story["scenes"], starts, ends, strict=True):
            for s, e, text in captions(voice, rate, a, b + 0.3, scene.get("phrases") or [narration.words_only(scene["say"])]):
                key = any(word in text for word in KEY_WORDS)
                self.words.append((s, e, lettering(text, SAY_Y, 108 if key else 100, YELLOW_TEXT if key else WHITE_TEXT)))
                said.append((s, text))

        def heard(word: str) -> float:
            return next(s for s, text in said if word in text)

        self.cue = {4: heard("ఎలుక") - self.cuts[4], 5: min(heard("మీరే") - self.cuts[5] - 0.1, self.cuts[6] - self.cuts[5] - 1.6)}
        turning = self.cue[5]  # 1, 2, 3 as each round is finished
        self.tags = [(self.cuts[5] + turning * a, self.cuts[5] + turning * b, lettering(n, TAG_Y, 190, YELLOW_TEXT))
                     for n, a, b in (("1", 1 / 3, 2 / 3), ("2", 2 / 3, 1.0), ("3", 1.0, 1.0 + 0.6 / turning))]
        self.ask = lettering(reels.ASK, 1460, 54, YELLOW_TEXT)
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))

    def shine(self, image, vp, shot, t) -> None:
        for point, radius, strength in shot.glows:
            x, y, dist = project(vp, point)
            if dist <= 0:
                continue
            r = int(radius / math.tan(math.radians(shot.fov) / 2) * H / 2 / dist * 1.5)
            if r < 8 or x < -r or x > W + r or y < -r or y > H + r:
                continue
            x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r), max(0, int(y) - r), min(H, int(y) + r)
            if x1 <= x0 or y1 <= y0:
                continue
            gx = (np.arange(x0, x1, 4, dtype=F32) - x) / r
            gy = (np.arange(y0, y1, 4, dtype=F32) - y) / r
            fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
            level = strength * (0.85 + 0.15 * math.sin(t * 6))
            light = np.clip(fall[..., None] * np.array([60, 170, 235], F32) * level, 0, 255).astype(np.uint8)
            light = cv2.resize(light, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR)
            image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], light)
            for i, (a, far, phase) in enumerate(self.sparkle):
                twinkle = max(0.0, math.sin(t * 4.5 + phase * 9 + i))
                if twinkle < 0.35:
                    continue
                ang, dist_px = a * math.tau + t * 0.4, r * (0.42 + 0.45 * far)
                cx, cy = int(x + math.cos(ang) * dist_px), int(y + math.sin(ang) * dist_px)
                arm = int(3 + r * 0.07 * twinkle)
                cv2.line(image, (cx - arm, cy), (cx + arm, cy), (215, 250, 255), 3, cv2.LINE_AA)
                cv2.line(image, (cx, cy - arm), (cx, cy + arm), (215, 250, 255), 3, cv2.LINE_AA)

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(SHOTS)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        shot = SHOTS[k](t, u, d, self.cue[k]) if k in self.cue else SHOTS[k](t, u, d)
        lamps = Soup()
        for i, spot in enumerate(cast.lamp_ring()):
            lamps.extend(cast.diya(t, i * 1.7).moved(spot))
        vp = camera(shot.eye, shot.target, shot.fov)
        batches = [lamps.arrays()] + [s.arrays() for s in shot.soups if s.items]
        image = self.renderer.render(batches, vp, shot.eye, shot.focus, shot.reach, shot.look, still=self.world)
        self.shine(image, vp, shot, t)
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        for start, end, tag in self.tags:
            if start <= t < end:
                tag.over(image, ease((t - start) / 0.12))
        if k == len(SHOTS) - 1 and u > 2.3:
            self.ask.over(image, ease((u - 2.3) / 0.3))
        return image


# ---------------------------------------------------------------- sound and files
def squeak(rate: int) -> np.ndarray:
    out = np.zeros(int(0.42 * rate), np.float32)
    for when in (0.0, 0.2):
        n = int(0.13 * rate)
        t = np.arange(n) / rate
        chirp = np.sin(2 * np.pi * (2100 * t + 6500 * t**2)) * np.sin(np.pi * t / (n / rate)) ** 2
        out[int(when * rate): int(when * rate) + n] += chirp.astype(np.float32)
    return out


def soundtrack(voice: np.ndarray, rate: int, cuts: list[float], cue: dict) -> np.ndarray:
    track = voice + bed(len(voice), rate, cuts, cue[5])
    said = speech_runs(voice, rate, cuts[4] + 0.2, cuts[5])[-1][1]  # "little mouse" ends here
    at = int(min(said + 0.05, cuts[5] - 0.35) * rate)
    piece = squeak(rate)[: len(track) - at]
    track[at: at + len(piece)] += piece * 0.05
    return track


def encode(film: Film, first: int, last: int, path: Path) -> None:
    tmp = path.with_name("part_" + path.name)
    ffmpeg = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
         "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "9M", "-bufsize", "18M",
         "-pix_fmt", "yuv420p", str(tmp)],
        stdin=subprocess.PIPE)
    for i in range(first, last):
        ffmpeg.stdin.write(cv2.cvtColor(film.frame(min(i / FPS, film.length - 1e-3)), cv2.COLOR_BGR2RGB).data)
    ffmpeg.stdin.close()
    if ffmpeg.wait():
        raise SystemExit("ffmpeg failed")
    os.replace(tmp, path)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--starts", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-6) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate = read_wav(args.audio)
    film = Film(voice, rate, json.loads(args.starts.read_text()), args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            cv2.imwrite(str(args.stills / f"at_{t:05.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times], "cuts", [round(c, 2) for c in film.cuts])
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="toon_"))
    work.mkdir(parents=True, exist_ok=True)
    frames = [round(c * FPS) for c in film.cuts[:-1]] + [math.ceil(film.length * FPS)]
    again = {int(x) for x in args.only.split(",") if x}
    mine = {int(x) for x in args.shots.split(",") if x}
    parts = []
    for k, (first, last) in enumerate(itertools.pairwise(frames)):
        parts.append(work / f"shot{k}.mp4")
        if mine and k not in mine:
            continue
        if not parts[-1].exists() or k in again:
            encode(film, first, last, parts[-1])
            print(f"shot {k}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    write_wav(work / "sound.wav", soundtrack(voice, rate, film.cuts, film.cue), rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
