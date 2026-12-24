"""Nanna and the one lie he told every day, as a 3D cartoon told by his daughter: fourteen short scenes
cut to the narration. A sample for the owner to judge: nothing here posts anything.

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

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone, write_wav
from channels.stories.toon import cast, family, homes
from channels.stories.toon.engine import F32, Renderer, Soup, ball, box, camera, project, rgb, torus, unit, v3
from channels.stories.toon.film import FPS, H, W, Film, Shot, clamp, ease, encode, lettering, mix, put
from channels.stories.toon.squirrel_film import levelled, phrase_captions, stretched

STORY = Path(__file__).parents[1] / "nanna.json"
SAY_Y = 1330
WHITE, YELLOW = (255, 255, 255, 255), (255, 214, 46, 255)
SPEAKER = {"ask": (255, 176, 214, 255), "ate": (156, 232, 255, 255), "why": (156, 232, 255, 255)}
KEY_WORDS = ("అబద్ధం", "తిన్నానులే", "చెప్పులు", "చెప్పుల్లో", "బూట్లు", "చదువు", "డిగ్రీ", "వంతు", "ప్రేమ", "కళ్ళు")
SLOWEST, PACE = 0.86, 12.0  # quick lines are slowed towards this many characters a second (for children)

# ---------------------------------------------------------------- light
DAWN = {"top": rgb(122, 140, 206), "low": rgb(255, 198, 144), "fog": rgb(244, 196, 168), "fog_start": 9.0, "fog_scale": 34.0,
        "fog_most": 0.78, "sun": v3(0.66, 0.46, 0.28), "sky_light": v3(0.62, 0.60, 0.74), "ground_light": v3(0.56, 0.46, 0.40),
        "to_sun": unit(v3(0.30, 0.50, 0.81))}
NOON = {"top": rgb(108, 178, 236), "low": rgb(250, 238, 204), "fog": rgb(246, 232, 200), "fog_start": 10.0, "fog_scale": 46.0,
        "fog_most": 0.62, "sun": v3(0.62, 0.55, 0.40), "sky_light": v3(0.62, 0.65, 0.72), "ground_light": v3(0.60, 0.50, 0.42),
        "to_sun": unit(v3(-0.30, 0.78, 0.55))}
RAIN = {"top": rgb(84, 100, 128), "low": rgb(150, 166, 184), "fog": rgb(140, 156, 176), "fog_start": 4.5, "fog_scale": 20.0,
        "fog_most": 0.78, "sun": v3(0.20, 0.22, 0.26), "sky_light": v3(0.58, 0.64, 0.78), "ground_light": v3(0.42, 0.42, 0.46),
        "to_sun": unit(v3(-0.20, 0.82, 0.53))}
NIGHT = {"top": rgb(14, 22, 56), "low": rgb(44, 58, 106), "fog": rgb(36, 48, 92), "fog_start": 8.0, "fog_scale": 30.0,
         "fog_most": 0.70, "sun": v3(0.22, 0.28, 0.46), "sky_light": v3(0.40, 0.46, 0.68), "ground_light": v3(0.30, 0.28, 0.38),
         "to_sun": unit(v3(0.45, 0.62, 0.64))}
ROOM = {"sun": v3(0.24, 0.20, 0.18), "sky_light": v3(0.50, 0.52, 0.66), "ground_light": v3(0.40, 0.34, 0.36),
        "to_sun": unit(v3(0.20, 0.72, 0.66)), "fog_most": 0.0}
SUNSET = {"top": rgb(126, 110, 184), "low": rgb(255, 180, 108), "fog": rgb(248, 170, 124), "fog_start": 10.0, "fog_scale": 36.0,
          "fog_most": 0.76, "sun": v3(0.58, 0.45, 0.30), "sky_light": v3(0.64, 0.58, 0.68), "ground_light": v3(0.54, 0.43, 0.38),
          "to_sun": unit(v3(0.42, 0.46, 0.78))}
HALL = {"sun": v3(0.44, 0.40, 0.32), "sky_light": v3(0.70, 0.66, 0.66), "ground_light": v3(0.56, 0.48, 0.42),
        "to_sun": unit(v3(-0.30, 0.70, 0.65)), "fog_most": 0.0}


# ---------------------------------------------------------------- the voices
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


def voice_track(folder: Path, scenes: list[dict]) -> tuple[np.ndarray, int, list[float]]:
    """each character's clip cut into its scenes, then all of them in story order"""
    pieces: dict[str, np.ndarray] = {}
    rate = 0
    for voice in dict.fromkeys(s["voice"] for s in scenes):
        clip, rate = narration.read(str(folder / f"{voice.lower()}.wav"))
        mine = [s for s in scenes if s["voice"] == voice]
        for scene, (a, b) in zip(mine, scene_spans(clip, rate, [s["say"] for s in mine]), strict=True):
            piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)]
            pace = len(narration.words_only(scene["say"])) / (b - a)
            pieces[scene["key"]] = levelled(stretched(piece, rate, max(SLOWEST, min(1.0, PACE / pace))), rate)
    quiet = np.zeros(int(0.3 * rate), np.float32)
    joined, spans, at = [], [], 0.0
    for scene in scenes:
        piece = pieces[scene["key"]]
        joined += [quiet, piece, quiet]
        spans.append((at + 0.3, at + 0.3 + len(piece) / rate))
        at += 0.6 + len(piece) / rate
    voice, starts = narration.assemble(np.concatenate(joined), rate, spans, gap=0.40, lead=0.35, tail=2.4)
    return voice.astype(np.float32), rate, starts


# ---------------------------------------------------------------- things drawn over the 3D picture
def light_pool(image: np.ndarray, vp, fov: float, lamps: list, dark: float) -> None:
    """a warm lamp: brighter and yellower near it, a little darker far from it"""
    small = (H // 4, W // 4)
    gy, gx = np.mgrid[0: small[0], 0: small[1]].astype(F32) * 4
    glow = np.zeros(small, F32)
    for point, radius, strength in lamps:
        x, y, dist = project(vp, point)
        if dist <= 0:
            continue
        r = radius / math.tan(math.radians(fov) / 2) * H / 2 / dist
        glow += strength * np.exp(-(((gx - x) ** 2 + (gy - y) ** 2) / (r * r)))
    glow = np.clip(glow, 0, 1.2)
    base = 1.0 - dark * (1.0 - np.clip(glow, 0, 1))
    gain = np.stack([base + 0.10 * glow, base + 0.34 * glow, base + 0.58 * glow], -1)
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


# ---------------------------------------------------------------- weather and small things
def rain(t: float, z: float, shelter, count: int = 520) -> Soup:
    """falling streaks, none of them under the umbrella. shelter: (x, z, radius, height of its rim)"""
    rng = np.random.default_rng(17)
    at = rng.uniform((-2.4, 0.0, z - 3.0), (2.4, 3.4, z + 0.9), (count, 3)).astype(F32)
    speed, long = rng.uniform(4.2, 5.6, count), rng.uniform(0.09, 0.17, count)
    at[:, 1] = np.mod(at[:, 1] - speed * t, 3.4)
    sx, sz, radius, rim = shelter
    dry = (np.hypot(at[:, 0] - sx, at[:, 2] - sz) < radius + 0.02) & (at[:, 1] < rim + 0.05)
    at, long = at[~dry], long[~dry]
    slant = np.stack([0.10 * long, long, np.zeros_like(long)], -1).astype(F32)
    wide = np.array([0.0042, 0.0, 0.0], F32)
    pts = np.stack([at - wide, at + wide, at + slant + wide * 0.4, at + slant - wide * 0.4], 1).reshape(-1, 3).astype(F32)
    base = np.arange(len(at)) * 4
    faces = np.concatenate([np.stack([base, base + 1, base + 2], -1), np.stack([base, base + 2, base + 3], -1)])
    s = Soup()
    s.add((pts, None, faces), rgb(206, 220, 244), 1)
    rng = np.random.default_rng(23)
    for i in range(34):  # rings where the drops land
        x, dz, phase = rng.uniform(-1.8, 1.8), rng.uniform(-2.0, 0.9), rng.uniform(0, 1)
        if math.hypot(x - sx, z + dz - sz) < radius:
            continue
        age = (t * 1.7 + phase) % 1.0
        s.add(torus((x, 0.022, z + dz), 0.025 + 0.085 * age, 0.0055 * (1 - age) + 0.001, n=14, k=4), rgb(190, 206, 232), 1)
        del i
    return s


def sweat(t: float, head) -> Soup:
    s = Soup()
    head = np.asarray(head, F32)
    for i, (dx, phase) in enumerate(((-0.148, 0.0), (0.150, 0.45), (-0.112, 0.75), (0.098, 0.20))):
        k = (t * 0.8 + phase) % 1.0
        at = head + v3(dx + 0.012 * math.copysign(1, dx) * k, 0.070 - 0.14 * k, 0.105 - 0.02 * abs(dx))
        s.add(ball(at, (0.011, 0.017 * (1 - 0.3 * k), 0.009), detail=(8, 6)), family.TEAR, 1)
        del i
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


# ---------------------------------------------------------------- the film
class NannaFilm(Film):
    SHOTS = ("hook", "dawn", "sun", "rain", "ask", "ate", "truth", "shoes", "save", "degree", "gift", "why", "turn", "moral")

    def __init__(self, voice: np.ndarray, rate: int, starts: list[float], ss: float = 1.5):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        builders = {"home_night": lambda: homes.home_set(lit=True), "home_day": lambda: homes.home_set(lit=False),
                    "road": homes.road_set, "yard": homes.yard_set, "room": homes.room_set, "shop": homes.shop_set,
                    "stage": homes.stage_set, "hall": homes.hall_set}
        self.sets = {name: build().arrays() for name, build in builders.items()}
        self.current = None
        self.scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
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
                size = 112 if "తిన్నానులే" in text or "అబద్ధం" in text else 104 if key else 96
                self.words.append((s, min(e, b + 0.3), lettering(text, SAY_Y, size, colour)))
        last_s, _, last = self.words[-1]
        self.words[-1] = (last_s, self.length, last)  # the last words stay to the end
        self.title = (lettering("నాన్న చెప్పిన", 410, 100, WHITE), lettering("అబద్ధం", 560, 176, YELLOW))
        self.ask = lettering(reels.ASK, 1462, 52, YELLOW)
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
    def shot(place, look, eye, target, fov=40.0, focus=None, reach=3.0) -> Shot:
        shot = Shot(eye, target, fov, focus=target if focus is None else focus, reach=reach)
        shot.place, shot.look = place, look
        shot.lamps, shot.dark, shot.suns = [], 0.0, []
        return shot

    # ------------------------------------------------ the fourteen scenes
    def shot_hook(self, t, u, d) -> Shot:
        k = ease((u - 1.95) / 1.15)  # from his face down to what he walks in, once the title has gone
        x = -0.95
        shot = self.shot("home_night", NIGHT, mix((x + 0.20, 1.20, 1.72), (x + 0.26, 0.74, 0.98), k),
                         mix((x, 1.04, -0.92), (x, 0.11, -0.42), k), 40, focus=(x, 0.4, -0.7), reach=2.8)
        shot.add(put(family.nanna(t, "lap", "lap", legs="step", smile=0.8, sad=0.25,
                                  closed=(u % 2.9) > 2.72, tilt=0.07 * math.sin(u * 1.3), nod=0.08), (x, 0, -0.98)))
        shot.lamps = [((0.0, 1.0, -1.45), 1.15, 0.85), ((-1.55, 1.36, -1.38), 0.55, 0.7), ((x, 1.0, -0.6), 0.75, 0.55)]
        shot.dark = 0.12
        return shot

    def shot_dawn(self, t, u, d) -> Shot:
        x = -2.5 + 1.15 * u
        pos = v3(x, 0, 0.10)
        pedal = u * 4.4
        k = ease(u / d)
        shot = self.shot("road", DAWN, pos + v3(mix(2.9, 2.3, k), 1.36, mix(3.2, 2.7, k)), pos + v3(0.05, 0.82, 0), 39,
                         focus=(x, 0.4, 0), reach=3.6)
        rig = homes.bicycle(spin=u * 3.9, pedal=pedal)
        rig.extend(family.nanna(t, "bars", "bars", legs="ride", pedal=pedal, smile=0.75, closed=(u % 3.0) > 2.82))
        shot.add(put(rig, pos, math.pi / 2))
        ahead = unit(pos + v3(0.05, 0.82, 0) - np.asarray(shot.eye, F32))
        level = unit(v3(ahead[0], 0, ahead[2]))
        left = v3(level[2], 0, -level[0])
        sun = np.asarray(shot.eye, F32) + level * 40 + left * 5.5 + v3(0, 3.6 + 0.9 * k, 0)
        shot.add(Soup_of(ball(sun, 1.25), rgb(255, 232, 150), 1))
        shot.suns = [(sun, 420, (70, 160, 255), 0.85)]
        return shot

    def shot_sun(self, t, u, d) -> Shot:
        smiling = ease((u - self.heard(2, "అయినా", 0.55)) / 0.7)
        z = -1.45 + 1.10 * clamp(u / (d * 0.92))
        pos = v3(0.05, 0, z)
        walk = u * 5.0 if u < d * 0.92 else 0.0
        shot = self.shot("yard", NOON, mix((0.85, 1.20, z + 3.7), (0.34, 1.52, z + 2.20), smiling),
                         mix((0.0, 1.02, z), (0.04, 1.36, z), smiling), 40, focus=(0, 0.5, -0.9), reach=3.4)
        body = family.nanna(t, "sack", "sack", walk=walk, lean=0.06, smile=0.1 + 0.9 * smiling, sad=0.6 * (1 - smiling),
                            closed=smiling < 0.5 and (u % 2.2) > 1.9, towel="shoulder")
        body.extend(homes.sack((0.0, 1.715, 0.02), 0.0, 1.02).moved(cast.about((0, 0.72, 0), family.rx(0.06))))
        body.extend(sweat(t, (0.0, 1.385, 0.052)))
        shot.add(put(body, pos + v3(0.012 * math.sin(u * 5.0), 0, 0), 0.14))
        return shot

    def shot_rain(self, t, u, d) -> Shot:
        k = ease(u / d)
        z = -0.80 + 0.95 * u / d
        dad, girl = v3(-0.30, 0, z), v3(0.26, 0, z + 0.05)
        shot = self.shot("road", RAIN, mix((0.60, 1.32, z + 3.70), (0.20, 1.26, z + 3.20), k), (0.11, 0.88, z), 40,
                         focus=(0, 0.5, z), reach=2.6)
        walk = u * 5.6
        father = family.nanna(t, "down", "umbrella", walk=walk, wet=1.0, smile=0.9, turn=0.36, nod=0.14, tilt=0.03)
        shot.add(put(father, dad))
        shot.add(put(family.child(t, "straps", "straps", walk=walk * 1.3, bag=True, smile=1.0, turn=-0.20, nod=-0.22,
                                  closed=(u % 2.4) > 2.25), girl))
        top = girl + v3(0.03, 1.70, 0.02)
        shot.add(homes.umbrella(dad + v3(0.245, 1.085, 0.30), top, 0.50))
        shot.add(rain(t, z, (top[0], top[2], 0.50, top[1] - 0.175)))
        drips = Soup()
        for i, (dx, dy, phase) in enumerate(((-0.14, 1.30, 0.0), (-0.02, 1.215, 0.5), (-0.22, 1.02, 0.3), (-0.25, 0.70, 0.8))):
            fall = (t * 1.4 + phase) % 1.0
            drips.add(ball(dad + v3(dx, dy - 0.16 * fall, 0.17), (0.010, 0.020, 0.008), detail=(8, 6)), family.TEAR, 1)
            del i
        shot.add(drips)
        return shot

    def table_setting(self, shot, t) -> None:
        """the two plates, the glass and the lamp of the night meal"""
        shot.add(homes.plate((0.16, 0.016, 0.31), 1.0), homes.tumbler((0.45, 0.062, 0.24)))
        shot.add(homes.plate((-0.21, 0.016, 0.27), 0.0))
        shot.add(homes.lantern((-0.04, 0.016, -0.34), t))
        shot.lamps = [((-0.04, 0.25, -0.30), 0.85, 0.75), ((0.0, 0.5, 0.2), 1.0, 0.35)]
        shot.dark = 0.16

    def shot_ask(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("room", ROOM, mix((-0.02, 0.90, 1.90), (0.08, 0.82, 1.55), k), (0.20, 0.44, 0.02), 38,
                         focus=(0, 0.3, 0), reach=2.2)
        self.table_setting(shot, t)
        shot.add(put(family.child(t, "lap", "lap", legs="sit", mouth=self.mouth(t), smile=0.4, sad=0.15, nod=-0.20, turn=-0.22,
                                  tilt=0.12 * ease(u / 0.6)), (0.31, 0, 0.02), -0.55))
        shot.add(put(family.nanna(t, "lap", "lap", legs="sit", smile=0.95, turn=0.10, nod=0.18), (-0.46, 0, -0.06), 0.70))
        return shot

    def shot_ate(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.shot("room", ROOM, mix((0.02, 1.24, 3.40), (-0.08, 1.14, 3.00), k), mix((-0.04, 0.22, 0.02), (-0.08, 0.27, 0.0), k),
                         40, focus=(0, 0.3, 0), reach=2.2)
        self.table_setting(shot, t)
        shot.add(put(family.nanna(t, "lap", "pat", legs="sit", mouth=self.mouth(t), smile=0.95, turn=0.28, nod=0.10),
                     (-0.46, 0, -0.06), 0.62))
        eating = u > self.heard(5, "తిను.", 0.8) + 0.25
        shot.add(put(family.child(t, "lap", "eat" if eating else "lap", legs="sit", smile=0.95, turn=-0.30, nod=-0.15,
                                  closed=(u % 2.5) > 2.35), (0.31, 0, 0.02), -0.55))
        return shot

    def shot_truth(self, t, u, d) -> Shot:
        k = ease((u - d * 0.14) / (d * 0.60))
        shot = self.shot("room", ROOM, mix((0.40, 1.04, 2.55), (-0.06, 1.24, 2.62), k), mix((0.08, 0.14, 0.10), (-0.20, 0.34, -0.08), k),
                         40, focus=(0, 0.3, 0), reach=2.2)
        shot.add(family.child_asleep(t, (-0.02, 0.150, 0.26)))
        smile = ease((u - self.heard(6, "చిరునవ్వుతో", 0.72)) / 0.6)
        lower = self.heard(6, "ఎన్నో", 0.40) - 0.1  # till then he fills his stomach with water
        drinking = 0.35 < u < lower
        dad, yaw = v3(-0.34, 0, -0.30), 0.22
        shot.add(put(family.nanna(t, "lap", "drink" if drinking else "tummy", legs="sit", smile=0.15 + 0.85 * smile,
                                  sad=0.75 - 0.55 * smile, nod=-0.14 if drinking else 0.20, turn=0.12, tilt=0.06,
                                  closed=drinking and u > 0.8, tears=0.55 * ease((u - d * 0.5) / 0.8), towel=None), dad, yaw))
        if drinking:
            wrist = family.ARMS["drink"][1]
            local = v3(wrist[0], wrist[1] - 0.56 + 0.022, wrist[2] - 0.015 + 0.045)
            shot.add(homes.tumbler(dad + family.ry(yaw) @ local, -0.55))
        else:
            shot.add(homes.tumbler((-0.62, 0.062, 0.24)))
        shot.add(homes.plate((-0.74, 0.016, 0.02), 0.0))
        shot.add(homes.lantern((0.46, 0.016, -0.26), t))
        shot.lamps = [((0.46, 0.22, -0.20), 0.70, 0.75), ((-0.2, 0.55, 0.1), 0.6, 0.20)]
        shot.dark = 0.34
        return shot

    def shot_shoes(self, t, u, d) -> Shot:
        joy = ease((u - self.heard(7, "నాకు", 0.5) + 0.25) / 0.75)
        dad, girl = v3(-0.22, 0, -0.35), v3(0.27, 0, -0.14)
        near = ease(u / (d * 0.5)) * 0.10
        shot = self.shot("shop", NOON, mix((0.50 - near, 0.56, 1.02 - near), (0.06, 1.14, 2.85), joy),
                         mix((-0.09, 0.07, -0.29), (0.02, 0.70, -0.32), joy), 40, focus=(0, 0.3, -0.4), reach=2.6)
        pose = "clap" if joy > 0.6 else "down"
        clap = 0.025 * abs(math.sin(u * 10)) if joy > 0.6 else 0.0
        apart = {sx: v3(sx * (family.ARMS["clap"][1][0] + clap), *family.ARMS["clap"][1][1:]) for sx in (-1, 1)}
        shot.add(put(family.nanna(t, pose, pose, smile=0.95, turn=0.36 * joy, nod=0.16 * joy, closed=joy > 0.6 and (u % 2.2) > 2.05,
                                  left_at=apart[-1] if joy > 0.6 else None, right_at=apart[1] if joy > 0.6 else None), dad))
        hop = abs(math.sin(u * 7.0)) * 0.085 * clamp(joy * 2 - 1)
        arms = "up" if joy > 0.55 else "down"
        shot.add(put(family.child(t, arms, arms, smile=1.0, mouth=0.7 * clamp(joy * 2 - 1), turn=-0.28 * joy, nod=-0.14,
                                  closed=joy > 0.8 and (u % 1.6) > 1.3), girl + v3(0, hop, 0), -0.06))
        if joy > 0.3:
            shot.glows.append((tuple(girl + v3(0.02, 0.05 + hop, 0.08)), 0.13, 0.55 * joy))
        return shot

    def shot_save(self, t, u, d) -> Shot:
        study = ease((u - self.heard(8, "నా", 0.72) + 0.45) / 0.9)
        shot = self.shot("room", ROOM, mix((-0.30, 1.16, 2.22), (0.00, 1.34, 3.55), study),
                         mix((-0.27, 0.48, 0.12), (-0.04, 0.36, 0.0), study), 40, focus=(0, 0.3, 0), reach=2.2)
        dad, yaw, tin = v3(-0.48, 0, -0.02), 0.45, v3(-0.21, 0.016, 0.27)
        hand_at = tin + v3(0, 0.275, 0)
        local = family.ry(-yaw) @ (hand_at - dad)
        shot.add(put(family.nanna(t, "lap", "lap", legs="sit", smile=0.75, nod=0.30, turn=0.05 + 0.35 * study,
                                  right_at=local + v3(0, 0.56, 0.015), towel=None), dad, yaw))
        shot.add(homes.tin_box(tin))
        for i in range(12):  # one rupee, then another
            start = 0.25 + 0.62 * i
            age = u - start
            if 0 <= age < 0.40:
                fall = (age / 0.40) ** 2
                shot.add(homes.coin(hand_at + v3(0.004, -0.015 - 0.075 * fall, 0.012), age * 14, 1.35))
        for i, (dx, dz) in enumerate(((0.14, 0.09), (0.11, 0.15), (0.17, 0.02))):
            shot.add(homes.coin(tin + v3(dx, 0.006 + 0.008 * i, dz), i * 1.3, 0.0))
        shot.add(homes.lantern((0.05, 0.016, 0.06), t))
        girl = v3(0.46, 0, -0.04)
        shot.add(put(family.child(t, "book", "book", legs="sit", smile=0.8, nod=0.30, tilt=0.05 * math.sin(u * 1.1),
                                  closed=(u % 3.2) > 3.0), girl, -0.42))
        shot.add(homes.book(girl + family.ry(-0.42) @ v3(0, 0.170, 0.255), -0.42).moved(
            cast.about(girl + family.ry(-0.42) @ v3(0, 0.170, 0.255), family.ry(-0.42) @ family.rx(-0.55) @ family.ry(0.42))))
        shot.lamps = [((0.05, 0.22, 0.10), 0.70, 0.90), ((0.3, 0.5, 0.0), 0.8, 0.30)]
        shot.dark = 0.34
        return shot

    def shot_degree(self, t, u, d) -> Shot:
        clap_at = self.heard(9, "అందరూ", 0.46) - 0.20
        if u < clap_at:
            k = ease(u / clap_at)
            shot = self.shot("stage", HALL, mix((-0.15, 1.42, 3.40), (0.05, 1.55, 2.70), k), mix((0, 1.22, -0.25), (0, 1.32, -0.25), k),
                             40, focus=(0, 0.8, -0.2), reach=2.8)
            her = v3(0.0, 0.32, -0.25)
            hold = v3(0.200, 1.145, 0.250)
            shot.add(put(family.woman(t, "down", "raise", gown=True, smile=1.0, tilt=0.06 * math.sin(u * 2),
                                      right_at=hold, closed=(u % 2.6) > 2.45), her))
            shot.add(homes.certificate(her + hold + v3(0, 0.035, 0.02), 1.15))
            for i, (x, shirt) in enumerate(((-0.66, rgb(70, 120, 190)), (0.68, rgb(214, 90, 70)))):  # clapping, at the sides
                back = homes.person_far((0, 0, 0), shirt, rgb(196, 138, 98), rgb(36, 24, 22), t + i * 0.5, clap=1.0, seated=False)
                shot.add(put(back, (x, -0.10, 0.95), math.pi, 0.92))
            shot.add(cast.petals(u * 0.8 + 1.0, centre=(0, 0, -1.25), n=130))
            shot.glows.append((tuple(her + hold + v3(0, 0.05, 0)), 0.20, 0.6))
            return shot
        v = u - clap_at
        push = ease((v - self.heard(9, "నాన్న", 0.68) + clap_at + 0.5) / 1.3)
        shot = self.shot("hall", HALL, mix((0.45, 1.42, 3.10), (0.10, 1.20, 1.45), push), mix((0.0, 0.92, -0.10), (0.02, 1.09, 0.02), push),
                         40, focus=(0, 0.7, -0.4), reach=2.8)
        shot.add(homes.audience(t, 1.0))
        shot.add(chair((0, 0, 0)))
        wipe = push > 0.55
        dab = 0.012 * math.sin(v * 7) if wipe else 0.0
        shot.add(put(family.nanna(t, "lap", "eye" if wipe else "chest", legs="step", old=True, best=True, smile=0.9,
                                  tears=1.0, closed=wipe and (v % 2.4) > 1.1, nod=0.07, towel="hand" if wipe else "shoulder",
                                  right_at=v3(0.100 + dab, 1.318, 0.205) if wipe else None), (0, 0, 0)))
        return shot

    def shot_gift(self, t, u, d) -> Shot:
        k = ease(u / d)
        fit = clamp((u - d * 0.22) / (d * 0.40))
        on = fit >= 1.0
        dad, girl = v3(-1.00, 0, -0.98), v3(-1.50, 0, -0.60)
        shot = self.shot("home_day", SUNSET, mix((-0.70, 1.20, 2.20), (-0.96, 1.12, 1.80), k), mix((-1.19, 0.58, -0.66), (-1.14, 0.62, -0.72), k),
                         40, focus=(-1.1, 0.4, -0.6), reach=2.4)
        shot.add(put(family.nanna(t, "lap", "chest" if on else "lap", legs="step", old=True, slippers="new" if on else None,
                                  smile=0.9, tears=0.8 * ease((u - d * 0.55) / 0.7), nod=0.20, turn=-0.20,
                                  towel="shoulder"), dad))
        shot.add(put(family.woman(t, "low", "low", legs="kneel", smile=1.0, nod=0.18 - 0.30 * ease((u - d * 0.70) / 0.6),
                                  lean=0.12 * ease(fit * 2), turn=-0.42, closed=(u % 2.6) > 2.45), girl, math.pi / 2 + 0.08))
        if not on:  # the new pair goes from her hands on to his feet
            for i, sx in enumerate((-1, 1)):
                start = v3(-1.24 + 0.085 * sx, 0.42, -0.56 + 0.03 * sx)
                end = dad + v3(sx * 0.118, 0.012, 0.381)
                shot.add(family.slipper(mix(start, end, ease(fit * 1.15 - 0.12 * i)), new=True))
        shot.add(homes.gift_box((-0.66, 0, -0.34)))
        shot.add(family.slipper((-1.57, 0.36, -0.90), new=False), family.slipper((-1.43, 0.36, -0.88), new=False, broken=True))
        if on:
            shot.glows.append((tuple(dad + v3(0, 0.06, 0.40)), 0.17, 0.55 * ease((u - d * 0.62) / 0.4)))
        return shot

    def together(self, t, shot, *, lean_in, mouth, tears) -> None:
        """father and daughter side by side on the step, the old chappals beside them"""
        dad, her = v3(-1.14, 0, -0.98), v3(-0.73, 0, -0.98)
        shot.add(put(family.nanna(t, "lap", "lap", legs="step", old=True, slippers="new", smile=0.95, tears=tears,
                                  closed=lean_in > 0.85, turn=0.40 * (1 - lean_in) + 0.04, tilt=-0.07 * lean_in, nod=0.05), dad))
        body = family.woman(t, "lap", "lap", legs="step", mouth=mouth, smile=1.0, closed=lean_in > 0.9,
                            turn=-0.34 * (1 - lean_in) - 0.04, tilt=0.34 * lean_in, tears=0.45 * lean_in)
        shot.add(put(body, her).moved(cast.about(her + v3(0, 0.45, 0), family.rz(0.13 * lean_in))))
        shot.add(family.slipper((-1.57, 0.36, -0.90), new=False), family.slipper((-1.43, 0.36, -0.88), new=False, broken=True))

    def shot_why(self, t, u, d) -> Shot:
        k = ease(u / d)
        dad = v3(-1.00, 0, -0.98)
        shot = self.shot("home_day", SUNSET, mix((-0.72, 1.24, 0.48), (-0.82, 1.22, 0.26), k), (-1.0, 1.08, -0.92), 38,
                         focus=(-1.0, 0.8, -0.8), reach=2.0)
        shot.add(put(family.nanna(t, "lap", "chest", legs="step", old=True, slippers="new", mouth=self.mouth(t), smile=0.65,
                                  sad=0.35, tears=1.0, nod=0.04, tilt=0.05 * math.sin(u * 2.2)), dad))
        return shot

    def shot_turn(self, t, u, d) -> Shot:
        lean_in = ease((u - self.heard(12, "ఇక", 0.74) + 0.25) / 0.9)
        k = ease(u / d)
        shot = self.shot("home_day", SUNSET, mix((-0.66, 1.20, 2.35), (-0.92, 1.14, 1.78), k), mix((-1.02, 0.80, -0.94), (-1.00, 0.88, -0.94), k),
                         40, focus=(-0.95, 0.6, -0.8), reach=2.4)
        self.together(t, shot, lean_in=lean_in, mouth=self.mouth(t), tears=0.6 + 0.4 * lean_in)
        return shot

    def shot_moral(self, t, u, d) -> Shot:
        cut = self.heard(13, "ఆయన", 0.42) - 0.15
        if u < cut:  # the two of them
            k = ease(u / cut)
            shot = self.shot("home_day", SUNSET, mix((-0.92, 1.14, 1.78), (-0.74, 1.30, 2.45), k),
                             mix((-1.00, 0.88, -0.94), (-0.98, 0.82, -0.94), k), 40, focus=(-0.95, 0.6, -0.8), reach=2.4)
            self.together(t, shot, lean_in=1.0, mouth=0.0, tears=0.8)
            return shot
        k = ease((u - cut) / max(1.0, d - cut - 0.6))  # only what he wore out for her
        shot = self.shot("home_day", SUNSET, mix((-1.74, 1.02, 0.28), (-1.62, 0.90, -0.02), k),
                         mix((-1.51, 0.34, -0.88), (-1.50, 0.36, -0.89), k), 40, focus=(-1.45, 0.4, -0.85), reach=1.6)
        shot.add(family.slipper((-1.57, 0.36, -0.90), new=False), family.slipper((-1.43, 0.36, -0.88), new=False, broken=True))
        shot.add(cast.petals(0.5 + (u - cut) * 0.55, centre=(-1.5, -1.0, -1.1), n=46))
        shot.glows.append(((-1.50, 0.42, -0.90), 0.20, 0.55 * ease((u - cut) / 0.8)))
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
        if k == 0:
            strength = ease((2.15 - t) / 0.35)  # gone before the camera tilts, so it never crosses his face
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


# ---------------------------------------------------------------- sound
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


def score(n: int, rate: int, cuts: list[float]) -> np.ndarray:
    """a slow broken-chord piano: thoughtful, then warm, then full at the degree, resting at the end"""
    track = np.zeros(n, np.float32)
    total = n / rate
    plan = [(0.0, ("Am", "F")), (cuts[1], ("C", "G", "Am", "F")), (cuts[6], ("Dm", "Am", "E")), (cuts[7], ("F", "C", "G", "Am")),
            (cuts[9], ("C", "G", "Am", "F")), (cuts[10], ("F", "C", "G", "Am")), (cuts[13], ("F", "G"))]
    notes: dict[str, np.ndarray] = {}
    step = 0.62
    for i, (begin, chords) in enumerate(plan):
        until = plan[i + 1][0] if i + 1 < len(plan) else total - 2.9
        t, c = begin, 0
        while t < until - 0.2:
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
    for a, b, chord, level in ((cuts[9], cuts[10], ("C4", "E4", "G4"), 1.0), (cuts[11], total - 0.6, ("F4", "A4", "C5"), 0.75)):
        wave_ = sum(np.sin(2 * np.pi * NOTE[x] * t) + 0.3 * np.sin(2 * np.pi * NOTE[x] * 2.003 * t) for x in chord) / 3
        pad += (wave_ * window(n, rate, a, b, 1.6) * level).astype(np.float32)
    return track + pad * 0.030


def soundtrack(film: NannaFilm) -> np.ndarray:
    voice, rate, cuts = film.voice, film.rate, film.cuts
    n = len(voice)
    music = score(n, rate, cuts)
    music *= 10 ** (-31 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    track = voice + music
    rng = np.random.default_rng(3)
    t = np.arange(n) / rate

    nights = sum(window(n, rate, cuts[a], cuts[b]) for a, b in ((0, 1), (4, 7), (8, 9)))  # crickets
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-48 / 20)).astype(np.float32)

    for i in range(9):  # birds at dawn
        when = cuts[1] + 0.15 + i * (cuts[2] - cuts[1] - 0.6) / 9 + rng.uniform(0, 0.2)
        m = int(0.14 * rate)
        s = np.arange(m) / rate
        f0 = rng.uniform(2500, 3600)
        call = np.sin(2 * np.pi * (f0 * s + 5200 * s**2)) * np.sin(np.pi * s / 0.14) ** 2
        for again in (0.0, 0.17):
            add(track, rate, when + again, call.astype(np.float32), 0.022)
    bell = tone(rate, 0.9, [(2093.0, 1.0), (2093.0 * 2.76, 0.45), (2093.0 * 5.4, 0.2)], 5.5, 0.002)
    for again in (0.0, 0.16):  # the cycle bell
        add(track, rate, cuts[1] + 0.35 + again, bell, 0.055)

    wet = window(n, rate, cuts[3], cuts[4], 0.3)  # rain
    track += (noise_band(n, rate, 2600, 2400, 5) * wet * 10 ** (-31 / 20)).astype(np.float32)
    track += (noise_band(n, rate, 400, 300, 6) * wet * 10 ** (-39 / 20)).astype(np.float32)

    for i, f in enumerate((1800.0, 2350.0)):  # a plate is set down
        add(track, rate, cuts[4] + 0.08 + 0.09 * i, tone(rate, 0.5, [(f, 1.0), (f * 2.3, 0.5)], 11, 0.001), 0.030)

    d = cuts[9] - cuts[8]  # coins
    for i in range(12):
        when = 0.25 + 0.62 * i + 0.40
        if when < d - 0.2:
            add(track, rate, cuts[8] + when, tone(rate, 0.5, [(3140.0, 1.0), (4710.0, 0.6), (6230.0, 0.3)], 11, 0.001), 0.050)

    hands = window(n, rate, cuts[9] + 0.5, cuts[10] - 0.3, 0.5)  # applause
    claps = np.zeros(n, np.float32)
    burst = noise_band(int(0.05 * rate), rate, 1500, 900, 9) * np.exp(-np.arange(int(0.05 * rate)) / rate * 120).astype(np.float32)
    for when in rng.uniform(cuts[9] + 0.5, cuts[10] - 0.3, int((cuts[10] - cuts[9]) * 46)):
        add(claps, rate, float(when), burst, float(rng.uniform(0.02, 0.05)))
    clap_at = film.heard(9, "అందరూ", 0.46)
    louder = 0.55 + 0.45 * window(n, rate, cuts[9] + clap_at - 0.2, cuts[9] + clap_at + 2.2, 0.4)
    track += claps * hands * louder

    chime = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.4)], 2.8, 0.004) for f in (783.99, 1046.5, 1318.5, 1568.0)}
    add(track, rate, 0.05, chime[783.99], 0.050)
    for i, f in enumerate((783.99, 1046.5, 1318.5)):  # the new shoes, then the new chappals
        add(track, rate, cuts[7] + film.heard(7, "నాకు", 0.5) + 0.25 + 0.11 * i, chime[f], 0.050)
    fitted = cuts[10] + (cuts[11] - cuts[10]) * 0.62
    for i, f in enumerate((1046.5, 1318.5, 1568.0)):
        add(track, rate, fitted + 0.11 * i, chime[f], 0.050)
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
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    voice, rate, starts = voice_track(args.voices, scenes)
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
