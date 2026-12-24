"""Nanna, his software job and the one lie he told every day, as a 3D cartoon told by his daughter, from
her childhood nights to her send-off, the night she comes home and feeds him, the hospital, and the
nights after he is gone: thirty-two short scenes cut to the narration. A sample for the owner to judge:
nothing here posts anything.

  python3 -m channels.stories.toon.nanna_film --voices DIR --out film.mp4
  python3 -m channels.stories.toon.nanna_film --voices DIR --stills DIR [--at 1,2]

--voices holds one wav per Gemini voice and take, as the voice-sample workflow makes them (--voice cast).
The score needs FluidSynth and the fluid-soundfont-gm package.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
import tempfile
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw
from scipy.signal import fftconvolve, resample_poly

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone
from channels.stories.toon import (
    cast,
    climax,
    family,
    homes,
    nanna_music,
    office,
    wedding,
)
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
    rz,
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
# silence held before a scene starts to speak, so that the feeling before it can land
HOLDS = {"lunch": 0.25, "rare": 0.25, "wedding": 0.2, "plea": 0.2, "alone": 0.4, "call": 0.3, "answer": 0.35, "door": 0.6,
         "seen": 0.3, "feed": 0.4, "full": 0.6, "meal": 1.1, "bed": 0.9, "gone": 1.5, "final": 0.6, "phone": 1.2, "cry": 2.0,
         "want": 0.9}
# read by the lighter voice model, which talks faster
SLOW_TAKES = {("Aoede", "d"), ("Aoede", "e"), ("Aoede", "f"), ("Charon", "b"), ("Charon", "c")}
ENDING_TAKES = {("Aoede", "e"), ("Aoede", "f"), ("Charon", "c")}
SAY_Y = 1330
WHITE, YELLOW = (255, 255, 255, 255), (255, 214, 46, 255)
PINK, BLUE = (255, 176, 214, 255), (156, 232, 255, 255)  # her words to him, and his
SPEAKER = {"ask": PINK, "lie": BLUE, "why": BLUE, "plea": PINK, "brave": BLUE, "answer": BLUE, "seen": BLUE, "feed": PINK,
           "full": BLUE, "bed": BLUE, "phone": PINK, "cry": PINK, "want": PINK}
KEY_WORDS = ("అబద్ధం", "అలసట", "డెడ్‌లైన్లు", "లాప్‌టాప్", "డిగ్రీ", "వంతు", "ప్రేమ", "కళ్ళు", "ఒక్కరే", "అప్పగింతల", "దగ్గరే",
             "నాన్నెప్పుడూ", "తప్పు", "తిన్నావా", "అలాగే", "నిండిందమ్మా", "బంగారు", "మర్చిపోలేదు", "తినిపిస్తాను", "కష్టపడే",
             "చూడలేనేమో")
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
WARD = {"sun": v3(0.26, 0.26, 0.29), "sky_light": v3(0.62, 0.66, 0.76), "ground_light": v3(0.48, 0.46, 0.50),
        "to_sun": unit(v3(-0.30, 0.66, 0.69)), "fog_most": 0.0}
LAMPLIT = {"sun": v3(0.36, 0.28, 0.19), "sky_light": v3(0.58, 0.50, 0.52), "ground_light": v3(0.46, 0.36, 0.30),
           "to_sun": unit(v3(-0.25, 0.55, 0.80)), "fog_most": 0.0}
CAPTION_Y = {"bed": 1415, "gone": 1398, "final": 1398}  # lower: under their hands, and under the lamp
HEAVY = {"meal": ("చివరి",), "gone": ("ఎప్పటికీ", "రాలేదు"), "want": ("కావాలి",)}  # the words that hurt, in the ending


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


def sobs_move_on(x: np.ndarray, rate: int, spans: list, says: list[str]) -> list:
    """a short, faint sound after a long pause at the end of a line is the sob that opens the next one"""
    pauses, out = narration.quiet_runs(x, rate, -38, 0.3), list(spans)
    for i in range(1, len(says)):
        a, b = out[i - 1]
        inner = [(p, q) for p, q in pauses if p > a and q < b]
        if not says[i].startswith("<") or not inner:
            continue
        p, q = inner[-1]
        tail, body = x[int(q * rate): int(b * rate)], x[int(a * rate): int(p * rate)]
        if q - p >= 1.0 and b - q < 1.0 and np.abs(tail).max() < 0.35 * np.abs(body).max():
            out[i - 1], out[i] = (a, p), (q, out[i][1])
    return out


def story(everything: bool = False) -> list[dict]:
    """the film's scenes; everything also gives the unused lines, which still sit in a recorded take"""
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    return [s for s in scenes if everything or not s.get("unused")]


def lead_in(x: np.ndarray, rate: int, after: float, a: float) -> float:
    """where the sob or breath before a scene's first word begins, if the voice made one"""
    level = narration.loudness(x, rate)
    for i in range(int(max(after + 0.25, a - 2.6) / narration.HOP), int(a / narration.HOP)):
        if level[i] > -50:
            return i * narration.HOP - 0.04
    return a


def voice_track(folder: Path) -> tuple[np.ndarray, int, list[float], list[float], list[float]]:
    """each recording cut into its own scenes, then the story's scenes in order with room to feel them;
    returns the sound, its rate, and for every scene the second its picture starts, its words start and end"""
    scenes, recorded, rate = story(), story(everything=True), 0
    pieces: dict[str, np.ndarray] = {}
    for voice, take in dict.fromkeys((s["voice"], s["take"]) for s in scenes):
        clip, rate = narration.read(str(folder / f"{voice.lower()}_{take}.wav"))
        mine = [s for s in recorded if (s["voice"], s["take"]) == (voice, take)]
        before, slowest = 0.0, 0.80 if (voice, take) in SLOW_TAKES else SLOWEST
        says = [s["say"] for s in mine]
        for scene, (a, b) in zip(mine, sobs_move_on(clip, rate, scene_spans(clip, rate, says), says), strict=True):
            pace = len(narration.words_only(scene["say"])) / (b - a)
            if scene["say"].startswith("<"):
                a = lead_in(clip, rate, before, a)
            before = b
            piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.15) * rate)]
            piece = levelled(stretched(piece, rate, max(slowest, min(1.0, PACE / pace))), rate)
            keep = 0.95 if (voice, take) in ENDING_TAKES else 0.65  # at the end the pauses are where she cries
            piece = narration.shorten_silence(piece, rate, keep=keep).copy()  # long pauses stay, dead air does not
            fade = int(0.02 * rate)
            piece[:fade] *= np.linspace(0, 1, fade)
            piece[-fade:] *= np.linspace(1, 0, fade)
            pieces[scene["key"]] = piece
    joined, cuts, starts, ends, at = [], [], [], [], 0.0
    for i, scene in enumerate(scenes):
        hold = 0.3 if i == 0 else 0.3 + HOLDS.get(scene["key"], 0.0)
        cuts.append(0.0 if i == 0 else at + 0.25)
        joined += [np.zeros(int(hold * rate), np.float32), pieces[scene["key"]]]
        at += int(hold * rate) / rate
        starts.append(at)
        at += len(pieces[scene["key"]]) / rate
        ends.append(at)
    joined.append(np.zeros(int(4.8 * rate), np.float32))  # her father's photo and the lamp, without words
    return np.concatenate(joined).astype(np.float32), rate, cuts, starts, ends


# ---------------------------------------------------------------- reaching for someone's mouth
class Placed:
    """where a point on a built character ends up in the room, and back again: the same lean, sit and turn
    that family.py applies"""

    def __init__(self, pos, yaw: float = 0.0, lean: float = 0.0, pivot: float = 0.70, shift=(0.0, 0.0, 0.0)):
        self.pos, self.yaw = v3(*pos), yaw
        self.lean, self.pivot, self.shift = rx(lean), v3(0, pivot, 0), v3(*shift)

    def world(self, local) -> np.ndarray:
        return self.pos + ry(self.yaw) @ (self.lean @ (np.asarray(local, F32) - self.pivot) + self.pivot + self.shift)

    def local(self, world) -> np.ndarray:
        return self.lean.T @ (ry(-self.yaw) @ (np.asarray(world, F32) - self.pos) - self.shift - self.pivot) + self.pivot

    def head(self, point, pivot_y: float, turn=0.0, nod=0.0, tilt=0.0) -> np.ndarray:
        pivot = v3(0, pivot_y, 0)
        return self.world(ry(turn) @ rz(tilt) @ rx(nod) @ (np.asarray(point, F32) - pivot) + pivot)


def seated(pos, yaw: float = 0.0) -> Placed:
    return Placed(pos, yaw, shift=(0.0, -0.262, -0.040))


def toward(elbow, target, back: float) -> tuple[np.ndarray, np.ndarray]:
    """the wrist `back` short of a target, and the way the hand points"""
    way = unit(np.asarray(target, F32) - np.asarray(elbow, F32))
    return np.asarray(target, F32) - way * back, way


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


def smoke(image: np.ndarray, vp, point, t: float, seed: int) -> None:
    """a thin thread of incense smoke, swaying as it climbs and fading away"""
    x, y, dist = project(vp, point)
    if dist <= 0:
        return
    x0, x1, y0, y1 = max(0, int(x) - 110), min(W, int(x) + 110), max(0, int(y) - 420), min(H, int(y) + 4)
    if x1 - x0 < 20 or y1 - y0 < 20:
        return
    mask = np.zeros((y1 - y0, x1 - x0), np.uint8)
    last = None
    for i in range(101):
        rise = i * 4.0
        sway = math.sin(rise * 0.030 - t * 2.1 + seed * 2.3) * (2 + rise * 0.085) + math.sin(rise * 0.011 - t * 0.9 + seed) * rise * 0.05
        here = (int((x + sway - x0) * 8), int((y - rise - y0) * 8))
        if last is not None:
            cv2.line(mask, last, here, int(150 * (1 - i / 101) ** 1.3 * min(1.0, i / 8)), 3 + i // 22, cv2.LINE_AA, shift=3)
        last = here
    mask = cv2.GaussianBlur(mask, (0, 0), 2.4).astype(np.float32)[..., None] / 255
    part = image[y0:y1, x0:x1].astype(np.float32)
    image[y0:y1, x0:x1] = (part + (np.float32((226, 228, 232)) - part) * mask).astype(np.uint8)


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


NOTIFICATIONS = (("Meeting 10:00", (66, 133, 244, 255), -250, -330), ("Deadline: today!", (234, 67, 53, 255), 215, -230),
                 ("Client call", (52, 168, 83, 255), -300, -60), ("P1 Bug!", (234, 67, 53, 255), -290, 110),
                 ("Review PR #214", (251, 188, 5, 255), -40, -440), ("Status update?", (66, 133, 244, 255), 130, -350))


# ---------------------------------------------------------------- the film
class NannaFilm(Film):
    SHOTS = ("hook", "morning", "office", "pain", "calls", "ask", "lie", "truth", "lunch", "function", "health", "rare", "degree",
             "turn", "why", "wedding", "plea", "brave", "alone", "call", "answer", "door", "seen", "feed", "full", "meal", "bed",
             "gone", "final", "phone", "cry", "want")

    def __init__(self, voice: np.ndarray, rate: int, cuts: list[float], starts: list[float], ends: list[float], ss: float = 1.5):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [*cuts, self.length]
        self.renderer = Renderer(ss=ss)
        builders = {"flat": office.flat_set, "office": office.office_set, "road": office.traffic_set,
                    "stage": homes.stage_set, "hall": homes.hall_set, "mandapam": wedding.mandapam_set,
                    "home": lambda: homes.home_set(lit=True), "herhome": wedding.her_home_set, "doorway": climax.doorway_set,
                    "ward": climax.ward_set, "memorial": climax.memorial_set}
        self.sets = {name: build().arrays() for name, build in builders.items()}
        self.ends = ends  # when each scene's words stop
        self.scenes = story()
        if [s["key"] for s in self.scenes] != list(self.SHOTS):
            raise SystemExit("the story's scenes and the shots do not match")
        self.words, self.said = [], []
        for scene, a, b in zip(self.scenes, starts, ends, strict=True):
            mine = phrase_captions(voice, rate, a, b, scene["phrases"], scene["say"].startswith("<"))
            self.said.append(mine)
            for s, e, text in mine:
                heavy = any(word in text for word in HEAVY.get(scene["key"], ()))
                key = heavy or any(word in text for word in KEY_WORDS)
                colour = SPEAKER.get(scene["key"], YELLOW if key else WHITE)
                if scene["key"] == "call" and ("నాన్నా" in text or "తిన్నావా" in text):
                    colour = PINK
                big = ("తప్పు", "అలాగే", "నిండిందమ్మా", "తిన్నావా", "చూడలేనేమో")
                size = (124 if heavy or any(w in text for w in big) else 112 if "అబద్ధం" in text or "అలసట లేద" in text
                        else 104 if key else 96)
                self.words.append((s, min(e, b + 0.3), lettering(text, CAPTION_Y.get(scene["key"], SAY_Y), size, colour)))
        last_s, _, last = self.words[-1]
        self.words[-1] = (last_s, ends[-1] + 1.2, last)  # her last words stay a little, then only his picture
        self.title = (lettering("నాన్న చెప్పిన", 410, 100, WHITE), lettering("అబద్ధం", 560, 176, YELLOW))
        self.ask = lettering(reels.ASK, 1458, 60, YELLOW)
        yy, xx = np.mgrid[0:H, 0:W].astype(F32)
        edge = np.clip(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2 - 0.22, 0, 1)
        self.vignette = np.repeat((128 * (1 - 0.46 * edge)).astype(np.uint8)[..., None], 3, -1)
        self.memory = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((0.86, 6), (0.98, 6), (1.07, 10))],
                               -1).astype(np.uint8)[:, None, :]
        self.cold = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((1.06, 6), (0.94, 2), (0.82, 0))],
                             -1).astype(np.uint8)[:, None, :]
        self.notes = [(bubble(text, dot), dx, dy) for text, dot, dx, dy in NOTIFICATIONS]
        self.honk = bubble("బీప్! బీప్!", (251, 188, 5, 255), 68)
        self.call_note = bubble("US client call", (52, 168, 83, 255), 48)
        self.time_note = bubble("రాత్రి 1:00", (66, 133, 244, 255), 48)
        self.ring_note = bubble("Calling నాన్న...", (52, 168, 83, 255), 56)
        self.her_note = bubble("బంగారు తల్లి calling...", (52, 168, 83, 255), 56)
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))

    def heard(self, k: int | str, word: str, fallback: float) -> float:
        """seconds into shot k (its number or name) at which a word is said"""
        k = self.SHOTS.index(k) if isinstance(k, str) else k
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
        shot.lamps, shot.dark, shot.suns, shot.stamps, shot.pain, shot.grade = [], 0.0, [], [], None, ""
        shot.smoke, shot.under = [], None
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
        away = max(1.0, self.heard("morning", "ఆఫీసుకి", 0.6) - 0.1)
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
        food = self.heard("office", "భోజనం", 0.5) - 0.2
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
        back = self.heard("pain", "నడుము", 0.36) - 0.12
        again = self.heard("pain", "అయినా", 0.60) + 0.30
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
        desk_at = self.heard("truth", "ఎర్రబడ్డ", 0.55) - 0.02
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

    def shot_lunch(self, t, u, d) -> Shot:
        rice = self.heard("lunch", "అన్నం", 0.34) - 0.25
        sweet = self.heard("lunch", "కానీ", 0.62) - 0.15
        box_at, her, yaw = v3(0.385, DESK, 0.050), v3(0.690, 0.0, 0.050), -1.45
        opened = ease((u - 0.35) / 0.8)
        if u < rice:  # she lifts the lid while he dozes
            k = ease(u / rice)
            shot = self.shot("flat", NIGHT, mix((0.58, 1.30, 2.05), (0.54, 1.22, 1.75), k), (0.33, 0.86, -0.05), 44,
                             focus=(0.5, 0.85, 0.0), reach=2.0)
        elif u < sweet:  # the rice, untouched
            k = ease((u - rice) / max(0.5, sweet - rice))
            shot = self.shot("flat", NIGHT, mix((0.54, 1.24, 0.56), (0.47, 1.14, 0.42), k), (0.40, 0.80, 0.055), 38,
                             focus=(0.39, 0.82, 0.05), reach=0.9)
        else:  # but her chocolate was not forgotten
            k = ease((u - sweet) / max(0.5, d - sweet))
            her, yaw = v3(0.84, 0.0, 0.40), -0.42
            shot = self.shot("flat", NIGHT, mix((0.54, 0.80, 1.66), (0.63, 0.79, 1.46), k), (0.82, 0.700, 0.42), 36,
                             focus=(0.80, 0.76, 0.52), reach=1.1)
        found = ease((u - sweet) / 0.5)
        hands = {}
        if u < sweet:
            sides = Placed(her, yaw)
            rim = 0.092
            hands = {"left_at": sides.local(box_at + v3(0.02, 0.055, -rim - 0.012)),
                     "right_at": sides.local(box_at + v3(0.02, 0.055, rim + 0.012))}
        else:
            hands = {"left_at": v3(-0.060, 0.652, 0.222), "right_at": v3(0.060, 0.652, 0.222)}
        chosen = u >= sweet
        shot.add(put(family.child(t, "desk", "desk", outfit="night", smile=0.55 * found, sad=0.55 + 0.30 * ease((u - rice) / 0.6),
                                  tears=0.9 * found, turn=0.22 if chosen else 0.55, nod=0.22 - 0.20 * found, tilt=0.07,
                                  closed=(u % 3.2) > 3.05, **hands), her, yaw))
        if chosen:
            shot.add(climax.chocolate(Placed(her, yaw).world((0.0, 0.668, 0.248)), yaw, 0.14 * math.sin((u - sweet) * 2.0)))
        shot.add(climax.open_box(box_at, opened))
        shot.add(self.at_desk(t, typing=False, left="lap", right="lap", tired=1.0, smile=0.25, sad=0.3, closed=True,
                              nod=0.40 + 0.015 * math.sin(t * 1.7), tilt=0.12))
        shot.add(put(office.laptop(), LAPTOP), self.sleeping_empty(), office.clock((-0.14, 1.86, -2.02), 2.1, 0.13))
        shot.lamps = [self.screen(0.75), ((0.55, 1.15, 0.35), 0.55, 0.60, False)]
        shot.dark = 0.34
        return shot

    def shot_function(self, t, u, d) -> Shot:
        run_at = self.heard("function", "అయినా", 0.45) - 0.15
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
        items = self.heard("health", "నా", 0.34) - 0.15
        carry = self.heard("health", "అన్నీ", 0.70) - 0.15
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

    def shot_rare(self, t, u, d) -> Shot:
        k = ease(u / d)
        said = self.heard("rare", "నా జీవితంలో", 0.5) - 0.2
        rub = 0.35 < u < said
        warm = ease((u - said) / 0.8)
        shot = self.shot("flat", NIGHT, mix((0.40, 1.29, 0.78), (0.19, 1.19, 0.44), k), mix((0.01, 1.08, -0.45), (0.0, 1.11, -0.45), k),
                         36, focus=(0.0, 1.13, -0.33), reach=1.0)
        shot.add(self.at_desk(t, typing=u >= said, right="eye" if rub else "type", tired=1.0, smile=0.10 + 0.55 * warm,
                              sad=0.65 - 0.35 * warm, tears=0.5 * warm, closed=rub and u < said - 0.45 or (u % 3.1) > 2.94,
                              nod=0.20 - 0.16 * warm, turn=-0.06, glasses=False))
        shot.add(climax.spectacles((-0.31, DESK + 0.028, -0.06), 0.35))
        shot.add(put(office.laptop(), LAPTOP), office.mug((0.37, DESK, -0.02)), self.sleeping(t),
                 office.clock((-0.14, 1.86, -2.02), 2.0 + 0.5 * k, 0.13))
        shot.suns.append(((0.0, 1.16, -0.75), 360, (50, 130, 210), 0.20 * warm))
        shot.lamps = [self.screen(0.95), ((0.55, 1.45, -0.20), 0.45, 0.30 + 0.30 * warm, False)]
        shot.dark = 0.34
        return shot

    def shot_degree(self, t, u, d) -> Shot:
        clap_at = self.heard("degree", "అందరూ", 0.46) - 0.20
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
        push = ease((v - self.heard("degree", "నాన్న", 0.68) + clap_at + 0.5) / 1.3)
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
        close_at = self.heard("turn", "లాప్‌టాప్", 0.45) - 0.35
        now_at = self.heard("turn", "ఇక", 0.86) - 0.25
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
        send_at = self.heard("wedding", "కానీ", 0.38) - 0.10
        feet_at = self.heard("wedding", "నా అడుగు", 0.70) - 0.12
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
        turn_at = self.heard("alone", "ఆయన", 0.14) + 0.75
        home_at = self.heard("alone", "నేను", 0.48) - 0.12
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
        glow = ease((u - self.heard("alone", "బొమ్మని", 0.78)) / 0.4)
        shot.suns.append((tuple(bear + v3(0, 0.12, 0.05)), 190, (40, 110, 190), 0.16 + 0.30 * glow))
        shot.lamps = [((0.45, 1.30, -0.60), 0.62, 0.62, False), ((0.95, 1.85, -2.0), 0.55, 0.35, True)]
        shot.dark = 0.34
        return shot

    def shot_call(self, t, u, d) -> Shot:
        k = ease(u / d)
        speak_at = self.heard("call", "నాన్నా", 0.68) - 0.12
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
        full_at = self.heard("answer", "కడుపు", 0.60) - 0.10
        up = ease((u - 0.85) / 1.4)
        plate = v3(0.015, DESK + 0.001, 0.045)
        shot = self.shot("flat", NIGHT, mix((0.16, 1.40, 0.68), (0.34, 1.37, 1.18), up), mix((0.02, 0.79, 0.02), (0.02, 1.00, -0.40), up),
                         38, focus=mix(plate, (0.0, 1.12, -0.36), up), reach=1.5)
        down = ease((u - full_at) / 0.7)
        shot.add(self.at_desk(t, typing=False, left="lap", right="phone", mouth=self.mouth(t), smile=0.95 - 0.60 * down,
                              sad=0.30 + 0.60 * down, tears=0.35 + 0.65 * down, tired=0.6, closed=(u % 2.7) > 2.55 or u > d - 0.35,
                              turn=0.10, tilt=-0.07, nod=0.05 + 0.30 * down))
        shot.add(wedding.phone(DAD + v3(0.176, 1.078, 0.040), -1.15, 0.22))
        shot.add(climax.thali(plate), office.mug((0.40, DESK, -0.08)), office.clock((-0.14, 1.86, -2.02), 1.55, 0.13))
        shot.add(climax.rain(t), office.teddy((0.78, 0.60, -1.46), -0.5))
        shot.lamps = [((0.55, 1.38, 0.05), 0.55, 0.55, False), ((0.0, 0.98, 0.20), 0.30, 0.40, False),
                      ((0.62, 1.62, -1.9), 0.55, 0.30, True)]
        shot.dark = 0.40
        return shot

    def shot_door(self, t, u, d) -> Shot:
        plate_at = self.heard("door", "పళ్ళెంలో", 0.58) - 0.20
        if u < plate_at:  # she has not told him she is coming
            k = ease(u / plate_at)
            shot = self.shot("doorway", NIGHT, mix((0.16, 1.40, 3.10), (0.04, 1.38, 1.30), k), mix((0.0, 1.16, -0.32), (0.0, 1.24, -0.32), k),
                             44, focus=(0.0, 1.3, -0.3), reach=2.6)
            heard = ease((u - self.heard("door", "నేను", 0.25) - 0.5) / 1.3)  # the phone comes down from her ear
            hand = mix(v3(*family.WOMAN_ARMS["phone"][1]), v3(0.055, 0.990, 0.215), heard)
            her = v3(0.0, 0.0, -0.36)
            shot.add(put(family.woman(t, "down", "phone", outfit="married", smile=0.12, sad=0.45 + 0.45 * heard,
                                      tears=0.25 + 0.75 * heard, closed=(u % 3.1) > 2.98, nod=0.03 + 0.04 * heard, right_at=hand), her))
            shot.add(wedding.phone(her + hand + v3(-0.010, 0.048, 0.014), -1.0 + 0.9 * heard, 0.20 * (1 - heard)))
            shot.add(climax.open_box(her + v3(-0.210, 0.545, 0.075), 0.0), climax.bag((0.44, 0.0, -0.04), -0.45))
            shot.add(climax.rain(t, -0.56, 0.56, 0.05, 2.20, -0.90, 80))
            shot.suns += [((0.40, 2.02, -0.55), 110, (60, 160, 255), 0.45), ((0.0, 1.36, -0.75), 330, (60, 130, 210), 0.20)]
            shot.lamps = [((0.0, 1.55, 0.45), 0.60, 0.55, False), ((0.40, 1.90, -0.45), 0.55, 0.45, False)]
            shot.dark = 0.30
            return shot
        v = u - plate_at  # the same full plate, gone cold
        k = ease(v / max(0.5, d - plate_at))
        shot = self.shot("flat", NIGHT, mix((0.18, 1.55, 0.72), (0.09, 1.34, 0.48), k), (0.02, 0.775, 0.030), 40,
                         focus=(0.02, 0.79, 0.05), reach=1.0)
        rest = seated(DAD).local((0.150, DESK + 0.040, -0.105))
        shot.grade = "cold"
        shot.add(self.at_desk(t, typing=False, left="lap", right="type", tired=1.0, sad=0.7, smile=0.2, nod=0.2, right_at=rest))
        phone_at = v3(-0.215, DESK + 0.008, 0.040)
        shot.add(climax.thali((0.015, DESK + 0.001, 0.045)))
        shot.add(wedding.phone(phone_at, 0.0).moved(cast.about(tuple(phone_at), rx(-math.pi / 2))))
        shot.suns.append((tuple(phone_at + v3(0, 0.02, 0)), 90, (220, 170, 110), 0.22))
        shot.lamps = [((0.05, 1.10, 0.12), 0.40, 0.60, False)]
        shot.dark = 0.42
        return shot

    def shot_seen(self, t, u, d) -> Shot:
        k = ease(u / d)
        turned = ease((u - 0.15) / 0.9)
        down = ease((u - 0.35) / 1.0)
        yaw = 0.34 * turned
        shot = self.shot("flat", NIGHT, mix((0.52, 1.30, 0.62), (0.34, 1.22, 0.34), k), (0.02, 1.11, -0.44), 36,
                         focus=(0.03, 1.12, -0.35), reach=1.0)
        hand = mix(v3(*family.ARMS["phone"][1]), v3(0.085, 0.985, 0.215), down)
        shot.add(self.at_desk(t, typing=False, left="lap", right="phone", yaw=yaw, right_at=hand, tired=1.0 - down,
                              mouth=self.mouth(t), smile=0.10 + 0.90 * ease((u - 1.3) / 1.0), sad=0.35, tears=ease((u - 0.7) / 1.0),
                              closed=1.15 < u < 1.35, turn=0.10 * turned, nod=0.04))
        where = seated(DAD, yaw).world(hand) + v3(0, 0.050, 0.004)
        shot.add(wedding.phone(where, -1.15 + yaw + 0.8 * down, 0.22 * (1 - down)))
        shot.add(climax.thali((0.015, DESK + 0.001, 0.045)), climax.rain(t))
        shot.suns.append(((0.62, 1.30, -0.80), 420, (60, 140, 220), 0.16 * turned))
        shot.lamps = [((0.62, 1.38, -0.05), 0.60, 0.40 + 0.40 * turned, False), ((0.0, 0.98, 0.20), 0.30, 0.30, False)]
        shot.dark = 0.32
        return shot

    def shot_feed(self, t, u, d) -> Shot:
        today = self.heard("feed", "ఈ రోజు", 0.55) - 0.25
        if u < today:
            return self.fed_then(t, u, today)
        return self.fed_now(t, u - today, d - today)

    def fed_then(self, t, u, d) -> Shot:
        """the old memory: she sits up on his desk, and he feeds her with his own hand"""
        k = ease(u / d)
        shot = self.shot("flat", WARM, mix((0.30, 1.42, 1.45), (0.24, 1.36, 1.14), k), (0.17, 1.10, -0.28), 42,
                         focus=(0.2, 1.1, -0.28), reach=1.6)
        shot.grade = "memory"
        her, her_yaw, his_yaw = v3(0.43, DESK, -0.10), -1.02, 0.80
        arrive = ease((u - 0.30) / 1.0)
        eaten = u > 1.40
        munch = 0.30 * abs(math.sin(u * 9)) if 1.40 < u < 2.7 else 0.0
        mouth = Placed(her, her_yaw, shift=(0.0, -0.296, -0.008)).head((0.0, 0.783, 0.112), 0.74, turn=0.30, nod=0.10)
        his = seated(DAD, his_yaw)
        elbow = v3(*family.ARMS["feed"][0]) * v3(-1, 1, 1)
        there, way = toward(elbow, his.local(mouth), 0.070)
        start = elbow + v3(0.10, -0.04, 0.17)
        back = ease((u - 1.50) / 0.8)
        wrist = mix(mix(start, there, arrive), start, back)
        shot.add(self.at_desk(t, typing=False, left="feed", right="lap", yaw=his_yaw, left_at=wrist, smile=1.0, sad=0.0,
                              turn=0.05, nod=-0.06, closed=(u % 2.9) > 2.75))
        if not eaten:
            shot.add(climax.morsel(his.world(wrist + way * 0.062) + v3(0, -0.012, 0)))
        shot.add(put(family.child(t, "lap", "lap", legs="sit", outfit="night", mouth=0.75 if 0.90 < u < 1.40 else munch, smile=1.0,
                                  nod=0.10, turn=0.30, closed=1.50 < u < 2.6), her, her_yaw))
        shot.add(climax.thali((0.10, DESK + 0.001, 0.100)))
        shot.lamps = [((0.45, 1.55, 0.25), 0.80, 0.55, False)]
        shot.dark = 0.12
        return shot

    def fed_now(self, t, v, d) -> Shot:
        """tonight: the same two places, the other way round"""
        k = ease(v / max(1.0, d))
        shot = self.shot("flat", WARM, mix((0.02, 1.40, 1.26), (-0.10, 1.29, 0.98), k), mix((-0.18, 1.08, -0.40), (-0.16, 1.09, -0.42), k),
                         43, focus=(-0.12, 1.12, -0.36), reach=1.5)
        her, her_yaw, his_yaw, lean = v3(-0.49, 0.0, -0.44), 1.12, -0.66, 0.34
        arrive = ease((v - 0.45) / 1.15)
        eaten = v > 1.75
        munch = 0.22 * abs(math.sin(v * 7.5)) if eaten and v < 3.4 else 0.0
        mouth = seated(DAD, his_yaw).head((0.0, 1.300, 0.176), 1.22, turn=-0.05, nod=0.02)
        hers = Placed(her, her_yaw, lean)
        elbow = v3(*family.WOMAN_ARMS["feed"][0]) * v3(-1, 1, 1)
        there, way = toward(elbow, hers.local(mouth), 0.070)
        start = elbow + v3(0.11, -0.07, 0.17)
        back = ease((v - 1.90) / 0.9)
        wrist = mix(mix(start, there, arrive), start, back)
        shot.add(put(family.woman(t, "feed", "low", outfit="married", lean=lean, left_at=wrist, smile=0.55, sad=0.45, tears=1.0,
                                  turn=-0.10, nod=0.02, tilt=-0.10, closed=(v % 3.3) > 3.15), her, her_yaw))
        if not eaten:
            shot.add(climax.morsel(hers.world(wrist + way * 0.062) + v3(0, -0.012, 0)))
        shot.add(self.at_desk(t, typing=False, left="lap", right="lap", yaw=his_yaw, tired=0.3,
                              mouth=0.80 if 1.25 < v < 1.75 else munch, smile=0.85 if eaten else 0.35, sad=0.45, tears=1.0,
                              closed=v > 1.85 and v < 3.6 or (v % 2.9) > 2.75, turn=-0.05, nod=0.02 + 0.05 * ease((v - 1.8) / 0.6)))
        shot.add(climax.thali((0.12, DESK + 0.001, 0.050)), climax.rain(t))
        shot.suns.append(((-0.20, 1.20, -0.90), 420, (50, 140, 220), 0.18))
        shot.lamps = [((0.15, 1.42, 0.15), 0.75, 0.55, False)]
        shot.dark = 0.20
        return shot

    def shot_full(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("flat", WARM, mix((-0.03, 1.20, 1.12), (-0.11, 1.12, 0.86), k), (-0.138, 0.995, -0.44), 41,
                         focus=(-0.08, 1.08, -0.36), reach=1.0)
        his_yaw, lay = -0.46, ease((u - 0.5) / 1.6)
        munch = 0.20 * abs(math.sin(u * 7.5)) if u < 1.0 else self.mouth(t)
        him = seated(DAD, his_yaw)
        her_yaw, lean = 0.95, 0.06
        kneel = Placed((0, 0, 0), her_yaw, 0.20 + lean, shift=(0.0, -0.300, -0.030))
        tilt, turn, chin = -0.30 * lay, -0.55, -0.30
        head = kneel.head((0.0, 1.355, 0.012), 1.18, turn=turn, nod=chin, tilt=tilt)
        place_at = mix((-0.300, 0.990, -0.410), (-0.168, 0.955, -0.385), lay)
        her = v3(*place_at) - head  # her head where it should rest; her knees are out of sight
        hand = Placed(her, her_yaw, 0.20 + lean, shift=(0.0, -0.300, -0.030)).local(him.world((-0.07, 1.040, 0.135)))
        shot.add(self.at_desk(t, typing=False, left="lap", right="lap", yaw=his_yaw, tired=0.2, mouth=munch, smile=1.0, sad=0.35,
                              tears=1.0, tilt=0.11 * lay, turn=-0.16 * ease((u - 0.6) / 0.8), nod=0.03,
                              closed=u < 0.9 or (u % 3.0) > 2.82))
        shot.add(put(family.woman(t, "hug", "lap", legs="kneel", outfit="married", lean=lean, left_at=hand, smile=0.85, sad=0.35,
                                  tears=1.0, turn=turn, nod=chin, tilt=tilt, closed=lay > 0.55), her))
        shot.suns.append(((-0.10, 1.20, -0.90), 430, (50, 140, 220), 0.20))
        shot.lamps = [((0.20, 1.40, 0.10), 0.75, 0.55, False)]
        shot.dark = 0.18
        return shot

    # ------------------------------------------------ the ending: he is gone
    def span(self, name: str) -> float:
        k = self.SHOTS.index(name)
        return self.cuts[k + 1] - self.cuts[k]

    def held(self, name: str) -> Shot:
        """the last picture of an earlier scene, standing still"""
        k = self.SHOTS.index(name)
        d = self.span(name)
        return getattr(self, "shot_" + name)(self.cuts[k + 1] - 0.05, d - 0.05, d)

    @staticmethod
    def through(shot: Shot, before: Shot, share: float) -> Shot:
        """`shot` coming up through the picture before it"""
        if share < 0.999:
            shot.under = (before, share)
        return shot

    def shot_meal(self, t, u, d) -> Shot:
        golden = self.held("full")  # their last meal together turns into a memory
        golden.grade = "memory"
        golden = self.through(golden, self.held("full"), ease(u / 1.2))
        gone = self.heard("meal", "చివరి", 0.65) - 0.9
        if u <= gone:
            return golden
        k = ease((u - gone) / max(1.0, d - gone))
        shot = self.shot("flat", NIGHT, mix((-0.56, 1.54, 1.60), (-0.42, 1.44, 1.32), k), (0.26, 0.74, -0.22), 44,
                         focus=(0.3, 0.9, -0.2), reach=1.6)
        her, yaw, lean = v3(0.66, 0.0, -0.28), -1.05, 0.20
        sits = Placed(her, yaw, lean, shift=(0.0, -0.240, -0.040))
        shot.add(put(family.woman(t, "lap", "lap", legs="step", outfit="plain", lean=lean, smile=0.0, sad=1.0, tears=1.0, nod=0.30,
                                  tilt=0.07, turn=0.16, closed=(u % 3.2) > 2.85, right_at=sits.local((0.355, DESK + 0.035, 0.055)),
                                  right_elbow=sits.local((0.525, DESK + 0.030, -0.030))), her, yaw))
        shot.add(climax.stool(tuple(her)), climax.thali((0.05, DESK + 0.001, 0.055)), office.spectacles((0.25, DESK + 0.012, 0.22), -0.45))
        shot.add(climax.rain(t))
        shot.lamps = [((0.14, 1.32, 0.22), 0.55, 0.60, False), ((0.62, 1.62, -1.9), 0.55, 0.30, True)]
        shot.dark = 0.40
        return self.through(shot, golden, ease((u - gone) / 1.6))

    def shot_bed(self, t, u, d) -> Shot:
        k = ease(u / d)
        sure = self.heard("bed", "రేపే", 0.35) - 0.15
        dont = self.heard("bed", "నువ్వు", 0.72) - 0.35  # "you... don't cry": his hand finds her cheek
        lift = ease((u - dont) / 1.1)
        shot = self.shot("ward", WARD, mix((0.70, 1.58, 0.84), (0.56, 1.46, 0.36), k), mix((0.30, 0.98, -1.06), (0.30, 1.00, -1.08), k),
                         44, focus=(0.22, 1.0, -1.05), reach=1.7)
        him_at, her_at, her_yaw, lean = v3(0.0, 0.52, -0.835), v3(0.72, 0.0, -1.14), -1.15, 0.45
        him = Placed(him_at, 0.0, -0.80, pivot=0.72, shift=(0.0, -0.560, -0.015))
        hers = Placed(her_at, her_yaw, lean, shift=(0.0, -0.240, -0.040))
        her_turn, her_nod = 0.22, 0.06 - 0.04 * lift
        cheek = hers.head((0.062, 1.285, 0.128), 1.18, turn=her_turn, nod=her_nod)
        elbow = mix(v3(0.305, 0.800, -0.985), v3(0.390, 0.880, -1.010), lift)
        reach = toward(elbow, cheek, 0.050)[0]
        wrist = mix(v3(0.250, 0.800, -0.790), reach, lift)
        away = self.heard("bed", "నువ్వు", 0.72) + 2.0  # and his eyes close
        shot.add(put(family.nanna(t, "down", "down", legs="sit", lean=-0.80, old=True, outfit="gown", slippers=None, glasses=False,
                                  tired=1.0, mouth=self.mouth(t), smile=0.45 + 0.45 * ease((u - sure) / 0.8), sad=0.20,
                                  tears=0.8 * ease((u - dont) / 1.4), turn=0.20 + 0.22 * ease((u - 0.4) / 1.2), tilt=-0.05, nod=0.08,
                                  closed=u < 0.55 or (u % 2.9) > 2.62 or u > min(away, d - 0.75),
                                  left_at=him.local((-0.250, 0.800, -0.790)), left_elbow=him.local((-0.305, 0.800, -0.985)),
                                  right_at=him.local(wrist), right_elbow=him.local(elbow)), him_at))
        near = mix(v3(0.292, 0.822, -0.765), wrist + v3(0.055, -0.035, 0.055), lift)  # both her hands round his
        far = mix(v3(0.285, 0.820, -0.842), wrist + v3(0.060, -0.040, -0.020), lift)
        shot.add(put(family.woman(t, "lap", "lap", legs="step", outfit="married", lean=lean, smile=0.12, sad=0.9, tears=1.0,
                                  turn=her_turn, nod=her_nod, tilt=-0.16 * lift, closed=(u % 3.1) > 2.9 or u > d - 1.2,
                                  left_at=hers.local(far), right_at=hers.local(near),
                                  left_elbow=hers.local(mix(v3(0.500, 0.790, -1.000), v3(0.500, 0.830, -1.010), lift)),
                                  right_elbow=hers.local(mix(v3(0.505, 0.790, -0.800), v3(0.490, 0.830, -0.850), lift))), her_at, her_yaw))
        fading = ease((u - dont - 0.8) / max(0.8, d - dont - 1.2))
        shot.add(climax.heartbeat(t * 0.9, 1.0 - 0.88 * fading))
        shot.lamps = [((0.18, 1.42, -0.70), 0.70, 0.55, False), ((0.52, 1.50, -1.70), 0.36, 0.40, True)]
        shot.dark = 0.30 + 0.10 * fading
        return shot

    def memorial(self, t, eye, target) -> Shot:
        """his photograph, the flowers round it, and the lamp that stays lit"""
        shot = self.shot("memorial", LAMPLIT, eye, target, 46, focus=(0.0, 1.02, -0.55), reach=1.2)
        fire, at = climax.flame(t)
        shot.add(fire)
        flick = 0.05 * math.sin(t * 13.0) + 0.04 * math.sin(t * 7.3 + 1.1)
        shot.suns.append((tuple(at + v3(0, 0, 0.03)), 170, (50, 140, 245), 0.50 + flick))
        shot.lamps = [((float(at[0]), 1.00, -0.24), 0.46, 0.65 + flick, False), ((0.0, 1.34, -0.46), 0.52, 0.45, False)]
        shot.dark = 0.36
        shot.smoke = [(0.272, 0.958, -0.366), (0.330, 0.958, -0.366)]
        return shot

    def shot_gone(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.memorial(t, mix((0.0, 1.26, 1.45), (0.0, 1.25, 1.20), k), (0.0, 0.84, -0.62))
        return self.through(shot, self.held("bed"), ease((u - 0.10) / 1.6))

    def shot_final(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.memorial(t, mix((0.0, 1.25, 1.20), (0.0, 1.24, 1.00), k), mix((0.0, 0.84, -0.62), (0.0, 0.88, -0.62), k))
        shot.add(climax.falling(u))
        return shot

    def his_phone(self, t, u, d) -> Shot:
        """on the desk, by the empty chair: it rings and rings"""
        k = ease(u / max(0.8, d))
        shot = self.shot("flat", NIGHT, mix((0.24, 1.54, 0.78), (0.18, 1.40, 0.56), k), (0.02, 0.73, 0.02), 40,
                         focus=(0.03, 0.76, 0.06), reach=1.0)
        ringing = (u % 1.25) < 0.72
        shake = 0.0042 * math.sin(t * 72) if ringing else 0.0
        at = v3(0.03 + shake, DESK + 0.009, 0.075)
        phone = wedding.phone(at, 0.0, 0.22 + shake * 6)
        turn = rz(0.22 + shake * 6)
        for dx, colour in ((-0.012, rgb(40, 190, 90)), (0.012, rgb(232, 66, 60))):
            phone.add(ball(at + turn @ v3(dx, -0.028, 0.010), (0.0075, 0.0075, 0.002)), colour, 1)
        phone.add(ball(at + turn @ v3(0, 0.016, 0.010), (0.013, 0.013, 0.002)), rgb(250, 170, 190), 1)
        shot.add(phone.moved(cast.about(tuple(at), rx(-math.pi / 2))))
        shot.add(office.spectacles((-0.13, DESK + 0.012, 0.02), 0.5), office.mug((0.20, DESK, -0.11)))
        shot.suns.append((tuple(at + v3(0, 0.02, 0)), 190, (240, 190, 130), 0.34 if ringing else 0.22))
        if u > 0.25:
            shot.stamps.append((self.her_note, 540, 560 + (5 * math.sin(t * 40) if ringing else 0), pop(u - 0.25), 1.0))
        shot.lamps = [((0.03, 0.95, 0.12), 0.34, 0.75, True), ((0.0, 1.10, -0.45), 0.50, 0.28, False)]
        shot.dark = 0.52
        return shot

    def shot_phone(self, t, u, d) -> Shot:
        rings = self.heard("phone", "నీ నంబర్", 0.25) + 1.1  # her call goes through: his desk
        asks = self.heard("phone", "తిన్నావా", 0.72) - 0.20  # back to her, for the question nobody answers
        if rings <= u < asks:
            return self.his_phone(t, u - rings, asks - rings)
        close = u >= asks
        k = ease((u - asks) / max(0.8, d - asks)) if close else ease(u / rings)
        eye = mix((0.42, 1.24, 0.60), (0.36, 1.20, 0.44), k) if close else mix((0.55, 1.46, 1.50), (0.40, 1.36, 1.10), k)
        shot = self.shot("herhome", NIGHT, eye, (0.06, 1.07, -0.44) if close else (0.05, 1.03, -0.45), 35,
                         focus=(0.06, 1.1, -0.45), reach=1.8)
        her, yaw = v3(0.05, 0, -0.45), -0.08
        shot.add(put(family.woman(t, "lap", "phone", legs="step", outfit="plain", smile=0.0, sad=1.0, tears=1.0, mouth=self.mouth(t),
                                  closed=(u % 2.7) > 2.4 or (close and u > d - 0.7), turn=0.16, tilt=-0.11, nod=0.14), her, yaw))
        shot.add(wedding.phone(her + ry(yaw) @ v3(0.163, 1.040, 0.048), -1.15, 0.22))
        shot.add(climax.rain(t, -1.02, -0.22, 1.17, 2.02))
        shot.grade = "cold"
        if not close and u > 0.6:
            shot.stamps.append((self.ring_note, 540, 430 + 6 * math.sin(t * 2.4), pop(u - 0.6), 1.0))
        shot.lamps = [((1.16, 1.45, -1.5), 0.7, 0.45, False), ((0.24, 1.22, -0.1), 0.45, 0.45, False)]
        shot.dark = 0.34
        return shot

    def on_her_knees(self, t, u, lifted: float, mouth: float) -> list[Soup]:
        """her on the floor by his desk, holding the teddy he used to hold; lifted 0 bowed to 1 asking"""
        sob = max(0.0, math.sin(t * 2.3)) ** 3 * math.sin(t * 19.0)
        at, yaw, lean = v3(0.24, 0.0, 0.62), -0.12, 0.10 - 0.08 * lifted + 0.030 * sob
        body = Placed(at, yaw, 0.20 + lean, shift=(0.0, -0.300, -0.030))
        her = put(family.woman(t, "hug", "hug", legs="kneel", outfit="plain", lean=lean, smile=0.0, sad=1.0, tears=1.0,
                               nod=mix(0.34, -0.08, lifted) + 0.02 * sob, tilt=0.10 - 0.05 * lifted + 0.020 * sob, turn=0.06,
                               mouth=mouth, closed=lifted < 0.35 or (u % 2.2) > 1.95,
                               left_at=(-0.055, 0.905, 0.232), right_at=(0.055, 0.885, 0.240), left_elbow=(-0.205, 0.860, 0.100),
                               right_elbow=(0.205, 0.860, 0.100)), at, yaw)
        return [her, office.teddy(tuple(body.world((0.0, 0.820, 0.200))), yaw)]

    def shot_cry(self, t, u, d) -> Shot:
        k = ease(u / d)
        asks = self.heard("cry", "ఎవరికి", 0.55) - 0.35
        shot = self.shot("flat", NIGHT, mix((0.44, 1.14, 2.20), (0.36, 1.09, 1.82), k), (0.23, 0.86, 0.66), 40,
                         focus=(0.24, 0.9, 0.7), reach=1.4)
        shot.add(*self.on_her_knees(t, u, ease((u - asks) / 0.8), self.mouth(t)))
        shot.add(climax.rain(t))
        shot.lamps = [((0.05, 1.45, 1.15), 0.55, 0.60, False), ((0.62, 1.62, -1.9), 0.55, 0.40, True)]
        shot.dark = 0.44
        return shot

    def shot_want(self, t, u, d) -> Shot:
        once = self.heard("want", "ఒక్కసారి", 0.35) - 0.30
        over = self.ends[self.SHOTS.index("want")] - self.cuts[self.SHOTS.index("want")] + 0.30  # her words are done
        if u < once + 1.3:
            k = ease(u / (once + 1.3))
            near = self.shot("flat", NIGHT, mix((0.40, 1.12, 1.82), (0.33, 1.10, 1.56), k), (0.232, 0.975, 0.70), 36,
                             focus=(0.24, 1.0, 0.72), reach=1.0)
            near.add(*self.on_her_knees(t, u + 1.0, 1.0, self.mouth(t)))
            near.add(climax.rain(t))
            near.lamps = [((0.05, 1.40, 1.10), 0.50, 0.62, False), ((0.62, 1.62, -1.9), 0.55, 0.40, True)]
            near.dark = 0.44
            if u <= once:
                return near
            return self.through(self.fed_then(t, u - once, over - once + 1.4), near, ease((u - once) / 1.3))
        golden = self.fed_then(t, u - once, over - once + 1.4)  # his hand, her mouthful: the one time she asks for
        if u <= over:
            return golden
        k = ease((u - over) / max(1.0, d - over))
        shot = self.memorial(t, mix((0.0, 1.26, 1.36), (0.0, 1.25, 1.08), k), (0.0, 0.85, -0.62))
        shot.add(climax.falling(u - over))
        return self.through(shot, golden, ease((u - over) / 1.6))

    # ------------------------------------------------ one frame
    def picture(self, shot: Shot, t: float) -> np.ndarray:
        """a shot drawn and lit, mixed over the one before it while it dissolves in"""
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
        if shot.grade == "cold":
            image = cv2.LUT(image, self.cold)
        if shot.grade == "memory":  # an old, warm memory: softer and golden
            soft = cv2.resize(cv2.GaussianBlur(cv2.resize(image, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 6), (W, H))
            cv2.addWeighted(image, 0.82, soft, 0.26, 0, dst=image)
            image = cv2.LUT(image, self.memory)
        cv2.multiply(image, self.vignette, dst=image, scale=1 / 128)
        if shot.pain:
            pain_marks(image, vp, shot.pain[0], t, shot.pain[1])
        for i, point in enumerate(shot.smoke):
            smoke(image, vp, point, t, i)
        for sprite, cx, cy, scale, alpha in shot.stamps:
            stamp(image, sprite, cx, cy, scale, alpha)
        if shot.under is not None:
            before, share = shot.under
            image = cv2.addWeighted(image, share, self.picture(before, t), 1 - share, 0)
        return image

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.SHOTS)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        image = self.picture(getattr(self, "shot_" + self.SHOTS[k])(t, u, d), t)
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
def typing_clicks(track: np.ndarray, rate: int, a: float, b: float, level: float, seed: int) -> None:
    rng = np.random.default_rng(seed)
    m = int(0.022 * rate)
    s = np.arange(m) / rate
    click = (noise_band(m, rate, 3200, 1500, 31) * np.exp(-s * 330)).astype(np.float32)
    at = a + 0.05
    while at < b - 0.05:
        add(track, rate, at, click, level * float(rng.uniform(0.6, 1.0)))
        at += float(rng.uniform(0.07, 0.20))


def room(x: np.ndarray, rate: int, seed: int, seconds: float = 0.55) -> np.ndarray:
    """a small room's echo of a sound, a different one for each ear"""
    n = int(seconds * rate)
    tail = np.random.default_rng(seed).normal(0, 1, n).astype(np.float32) * np.exp(-np.arange(n) / rate * 9.0).astype(np.float32)
    tail[: int(0.018 * rate)] = 0  # the first echo comes back a moment later
    tail = np.convolve(tail, np.ones(6, np.float32) / 6, "same")
    tail /= float(np.sqrt(np.sum(tail**2)))
    return fftconvolve(x, tail)[: len(x)].astype(np.float32)


def ducking(music: np.ndarray, voice: np.ndarray, rate: int, under: float = 10.0) -> np.ndarray:
    """the gain that keeps the score `under` decibels below the voice while it speaks, easing in just before
    the words and back up slowly after them"""
    hop = int(rate * 0.05)
    at = np.arange(0, len(voice), hop)
    size = np.diff(np.append(at, len(voice)))
    said = np.sqrt(np.add.reduceat(voice.astype(np.float64) ** 2, at) / size)
    played = np.sqrt(np.add.reduceat(music.mean(axis=1).astype(np.float64) ** 2, at) / size)
    allowed = np.maximum(said, 10 ** (-23 / 20)) * 10 ** (-under / 20)
    swell = np.minimum(1.0, 10 ** (-24.5 / 20) / (played + 1e-9))  # in a pause it may rise, not past the voice
    gain = np.where(said > 10 ** (-40 / 20), np.minimum(0.72, allowed / (played + 1e-9)), swell)
    gain = np.min([np.roll(gain, -k) for k in range(5)], axis=0)  # a quarter of a second early
    out, now = np.empty_like(gain), 1.0
    for i, g in enumerate(gain):
        now += (g - now) * (0.45 if g < now else 0.09)
        out[i] = now
    return np.interp(np.arange(len(voice)) / hop, np.arange(len(out)) + 0.5, out).astype(np.float32)


def effects(film: NannaFilm, voice: np.ndarray, rate: int) -> np.ndarray:
    """the sounds of the places: crickets, traffic, the office, keys, claps, anklets, the car, the phone, rain"""
    n = len(voice)
    track = np.zeros(n, np.float32)

    def cut(name: str) -> float:
        return film.cuts[film.SHOTS.index(name)]

    def end(name: str) -> float:
        return film.cuts[film.SHOTS.index(name) + 1]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    feet_at = at("wedding", "నా అడుగు", 0.70) - 0.12
    turn_at = at("alone", "ఆయన", 0.14) + 0.75
    home_at = at("alone", "నేను", 0.48) - 0.12
    speak_at = at("call", "నాన్నా", 0.68) - 0.12
    plate_at = at("door", "పళ్ళెంలో", 0.58) - 0.20
    alone_at = at("meal", "చివరి", 0.65) - 0.9  # she is at his place without him
    dont = at("bed", "నువ్వు", 0.72) - 0.35
    rings = at("phone", "నీ నంబర్", 0.25) + 1.1
    asks = at("phone", "తిన్నావా", 0.72) - 0.20
    rng = np.random.default_rng(3)
    t = np.arange(n) / rate

    nights = sum(window(n, rate, a, b) for a, b in ((0.0, end("hook")), (cut("calls"), cut("function")),
                                                    (cut("health"), cut("degree")), (home_at, cut("call")),
                                                    (cut("answer"), cut("door")), (cut("seen"), cut("meal")),
                                                    (alone_at, cut("bed"))))  # crickets far off
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-56 / 20)).astype(np.float32)

    road = window(n, rate, cut("morning"), cut("office"), 0.25)  # traffic
    track += (noise_band(n, rate, 140, 120, 5) * road * 10 ** (-34 / 20)).astype(np.float32)
    track += (noise_band(n, rate, 900, 700, 6) * road * 10 ** (-48 / 20)).astype(np.float32)
    horn = tone(rate, 0.22, [(415.0, 1.0), (522.0, 0.9), (830.0, 0.35), (1044.0, 0.3)], 2.0, 0.01)
    for start in (0.45, 1.55, 2.35):
        for again in (0.0, 0.26):
            add(track, rate, cut("morning") + start + again, horn, 0.028)

    work = window(n, rate, cut("office"), cut("calls"), 0.3)  # the office hum
    track += (noise_band(n, rate, 420, 320, 9) * work * 10 ** (-48 / 20)).astype(np.float32)
    ding = tone(rate, 0.7, [(1318.5, 1.0), (1976.0, 0.5)], 7.0, 0.003)
    for i in range(len(NOTIFICATIONS)):
        add(track, rate, cut("office") + 0.10 + 0.28 * i, ding, 0.034)
    tick = tone(rate, 0.09, [(2400.0, 1.0), (3700.0, 0.5)], 60, 0.001)
    for i in range(int((cut("pain") - cut("office")) / 0.5)):
        add(track, rate, cut("office") + 0.25 + 0.5 * i, tick, 0.015)

    back = at("pain", "నడుము", 0.36) - 0.12
    again = at("pain", "అయినా", 0.60) + 0.30
    desk_at = at("truth", "ఎర్రబడ్డ", 0.55) - 0.02
    close_at = at("turn", "లాప్‌టాప్", 0.45) - 0.35
    for a, b, level, seed in ((0.0, 2.0, 0.026, 1), (2.95, cut("morning"), 0.026, 2), (cut("office"), cut("pain"), 0.036, 3),
                              (again, cut("calls"), 0.036, 4), (cut("calls"), cut("ask"), 0.022, 5),
                              (desk_at + 1.1, cut("lunch"), 0.026, 6), (cut("rare") + 2.6, cut("degree"), 0.016, 7),
                              (cut("turn"), close_at, 0.022, 8)):
        typing_clicks(track, rate, a, b, level, seed)
    add(track, rate, back, tone(rate, 0.9, [(98.0, 1.0), (147.0, 0.5)], 4.0, 0.02), 0.075)  # the ache

    for i, f in enumerate((880.0, 1318.5)):  # the call connects
        add(track, rate, cut("calls") + 0.12 + 0.14 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.040)

    run = at("function", "అయినా", 0.45) - 0.15  # running feet, then clapping as she dances
    joy = end("function") - 1.55
    step = (noise_band(int(0.06 * rate), rate, 180, 160, 12) * np.exp(-np.arange(int(0.06 * rate)) / rate * 70)).astype(np.float32)
    at_ = run + 0.05
    while at_ < joy - 0.05:
        add(track, rate, at_, step, 0.070)
        at_ += 0.30
    burst = noise_band(int(0.05 * rate), rate, 1500, 900, 9) * np.exp(-np.arange(int(0.05 * rate)) / rate * 120).astype(np.float32)
    claps = np.zeros(n, np.float32)
    for when in rng.uniform(joy + 0.15, end("function") - 0.2, 60):
        add(claps, rate, float(when), burst, float(rng.uniform(0.018, 0.040)))
    for when in rng.uniform(cut("degree") + 0.5, end("degree") - 0.3, int((end("degree") - cut("degree")) * 40)):
        add(claps, rate, float(when), burst, float(rng.uniform(0.016, 0.044)))
    clap_at = film.heard("degree", "అందరూ", 0.46)
    hands = window(n, rate, joy, end("function") - 0.1, 0.2) + window(n, rate, cut("degree") + 0.5, end("degree") - 0.3, 0.5)
    louder = 0.45 + 0.55 * np.maximum(window(n, rate, cut("degree") + clap_at - 0.2, cut("degree") + clap_at + 2.2, 0.4),
                                      window(n, rate, joy, end("function"), 0.2))
    track += claps * hands * louder

    chime = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.4)], 2.8, 0.004) for f in (783.99, 1046.5, 1318.5, 1568.0)}
    add(track, rate, 0.05, chime[783.99], 0.045)
    add(track, rate, at("lunch", "కానీ", 0.62) - 0.05, chime[1568.0], 0.022)  # the chocolate
    items = at("health", "నా", 0.34) - 0.15
    for i, f in enumerate((783.99, 1046.5, 1318.5, 1568.0)):  # one burden after another
        add(track, rate, items + 0.36 * i, chime[f], 0.024)
    shut = (noise_band(int(0.09 * rate), rate, 500, 450, 14) * np.exp(-np.arange(int(0.09 * rate)) / rate * 60)).astype(np.float32)
    add(track, rate, close_at + 0.86, shut, 0.15)  # the lid comes down
    add(track, rate, cut("lunch") + 0.55, shut, 0.05)  # and the lunch box lid comes off
    for i, f in enumerate((1046.5, 1318.5, 1568.0)):  # rice and blessings
        add(track, rate, cut("wedding") + 0.55 + 0.13 * i, chime[f], 0.014)
    jingle = sum(tone(rate, 0.16, [(f, 1.0), (f * 1.51, 0.5)], 24, 0.001) for f in (2960.0, 3520.0, 4180.0)) / 3
    for when in (feet_at + 0.30, feet_at + 0.52, feet_at + 1.20):  # her anklets, as she tries to go and cannot
        add(track, rate, when, jingle.astype(np.float32), 0.036)
    engine = (noise_band(n, rate, 90, 70, 15) * window(n, rate, cut("alone"), turn_at, 0.25)).astype(np.float32)  # the car leaves
    track += engine * np.clip((turn_at - t) / max(0.5, turn_at - cut("alone")), 0, 1).astype(np.float32) * 10 ** (-33 / 20)
    pulse = np.arange(int(0.40 * rate)) / rate
    ring = (np.sin(2 * np.pi * 400 * pulse) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * pulse))
            * np.clip(pulse / 0.02, 0, 1) * np.clip((0.40 - pulse) / 0.02, 0, 1)).astype(np.float32)
    for when in (cut("call") + 0.20, cut("call") + 0.80):  # it rings at her father's end
        add(track, rate, when, ring, 0.024)
    for i, f in enumerate((880.0, 1318.5)):  # and he picks up
        add(track, rate, speak_at - 0.50 + 0.12 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.026)

    wet = window(n, rate, cut("answer"), end("door"), 0.6) * 1.0 + window(n, rate, cut("seen"), end("seen"), 0.4) * 0.6
    wet += window(n, rate, home_at, cut("call"), 0.8) * 0.5 + window(n, rate, cut("feed") + 2.0, cut("meal"), 0.8) * 0.35
    wet += window(n, rate, alone_at, cut("bed"), 0.8) * 0.45 + window(n, rate, cut("phone"), rings, 0.4) * 0.6
    wet += window(n, rate, asks, end("phone"), 0.4) * 0.6 + window(n, rate, cut("cry"), at("want", "ఒక్కసారి", 0.35), 0.8) * 0.7
    patter = noise_band(n, rate, 2600, 2200, 71) * (0.75 + 0.25 * noise_band(n, rate, 6, 5, 72))
    track += (patter * wet * 10 ** (-47 / 20)).astype(np.float32)  # rain
    clock = tone(rate, 0.07, [(1700.0, 1.0), (2900.0, 0.6)], 75, 0.001)
    when = cut("answer") + 0.4
    while when < end("answer") - 0.2:  # the clock, while the plate waits
        add(track, rate, when, clock, 0.030)
        when += 1.0
    thud = tone(rate, 0.30, [(58.0, 1.0), (87.0, 0.5)], 14, 0.008)
    when, gap = plate_at - 0.15, 0.95
    while when < end("door") - 0.25:  # her heart, as she sees it
        add(track, rate, when, thud, 0.16)
        add(track, rate, when + 0.24, thud, 0.11)
        when += gap
    clink = tone(rate, 0.5, [(2093.0, 1.0), (3140.0, 0.6), (4700.0, 0.3)], 11, 0.001)
    for when in (at("feed", "ఈ రోజు", 0.55) - 0.05, cut("feed") + 0.15):
        add(track, rate, when, clink, 0.022)

    # his last meal: the clock, each tick slower
    when, gap = alone_at + 0.3, 1.0
    while when < end("meal") - 0.2:
        add(track, rate, when, clock, 0.026)
        when, gap = when + gap, gap * 1.22
    # the hospital: a hum, and the beat on the screen growing faint (never a long tone)
    ward = window(n, rate, cut("bed"), end("bed"), 0.8)
    track += (noise_band(n, rate, 300, 220, 81) * ward * 10 ** (-52 / 20)).astype(np.float32)
    beep = tone(rate, 0.12, [(988.0, 1.0), (1976.0, 0.18)], 14, 0.004)
    when = cut("bed") + 0.35
    while when < end("bed") - 0.5:
        weak = ease((when - dont - 0.8) / max(0.8, end("bed") - dont - 1.2))
        add(track, rate, when, beep, 0.030 * (1 - 0.85 * weak))
        when += 1 / 0.9
    bell = tone(rate, 3.4, [(233.0, 1.0), (466.5, 0.55), (587.0, 0.30), (932.0, 0.16), (1318.0, 0.08)], 1.1, 0.006)
    add(track, rate, cut("gone") + 1.0, bell, 0.060)  # one stroke of a temple bell
    # every night: it rings for her, and on his empty desk it buzzes and buzzes
    for when in (cut("phone") + 0.45, cut("phone") + 1.05, cut("phone") + 2.95, cut("phone") + 3.55, asks + 0.35, asks + 0.95):
        add(track, rate, when, ring, 0.020)
    hum = np.arange(int(0.72 * rate)) / rate
    buzz = (np.sign(np.sin(2 * np.pi * 155 * hum)) * 0.35 + np.sin(2 * np.pi * 310 * hum) * 0.3)
    buzz = (buzz * np.clip(hum / 0.03, 0, 1) * np.clip((0.72 - hum) / 0.05, 0, 1)).astype(np.float32)
    tune = [tone(rate, 0.30, [(f, 1.0), (f * 2, 0.25)], 8.0, 0.004) for f in (1318.5, 1568.0, 1975.5)]
    start = rings
    while start < asks - 0.3:
        add(track, rate, start, buzz, 0.060)
        for i, note in enumerate(tune):
            add(track, rate, start + 0.16 * i, note, 0.022)
        start += 1.25
    drop = tone(rate, 0.22, [(425.0, 1.0)], 3.0, 0.004)
    for i in range(3):  # nobody answered
        add(track, rate, end("phone") - 1.15 + 0.34 * i, drop, 0.020)
    sure = at("final", "తప్పు", 0.62) - 0.05
    for i, f in enumerate((783.99, 1046.5, 1318.5)):  # and the last word lands
        add(track, rate, sure + 0.10 * i, chime[f], 0.030)
    return track


def soundtrack(film: NannaFilm) -> tuple[np.ndarray, int]:
    """the voice in a small room, the score ducking under it, and the sounds of the places: stereo at 48 kHz"""
    rate = nanna_music.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def at(name: str, word: str | None = None, part: float = 0.5):
        k = film.SHOTS.index(name)
        if word is None:
            return film.cuts[k], film.cuts[k + 1]
        if word == "$end":
            return film.ends[k]
        return film.cuts[k] + film.heard(k, word, part)

    music = nanna_music.score(at, n / rate)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music *= 10 ** (-25.5 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    music *= ducking(music, voice, rate)[:, None]
    both = voice + 0.75 * effects(film, voice, rate)
    track = music + np.stack([both + 0.13 * room(voice, rate, 41), both + 0.13 * room(voice, rate, 42)], axis=1)
    edge = int(0.6 * rate)  # the last chord dies away
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    return track.astype(np.float32), rate


def write_wav(path: Path, data: np.ndarray, rate: int) -> None:
    with wave.open(str(path), "wb") as f:
        f.setnchannels(data.shape[1])
        f.setsampwidth(2)
        f.setframerate(rate)
        f.writeframes((np.clip(data, -0.98, 0.98) * 32767).astype(np.int16).tobytes())


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-31) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate, cuts, starts, ends = voice_track(args.voices)
    film = NannaFilm(voice, rate, cuts, starts, ends, args.ss)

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
    write_wav(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
