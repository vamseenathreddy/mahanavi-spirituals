"""Nanna, his software job and the one lie he told every day, as a 3D cartoon told by his daughter, from
her childhood nights to her send-off and after: twenty-one short scenes cut to the narration. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.nanna_film --voices DIR --out film.mp4
  python3 -m channels.stories.toon.nanna_film --voices DIR --stills DIR [--at 1,2]

--voices holds one wav per Gemini voice, as the voice-sample workflow makes them (--voice cast).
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

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone, write_wav
from channels.stories.toon import cast, family, homes, office, wedding
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    ball,
    box,
    camera,
    project,
    rgb,
    rx,
    ry,
    unit,
    v3,
)
from channels.stories.toon.film import (
    FPS,
    Film,
    H,
    Shot,
    W,
    clamp,
    ease,
    encode,
    lettering,
    mix,
    put,
)
from channels.stories.toon.squirrel_film import levelled, phrase_captions, stretched
from mahanavi.video.rashi_2027_table import font

STORY = Path(__file__).parents[1] / "nanna.json"
WEDDING = Path(__file__).parents[1] / "nanna_wedding.json"  # the second part; its own recording, in --voices/wedding
END = Path(__file__).parents[1] / "nanna_end.json"  # the closing line, recorded on its own in --voices/end
SAY_Y = 1330
WHITE, YELLOW = (255, 255, 255, 255), (255, 214, 46, 255)
PINK, BLUE = (255, 176, 214, 255), (156, 232, 255, 255)  # her words to him, and his
SPEAKER = {"ask": PINK, "lie": BLUE, "why": BLUE, "plea": PINK, "brave": BLUE, "answer": BLUE}
KEY_WORDS = ("అబద్ధం", "అలసట", "డెడ్‌లైన్లు", "లాప్‌టాప్", "డిగ్రీ", "వంతు", "ప్రేమ", "కళ్ళు", "ఒక్కరే", "అప్పగింతల", "దగ్గరే",
             "నాన్నెప్పుడూ", "తప్పు")
SLOWEST, PACE = 0.86, 12.0  # quick lines are slowed towards this many characters a second (for children)

DESK = 0.74
LAPTOP = (0.0, DESK, -0.05)
DAD = v3(0.0, 0.0, -0.45)  # on his chair, at home and at work
CHILD_BY_DAD = v3(0.50, 0.0, -0.40)  # close by his chair
CHILD_AT_DESK = v3(0.72, 0.0, 0.04)  # at the end of the desk

# ---------------------------------------------------------------- light
NIGHT = {"sun": v3(0.30, 0.25, 0.24), "sky_light": v3(0.62, 0.58, 0.66), "ground_light": v3(0.50, 0.40, 0.38),
         "to_sun": unit(v3(0.45, 0.62, 0.64)), "fog_most": 0.0}
HOME = {"sun": v3(0.30, 0.25, 0.20), "sky_light": v3(0.60, 0.56, 0.64), "ground_light": v3(0.48, 0.40, 0.36),
        "to_sun": unit(v3(-0.30, 0.60, 0.74)), "fog_most": 0.0}
OFFICE = {"sun": v3(0.32, 0.30, 0.27), "sky_light": v3(0.72, 0.73, 0.80), "ground_light": v3(0.58, 0.53, 0.50),
          "to_sun": unit(v3(-0.35, 0.72, 0.60)), "fog_most": 0.0}
EVENING = {"sun": v3(0.36, 0.24, 0.15), "sky_light": v3(0.58, 0.52, 0.62), "ground_light": v3(0.46, 0.38, 0.36),
           "to_sun": unit(v3(-0.50, 0.55, 0.66)), "fog_most": 0.0}
ROAD = {"top": rgb(150, 182, 232), "low": rgb(255, 214, 172), "fog": rgb(232, 210, 198), "fog_start": 9.0, "fog_scale": 40.0,
        "fog_most": 0.75, "sun": v3(0.62, 0.50, 0.34), "sky_light": v3(0.66, 0.66, 0.78), "ground_light": v3(0.56, 0.48, 0.42),
        "to_sun": unit(v3(0.35, 0.55, 0.76))}
HALL = {"sun": v3(0.44, 0.40, 0.32), "sky_light": v3(0.70, 0.66, 0.66), "ground_light": v3(0.56, 0.48, 0.42),
        "to_sun": unit(v3(-0.30, 0.70, 0.65)), "fog_most": 0.0}
MANDAPAM = {"sun": v3(0.40, 0.33, 0.22), "sky_light": v3(0.66, 0.60, 0.62), "ground_light": v3(0.56, 0.46, 0.40),
            "to_sun": unit(v3(-0.25, 0.60, 0.75)), "fog_most": 0.0}
DUSK = {"top": rgb(112, 122, 190), "low": rgb(255, 178, 136), "fog": rgb(236, 182, 166), "fog_start": 8.0, "fog_scale": 30.0,
        "fog_most": 0.6, "sun": v3(0.52, 0.34, 0.22), "sky_light": v3(0.60, 0.54, 0.68), "ground_light": v3(0.50, 0.40, 0.38),
        "to_sun": unit(v3(-0.45, 0.50, 0.74))}
WARM = {"sun": v3(0.34, 0.28, 0.21), "sky_light": v3(0.62, 0.56, 0.60), "ground_light": v3(0.50, 0.42, 0.36),
        "to_sun": unit(v3(-0.30, 0.60, 0.74)), "fog_most": 0.0}


def scene_spans(x: np.ndarray, rate: int, says: list[str]) -> list[tuple[float, float]]:
    """like narration.scene_spans (the cuts fall in pauses, each scene getting its fair share of the speech),
    found step by step so that a long clip with many scenes is split quickly"""
    total = len(x) / rate
    pauses: list[list[float]] = []
    for a, b in narration.quiet_runs(x, rate, -38, 0.3):
        if pauses and a - pauses[-1][1] < 0.15:
            pauses[-1][1] = b
        else:
            pauses.append([a, b])
    first = pauses[0][1] if pauses and pauses[0][0] < 0.05 else 0.0
    end = pauses[-1][0] if pauses and pauses[-1][1] > total - 0.05 else total
    inner = [p for p in pauses if p[0] > 1.0 and p[1] < total - 0.5]
    weight = np.array([len(narration.words_only(s)) for s in says], float)
    weight /= weight.sum()

    def speech(a: float, b: float) -> float:
        return (b - a) - sum(max(0.0, min(b, q) - max(a, p)) for p, q in pauses)

    spoken = speech(first, end)
    best = {(0, -1): (0.0, [])}
    for k in range(1, len(says)):
        for i in range(len(inner)):
            options = [(cost + 30 * (speech(first if j < 0 else inner[j][1], inner[i][0]) / spoken - weight[k - 1]) ** 2
                        - 0.15 * (inner[i][1] - inner[i][0]), [*path, i])
                       for (kk, j), (cost, path) in best.items() if kk == k - 1 and j < i]
            if options:
                best[(k, i)] = min(options)
    ends = [(cost + 30 * (speech(first if j < 0 else inner[j][1], end) / spoken - weight[-1]) ** 2, path)
            for (kk, j), (cost, path) in best.items() if kk == len(says) - 1]
    _, path = min(ends)
    return list(zip([first] + [inner[i][1] for i in path], [inner[i][0] for i in path] + [end], strict=True))


def story() -> list[dict]:
    """every scene in order: the first part without its ending, the wedding part with the new ending, the last line"""
    first, more, end = (json.loads(p.read_text(encoding="utf-8"))["scenes"] for p in (STORY, WEDDING, END))
    new = {s["key"] for s in more}
    return [s for s in first if s["key"] not in new] + more + end


def voice_track(folder: Path) -> tuple[np.ndarray, int, list[float]]:
    """each recording cut into its own scenes, then the story's scenes in order"""
    pieces: dict[str, np.ndarray] = {}
    rate = 0
    for part, path in (("", STORY), ("wedding", WEDDING), ("end", END)):
        scenes = json.loads(path.read_text(encoding="utf-8"))["scenes"]
        for voice in dict.fromkeys(s["voice"] for s in scenes):
            clip, rate = narration.read(str(folder / part / f"{voice.lower()}.wav"))
            mine = [s for s in scenes if s["voice"] == voice]
            for scene, (a, b) in zip(mine, scene_spans(clip, rate, [s["say"] for s in mine]), strict=True):
                piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)]
                pace = len(narration.words_only(scene["say"])) / (b - a)
                pieces[scene["key"]] = levelled(stretched(piece, rate, max(SLOWEST, min(1.0, PACE / pace))), rate)
    quiet = np.zeros(int(0.3 * rate), np.float32)
    joined, spans, at = [], [], 0.0
    for scene in story():
        piece = pieces[scene["key"]]
        joined += [quiet, piece, quiet]
        spans.append((at + 0.3, at + 0.3 + len(piece) / rate))
        at += 0.6 + len(piece) / rate
    voice, starts = narration.assemble(np.concatenate(joined), rate, spans, gap=0.40, lead=0.35, tail=2.4)
    return voice.astype(np.float32), rate, starts


# ---------------------------------------------------------------- things drawn over the 3D picture
def light_pool(image: np.ndarray, vp, fov: float, lamps: list, dark: float) -> None:
    """lamps (point, radius, strength, cool): brighter near each, warm like a bulb or blue like a screen,
    a little darker far from all of them"""
    small = (H // 4, W // 4)
    gy, gx = np.mgrid[0: small[0], 0: small[1]].astype(F32) * 4
    warm, cool = np.zeros(small, F32), np.zeros(small, F32)
    for point, radius, strength, blue in lamps:
        x, y, dist = project(vp, point)
        if dist <= 0:
            continue
        r = radius / math.tan(math.radians(fov) / 2) * H / 2 / dist
        light = cool if blue else warm
        light += (strength * np.exp(-(((gx - x) ** 2 + (gy - y) ** 2) / (r * r)))).astype(F32)
    warm, cool = np.clip(warm, 0, 1.2), np.clip(cool, 0, 1.2)
    base = 1.0 - dark * (1.0 - np.clip(warm + cool, 0, 1))
    gain = np.stack([base + 0.06 * warm + 0.20 * cool, base + 0.24 * warm + 0.17 * cool, base + 0.42 * warm + 0.12 * cool], -1)
    gain = cv2.resize(np.clip(gain * 128, 0, 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
    cv2.multiply(image, gain, dst=image, scale=1 / 128)


def halo(image: np.ndarray, x: float, y: float, r: int, colour, strength: float) -> None:
    """a soft round light added to the picture (colour is BGR)"""
    x0, x1, y0, y1 = max(0, int(x) - r), min(W, int(x) + r), max(0, int(y) - r), min(H, int(y) + r)
    if x1 - x0 < 8 or y1 - y0 < 8 or strength <= 0:
        return
    gx = (np.arange(x0, x1, 4, dtype=F32) - x) / r
    gy = (np.arange(y0, y1, 4, dtype=F32) - y) / r
    fall = np.clip(1 - np.sqrt(gx[None, :] ** 2 + gy[:, None] ** 2), 0, 1) ** 2
    light = np.clip(fall[..., None] * np.asarray(colour, F32) * strength, 0, 255).astype(np.uint8)
    image[y0:y1, x0:x1] = cv2.add(image[y0:y1, x0:x1], cv2.resize(light, (x1 - x0, y1 - y0), interpolation=cv2.INTER_LINEAR))


def bubble(text: str, dot: tuple, size: int = 48) -> np.ndarray:
    """a phone or office pop-up: a white pill with a coloured dot"""
    face = font(size, 800)
    wide, high = int(face.getlength(text)) + size * 2 + 26, int(size * 2.2)
    image = Image.new("RGBA", (wide + 20, high + 20))
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((12, 15, 12 + wide, 15 + high), high // 3, fill=(20, 20, 40, 110))
    draw.rounded_rectangle((8, 8, 8 + wide, 8 + high), high // 3, fill=(255, 255, 255, 246))
    r = size * 0.34
    cx, cy = 8 + size * 0.90, 8 + high / 2
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=dot)
    draw.text((8 + size * 1.62, cy), text, font=face, fill=(34, 34, 56, 255), anchor="lm")
    return np.array(image)


def stamp(image: np.ndarray, sprite: np.ndarray, cx: float, cy: float, scale: float = 1.0, alpha: float = 1.0) -> None:
    if scale <= 0.05 or alpha <= 0.02:
        return
    rgba = cv2.resize(sprite, (max(2, int(sprite.shape[1] * scale)), max(2, int(sprite.shape[0] * scale))),
                      interpolation=cv2.INTER_AREA if scale < 1 else cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xb <= xa or yb <= ya:
        return
    part = rgba[ya - y0: yb - y0, xa - x0: xb - x0].astype(F32)
    a = part[..., 3:4] / 255 * alpha
    region = image[ya:yb, xa:xb].astype(F32)
    image[ya:yb, xa:xb] = (region * (1 - a) + part[..., 2::-1] * a).astype(np.uint8)


def pop(age: float) -> float:
    """grows past its size and settles"""
    return 1.14 * ease(age / 0.22) - 0.14 * ease((age - 0.22) / 0.16)


def pain_marks(image: np.ndarray, vp, point, t: float, strength: float) -> None:
    x, y, dist = project(vp, point)
    if dist <= 0 or strength <= 0:
        return
    over = image.copy()
    beat = 1 + 0.16 * math.sin(t * 12)
    for i in range(7):
        a = -math.pi * 0.62 + i * math.pi * 1.24 / 6
        p1 = (int(x + math.cos(a) * 56 * beat), int(y + math.sin(a) * 56 * beat))
        p2 = (int(x + math.cos(a) * (104 + 22 * (i % 2)) * beat), int(y + math.sin(a) * (104 + 22 * (i % 2)) * beat))
        cv2.line(over, p1, p2, (50, 50, 238), 14, cv2.LINE_AA)
    cv2.addWeighted(over, strength, image, 1 - strength, 0, dst=image)


def noise_band(n: int, rate: int, centre: float, width: float, seed: int) -> np.ndarray:
    spectrum = np.fft.rfft(np.random.default_rng(seed).standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / rate)
    spectrum *= np.exp(-(((freqs - centre) / width) ** 2))
    out = np.fft.irfft(spectrum, n).astype(np.float32)
    return out / (float(np.sqrt(np.mean(out**2))) or 1.0)


def window(n: int, rate: int, a: float, b: float, edge: float = 0.35) -> np.ndarray:
    t = np.arange(n) / rate
    return (np.clip((t - a) / edge, 0, 1) * np.clip((b - t) / edge, 0, 1)).astype(np.float32)


NOTE = {"D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.0, "A3": 220.0, "B3": 246.94, "C4": 261.63, "D4": 293.66,
        "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "B4": 493.88, "C5": 523.25, "D5": 587.33, "E5": 659.25,
        "G5": 783.99}
CHORDS = {"Am": ("A3", "E4", "C5", "E4"), "F": ("F3", "C4", "A4", "C4"), "C": ("C4", "G4", "E5", "G4"),
          "G": ("G3", "D4", "B4", "D4"), "Dm": ("D3", "A3", "F4", "A3"), "E": ("E3", "B3", "G4", "B3")}


def piano(rate: int, f: float) -> np.ndarray:
    return tone(rate, 2.6, [(f, 1.0), (2 * f, 0.34), (3 * f, 0.13), (4 * f, 0.05)], 1.5, 0.008)


NOTIFICATIONS = (("Meeting 10:00", (66, 133, 244, 255), -250, -330), ("Deadline: today!", (234, 67, 53, 255), 215, -230),
                 ("Client call", (52, 168, 83, 255), -300, -60), ("P1 Bug!", (234, 67, 53, 255), -290, 110),
                 ("Review PR #214", (251, 188, 5, 255), -40, -440), ("Status update?", (66, 133, 244, 255), 130, -350))


# ---------------------------------------------------------------- the film
class NannaFilm(Film):
    SHOTS = ("hook", "morning", "office", "pain", "calls", "ask", "lie", "truth", "function", "health", "degree", "turn", "why",
             "wedding", "plea", "brave", "alone", "call", "answer", "moral", "final")

    def __init__(self, voice: np.ndarray, rate: int, starts: list[float], ss: float = 1.5):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        builders = {"flat": office.flat_set, "office": office.office_set, "road": office.traffic_set,
                    "stage": homes.stage_set, "hall": homes.hall_set, "mandapam": wedding.mandapam_set,
                    "home": lambda: homes.home_set(lit=True), "herhome": wedding.her_home_set}
        self.sets = {name: build().arrays() for name, build in builders.items()}
        self.current = None
        self.scenes = story()
        if [s["key"] for s in self.scenes] != list(self.SHOTS):
            raise SystemExit("the story's scenes and the shots do not match")
        ends = [*[s - 0.25 for s in starts[1:]], self.length - 2.1]
        self.words, self.said = [], []
        for scene, a, b in zip(self.scenes, starts, ends, strict=True):
            mine = phrase_captions(voice, rate, a, b, scene["phrases"], scene["say"].startswith("<"))
            self.said.append(mine)
            for s, e, text in mine:
                key = any(word in text for word in KEY_WORDS)
                colour = SPEAKER.get(scene["key"], YELLOW if key else WHITE)
                if scene["key"] == "call" and ("నాన్నా" in text or "పడుకున్నావా" in text):
                    colour = PINK
                size = 128 if "తప్పు" in text else 112 if "అబద్ధం" in text or "అలసట లేద" in text else 104 if key else 96
                self.words.append((s, min(e, b + 0.3), lettering(text, SAY_Y, size, colour)))
        last_s, _, last = self.words[-1]
        self.words[-1] = (last_s, self.length, last)  # the last words stay to the end
        self.title = (lettering("నాన్న చెప్పిన", 410, 100, WHITE), lettering("అబద్ధం", 560, 176, YELLOW))
        self.ask = lettering(reels.ASK, 1458, 60, YELLOW)
        self.notes = [(bubble(text, dot), dx, dy) for text, dot, dx, dy in NOTIFICATIONS]
        self.honk = bubble("బీప్! బీప్!", (251, 188, 5, 255), 68)
        self.call_note = bubble("US client call", (52, 168, 83, 255), 48)
        self.time_note = bubble("రాత్రి 1:00", (66, 133, 244, 255), 48)
        self.ring_note = bubble("Calling నాన్న...", (52, 168, 83, 255), 56)
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))

    def heard(self, k: int, word: str, fallback: float) -> float:
        """seconds into shot k at which a word is said"""
        for start, _, text in self.said[k]:
            if word in text:
                return start - self.cuts[k]
        return fallback * (self.cuts[k + 1] - self.cuts[k])

    def mouth(self, t: float) -> float:
        """how far a speaking mouth is open"""
        n = int(self.rate * 0.03)
        i = max(0, int(t * self.rate) - n // 2)
        piece = self.voice[i: i + n]
        if not piece.size:
            return 0.0
        db = 20 * math.log10(float(np.sqrt(np.mean(piece**2))) + 1e-9)
        return clamp((db + 36) / 20)

    @staticmethod
    def shot(place_name, look, eye, target, fov=40.0, focus=None, reach=3.0) -> Shot:
        shot = Shot(eye, target, fov, focus=target if focus is None else focus, reach=reach)
        shot.place, shot.look = place_name, look
        shot.lamps, shot.dark, shot.suns, shot.stamps, shot.pain = [], 0.0, [], [], None
        return shot

    # ------------------------------------------------ pieces used by several scenes
    @staticmethod
    def keys(t: float) -> dict:
        """wrists over the keyboard, fingers going"""
        out = {}
        for name, sx in (("left_at", -1), ("right_at", 1)):
            x, y, z = family.ARMS["type"][1]
            out[name] = v3(sx * x, y + 0.010 * max(0.0, math.sin(t * 15 + sx * 1.7)), z + 0.006 * math.sin(t * 9 + sx))
        return out

    def at_desk(self, t: float, *, typing: bool = True, left: str = "type", right: str = "type", yaw: float = 0.0, **kw) -> Soup:
        kw.setdefault("outfit", "tee")
        kw.setdefault("slippers", "formal" if kw["outfit"] == "office" else None)
        kw.setdefault("glasses", True)
        if typing:
            hands = self.keys(t)
            if left == "type":
                kw.setdefault("left_at", hands["left_at"])
            if right == "type":
                kw.setdefault("right_at", hands["right_at"])
        return put(family.nanna(t, left, right, legs="step", **kw), DAD, yaw)

    @staticmethod
    def screen(strength: float = 0.9) -> tuple:
        return ((0.0, 0.98, -0.22), 0.46, strength, True)

    @staticmethod
    def sleeping(t: float) -> Soup:
        return put(family.child_asleep(t, (0.52, 0.150, -1.42)), (0, 0.46, 0))

    # ------------------------------------------------ the fourteen scenes
    def shot_hook(self, t, u, d) -> Shot:
        k = ease((u - 1.9) / max(0.8, d - 2.2))
        shot = self.shot("flat", NIGHT, mix((0.16, 1.42, 1.04), (0.55, 1.62, 1.75), k), mix((0.0, 1.11, -0.47), (0.03, 1.00, -0.40), k),
                         40, focus=(0, 0.7, -0.5), reach=2.6)
        rubbing = 2.05 < u < 2.95
        smile = ease((u - 3.0) / 0.45)
        shot.add(self.at_desk(t, left="eye" if rubbing else "type", smile=0.15 + 0.85 * smile, sad=0.45 * (1 - smile), tired=1.0,
                              closed=rubbing or (u % 2.8) > 2.66, nod=0.14 - 0.10 * smile, turn=-0.08 * smile))
        shot.add(put(office.laptop(), LAPTOP), office.mug((0.37, DESK, -0.02)), office.clock((-0.14, 1.86, -2.02), 1.5, 0.13))
        shot.add(office.paper((-0.36, DESK + 0.004, -0.02), 0.3).moved(cast.about((-0.36, DESK, -0.02), rx(-math.pi / 2))))
        shot.lamps = [self.screen(1.0), ((-1.2, 1.6, -1.5), 0.9, 0.35, False)]
        shot.dark = 0.30
        return shot

    def shot_morning(self, t, u, d) -> Shot:
        away = max(1.0, self.heard(1, "ఆఫీసుకి", 0.6) - 0.1)
        go = clamp((u - away) / (d - away)) ** 2
        z = -0.45 + 0.20 * ease(u / away) + 1.55 * go
        shot = self.shot("road", ROAD, mix((0.95, 1.58, 3.05), (1.30, 1.45, 3.75), ease(go * 1.3)),
                         mix((0.0, 0.92, -0.30), (0.0, 0.90, 0.45), ease(go * 1.3)), 40, focus=(0, 0.5, z), reach=3.8)
        looking = 0.7 < u < away
        hands = {"right_at": v3(0.215, 1.053, 0.385)}
        if not looking:
            hands["left_at"] = v3(-0.215, 1.053, 0.385)
        rider = family.nanna(t, "watch" if looking else "bars", "bars", legs="scooter", outfit="office", slippers="formal",
                             helmet=True, bag=True, glasses=True, tired=0.6, smile=0.2 + 0.5 * go, sad=0.5 * (1 - go),
                             closed=(u % 2.7) > 2.55, nod=0.18 if looking else 0.02, turn=-0.30 if looking else 0.04, **hands)
        rig = office.scooter(spin=z / 0.2)
        rig.extend(rider)
        shot.add(put(rig, (0.0, 0.004 * math.sin(t * 34), z)))
        creep = 0.10 * ease(u / away) + 0.55 * go
        shot.add(put(office.car(rgb(214, 74, 62)), (-1.50, 0, -0.85 + creep)),
                 put(office.car(rgb(232, 234, 240)), (1.55, 0, -2.00 + creep)),
                 put(office.bus(), (-1.55, 0, -5.20 + creep)),
                 put(office.car(rgb(70, 150, 104)), (0.10, 0, -3.70 + creep)),
                 put(office.car(rgb(250, 196, 50), taxi=True), (1.60, 0, -5.90 + creep)))
        for start, cx, cy in ((0.45, 250, 640), (1.55, 800, 560), (2.35, 270, 470)):
            age = u - start
            if 0 <= age < 0.8:
                shot.stamps.append((self.honk, cx, cy + 6 * math.sin(age * 40), pop(age), 1.0 - ease((age - 0.6) / 0.2)))
        return shot

    def office_hours(self, t, u, d, shot, *, day: float, hours: float) -> None:
        shot.add(office.city_view(day), office.clock((-0.90, 1.97, -3.20), hours, 0.20))
        shot.add(put(office.laptop(), LAPTOP))

    def shot_office(self, t, u, d) -> Shot:
        food = self.heard(2, "భోజనం", 0.5) - 0.2
        close = ease((u - food) / 1.0)
        shot = self.shot("office", OFFICE, mix((0.70, 1.64, 1.60), (-0.10, 1.52, 1.45), close),
                         mix((0.0, 1.06, -0.45), (-0.14, 0.97, -0.24), close), 40, focus=(0, 0.7, -0.5), reach=2.8)
        self.office_hours(t, u, d, shot, day=0.05 + 0.50 * clamp(u / d), hours=9.0 + 8.5 * ease(u / d))
        busy = ease(u / d)
        shot.add(self.at_desk(t * (1.0 + 0.3 * busy), outfit="office", tired=0.2 + 0.6 * busy, smile=0.05, sad=0.2 + 0.4 * busy,
                              closed=(u % 2.4) > 2.27, nod=0.12, turn=0.10 * math.sin(u * 2.4) * (1 - close)))
        shot.add(office.tiffin((-0.35, DESK, 0.04)), office.mug((0.33, DESK, 0.02)))
        if u > 1.3:
            shot.add(office.mug((0.45, DESK, -0.14), rgb(64, 120, 200)))
        if u > 2.6:
            shot.add(office.mug((0.29, DESK, -0.19), rgb(240, 186, 60)))
        hx, hy, _ = project(camera(v3(0.70, 1.64, 1.60), v3(0.0, 1.06, -0.45), 40), (0.0, 1.12, -0.47))
        for i, (sprite, dx, dy) in enumerate(self.notes):
            age = u - (0.10 + 0.28 * i)
            if age >= 0:
                cx = min(760, max(280, hx + dx))
                cy = min(1180, max(360, hy + dy)) + 8 * math.sin(t * 2.3 + i)
                shot.stamps.append((sprite, cx, cy, pop(age), 1.0 - ease((u - food) / 0.35)))
        shot.lamps = [self.screen(0.35)]
        return shot

    def shot_pain(self, t, u, d) -> Shot:
        back = self.heard(3, "నడుము", 0.36) - 0.12
        again = self.heard(3, "అయినా", 0.60) + 0.30
        if u < back:  # his eyes burn
            k = ease(u / back)
            shot = self.shot("office", EVENING, mix((0.42, 1.44, 1.22), (0.30, 1.37, 1.00), k), (0.0, 1.05, -0.45), 40,
                             focus=(0, 0.8, -0.5), reach=2.0)
            rub = 0.008 * math.sin(u * 13)
            wrist = family.ARMS["eye"][1]
            shot.add(self.at_desk(t, typing=False, left="eye", right="eye", outfit="office", glasses=False, tired=1.0, closed=True,
                                  sad=0.85, smile=0.0, nod=0.12, left_at=v3(-wrist[0] + rub, wrist[1], wrist[2]),
                                  right_at=v3(wrist[0] - rub, wrist[1], wrist[2])))
        elif u < again:  # his back
            v = u - back
            k = ease(v / (again - back))
            shot = self.shot("office", EVENING, mix((1.82, 1.24, 0.24), (1.62, 1.18, 0.10), k), (0.0, 0.90, -0.46), 40,
                             focus=(0, 0.7, -0.5), reach=2.0)
            ache = ease(v / 0.45)
            shot.add(self.at_desk(t, typing=False, left="back", right="back", outfit="office", tired=1.0, closed=ache > 0.5,
                                  sad=ache, smile=0.0, mouth=0.35 * ache, nod=-0.16 * ache, lean=-0.13 * ache))
            shot.pain = ((-0.02, 0.69, -0.77), 0.85 * ache * (0.75 + 0.25 * math.sin(v * 9)))
        else:  # and still he goes on
            k = ease((u - again) / (d - again))
            shot = self.shot("office", EVENING, mix((-0.52, 1.46, 1.16), (-0.34, 1.40, 0.90), k), (0.0, 1.06, -0.46), 40,
                             focus=(0, 0.8, -0.5), reach=2.2)
            shot.add(self.at_desk(t * 1.2, outfit="office", tired=0.9, smile=0.6, sad=0.2, nod=0.08, closed=(u % 2.6) > 2.46))
        self.office_hours(t, u, d, shot, day=0.62 + 0.14 * u / d, hours=19.5 + u * 0.12)
        shot.add(office.tiffin((-0.35, DESK, 0.04)), office.mug((0.33, DESK, 0.02)), office.mug((0.45, DESK, -0.14), rgb(64, 120, 200)))
        if u < back:  # his glasses, taken off
            shot.add(office.spectacles((0.27, DESK + 0.008, -0.17), 0.4))
        shot.lamps = [self.screen(0.55)]
        shot.dark = 0.14
        return shot

    def shot_calls(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", NIGHT, mix((-0.86, 1.52, 1.72), (-0.58, 1.46, 1.42), k), (0.20, 0.96, -0.72), 40,
                         focus=(0.2, 0.6, -0.8), reach=2.8)
        talking = math.sin(t * 1.9) > -0.35
        shot.add(self.at_desk(t, headset=True, tired=1.0, smile=0.35, sad=0.3, closed=(u % 2.9) > 2.75, nod=0.06,
                              mouth=0.55 * abs(math.sin(t * 8.7)) * talking, turn=0.05 * math.sin(u * 1.3)))
        shot.add(put(office.laptop(), LAPTOP), office.mug((0.37, DESK, -0.02)), office.clock((-0.14, 1.88, -2.02), 1.0 + 0.9 * k, 0.14))
        shot.add(self.sleeping(t))
        for i, (sprite, cx, cy) in enumerate(((self.call_note, 330, 430), (self.time_note, 700, 560))):
            age = u - (0.3 + 1.4 * i)
            if age >= 0:
                shot.stamps.append((sprite, cx, cy + 7 * math.sin(t * 2.1 + i), pop(age), 1.0))
        shot.lamps = [self.screen(1.0), ((0.50, 1.05, -1.45), 0.55, 0.40, False)]
        shot.dark = 0.30
        return shot

    def little_one(self, t, u, *, mouth, rub, smile, closed=False, nod=-0.20, at=CHILD_BY_DAD) -> Soup:
        body = family.child(t, "hold", "rub" if rub else "down", outfit="night", mouth=mouth, smile=smile, sad=0.10,
                            closed=closed or rub, nod=nod, turn=-0.42, tilt=0.10)
        body.extend(office.teddy((-0.055, 0.455, 0.175), 0.2).moved(cast.about((-0.055, 0.455, 0.175), np.eye(3, dtype=F32) * 0.92)))
        return put(body, at, -0.45)

    def shot_ask(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", NIGHT, mix((0.82, 1.42, 2.65), (0.76, 1.34, 2.34), k), (0.43, 0.86, -0.16), 40,
                         focus=(0.3, 0.6, -0.2), reach=2.4)
        turned = ease((u - 0.5) / 0.7)
        shot.add(self.at_desk(t, typing=turned < 0.4, headset=True, tired=1.0, smile=0.35 + 0.55 * turned, sad=0.2,
                              turn=0.62 * turned, nod=0.16 * turned, closed=(u % 2.9) > 2.75))
        shot.add(self.little_one(t, u, mouth=self.mouth(t), rub=u < 1.0, smile=0.35, at=CHILD_AT_DESK))
        shot.add(put(office.laptop(), LAPTOP), office.mug((-0.37, DESK, -0.02)), self.sleeping_empty())
        shot.lamps = [self.screen(0.85), ((0.75, 1.25, 0.05), 0.60, 0.45, False)]
        shot.dark = 0.22
        return shot

    @staticmethod
    def sleeping_empty() -> Soup:
        """her cot with the sheet thrown back"""
        s = Soup()
        s.add(ball((0.52, 0.520, -1.44), (0.200, 0.058, 0.200), detail=(24, 14)), rgb(240, 226, 206), 5)
        s.add(box((1.16, 0.500, -1.40), (0.70, 0.080, 0.62), ry(0.10)), rgb(62, 120, 170), 5)
        return s

    def shot_lie(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", NIGHT, mix((1.04, 1.40, 1.52), (0.92, 1.34, 1.28), k), (0.33, 0.91, -0.42), 40,
                         focus=(0.2, 0.8, -0.4), reach=2.2)
        yaw = 0.45
        pat = v3(0.440, 1.040 + 0.014 * math.sin(u * 5.0) * (u > 1.2), -0.38)
        local = ry(-yaw) @ (pat - DAD) + v3(0, 0.262, 0.040)
        shot.add(self.at_desk(t, typing=False, left="lap", right="wave" if u > 0.6 else "lap", yaw=yaw, tired=1.0,
                              mouth=self.mouth(t), smile=0.95, sad=0.22, turn=0.22, nod=0.14, tilt=0.05,
                              closed=(u % 2.5) > 2.33, right_at=local if u > 0.6 else None))
        shot.add(self.little_one(t, u, mouth=0.0, rub=False, smile=0.85, closed=(u % 2.2) > 1.7, nod=-0.10))
        shot.add(put(office.laptop(), LAPTOP), self.sleeping_empty())
        shot.lamps = [self.screen(0.75), ((0.75, 1.25, 0.05), 0.60, 0.50, False)]
        shot.dark = 0.22
        return shot

    def shot_truth(self, t, u, d) -> Shot:
        desk_at = self.heard(7, "ఎర్రబడ్డ", 0.55) - 0.02
        if u < desk_at:  # he puts her to sleep
            k = ease(u / desk_at)
            shot = self.shot("flat", NIGHT, mix((0.26, 1.54, 1.04), (0.34, 1.49, 0.90), k), (0.78, 0.82, -1.25), 40,
                             focus=(0.8, 0.6, -1.3), reach=2.4)
            seat, yaw = v3(0.97, 0.0, -1.10), -0.42
            pat = v3(0.76, 0.690 + 0.022 * abs(math.sin(u * 3.2)), -1.27)
            local = ry(-yaw) @ (pat - seat) + v3(0, 0.262, 0.040)
            shot.add(put(family.nanna(t, "give", "lap", legs="step", outfit="tee", slippers=None, glasses=True, tired=0.9,
                                      smile=0.9, sad=0.2, turn=-0.30, nod=0.30, closed=(u % 2.7) > 2.55, left_at=local), seat, yaw))
            shot.add(self.sleeping(t), put(office.laptop(), LAPTOP))
            shot.add(office.teddy((0.40, 0.475, -1.14), 0.5))
            shot.lamps = [((0.45, 1.15, -1.05), 0.65, 0.75, False), self.screen(0.5)]
            shot.dark = 0.36
            return shot
        v = u - desk_at  # and goes back to work
        k = ease(v / (d - desk_at))
        shot = self.shot("flat", NIGHT, mix((0.24, 1.35, 0.80), (0.12, 1.30, 0.60), k), (0.0, 1.10, -0.47), 40,
                         focus=(0, 0.8, -0.5), reach=2.4)
        rubbing = v < 1.1
        wrist = family.ARMS["eye"][1]
        extra = {"left_at": v3(-wrist[0] + 0.008 * math.sin(v * 12), wrist[1], wrist[2])} if rubbing else {}
        shot.add(self.at_desk(t, left="eye" if rubbing else "type", tired=1.0, closed=rubbing or (v % 2.6) > 2.45,
                              smile=0.2 + 0.3 * ease((v - 1.6) / 0.8), sad=0.55, nod=0.10, **extra))
        shot.add(put(office.laptop(), LAPTOP), self.sleeping(t), office.clock((-0.14, 1.86, -2.02), 2.25, 0.13))
        shot.lamps = [self.screen(1.05)]
        shot.dark = 0.36
        return shot

    def shot_function(self, t, u, d) -> Shot:
        run_at = self.heard(8, "అయినా", 0.45) - 0.15
        joy_at = d - 1.55
        girl = v3(0.0, 0.32, -0.30)
        if run_at <= u < joy_at:  # here he comes
            v = u - run_at
            k = clamp(v / (joy_at - run_at))
            z = -1.45 + 1.30 * k
            shot = self.shot("hall", HALL, mix((0.40, 1.42, 1.95), (0.18, 1.40, 1.85), ease(k)), (0.0, 1.00, -0.62), 40,
                             focus=(0, 0.7, -0.6), reach=2.8)
            shot.add(homes.audience(t, 0.0))
            body = family.nanna(t, "chest", "wave", walk=v * 10.5, outfit="office", slippers="formal", glasses=True, bag=True,
                                mouth=0.30 + 0.25 * abs(math.sin(v * 9)), smile=0.95, tired=0.4, turn=0.05, tilt=0.06)
            body.extend(sweat(t, (0.0, 1.385, 0.052)))
            shot.add(put(body, (0.04 * math.sin(v * 5.2), 0.025 * abs(math.sin(v * 10.5)), z)))
            return shot
        happy = u >= joy_at
        k = ease((u - joy_at) / 1.4) if happy else ease(u / run_at)
        eye = mix((0.0, 1.30, 1.95), (0.0, 1.22, 1.62), k) if happy else mix((0.0, 1.14, 2.20), (0.0, 1.16, 1.80), k)
        shot = self.shot("stage", HALL, eye, (0.0, 0.90, -0.30), 40, focus=(0, 0.6, -0.3), reach=2.6)
        hop = abs(math.sin(u * 8.0)) * 0.085 if happy else 0.0
        arms = "up" if happy else "down"
        look = 0.0 if happy else 0.42 * math.sin(u * 1.9)
        shot.add(put(family.child(t, arms, arms, outfit="dance", mouth=0.6 if happy else 0.0, smile=1.0 if happy else 0.0,
                                  sad=0.0 if happy else 0.85, turn=look, nod=-0.10 if happy else 0.12,
                                  tilt=0.10 * math.sin(u * 7) if happy else 0.0, closed=(u % 2.3) > 2.16),
                     girl + v3(0, hop, 0), 0.20 * math.sin(u * 4.0) if happy else 0.0))
        if happy:
            shot.glows.append((tuple(girl + v3(0, 0.55 + hop, 0.15)), 0.34, 0.45))
            shot.add(cast.petals(u * 0.8 + 0.4, centre=(0, 0, -1.1), n=110))
        else:
            shot.lamps = [((0.0, 1.0, -0.1), 0.55, 0.55, False)]
            shot.dark = 0.30
        return shot

    def shot_health(self, t, u, d) -> Shot:
        items = self.heard(9, "నా", 0.34) - 0.15
        carry = self.heard(9, "అన్నీ", 0.70) - 0.15
        k = ease(u / d)
        shot = self.shot("flat", NIGHT, mix((0.34, 1.58, 1.82), (0.18, 1.56, 1.55), k), (0.0, 1.22, -0.50), 40,
                         focus=(0, 0.8, -0.6), reach=2.6)
        pill, drink = u < 0.95, 0.95 <= u < min(items, 2.1)
        extra: dict = {}
        if pill:
            start = v3(*family.ARMS["type"][1])
            extra["right_at"] = mix(start, v3(*family.ARMS["mouth"][1]), ease((u - 0.15) / 0.6))
        shot.add(self.at_desk(t, typing=not (pill or drink), left="type", right="mouth" if pill else "drink" if drink else "type",
                              tired=1.0, smile=0.15 + 0.5 * ease((u - carry) / 0.6), sad=0.6 - 0.35 * ease((u - carry) / 0.6),
                              closed=pill and u > 0.6 or drink or (u % 2.7) > 2.55, nod=-0.12 if drink else 0.06, **extra))
        if pill:
            at = DAD + extra["right_at"] + v3(-0.012, -0.262 + 0.040, -0.040 + 0.045)
            shot.add(Soup_of(ball(at, (0.022, 0.012, 0.012)), rgb(240, 70, 70)))
        elif drink:
            wrist = family.ARMS["drink"][1]
            shot.add(homes.tumbler(DAD + v3(wrist[0], wrist[1] - 0.262 + 0.022, wrist[2] - 0.040 + 0.030), -0.55))
        shot.add(office.pills((0.30, DESK + 0.006, -0.02), 0.4).moved(cast.about((0.30, DESK + 0.006, -0.02), rx(-math.pi / 2))))
        if not drink:
            shot.add(homes.tumbler((0.42, DESK + 0.047, -0.05)))
        shot.add(put(office.laptop(), LAPTOP), self.sleeping(t))
        settle = ease((u - carry) / 0.8)
        things = ((office.house_model, (0.0, 1.55, -0.52), 1.15), (self.fee, (-0.31, 1.36, -0.50), 1.0),
                  (office.school_bag, (0.31, 1.33, -0.50), 1.05), (office.coin_stack, (0.24, 1.60, -0.56), 1.0))
        for i, (make, at, size) in enumerate(things):
            age = u - (items + 0.36 * i)
            if age < 0:
                continue
            drop = v3(0, -0.10 * settle + 0.018 * math.sin(t * 2.4 + i * 1.3) * (1 - settle), 0)
            where = v3(*at) + drop
            shot.add(make(where, size * pop(age)))
            shot.glows.append((tuple(where + v3(0, 0.08, -0.05)), 0.12, 0.30))
        shot.lamps = [self.screen(0.85), ((0.0, 1.75, -0.3), 0.55, 0.50 * ease((u - items) / 0.5), False)]
        shot.dark = 0.34
        return shot

    @staticmethod
    def fee(at, k: float) -> Soup:
        return office.paper((0, 0.09, 0), 0.25, head=rgb(214, 70, 60)).moved(office.place(at, 0.0, 0.85 * k))

    def shot_degree(self, t, u, d) -> Shot:
        clap_at = self.heard(10, "అందరూ", 0.46) - 0.20
        if u < clap_at:
            k = ease(u / clap_at)
            shot = self.shot("stage", HALL, mix((-0.15, 1.42, 3.40), (0.05, 1.55, 2.70), k), mix((0, 1.22, -0.25), (0, 1.32, -0.25), k),
                             40, focus=(0, 0.8, -0.2), reach=2.8)
            her = v3(0.0, 0.32, -0.25)
            hold = v3(0.200, 1.145, 0.250)
            shot.add(put(family.woman(t, "down", "raise", gown=True, smile=1.0, tilt=0.06 * math.sin(u * 2),
                                      right_at=hold, closed=(u % 2.6) > 2.45), her))
            shot.add(homes.certificate(her + hold + v3(0, 0.035, 0.02), 1.15))
            shot.add(cast.petals(u * 0.8 + 1.0, centre=(0, 0, -1.25), n=130))
            shot.glows.append((tuple(her + hold + v3(0, 0.05, 0)), 0.20, 0.6))
            return shot
        v = u - clap_at
        push = ease((v - self.heard(10, "నాన్న", 0.68) + clap_at + 0.5) / 1.3)
        shot = self.shot("hall", HALL, mix((0.45, 1.42, 3.10), (0.10, 1.20, 1.45), push), mix((0.0, 0.92, -0.10), (0.02, 1.09, 0.02), push),
                         40, focus=(0, 0.7, -0.4), reach=2.8)
        shot.add(homes.audience(t, 1.0))
        shot.add(chair((0, 0, 0)))
        wipe = push > 0.55
        dab = 0.012 * math.sin(v * 7) if wipe else 0.0
        hand = v3(0.100 + dab, 1.318, 0.205)
        shot.add(put(family.nanna(t, "lap", "eye" if wipe else "chest", legs="step", old=True, best=True, outfit="office",
                                  slippers="formal", smile=0.9, tears=1.0, closed=wipe and (v % 2.4) > 1.1, nod=0.07,
                                  right_at=hand if wipe else None), (0, 0, 0)))
        if wipe:  # his handkerchief
            at = hand + v3(-0.020, -0.262 + 0.010, -0.040 + 0.035)
            shot.add(Soup_of(ball(at, (0.050, 0.044, 0.018)), rgb(250, 250, 246), 5))
        return shot

    def shot_turn(self, t, u, d) -> Shot:
        close_at = self.heard(11, "లాప్‌టాప్", 0.45) - 0.35
        now_at = self.heard(11, "ఇక", 0.86) - 0.25
        shut = ease((u - close_at) / 0.9)
        held = ease((u - now_at) / 0.7)
        k = ease(u / d)
        shot = self.shot("flat", HOME, mix((0.66, 1.60, 2.60), (0.54, 1.52, 2.30), k), mix((0.34, 1.02, -0.28), (0.33, 1.03, -0.28), k),
                         40, focus=(0.3, 0.7, -0.3), reach=2.6)
        angle = 102.0 * (1 - shut)
        yaw = 0.30 * shut
        reach_to = v3(0.36, 0.94, -0.20)
        mine = ry(-yaw) @ (reach_to - DAD) + v3(0, 0.262, 0.040)
        extra = {"right_at": mine} if held > 0.05 else {}
        shot.add(self.at_desk(t, typing=shut < 0.1, left="type" if shut < 0.5 else "lap", yaw=yaw,
                              right="give" if held > 0.05 else "type" if shut < 0.5 else "lap", old=True, tired=0.4,
                              smile=0.3 + 0.65 * ease((u - close_at - 0.6) / 0.8), tears=held,
                              turn=0.55 * ease((u - close_at - 0.2) / 0.7), nod=0.12 - 0.34 * ease((u - close_at - 0.2) / 0.7),
                              closed=(u % 2.8) > 2.66, **extra))
        shot.add(put(office.laptop(angle, glow=shut < 0.85), LAPTOP))
        # she walks in from the side, leans over, shuts it, then takes his hand
        enter = ease(u / 1.1)
        her = v3(0.78 - 0.08 * enter, 0.0, -0.05)
        lean = 0.34 * ease((u - close_at + 0.6) / 0.6) * (1 - 0.6 * ease((u - close_at - 1.3) / 0.6)) + 0.22 * held
        lid = math.radians(angle)
        on_lid = v3(0.155, DESK + 0.020 + 0.205 * math.sin(lid) + 0.020, 0.064 - 0.205 * math.cos(lid))
        rest = her + v3(-0.05, 0.69, 0.17)
        reaching = ease((u - close_at + 0.55) / 0.5) * (1 - ease((u - close_at - 1.3) / 0.6))
        target = mix(rest, on_lid, reaching)
        target = mix(target, reach_to + v3(0.02, 0.01, 0.02), held)
        face_yaw = -math.pi / 2 - 0.10
        local = ry(-face_yaw) @ (target - her)
        q = local - v3(0, 0.70, 0)
        local = rx(-lean) @ q + v3(0, 0.70, 0)
        shot.add(put(family.woman(t, "down", "give", walk=u * 6.0 if enter < 0.96 else 0.0, lanyard=True, right_at=local,
                                  smile=0.95, turn=0.48 * ease((u - 0.8) / 0.7), tilt=0.07, lean=lean, nod=0.10,
                                  mouth=self.mouth(t) if u > now_at - 1.0 else 0.0, closed=(u % 2.5) > 2.35,
                                  tears=0.6 * held), her, face_yaw))
        shot.add(self.sleeping_empty())
        shot.lamps = [((0.2, 1.35, 0.3), 0.85, 0.45, False), self.screen(0.6 * (1 - shut))]
        shot.dark = 0.18
        return shot

    def shot_why(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", HOME, mix((0.46, 1.34, 0.70), (0.38, 1.29, 0.52), k), (0.03, 1.09, -0.46), 40,
                         focus=(0, 0.9, -0.45), reach=2.0)
        shot.add(self.at_desk(t, typing=False, left="lap", right="chest", old=True, mouth=self.mouth(t), smile=0.85, sad=0.35,
                              tears=1.0, tired=0.4, turn=0.30, nod=0.04, tilt=0.07 * math.sin(u * 2.2), closed=u > d - 0.75))
        shot.add(put(office.laptop(0.0, glow=False), LAPTOP))
        shot.lamps = [((0.45, 1.35, 0.1), 0.75, 0.50, False)]
        shot.dark = 0.20
        return shot

    # ------------------------------------------------ the wedding, the send-off and after
    def shot_wedding(self, t, u, d) -> Shot:
        send_at = self.heard(13, "కానీ", 0.38) - 0.10
        feet_at = self.heard(13, "నా అడుగు", 0.70) - 0.12
        if u < send_at:  # the blessing in the pandiri
            k = ease(u / send_at)
            shot = self.shot("mandapam", MANDAPAM, mix((0.30, 1.66, 3.75), (0.08, 1.58, 3.25), k),
                             mix((-0.09, 1.20, -0.30), (-0.07, 1.24, -0.30), k), 40, focus=(0, 1.2, -0.35), reach=2.8)
            hand = v3(0.31, 1.40 + 0.05 * math.sin(u * 7), 0.22)
            father, yaw = v3(-0.62, wedding.STAGE, -0.22), 0.95
            shot.add(put(family.nanna(t, "chest", "wave", old=True, outfit="wedding", slippers=None, glasses=True, smile=1.0,
                                      tears=1.0, turn=-0.22, nod=0.06, right_at=hand, closed=(u % 2.6) > 2.45), father, yaw))
            shot.add(put(family.woman(t, "chest", "chest", outfit="bride", wreath=True, smile=0.85, tilt=0.08, nod=0.10,
                                      turn=0.06, closed=(u % 2.4) > 2.2), (-0.16, wedding.STAGE, -0.34), 0.14))
            shot.add(put(family.nanna(t, "lap", "lap", outfit="groom", slippers=None, wreath=True, smile=1.0, turn=-0.14,
                                      closed=(u % 2.9) > 2.75), (0.28, wedding.STAGE, -0.38), -0.14))
            shot.add(wedding.akshintalu(u + 0.55, father + ry(yaw) @ (hand + v3(0, 0.05, 0)),
                                        [(-0.16, 1.57, -0.34), (0.28, 1.62, -0.38)]))
            shot.glows.append(((0.05, 1.40, -1.2), 0.55, 0.22))
            return shot
        if u < feet_at:  # the send-off
            k = ease((u - send_at) / (feet_at - send_at))
            shot = self.shot("home", DUSK, mix((-0.30, 1.62, 4.05), (-0.40, 1.52, 3.55), k), (-0.06, 0.95, -0.2), 40,
                             focus=(-0.3, 0.9, 0.0), reach=3.0)
            shot.add(wedding.wedding_car((0.66, 0, -0.30), math.pi / 2 - 0.34))
            go = ease(k * 1.4)
            shot.add(put(family.woman(t, "chest", "chest", outfit="bride", wreath=True, walk=u * 5.0 if go < 0.98 else 0.0,
                                      smile=0.15, sad=0.8, tears=1.0, turn=-0.75 * ease((k - 0.55) / 0.3), nod=0.10),
                         mix((-0.62, 0, -0.22), (-0.42, 0, 0.14), go), 0.70))
            shot.add(put(family.nanna(t, "down", "give", outfit="groom", slippers=None, wreath=True, smile=0.4, turn=-0.55),
                         (-0.10, 0, 0.36), 0.55))
            shot.add(put(family.nanna(t, "down", "chest", old=True, outfit="wedding", slippers="formal", glasses=True, sad=1.0,
                                      smile=0.15, tears=1.0, nod=0.08), (-0.66, 0.15, -0.70), 0.40))
            shot.add(cast.petals(u * 0.6, centre=(-0.2, 0, -0.2), n=70))
            return shot
        v = u - feet_at  # her step does not go forward
        k = ease(v / (d - feet_at))
        shot = self.shot("home", DUSK, mix((0.54, 0.68, 0.34), (0.40, 0.60, 0.14), k), (-0.01, 0.47, -0.90), 32,
                         focus=(0, 0.42, -0.86), reach=0.9)
        step = math.sin(math.pi * clamp(v / 1.25))  # one foot lifts to go, and comes back
        shot.add(put(family.woman(t, "chest", "chest", outfit="bride", wreath=True, toe=step, sad=0.9, tears=1.0),
                     (0.02, 0.36, -0.95), 0.05))
        shot.add(put(family.nanna(t, "down", "down", old=True, outfit="wedding", slippers=None), (-0.30, 0.36, -1.14), 0.2))
        shot.add(cast.petals(u * 0.35 + 0.3, centre=(0, 0.3, -0.9), n=36))
        shot.lamps = [((0.05, 0.55, -0.70), 0.30, 0.45, False)]
        shot.dark = 0.14
        return shot

    def shot_plea(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("home", DUSK, mix((0.74, 1.56, 1.66), (0.50, 1.47, 1.30), k), (0.13, 1.21, -0.16), 38,
                         focus=(0.13, 1.3, -0.12), reach=1.6)
        run = ease(u / 0.8)  # back into his arms
        shot.add(put(family.nanna(t, "hug", "hug", old=True, outfit="wedding", slippers="formal", glasses=True, sad=0.75,
                                  smile=0.2, tears=1.0, closed=(u % 3.0) > 1.9, nod=0.14, tilt=0.10, turn=-0.24),
                     (-0.05, 0.035, -0.24), 0.62))
        shot.add(put(family.woman(t, "hug", "hug", outfit="bride", wreath=True, tears=1.0, sad=0.95, smile=0.05,
                                  lean=0.17 * run, nod=0.16, turn=0.52, tilt=-0.14, mouth=self.mouth(t) if u > 0.7 else 0.0,
                                  walk=u * 9.0 if run < 0.95 else 0.0, closed=(u % 2.2) > 1.8),
                     mix((0.70, 0, 0.16), (0.32, -0.085, -0.04), run), -1.02))
        shot.add(cast.petals(u * 0.45 + 0.8, centre=(0, 0, -0.3), n=60))
        shot.lamps = [((0.15, 1.35, 0.2), 0.55, 0.45, False)]
        shot.dark = 0.16
        return shot

    def shot_brave(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("home", DUSK, mix((0.26, 1.52, 2.02), (0.18, 1.45, 1.66), k), (0.09, 1.23, -0.08), 38,
                         focus=(-0.05, 1.3, -0.15), reach=1.5)
        lean = 0.50 + 0.32 * ease(u / 0.9)  # she bends for his blessing, and his hand comes down on her head
        her, turned = v3(0.63, -0.03, 0.23), -1.92
        crown = v3(0.0, 0.70 + 0.795 * math.cos(lean), 0.795 * math.sin(lean) + 0.02)
        father, yaw = v3(-0.16, 0.0, -0.30), 1.05
        wrist = ry(-yaw) @ (her + ry(turned) @ crown - father) + v3(0.0, 0.030, -0.015)
        shot.add(put(family.nanna(t, "bless", "chest", old=True, outfit="wedding", slippers="formal", glasses=True,
                                  mouth=self.mouth(t), smile=0.92, sad=0.45, tears=1.0, closed=(u % 2.6) > 2.45, turn=-0.32,
                                  nod=0.16, tilt=0.06, left_at=wrist), father, yaw))
        shot.add(put(family.woman(t, "chest", "chest", outfit="bride", wreath=True, sad=0.8, tears=1.0, nod=-0.22, turn=0.40,
                                  lean=lean, closed=True), her, turned))
        shot.lamps = [((0.0, 1.45, 0.25), 0.45, 0.50, False)]
        shot.dark = 0.16
        return shot

    def shot_alone(self, t, u, d) -> Shot:
        turn_at = self.heard(16, "ఆయన", 0.14) + 0.75
        home_at = self.heard(16, "నేను", 0.48) - 0.12
        father = (-0.55, 0, 0.74)
        if u < turn_at:  # the car goes
            k = clamp(u / turn_at)
            shot = self.shot("home", DUSK, (-3.60, 1.85, 0.20), (0.40, 0.92, 0.36), 40, focus=(0.2, 0.8, 0.4), reach=4.2)
            shot.add(wedding.wedding_car((1.10 + 3.2 * k**1.4, 0, 0.12), math.pi / 2))
            shot.add(put(family.nanna(t, "chest", "wave", old=True, outfit="wedding", slippers="formal", glasses=True, smile=0.7),
                         (-0.85, 0, 0.70), math.pi / 2 - 0.12))
            shot.add(homes.palm(5.2, -1.5, 3.4, 0.30, seed=31), homes.palm(8.0, 1.9, 3.8, -0.28, seed=33),
                     homes.bush(3.6, 1.55, 0.34, seed=35), homes.bush(6.5, -1.0, 0.42, seed=37))
            shot.add(cast.petals(u * 0.6 + 0.5, centre=(0.6, 0, 0.2), n=60))
            return shot
        if u < home_at:  # his face, once she cannot see it
            v = u - turn_at
            fall = ease((v - 0.15) / 1.1)
            shot = self.shot("home", DUSK, mix((0.72, 1.46, 0.46), (0.46, 1.41, 0.54), ease(v / (home_at - turn_at))),
                             (-0.55, 1.29, 0.73), 36, focus=(-0.55, 1.38, 0.73), reach=1.4)
            shot.add(put(family.nanna(t, "chest", "wave" if fall < 0.45 else "chest", old=True, outfit="wedding",
                                      slippers="formal", glasses=True, smile=0.85 * (1 - fall), sad=0.25 + 0.75 * fall, tears=fall,
                                      tired=0.75 * fall, closed=v > 1.45, nod=0.24 * fall), father, math.pi / 2 - 0.12))
            shot.lamps = [((-0.40, 1.36, 0.73), 0.34, 0.75, False)]
            shot.dark = 0.10 * fall
            return shot
        v = u - home_at  # at night, with her old bear
        k = ease(v / (d - home_at))
        seat = v3(0.90, 0, -1.10)
        shot = self.shot("flat", NIGHT, mix((0.34, 1.42, 0.90), (0.62, 1.19, 0.08), k), mix((0.86, 0.86, -1.10), (0.90, 0.90, -1.08), k),
                         38, focus=(0.9, 0.9, -1.05), reach=1.6)
        sob = 0.007 * max(0.0, math.sin(v * 7.5))
        shot.add(put(family.nanna(t, "cradle", "cradle", legs="step", old=True, outfit="tee", slippers=None, glasses=True, sad=1.0,
                                  smile=0.0, tears=1.0, closed=(v % 3.0) > 0.9, nod=0.30, tilt=0.09, tired=0.5),
                     seat + v3(0, sob, 0), -0.18))
        bear = seat + ry(-0.18) @ v3(0.0, 0.615 + sob, 0.240)
        shot.add(office.teddy(tuple(bear), -0.18).moved(cast.about(tuple(bear), np.eye(3, dtype=F32) * 1.22)))
        glow = ease((u - self.heard(16, "బొమ్మని", 0.78)) / 0.4)
        shot.suns.append((tuple(bear + v3(0, 0.12, 0.05)), 190, (40, 110, 190), 0.16 + 0.30 * glow))
        shot.lamps = [((0.45, 1.30, -0.60), 0.62, 0.62, False), ((0.95, 1.85, -2.0), 0.55, 0.35, True)]
        shot.dark = 0.34
        return shot

    def shot_call(self, t, u, d) -> Shot:
        k = ease(u / d)
        speak_at = self.heard(17, "నాన్నా", 0.62) - 0.12
        shot = self.shot("herhome", WARM, mix((0.60, 1.52, 1.50), (0.40, 1.38, 1.04), k), (0.06, 1.05, -0.47), 36,
                         focus=(0.06, 1.1, -0.45), reach=1.8)
        her, yaw = v3(0.05, 0, -0.45), -0.08
        lift = ease((u - speak_at) / 0.4)
        shot.add(put(family.woman(t, "lap", "phone", legs="step", outfit="married", smile=0.45 + 0.45 * lift, sad=0.25,
                                  tears=0.8, mouth=self.mouth(t) if u > speak_at else 0.0, closed=(u % 2.6) > 2.45, turn=0.12,
                                  tilt=-0.08, nod=0.05), her, yaw))
        shot.add(wedding.phone(her + ry(yaw) @ v3(0.163, 1.040, 0.048), -1.15, 0.22))
        if u > 0.45:
            shot.stamps.append((self.ring_note, 540, 420 + 6 * math.sin(t * 2.4), pop(u - 0.45), 1.0))
        shot.lamps = [((1.16, 1.45, -1.5), 0.8, 0.50, False), ((0.20, 1.20, -0.1), 0.50, 0.40, False)]
        shot.dark = 0.20
        return shot

    def shot_answer(self, t, u, d) -> Shot:
        k = ease(u / d)
        seat, yaw = v3(0.92, 0, -1.10), -0.12
        shot = self.shot("flat", NIGHT, mix((0.48, 1.38, 0.46), (0.66, 1.29, 0.04), k), (0.93, 1.00, -1.10), 36,
                         focus=(0.93, 1.1, -1.08), reach=1.4)
        shot.add(put(family.nanna(t, "cradle", "phone", legs="step", old=True, outfit="tee", slippers=None, glasses=True,
                                  mouth=self.mouth(t), smile=0.92, sad=0.25, tears=1.0, tired=0.4, closed=(u % 2.7) > 2.55,
                                  turn=0.12, tilt=-0.08, nod=0.04), seat, yaw))
        shot.add(wedding.phone(seat + ry(yaw) @ v3(0.176, 1.078, 0.040), -1.15, 0.22))
        bear = seat + ry(yaw) @ v3(-0.075, 0.585, 0.235)
        shot.add(office.teddy(tuple(bear), yaw).moved(cast.about(tuple(bear), np.eye(3, dtype=F32) * 1.15)))
        shot.lamps = [((0.45, 1.28, -0.55), 0.58, 0.70, False), ((1.10, 1.12, -0.95), 0.22, 0.35, True)]
        shot.dark = 0.32
        return shot

    def shot_moral(self, t, u, d) -> Shot:
        now_at = self.heard(19, "అందుకే", 0.32) - 0.12
        if u < now_at:  # all those nights
            k = ease(u / now_at)
            shot = self.shot("flat", NIGHT, mix((0.14, 1.36, 0.92), (-0.34, 1.52, 1.45), k),
                             mix((0.0, 1.08, -0.47), (0.10, 1.00, -0.65), k), 40, focus=(0.1, 0.8, -0.6), reach=2.6)
            shot.add(self.at_desk(t, tired=0.85, smile=0.45, sad=0.25, nod=0.06, closed=(u % 3.0) > 2.86))
            shot.add(put(office.laptop(), LAPTOP), office.mug((0.37, DESK, -0.02)), self.sleeping(t),
                     office.clock((-0.14, 1.88, -2.02), 1.0 + 0.25 * u / now_at, 0.14))
            shot.lamps = [self.screen(1.0), ((0.50, 1.05, -1.45), 0.50, 0.30, False)]
            shot.dark = 0.40
            return shot
        v = u - now_at  # she is home again, beside him
        k = ease(v / max(1.0, d - now_at - 1.2))
        shot = self.shot("flat", WARM, mix((0.66, 1.39, 0.62), (0.40, 1.54, 1.42), k), mix((0.99, 1.02, -1.10), (0.93, 0.94, -1.10), k),
                         38, focus=(0.98, 1.05, -1.08), reach=1.6)
        shot.add(put(family.nanna(t, "lap", "lap", legs="step", old=True, outfit="tee", slippers=None, glasses=True, smile=1.0,
                                  sad=0.10, tears=0.8, tilt=-0.13, turn=0.20, nod=0.05, closed=(v % 3.4) > 2.5), (0.84, 0, -1.10), 0.10))
        her, yaw = v3(1.175, 0, -1.08), -0.18
        shot.add(put(family.woman(t, "lap", "lap", legs="step", outfit="married", smile=0.95, sad=0.05, tears=0.6, tilt=0.33,
                                  turn=-0.12, closed=v > 1.4), her, yaw))
        bear = her + ry(yaw) @ v3(0.0, 0.50, 0.215)
        shot.add(office.teddy(tuple(bear), yaw))
        shot.add(cast.petals(v * 0.35 + 0.6, centre=(0.98, 0, -1.1), n=46))
        shot.lamps = [((0.70, 1.45, -0.45), 0.80, 0.55, False)]
        shot.dark = 0.16
        return shot

    def shot_final(self, t, u, d) -> Shot:
        sure = self.heard(20, "నాన్నెప్పుడూ", 0.45) - 0.20  # from looking at him to looking at us
        k = ease(u / max(1.0, d - 1.3))
        shot = self.shot("flat", WARM, mix((0.40, 1.54, 1.42), (0.80, 1.34, 0.56), k), mix((0.93, 0.94, -1.10), (1.00, 1.06, -1.09), k),
                         38, focus=(1.0, 1.1, -1.08), reach=1.5)
        up, round_ = ease(u / 0.7), ease((u - sure) / 0.7)  # she lifts her head from his shoulder, then both face us
        shot.add(put(family.nanna(t, "lap", "lap", legs="step", old=True, outfit="tee", slippers=None, glasses=True, smile=1.0,
                                  sad=0.05, tears=0.6, tilt=mix(-0.13, -0.08, round_), turn=mix(mix(0.20, 0.28, up), -0.10, round_),
                                  nod=mix(0.05, 0.08, up) * (1 - round_), closed=(u % 2.7) > 2.55), (0.84, 0, -1.10), 0.10))
        her, yaw = v3(1.175, 0, -1.08), -0.18
        shot.add(put(family.woman(t, "lap", "lap", legs="step", outfit="married", smile=1.0, sad=0.0, tears=0.5,
                                  tilt=mix(mix(0.33, 0.02, up), 0.24, round_), turn=mix(mix(-0.12, -0.28, up), -0.08, round_),
                                  nod=-0.10 * up * (1 - round_), mouth=self.mouth(t), closed=u < 0.2 or (u % 3.1) > 2.95), her, yaw))
        bear = her + ry(yaw) @ v3(0.0, 0.50, 0.215)
        shot.add(office.teddy(tuple(bear), yaw))
        before = self.cuts[20] - self.cuts[19] - (self.heard(19, "అందుకే", 0.32) - 0.12)  # the petals carry on falling
        shot.add(cast.petals((u + before) * 0.35 + 0.6, centre=(0.98, 0, -1.1), n=46))
        shot.lamps = [((0.70, 1.45, -0.45), 0.80, 0.55, False)]
        shot.dark = 0.16
        return shot

    # ------------------------------------------------ one frame
    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.SHOTS)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        shot = getattr(self, "shot_" + self.SHOTS[k])(t, u, d)
        if shot.place != self.current:  # shadows kept for one set must not fall on another
            self.renderer.still_maps.clear()
            self.current = shot.place
        vp = camera(shot.eye, shot.target, shot.fov)
        batches = [s.arrays() for s in shot.soups if s.items]
        image = self.renderer.render(batches, vp, shot.eye, shot.focus, shot.reach, shot.look, still=self.sets[shot.place])
        if shot.lamps:
            light_pool(image, vp, shot.fov, shot.lamps, shot.dark)
        for point, radius, colour, strength in shot.suns:
            x, y, dist = project(vp, point)
            if dist > 0:
                halo(image, x, y, radius, colour, strength)
        self.shine(image, vp, shot, t)
        if shot.pain:
            pain_marks(image, vp, shot.pain[0], t, shot.pain[1])
        for sprite, cx, cy, scale, alpha in shot.stamps:
            stamp(image, sprite, cx, cy, scale, alpha)
        if k == 0:
            strength = ease((2.15 - t) / 0.35)  # gone before the camera pulls back
            for line in self.title:
                line.over(image, strength)
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        last = len(self.SHOTS) - 1
        show = self.length - 1.7
        if k == last and t > show:
            self.ask.over(image, ease((t - show) / 0.3))
        return image


def Soup_of(mesh, colour, mat: int = 0) -> Soup:
    s = Soup()
    s.add(mesh, colour, mat)
    return s


def sweat(t: float, head) -> Soup:
    s = Soup()
    head = np.asarray(head, F32)
    for dx, phase in ((-0.148, 0.0), (0.150, 0.45), (-0.112, 0.75), (0.098, 0.20)):
        k = (t * 0.8 + phase) % 1.0
        at = head + v3(dx + 0.012 * math.copysign(1, dx) * k, 0.070 - 0.14 * k, 0.105 - 0.02 * abs(dx))
        s.add(ball(at, (0.011, 0.017 * (1 - 0.3 * k), 0.009), detail=(8, 6)), family.TEAR, 1)
    return s


def chair(at) -> Soup:
    s = Soup()
    x, _, z = at
    s.add(box((x, 0.335, z - 0.03), (0.44, 0.07, 0.40)), rgb(150, 100, 60), 2)
    for dx in (-0.19, 0.19):
        for dz in (-0.20, 0.14):
            s.add(box((x + dx, 0.155, z + dz), (0.05, 0.31, 0.05)), rgb(112, 72, 44), 2)
        s.add(box((x + dx, 0.62, z - 0.22), (0.05, 0.56, 0.05)), rgb(112, 72, 44), 2)
    s.add(box((x, 0.82, z - 0.22), (0.44, 0.16, 0.035)), rgb(150, 100, 60), 2)
    return s


# ---------------------------------------------------------------- sound
def reed(rate: int, f: float, seconds: float) -> np.ndarray:
    """a nadaswaram-like note: bright and reedy, its pitch trembling once it is held"""
    t = np.arange(int(seconds * rate)) / rate
    vibrato = 1 + 0.009 * np.sin(2 * np.pi * 5.8 * t) * np.clip((t - 0.10) * 6, 0, 1)
    phase = 2 * np.pi * f * np.cumsum(vibrato) / rate
    wave_ = sum(a * np.sin((i + 1) * phase) for i, a in enumerate((0.55, 0.90, 1.00, 0.70, 0.50, 0.36, 0.22, 0.14)))
    env = np.clip(t / 0.025, 0, 1) * np.clip((seconds - t) / 0.06, 0, 1)
    return (wave_ * env / 3.0).astype(np.float32)


def auspicious(track: np.ndarray, rate: int, a: float, b: float) -> None:
    """the wedding pipe and drum for as long as the blessing lasts: an original phrase in five notes"""
    phrase = ((659.25, 1), (783.99, 1), (880.0, 2), (783.99, 1), (880.0, 1), (1046.5, 2), (880.0, 1), (783.99, 1), (659.25, 2))
    at, beat, i = a + 0.04, 0.19, 0
    while at < b - 0.10:
        f, beats = phrase[i % len(phrase)]
        length = min(beats * beat, b - at)
        add(track, rate, at, reed(rate, f, length + 0.03), 0.050)
        at += length
        i += 1
    s = np.arange(int(0.16 * rate)) / rate
    low = (np.sin(2 * np.pi * 92 * s * (1 - 0.9 * s)) * np.exp(-s * 26)).astype(np.float32)
    high = (noise_band(len(s), rate, 1900, 900, 61) * np.exp(-s * 85)).astype(np.float32)
    at, i = a + 0.04, 0
    while at < b - 0.15:
        add(track, rate, at, low if i % 4 in (0, 3) else high, 0.085 if i % 4 in (0, 3) else 0.022)
        at += beat
        i += 1


def score(n: int, rate: int, cuts: list[float], pipe: tuple[float, float], home_again: float) -> np.ndarray:
    """a slow broken-chord piano: thoughtful, tired at work, warm at home, full at the degree, silent while the wedding
    pipe plays, low at the send-off, resting at the end"""
    track = np.zeros(n, np.float32)
    total = n / rate
    plan = [(0.0, ("Am", "F")), (cuts[1], ("C", "G", "Am", "F")), (cuts[3], ("Dm", "Am", "F", "E")), (cuts[5], ("F", "C", "G", "Am")),
            (cuts[7], ("Dm", "Am", "E")), (cuts[8], ("F", "C", "G", "Am")), (cuts[9], ("Dm", "F", "C", "E")),
            (cuts[10], ("C", "G", "Am", "F")), (cuts[11], ("F", "C", "G", "Am")), (pipe[0], ()), (pipe[1], ("Am", "F", "Dm", "E")),
            (cuts[15], ("F", "C", "G", "Am")), (cuts[16], ("Dm", "Am", "F", "E")), (cuts[17], ("F", "C", "G", "Am")),
            (cuts[19], ("Dm", "F", "G")), (home_again, ("F", "C", "G", "Am"))]
    notes: dict[str, np.ndarray] = {}
    step = 0.62
    for i, (begin, chords) in enumerate(plan):
        until = plan[i + 1][0] if i + 1 < len(plan) else total - 2.9
        t, c = begin, 0
        while chords and t < until - 0.2:
            for j, name in enumerate(CHORDS[chords[c % len(chords)]]):
                when = t + j * step
                if when >= until - 0.15:
                    break
                if name not in notes:
                    notes[name] = piano(rate, NOTE[name])
                add(track, rate, when, notes[name], 0.20 if j == 0 else 0.13)
            t += 4 * step
            c += 1
    for k, name in enumerate(("C4", "E4", "G4", "C5")):  # the last chord, left to ring
        add(track, rate, total - 2.8 + 0.07 * k, piano(rate, NOTE[name]), 0.15)
    pad = np.zeros(n, np.float32)
    t = np.arange(n) / rate
    for a, b, chord, level in ((cuts[10], cuts[11], ("C4", "E4", "G4"), 1.0), (cuts[12], cuts[13], ("F4", "A4", "C5"), 0.75),
                               (cuts[14], cuts[16], ("A3", "C4", "E4"), 1.15), (cuts[16] + 1.5, cuts[17], ("D4", "F4", "A4"), 0.95),
                               (home_again, total - 0.6, ("F4", "A4", "C5"), 1.0)):
        wave_ = sum(np.sin(2 * np.pi * NOTE[x] * t) + 0.3 * np.sin(2 * np.pi * NOTE[x] * 2.003 * t) for x in chord) / 3
        pad += (wave_ * window(n, rate, a, b, 1.6) * level).astype(np.float32)
    return track + pad * 0.030


def typing_clicks(track: np.ndarray, rate: int, a: float, b: float, level: float, seed: int) -> None:
    rng = np.random.default_rng(seed)
    m = int(0.022 * rate)
    s = np.arange(m) / rate
    click = (noise_band(m, rate, 3200, 1500, 31) * np.exp(-s * 330)).astype(np.float32)
    at = a + 0.05
    while at < b - 0.05:
        add(track, rate, at, click, level * float(rng.uniform(0.6, 1.0)))
        at += float(rng.uniform(0.07, 0.20))


def soundtrack(film: NannaFilm) -> np.ndarray:
    voice, rate, cuts = film.voice, film.rate, film.cuts
    n = len(voice)
    send_at = cuts[13] + film.heard(13, "కానీ", 0.38) - 0.10
    feet_at = cuts[13] + film.heard(13, "నా అడుగు", 0.70) - 0.12
    turn_at = cuts[16] + film.heard(16, "ఆయన", 0.14) + 0.75
    home_at = cuts[16] + film.heard(16, "నేను", 0.48) - 0.12
    speak_at = cuts[17] + film.heard(17, "నాన్నా", 0.62) - 0.12
    home_again = cuts[19] + film.heard(19, "అందుకే", 0.32) - 0.12
    music = score(n, rate, cuts, (cuts[13], send_at), home_again)
    music *= 10 ** (-31 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    track = voice + music
    rng = np.random.default_rng(3)
    t = np.arange(n) / rate

    nights = sum(window(n, rate, a, b) for a, b in ((cuts[0], cuts[1]), (cuts[4], cuts[8]), (cuts[9], cuts[10]),
                                                    (home_at, cuts[17]), (cuts[17], cuts[-1])))  # crickets far off
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-54 / 20)).astype(np.float32)

    road = window(n, rate, cuts[1], cuts[2], 0.25)  # traffic
    track += (noise_band(n, rate, 140, 120, 5) * road * 10 ** (-33 / 20)).astype(np.float32)
    track += (noise_band(n, rate, 900, 700, 6) * road * 10 ** (-46 / 20)).astype(np.float32)
    horn = tone(rate, 0.22, [(415.0, 1.0), (522.0, 0.9), (830.0, 0.35), (1044.0, 0.3)], 2.0, 0.01)
    for start in (0.45, 1.55, 2.35):
        for again in (0.0, 0.26):
            add(track, rate, cuts[1] + start + again, horn, 0.030)

    work = window(n, rate, cuts[2], cuts[4], 0.3)  # the office hum
    track += (noise_band(n, rate, 420, 320, 9) * work * 10 ** (-47 / 20)).astype(np.float32)
    ding = tone(rate, 0.7, [(1318.5, 1.0), (1976.0, 0.5)], 7.0, 0.003)
    for i in range(len(NOTIFICATIONS)):
        add(track, rate, cuts[2] + 0.10 + 0.28 * i, ding, 0.036)
    tick = tone(rate, 0.09, [(2400.0, 1.0), (3700.0, 0.5)], 60, 0.001)
    for i in range(int((cuts[3] - cuts[2]) / 0.5)):
        add(track, rate, cuts[2] + 0.25 + 0.5 * i, tick, 0.016)

    back = cuts[3] + film.heard(3, "నడుము", 0.36) - 0.12
    again = cuts[3] + film.heard(3, "అయినా", 0.60) + 0.30
    desk_at = cuts[7] + film.heard(7, "ఎర్రబడ్డ", 0.55) - 0.02
    close_at = cuts[11] + film.heard(11, "లాప్‌టాప్", 0.45) - 0.35
    for a, b, level, seed in ((0.0, 2.0, 0.030, 1), (2.95, cuts[1], 0.030, 2), (cuts[2], cuts[3], 0.040, 3), (again, cuts[4], 0.040, 4),
                              (cuts[4], cuts[5], 0.026, 5), (desk_at + 1.1, cuts[8], 0.030, 6),
                              (cuts[9] + 2.1, cuts[10], 0.022, 7), (cuts[11], close_at, 0.026, 8), (cuts[19], home_again, 0.022, 9)):
        typing_clicks(track, rate, a, b, level, seed)
    add(track, rate, back, tone(rate, 0.9, [(98.0, 1.0), (147.0, 0.5)], 4.0, 0.02), 0.075)  # the ache

    for i, f in enumerate((880.0, 1318.5)):  # the call connects
        add(track, rate, cuts[4] + 0.12 + 0.14 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.045)

    run = cuts[8] + film.heard(8, "అయినా", 0.45) - 0.15  # running feet, then clapping as she dances
    joy = cuts[9] - 1.55
    step = (noise_band(int(0.06 * rate), rate, 180, 160, 12) * np.exp(-np.arange(int(0.06 * rate)) / rate * 70)).astype(np.float32)
    at = run + 0.05
    while at < joy - 0.05:
        add(track, rate, at, step, 0.075)
        at += 0.30
    burst = noise_band(int(0.05 * rate), rate, 1500, 900, 9) * np.exp(-np.arange(int(0.05 * rate)) / rate * 120).astype(np.float32)
    claps = np.zeros(n, np.float32)
    for when in rng.uniform(joy + 0.15, cuts[9] - 0.2, 60):
        add(claps, rate, float(when), burst, float(rng.uniform(0.02, 0.045)))
    for when in rng.uniform(cuts[10] + 0.5, cuts[11] - 0.3, int((cuts[11] - cuts[10]) * 46)):
        add(claps, rate, float(when), burst, float(rng.uniform(0.02, 0.05)))
    clap_at = film.heard(10, "అందరూ", 0.46)
    hands = window(n, rate, joy, cuts[9] - 0.1, 0.2) + window(n, rate, cuts[10] + 0.5, cuts[11] - 0.3, 0.5)
    louder = 0.55 + 0.45 * np.maximum(window(n, rate, cuts[10] + clap_at - 0.2, cuts[10] + clap_at + 2.2, 0.4),
                                      window(n, rate, joy, cuts[9], 0.2))
    track += claps * hands * louder

    chime = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.4)], 2.8, 0.004) for f in (783.99, 1046.5, 1318.5, 1568.0)}
    add(track, rate, 0.05, chime[783.99], 0.050)
    items = cuts[9] + film.heard(9, "నా", 0.34) - 0.15
    for i, f in enumerate((783.99, 1046.5, 1318.5, 1568.0)):  # one burden after another
        add(track, rate, items + 0.36 * i, chime[f], 0.028)
    shut = (noise_band(int(0.09 * rate), rate, 500, 450, 14) * np.exp(-np.arange(int(0.09 * rate)) / rate * 60)).astype(np.float32)
    add(track, rate, close_at + 0.86, shut, 0.16)  # the lid comes down
    for i, f in enumerate((1046.5, 1318.5, 1568.0)):
        add(track, rate, cuts[11] + film.heard(11, "ఇక", 0.86) - 0.1 + 0.11 * i, chime[f], 0.040)
    auspicious(track, rate, cuts[13], send_at)  # the wedding
    for i, f in enumerate((1046.5, 1318.5, 1568.0)):  # rice and blessings
        add(track, rate, cuts[13] + 0.55 + 0.13 * i, chime[f], 0.016)
    jingle = sum(tone(rate, 0.16, [(f, 1.0), (f * 1.51, 0.5)], 24, 0.001) for f in (2960.0, 3520.0, 4180.0)) / 3
    for when in (feet_at + 0.30, feet_at + 0.52, feet_at + 1.20):  # her anklets, as she tries to go and cannot
        add(track, rate, when, jingle.astype(np.float32), 0.040)
    engine = (noise_band(n, rate, 90, 70, 15) * window(n, rate, cuts[16], turn_at, 0.25)).astype(np.float32)  # the car leaves
    track += engine * np.clip((turn_at - t) / max(0.5, turn_at - cuts[16]), 0, 1).astype(np.float32) * 10 ** (-32 / 20)
    pulse = np.arange(int(0.40 * rate)) / rate
    ring = (np.sin(2 * np.pi * 400 * pulse) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * pulse))
            * np.clip(pulse / 0.02, 0, 1) * np.clip((0.40 - pulse) / 0.02, 0, 1)).astype(np.float32)
    for when in (cuts[17] + 0.20, cuts[17] + 0.80):  # it rings at her father's end
        add(track, rate, when, ring, 0.026)
    for i, f in enumerate((880.0, 1318.5)):  # and he picks up
        add(track, rate, speak_at - 0.50 + 0.12 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.030)
    add(track, rate, home_again, chime[1046.5], 0.036)
    sure = cuts[20] + film.heard(20, "తప్పు", 0.62) - 0.05
    for i, f in enumerate((783.99, 1046.5, 1318.5)):  # and the last word lands
        add(track, rate, sure + 0.10 * i, chime[f], 0.034)
    edge = int(0.04 * rate)  # no fade to silence: only enough not to click
    track[-edge:] *= np.linspace(1, 0, edge, dtype=np.float32)
    return track


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-13) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate, starts = voice_track(args.voices)
    film = NannaFilm(voice, rate, starts, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            cv2.imwrite(str(args.stills / f"at_{t:05.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times])
        print("cuts", [round(c, 2) for c in film.cuts])
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="nanna_"))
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
    write_wav(work / "sound.wav", soundtrack(film), rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
