"""The squirrel and Sri Rama as a 3D cartoon: nine shots cut to the narration, one male voice for each
character. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.squirrel_film --voices DIR --out film.mp4
  python3 -m channels.stories.toon.squirrel_film --voices DIR --stills DIR [--at 1,2]

--voices holds one wav per Gemini voice, as the voice-sample workflow makes them (--voice cast).

With --outro squirrel.wav (the story's "youtube_outro" line) it makes the YouTube version: no "follow" line,
and the squirrel asks viewers to like and subscribe at the end.
"""

from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone, write_wav
from channels.stories.toon import cast, ramayana, shore
from channels.stories.toon.engine import Renderer, Soup, camera, rgb, rock, rz, v3
from channels.stories.toon.film import (
    FPS,
    Film,
    Shot,
    aksharas,
    chunks,
    clamp,
    ease,
    encode,
    lettering,
    mix,
    put,
    speech_runs,
    squeak,
    timed,
)
from mahanavi.video.rashi_2027_table import font

STORY = Path(__file__).parents[1] / "squirrel_rama.json"
SAY_Y, TITLE_Y = 1330, 420
GROUND, HAND = 1.15, 0.80  # how big the squirrel is drawn on the sand and in Rama's hands
WHITE, YELLOW = (255, 255, 255, 255), (255, 214, 46, 255)
SPEAKER = {"mock": (255, 172, 70, 255), "answer": (150, 236, 255, 255), "rama": (255, 224, 90, 255)}
KEY_WORDS = ("ఉడుత", "వారధి", "రామయ్య", "రాముడి", "కొండంత", "చారలు", "శ్రీరామ్", "మనసు")
SLOWEST, PACE = 0.86, 12.0  # quick lines are slowed towards this many characters a second (for children)


# ---------------------------------------------------------------- the voices
def stretched(x: np.ndarray, rate: int, tempo: float) -> np.ndarray:
    """the same voice, slower, at the same pitch"""
    if tempo >= 0.995:
        return x
    run = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-",
                          "-af", f"atempo={tempo:.3f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(),
                         capture_output=True, check=True)
    return np.frombuffer(run.stdout, np.float32).copy()


def levelled(x: np.ndarray, rate: int, db: float = -19.0) -> np.ndarray:
    """every character equally loud"""
    n = int(rate * 0.01)
    lv = narration.loudness(x, rate)
    talk = x[: len(lv) * n].reshape(len(lv), n)[lv > -40]
    gain = 10 ** (db / 20) / (float(np.sqrt(np.mean(talk**2))) if talk.size else 1.0)
    peak = float(np.abs(x).max()) or 1.0
    return x * min(gain, 0.93 / peak)


def voice_track(folder: Path, scenes: list[dict]) -> tuple[np.ndarray, int, list[float]]:
    """each character's clip cut into its scenes, then all of them in story order"""
    pieces: dict[str, np.ndarray] = {}
    rate = 0
    for voice in dict.fromkeys(s["voice"] for s in scenes):
        clip, rate = narration.read(str(folder / f"{voice.lower()}.wav"))
        mine = [s for s in scenes if s["voice"] == voice]
        for scene, (a, b) in zip(mine, narration.scene_spans(clip, rate, [s["say"] for s in mine]), strict=True):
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
    voice, starts = narration.assemble(np.concatenate(joined), rate, spans, gap=0.45, lead=0.3, tail=2.2)
    return voice.astype(np.float32), rate, starts


def phrase_captions(voice, rate, a: float, b: float, phrases: list[str], tagged: bool) -> list[tuple[float, float, str]]:
    """like captions() in film.py, but the stretches of speech are grouped so that each phrase gets its fair
    share of the time (a slow reader breaks a line in many places)"""
    runs = speech_runs(voice, rate, a, b)
    if tagged and len(runs) > len(phrases) and runs[0][1] - runs[0][0] < 0.5:
        runs = runs[1:]  # the sigh or breath before the first word
    if len(runs) < len(phrases):
        return timed(voice, rate, a, b, [c for p in phrases for c in chunks(p)])
    weight = np.array([aksharas(p) + 1.0 for p in phrases])
    weight /= weight.sum()
    total = sum(e - s for s, e in runs)
    best, groups = float("inf"), []
    for cut in itertools.combinations(range(1, len(runs)), len(phrases) - 1):
        edges = [0, *cut, len(runs)]
        parts = [runs[i:j] for i, j in itertools.pairwise(edges)]
        share = np.array([sum(e - s for s, e in part) for part in parts]) / total
        cost = float(((share - weight) ** 2).sum()) - 0.06 * sum(runs[i][0] - runs[i - 1][1] for i in cut)
        if cost < best:
            best, groups = cost, [(part[0][0], part[-1][1]) for part in parts]
    out = []
    for k, (phrase, (start, end)) in enumerate(zip(phrases, groups, strict=True)):
        upto = groups[k + 1][0] if k + 1 < len(groups) else end + 0.3
        inside = timed(voice, rate, start, end, chunks(phrase))
        out.extend([*inside[:-1], (inside[-1][0], upto, inside[-1][2])])
    return out


# ---------------------------------------------------------------- the film
def facing(a, b) -> float:
    """the yaw that turns a figure at a towards b"""
    return math.atan2(b[0] - a[0], b[2] - a[2])


def rama_hands(at, yaw: float, kneel: float = 0.0) -> np.ndarray:
    """where the squirrel sits when Rama holds it"""
    x, y, z = ramayana.CUP_AT
    return v3(at[0] + math.sin(yaw) * z + math.cos(yaw) * x, at[1] + y - 0.27 * kneel,
              at[2] + math.cos(yaw) * z - math.sin(yaw) * x)


def subscribe_button() -> Image.Image:
    """a red pill with the word, drawn at twice the size for clean edges"""
    s, w, h, m = 2, 620, 164, 30
    image = Image.new("RGBA", ((w + 2 * m) * s, (h + 2 * m) * s))
    d = ImageDraw.Draw(image)
    d.rounded_rectangle([(m + 6) * s, (m + 10) * s, (m + w + 6) * s, (m + h + 10) * s], radius=h * s // 2, fill=(0, 0, 0, 90))
    d.rounded_rectangle([m * s, m * s, (m + w) * s, (m + h) * s], radius=h * s // 2, fill=(218, 30, 24, 255),
                        outline=(255, 255, 255, 255), width=6 * s)
    d.text(((m + 260) * s, (m + h / 2 + 2) * s), "SUBSCRIBE", font=font(66 * s, 900), fill=(255, 255, 255, 255), anchor="mm")
    return image


def bell_icon() -> Image.Image:
    """a white bell, hung from the middle of its top edge"""
    s = 2
    image = Image.new("RGBA", (120 * s, 120 * s))
    d = ImageDraw.Draw(image)
    white = (255, 255, 255, 255)
    d.ellipse([53 * s, 10 * s, 67 * s, 24 * s], fill=white)
    d.pieslice([31 * s, 18 * s, 89 * s, 86 * s], 180, 360, fill=white)
    d.polygon([(31 * s, 51 * s), (89 * s, 51 * s), (92 * s, 74 * s), (102 * s, 88 * s), (18 * s, 88 * s), (28 * s, 74 * s)],
              fill=white)
    d.ellipse([49 * s, 91 * s, 71 * s, 108 * s], fill=white)
    return image


def stamp(frame: np.ndarray, patch: Image.Image, cx: float, cy: float, scale: float) -> None:
    """lay a picture drawn at twice its size over a frame, centred at (cx, cy)"""
    if scale <= 0.02:
        return
    w, h = max(2, int(patch.width * scale / 2)), max(2, int(patch.height * scale / 2))
    rgba = np.asarray(patch.resize((w, h), Image.LANCZOS), dtype=np.float32)
    x0, y0 = int(cx - w / 2), int(cy - h / 2)
    a = rgba[..., 3:] / 255.0
    under = frame[y0: y0 + h, x0: x0 + w].astype(np.float32)
    frame[y0: y0 + h, x0: x0 + w] = (under * (1 - a) + rgba[..., 2::-1] * a).astype(np.uint8)


class SquirrelFilm(Film):
    def __init__(self, voice: np.ndarray, rate: int, starts: list[float], ss: float = 1.5,
                 outro: np.ndarray | None = None):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.world = shore.shore().arrays()
        self.scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
        ends = [*[s - 0.25 for s in starts[1:]], self.length - 2.0]
        self.words, self.said, self.spoken = [], [], []
        for scene, a, b in zip(self.scenes, starts, ends, strict=True):
            mine = phrase_captions(voice, rate, a, b, scene["phrases"], scene["say"].startswith("<"))
            self.said.append([(s, e, text) for s, e, text in mine])
            self.spoken.append((a, b))
            for s, e, text in mine:
                key = any(word in text for word in KEY_WORDS)
                colour = SPEAKER.get(scene["key"], YELLOW if key else WHITE)
                size = 112 if "శ్రీరామ్" in text else 104 if key else 96
                self.words.append((s, min(e, b + 0.3), lettering(text, SAY_Y, size, colour)))
        hail = next(s for s, _, text in self.said[-1] if "జై" in text)
        self.words = [(s, self.length if s >= hail else e, o) for s, e, o in self.words]
        self.title = lettering("ఉడుతా భక్తి", TITLE_Y, 128, YELLOW)
        self.ask = lettering(reels.ASK, 1460, 54, YELLOW)
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))
        self.stripes_at = 0.0
        self.outro = outro is not None
        if outro is not None:
            self.add_outro(outro)

    def add_outro(self, clip: np.ndarray) -> None:
        """the YouTube ending: the squirrel asks for a like and a subscribe (clip is at the voice's rate)"""
        line = json.loads(STORY.read_text(encoding="utf-8"))["youtube_outro"]
        rate = self.rate
        a, b = narration.scene_spans(clip, rate, [line["say"]])[0]
        piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)]
        pace = len(narration.words_only(line["say"])) / (b - a)
        piece = levelled(stretched(piece, rate, max(SLOWEST, min(1.0, PACE / pace))), rate)
        start = self.length + 0.35
        quiet = [np.zeros(int(s * rate), np.float32) for s in (0.35, 1.5)]
        self.voice = np.concatenate([self.voice, quiet[0], piece, quiet[1]]).astype(np.float32)
        self.length = len(self.voice) / rate
        self.cuts.append(self.length)
        self.SHOTS = (*self.SHOTS, "outro")
        self.ask = None  # "follow" is for Facebook and Instagram
        mine = phrase_captions(self.voice, rate, start, start + len(piece) / rate, line["phrases"], False)
        self.said.append(mine)
        self.spoken.append((start, start + len(piece) / rate))
        for i, (s, e, text) in enumerate(mine):
            last = i == len(mine) - 1
            colour = YELLOW if "సబ్" in text else SPEAKER["answer"]
            self.words.append((s, self.length if last else e, lettering(text, SAY_Y, 108 if "సబ్" in text else 96, colour)))
        self.button, self.bell = subscribe_button(), bell_icon()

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

    # ------------------------------------------------ the nine shots
    def shot_hook(self, t, u, d) -> Shot:
        k = ease(u / d)
        at = v3(0.0, 0, 0.6)
        shot = Shot(mix((0.36, 0.74, 3.30), (0.02, 0.60, 2.66), k), mix((0, 0.24, 0.6), (0, 0.23, 0.6), k), 40,
                    focus=(0, 0.2, -0.6), reach=4.5)
        blink = (u % 2.3) > 2.16
        shot.add(put(ramayana.squirrel(t, tilt=0.14 * math.sin(u * 1.7), turn=0.10 * math.sin(u * 1.1), shut=blink,
                                       wave=1.0 if d * 0.52 < u < d * 0.9 else 0.0), at, 0.05, GROUND))
        go = u / d
        for seed, kind, start, end in ((3, 0, (1.55, 0.0, -2.6), (0.62, 0.14, -3.9)), (8, 2, (0.72, 0.14, -6.0), (1.00, 0.14, -8.4))):
            spot = mix(start, end, go)
            shot.add(put(ramayana.monkey(t, kind, "carry", walk=u * 8), spot, facing(start, end), 0.9))
            shot.add(put(ramayana.boulder(seed), spot + v3(0, 1.22 + 0.02 * math.sin(u * 16), 0.04), 0.4))
        shot.add(shore.bridge(22))
        return shot

    def shot_bridge(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((1.15, 3.35, 6.3), (-0.05, 2.55, 5.3), k), mix((0.10, 0.62, -2.4), (0.34, 0.72, -3.2), k), 43,
                    focus=(0.3, 0, -2.2), reach=6.5)
        ram = v3(-0.62, 0, -0.55)
        shot.add(put(ramayana.rama(t, "bow", turn=0.25 * math.sin(u * 0.7)), ram, 0.42, 1.0))
        base, every = 18, max(0.42, (d - 1.0) / 14)
        shot.add(shore.bridge(base))
        stones = shore.bridge_stones()
        for i in range(base, len(stones)):  # the bridge grows as we watch
            lands = 0.55 + (i - base) * every * 0.55
            age = u - lands
            if age < -0.45:
                break
            at, size = stones[i]
            drop = max(0.0, -age) / 0.45
            one = Soup()
            one.add(rock((0, 0, 0), size, np.random.default_rng(100 + i), rough=0.16, levels=1),
                    (rgb(164, 150, 140), rgb(142, 130, 126))[i % 2], 4)
            shot.add(put(one, at + v3(-0.5 * drop, 1.7 * drop * (2 - drop), 0.3 * drop), drop * 2.0))
            shot.add(shore.splash(at + v3(0, -0.02, 0), age, 1.7, seed=i))
        for n, (kind, start, end, delay) in enumerate((
                (0, (1.45, 0, 0.55), (0.38, 0.0, -1.75), 0.0), (1, (2.15, 0, -0.45), (0.70, 0.0, -1.65), 0.25),
                (3, (0.35, 0.17, -2.6), (0.70, 0.17, -5.6), 0.0))):
            go = clamp((u - delay) / (d * 1.02))
            spot = mix(start, end, go)
            shot.add(put(ramayana.monkey(t + n, kind, "carry", walk=u * 9 + n), spot, facing(start, end), 0.92))
            shot.add(put(ramayana.boulder(3 + n), spot + v3(0, 1.25 + 0.025 * math.sin(u * 18 + n), 0.04), n * 0.7))
        return shot

    def squirrel_path(self, u: float, d: float, cues: dict) -> tuple[np.ndarray, str, float]:
        """where the squirrel is, what it is doing, and how far through that it is"""
        home, sea, sand_spot, stone = self.places()
        w, r, c, v = cues["water"], cues["roll"], cues["off"], cues["shake"]
        if u < w - 0.40:
            return home, "hello", u / max(w, 0.1)
        if u < w + 0.35:
            k = (u - w + 0.40) / 0.75
            return mix(home, sea, ease(k)) + v3(0, 0.22 * math.sin(math.pi * clamp(k * 1.6 - 0.6)), 0), "to_sea", k
        if u < r:
            return sea + v3(0, 0.025 * math.sin(u * 9), 0), "bathe", (u - w - 0.35) / max(0.1, r - w - 0.35)
        if u < r + 0.55:
            k = (u - r) / 0.55
            return mix(sea, sand_spot, ease(k)) + v3(0, 0.30 * math.sin(math.pi * clamp(k * 1.7)), 0), "back", k
        if u < c:
            k = (u - r - 0.55) / max(0.1, c - r - 0.55)
            return sand_spot + v3(0.24 * math.sin(k * math.tau * 1.5), 0, 0), "roll", k
        if u < v:
            k = clamp((u - c) / max(0.1, v - c))
            hop = abs(math.sin(k * math.pi * 3)) * 0.12
            return mix(sand_spot, stone, ease(k)) + v3(0, hop + 0.28 * math.sin(math.pi * clamp(k * 1.5 - 0.5)), 0), "carry", k
        return stone, "shake", (u - v) / max(0.1, d - v)

    def places(self) -> tuple:
        """the squirrel's spots in the third scene: where it starts, the water, the sand and the first stone"""
        stone = v3(*shore.bridge_stones()[1][0]) + v3(0, 0.17, 0.04)
        return v3(-0.10, 0, 0.45), v3(-0.62, -0.135, -2.30), v3(-0.22, 0, -0.35), stone

    def work_cues(self) -> dict:
        water = self.heard(2, "నీళ్లలో", 0.18)
        roll = max(self.heard(2, "ఇసుకలో", 0.30), water + 0.85)
        off = max(self.heard(2, "ఇసుకను", 0.48), roll + 1.45)
        return {"water": water, "roll": roll, "off": off, "shake": max(self.heard(2, "వారధి", 0.64), off + 0.95)}

    def shot_work(self, t, u, d) -> Shot:
        cues = self.work_cues()
        pos, doing, k = self.squirrel_path(u, d, cues)
        track = [self.squirrel_path(min(d, max(0.0, u + i * 0.09)), d, cues)[0] for i in range(-3, 4)]  # no lag
        follow = sum(track) / len(track)
        follow = v3(follow[0], max(0.0, follow[1]), follow[2])
        aside = ease((u - cues["water"] + 0.75) / 0.45) * (1 - ease((u - cues["roll"] - 0.2) / 0.7))  # watch the run side on
        side = 0.45 - 2.25 * aside - 1.55 * ease((u - cues["off"]) / 0.9)
        shot = Shot(follow + v3(side, 1.10, 3.05 - 0.55 * aside), follow + v3(0, 0.17, 0), 38, focus=(-0.2, 0, -0.9), reach=3.6)
        home, sea, sandy, stone = self.places()
        if doing == "hello":
            near = self.cuts[2] + cues["water"] - 0.75
            yaw = 0.05 + (facing(home, sea) - 0.05) * ease((t - near) / 0.35)
            shot.add(put(ramayana.squirrel(t, wave=1.0 if 0.15 < u < cues["water"] - 0.75 else 0.0), pos, yaw, GROUND))
        elif doing in ("to_sea", "back"):
            a, b = (home, sea) if doing == "to_sea" else (sea, sandy)
            wet = 0.0 if doing == "to_sea" and k < 0.8 else 1.0
            shot.add(put(ramayana.squirrel(t, "run", step=u * 24, wet=wet), pos, facing(a, b), GROUND))
        elif doing == "bathe":
            shot.add(put(ramayana.squirrel(t, "run", wet=1.0, shut=True, tilt=0.22 * math.sin(u * 17)), pos,
                         facing(sea, sandy) + 0.3 * math.sin(u * 7), GROUND))
        elif doing == "roll":
            turns = ease(k * 1.1) * math.tau * 2
            body = ramayana.squirrel(t, "run", wet=0.6, sand=clamp(k * 1.6), shut=True)
            shot.add(put(body.moved(cast.about((0, 0.13, 0), rz(turns))), pos, 0.35, GROUND))
            shot.add(put(shore.sand_puff((0, 0.05, 0), (u % 0.55) + 0.05, seed=int(u / 0.55)), pos, 0.0, 1.0))
        elif doing == "carry":
            shot.add(put(ramayana.squirrel(t, "run", step=u * 22, sand=1.0, wet=0.3), pos, facing(sandy, stone), GROUND))
        else:
            shiver = 0.42 * math.sin(u * 34) * (1 - clamp(k * 1.1 - 0.35))
            left = 1.0 - 0.75 * clamp(k * 1.4)
            body = ramayana.squirrel(t, "run", sand=left, wet=0.15, shut=k < 0.6)
            yaw = 1.15 - 0.9 * ease((k - 0.6) / 0.3)
            shot.add(put(body.moved(cast.about((0, 0.13, 0), rz(shiver))), pos, yaw, GROUND))
            shot.add(put(shore.sand_puff((0, 0.14, 0), u - cues["shake"], seed=11, amount=90), pos))
        landed = cues["water"] + 0.35
        if u > landed:
            shot.add(shore.splash((sea[0], shore.SEA_LEVEL, sea[2]), u - landed, 1.25, seed=5))
            shot.add(shore.splash((sea[0] + 0.1, shore.SEA_LEVEL, sea[2] + 0.1), u - landed - 0.42, 0.7, seed=6))
        shot.add(shore.bridge(26))
        far = v3(1.35, 0, -1.55)
        go = clamp(u / d)
        spot = mix(far, (0.55, 0.14, -3.3), go)
        shot.add(put(ramayana.monkey(t, 1, "carry", walk=u * 7), spot, facing(far, (0.55, 0.14, -3.3)), 0.9))
        shot.add(put(ramayana.boulder(5), spot + v3(0, 1.22, 0.04)))
        return shot

    def shot_mock(self, t, u, d) -> Shot:
        k = ease(u / d)
        ask, away = self.heard(3, "నీ", 0.34), self.heard(3, "తప్పుకో", 0.74)
        big, small = v3(-0.34, 0, -0.10), v3(0.30, 0, 0.78)
        shot = Shot(mix((0.62, 1.12, 4.55), (0.20, 0.92, 3.95), k), mix((0.0, 0.66, 0.2), (0.0, 0.64, 0.25), k), 40,
                    focus=(0, 0.3, 0), reach=4.0)
        pose = "laugh" if u < ask else "point" if u < away else "shoo"
        bounce = abs(math.sin(u * 12)) * 0.035 if pose == "laugh" else 0.0
        talking = self.mouth(t)
        shot.add(put(ramayana.monkey(t, 1, pose, mouth=max(0.0, talking), nod=-0.10 if pose == "laugh" else 0.20,
                                     turn=0.0), big + v3(0, bounce, 0), facing(big, small) * 0.62, 1.12))
        shot.add(put(ramayana.monkey(t + 1.3, 2, "laugh" if u < away else "stand", mouth=0.55 + 0.4 * math.sin(u * 13)),
                     (0.82, abs(math.sin(u * 11 + 1)) * 0.03, -1.05), -0.55, 0.95))
        startled = abs(math.sin(clamp((u - 0.1) * 3) * math.pi)) * 0.06
        shot.add(put(ramayana.squirrel(t, look_up=0.45, sad=ease((u - ask) / 0.6), clasp=True), small + v3(0, startled, 0),
                     facing(small, big) * 0.55, GROUND))
        shot.add(shore.bridge(28))
        return shot

    def shot_answer(self, t, u, d) -> Shot:
        k = ease(u / d)
        brave = self.heard(4, "కానీ", 0.45)
        at = v3(0.08, 0, 0.62)
        shot = Shot(mix((0.20, 0.66, 2.75), (0.10, 0.54, 2.20), k), mix((0.08, 0.27, 0.62), (0.08, 0.27, 0.62), k), 40,
                    focus=(0, 0.2, 0.2), reach=3.0)
        firm = ease((u - brave) / 0.5)
        shot.add(put(ramayana.squirrel(t, mouth=self.mouth(t), sad=1.0 - 0.7 * firm, tears=1.0 - 0.5 * firm, clasp=True,
                                       look_up=0.20 + 0.10 * firm, tilt=0.10 * (1 - firm) - 0.04 * firm,
                                       shut=(u % 2.6) > 2.46), at, -0.22, GROUND))
        shot.add(put(ramayana.monkey(t, 1, "stand", nod=0.22), (-0.78, 0, -1.25), 0.70, 1.05))
        shot.add(shore.bridge(28))
        return shot

    def shot_lift(self, t, u, d) -> Shot:
        k = ease(u / d)
        stop, ground = v3(-0.28, 0, 0.30), v3(0.30, 0, 0.66)
        walked = ease(u / (d * 0.36))
        start = v3(-1.75, 0, -0.10)
        ram = mix(start, stop, walked)
        yaw = facing(start, stop) * (1 - walked) + facing(stop, ground) * walked
        down = ease((u - d * 0.34) / (d * 0.16))
        up = ease((u - d * 0.72) / (d * 0.22))
        kneel = down * (1 - up)
        ram = ram + v3(0, abs(math.sin(u * 7.5)) * 0.03 * (1 - walked), 0)
        turned = yaw + (0.45 - yaw) * up * 0.8
        shot = Shot(mix((0.95, 1.75, 5.55), (0.45, 1.45, 4.25), k), mix((-0.05, 0.80, 0.35), (-0.02, 0.86, 0.45), k), 40,
                    focus=(0, 0.3, 0.3), reach=4.0)
        hop = ease((u - d * 0.56) / (d * 0.13))
        held = rama_hands(stop, turned, kneel)
        where = mix(ground, held, hop) + v3(0, 0.34 * math.sin(math.pi * hop) if hop < 1 else 0.0, 0)
        size = GROUND + (HAND - GROUND) * hop
        wait = -1.30  # facing him, turned enough to show us its face
        look = wait + (turned + 0.75 - wait) * hop
        shot.add(put(ramayana.rama(t, "cup" if u > d * 0.30 else "bow", kneel=kneel, nod=0.20 * down), ram, turned))
        shot.add(put(ramayana.squirrel(t, look_up=0.5 * ease((u - d * 0.25) / 0.4), clasp=hop < 0.05, sad=0.35 * (1 - hop),
                                       tears=0.4 * (1 - hop), tail="up" if hop < 0.5 else "round"), where, look, size))
        shot.add(put(ramayana.monkey(t, 1, "stand", sad=True, nod=0.12), (0.85, 0, -0.95), -0.55, 1.0))
        shot.add(shore.bridge(30))
        if up > 0:
            shot.glows.append((tuple(held + v3(0, 0.15, 0)), 0.30, up * 0.45))
        return shot

    def shot_rama(self, t, u, d) -> Shot:
        k = ease(u / d)
        ram, yaw = v3(0, 0, 0.1), 0.22
        held = rama_hands(ram, yaw)
        shot = Shot(mix((0.75, 1.50, 3.65), (0.10, 1.40, 2.90), k), mix((0.02, 1.08, 0.2), (0.03, 1.12, 0.2), k), 40,
                    focus=(0, 0.6, 0.2), reach=3.6, )
        shot.look = shore.mix_looks(shore.DAY, shore.DUSK, 0.45 + 0.2 * k)
        shot.add(put(ramayana.rama(t, "cup", nod=0.17 + 0.03 * math.sin(u * 1.4), turn=0.06 * math.sin(u * 0.6),
                                   smile=self.mouth(t) * 0.7), ram, yaw))
        shot.add(put(ramayana.squirrel(t, look_up=0.52, tilt=0.08 * math.sin(u * 1.3), shut=d * 0.55 < u < d * 0.62,
                                       tail="side"), held, yaw + 0.95, HAND))
        shot.add(put(ramayana.monkey(t, 1, "fold", sad=True, nod=0.26), (0.92, 0, -1.15), -0.5, 1.0))
        shot.add(put(ramayana.monkey(t, 2, "fold", nod=0.18), (-1.0, 0, -1.45), 0.45, 0.95))
        shot.add(shore.bridge(34))
        shot.glows.append((tuple(held + v3(0, 0.12, -0.05)), 0.24, 0.55 + 0.2 * math.sin(u * 2)))
        return shot

    def shot_stripes(self, t, u, d) -> Shot:
        show = self.heard(7, "ఈనాటికీ", 0.62) - 0.1
        ram, held = v3(0, 0, 0), rama_hands((0, 0, 0), 0.0)
        if u < show:
            first, second = (d * 0.10, d * 0.30), (d * 0.34, d * 0.52)
            a = ease((u - first[0]) / (first[1] - first[0]))
            b = ease((u - second[0]) / (second[1] - second[0]))
            stroke = a if u < second[0] - 0.12 else b
            drawn = a * 0.72 + b * 0.28
            near = ease(u / show)
            shot = Shot(mix((0.34, 1.76, 2.10), (0.16, 1.68, 1.82), near), mix((0.03, 0.95, 0.33), (0.02, 0.95, 0.34), near), 33,
                        focus=(0, 0.8, 0.3), reach=2.2)
            shot.look = shore.mix_looks(shore.DAY, shore.DUSK, 0.7)
            shot.add(put(ramayana.rama(t, "stroke", stroke=stroke, nod=0.22, smile=0.0, closed=u > second[0]), ram, 0.0))
            shot.add(put(ramayana.squirrel(t, "run", stripes=drawn, shut=True, tilt=0.06 * math.sin(u * 3)), held + v3(0.0, -0.012, 0.0),
                         math.pi / 2, HAND))
            if drawn > 0.02:
                shot.glows.append((tuple(held + v3(0, 0.17, 0.05)), 0.20, min(0.7, drawn)))
        else:
            v = ease((u - show) / max(0.3, d - show - 0.4))
            shot = Shot(mix((-0.34, 1.52, 2.15), (0.05, 1.40, 1.92), v), mix((0.0, 0.99, 0.34), (0.0, 1.00, 0.34), v), 34,
                        focus=(0, 0.8, 0.3), reach=2.2)
            shot.look = shore.mix_looks(shore.DAY, shore.DUSK, 0.8)
            shot.add(put(ramayana.rama(t, "cup", nod=0.20, closed=True), ram, 0.0))
            back = ease((u - show - 1.2) / 0.6)
            shot.add(put(ramayana.squirrel(t, stripes=1.0, turn=2.0 * back, look_up=0.15 * back, tail="side"),
                         held + v3(0, -0.004, 0.0), math.pi, HAND * 1.06))
            shot.glows.append((tuple(held + v3(0, 0.15, -0.02)), 0.26, 0.55 + 0.25 * math.sin((u - show) * 5)))
        shot.add(shore.bridge(34))
        return shot

    def shot_moral(self, t, u, d) -> Shot:
        k = ease((u - d * 0.10) / (d * 0.72))
        hero = v3(0.20, 0, 0.80)
        shot = Shot(mix((0.42, 1.18, 4.15), (0.0, 2.20, 5.90), k), mix((0.10, 0.56, 0.3), (0.14, 0.12, -1.3), k), 41,
                    focus=(0, 0.2, -0.4), reach=6.0)
        shot.look = shore.DUSK
        perch = Soup()
        perch.add(rock((0, 0.07, 0), (0.27, 0.15, 0.24), np.random.default_rng(77), rough=0.14, levels=1),
                  rgb(178, 158, 138), 4)
        shot.add(put(perch, hero))
        hail = self.heard(8, "జై", 0.85)
        cheer = u > hail - 0.2
        hop = abs(math.sin((u - hail) * 7)) * 0.07 if cheer else 0.0
        proud = ease((u - 0.9) / 0.7)
        shot.add(put(ramayana.squirrel(t, stripes=1.0, turn=2.15 * proud, shut=(u % 2.8) > 2.66, tail="side"),
                     hero + v3(0, 0.205 + hop, 0), math.pi + 0.28, GROUND * 1.1))
        shot.add(put(ramayana.rama(t, "bless", nod=0.06), (-0.55, 0, -0.35), 0.32, 1.02))
        for i, (spot, yaw, kind) in enumerate((((0.85, 0, -0.45), -0.45, 0), ((1.35, 0, -1.25), -0.6, 1),
                                               ((0.20, 0.19, -3.0), 0.0, 2), ((0.95, 0.19, -5.2), -0.1, 3),
                                               ((-1.45, 0, -1.2), 0.5, 2))):
            jump = abs(math.sin((u * 6.5) + i * 1.7)) * 0.10 if cheer else 0.0
            shot.add(put(ramayana.monkey(t + i, kind, "cheer" if cheer else "fold", mouth=0.7 if cheer else 0.0),
                         v3(*spot) + v3(0, jump, 0), yaw, 0.95))
        shot.add(shore.bridge(56))
        if cheer:
            shot.add(cast.petals((u - hail) + 1.2, centre=(0, 0, 0.2), n=190))
        else:
            shot.add(cast.petals(u * 0.45, centre=(0, 0.2, -0.4), n=70))
        return shot

    def button_times(self) -> tuple[float, float]:
        """seconds into the last shot at which the button appears and the bell rings"""
        pop = self.heard(9, "లైక్", 0.5) - 0.15
        return pop, max(pop + 0.45, self.heard(9, "సబ్", 0.65))

    def shot_outro(self, t, u, d) -> Shot:
        k = ease(u / 1.3)
        hero = v3(0.20, 0, 0.80)
        shot = Shot(mix((0.0, 2.20, 5.90), (0.20, 0.92, 3.70), k), mix((0.14, 0.12, -1.3), (0.20, 0.58, 0.8), k),
                    41 - k, focus=(0, 0.2, -0.2), reach=5.0)
        shot.look = shore.DUSK
        perch = Soup()
        perch.add(rock((0, 0.07, 0), (0.27, 0.15, 0.24), np.random.default_rng(77), rough=0.14, levels=1),
                  rgb(178, 158, 138), 4)
        shot.add(put(perch, hero))
        about = ease((u - 0.15) / 0.6)  # it hops round to face us
        hop = math.sin(math.pi * about) * 0.16
        talking = 0.35 < u < d - 1.4
        shot.add(put(ramayana.squirrel(t, stripes=1.0, turn=2.15 * (1 - about), mouth=self.mouth(t) if talking else 0.0,
                                       wave=1.0 if u > 0.8 else 0.0, look_up=0.10 * about, tilt=0.07 * math.sin(u * 2.4),
                                       shut=(u % 2.4) > 2.28, tail="side"),
                     hero + v3(0, 0.205 + hop, 0), mix(math.pi + 0.28, math.tau - 0.12, about), GROUND * 1.1))
        shot.add(put(ramayana.rama(t, "bless", nod=0.06), mix((-0.55, 0, -0.35), (-0.36, 0, -0.45), k), 0.32, 1.02))
        calm = 1 - clamp(u / 1.6)
        for i, (spot, yaw, kind) in enumerate((((0.85, 0, -0.45), -0.45, 0), ((1.35, 0, -1.25), -0.6, 1),
                                               ((0.20, 0.19, -3.0), 0.0, 2), ((0.95, 0.19, -5.2), -0.1, 3),
                                               ((-1.45, 0, -1.2), 0.5, 2))):
            jump = abs(math.sin((u * 6.5) + i * 1.7)) * 0.10 * calm
            shot.add(put(ramayana.monkey(t + i, kind, "cheer", mouth=0.6 * calm), v3(*spot) + v3(0, jump, 0), yaw, 0.95))
        shot.add(shore.bridge(56))
        since = self.cuts[9] - self.cuts[8] - self.heard(8, "జై", 0.85) + u
        shot.add(cast.petals(since + 1.2, centre=(0, 0, 0.2), n=190))
        return shot

    SHOTS = ("hook", "bridge", "work", "mock", "answer", "lift", "rama", "stripes", "moral")

    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.SHOTS)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        shot = getattr(self, "shot_" + self.SHOTS[k])(t, u, d)
        vp = camera(shot.eye, shot.target, shot.fov)
        batches = [shore.water(t).arrays()] + [s.arrays() for s in shot.soups if s.items]
        look = {**shore.DAY, **shot.look}
        image = self.renderer.render(batches, vp, shot.eye, shot.focus, shot.reach, look, still=self.world)
        self.shine(image, vp, shot, t)
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        if k == 0:
            self.title.over(image, ease(t / 0.25) * ease((d - t) / 0.3))
        hail = self.cuts[8] + self.heard(8, "జై", 0.85)
        if k == 8 and self.ask and t > hail + 0.9:
            self.ask.over(image, ease((t - hail - 0.9) / 0.3))
        if k == 9:
            pop, ring = self.button_times()
            if u > pop:
                grow = ease((u - pop) / 0.3)
                size = grow * (1 + 0.18 * math.sin(math.pi * clamp((u - pop - 0.1) / 0.35)) + 0.025 * math.sin((u - pop) * 7))
                stamp(image, self.button, 540, 500, size)
                swing = 22 * math.sin((u - ring) * 24) * max(0.0, 1 - (u - ring) / 1.3) if u > ring else 0.0
                bell = self.bell.rotate(swing, resample=Image.BICUBIC, center=(self.bell.width / 2, 16))
                stamp(image, bell, 540 + 222 * size, 500, size * 0.95)
        return image


# ---------------------------------------------------------------- sound
def waves(n: int, rate: int) -> np.ndarray:
    """the sea: soft noise that swells and falls"""
    noise = np.fft.rfft(np.random.default_rng(12).standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / rate)
    noise *= np.exp(-(((freqs - 320) / 420) ** 2))
    out = np.fft.irfft(noise, n).astype(np.float32)
    t = np.arange(n) / rate
    swell = 0.35 + 0.65 * np.clip(np.sin(2 * np.pi * t / 6.5) * 0.5 + 0.5, 0, 1) ** 2
    out *= swell.astype(np.float32)
    return out / (float(np.sqrt(np.mean(out**2))) or 1.0)


def plop(rate: int, seed: int = 1, seconds: float = 0.45) -> np.ndarray:
    """a splash"""
    n = int(seconds * rate)
    noise = np.fft.rfft(np.random.default_rng(seed).standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / rate)
    noise *= np.exp(-(((freqs - 1900) / 1300) ** 2))
    out = np.fft.irfft(noise, n).astype(np.float32)
    t = np.arange(n) / rate
    out *= (np.exp(-t * 9) * np.clip(t / 0.012, 0, 1)).astype(np.float32)
    return out / (float(np.abs(out).max()) or 1.0)


def conch(rate: int, seconds: float = 2.4) -> np.ndarray:
    """a long soft shankha"""
    t = np.arange(int(seconds * rate)) / rate
    pitch = 233.0 * (1 + 0.035 * np.clip(1 - t / 0.35, 0, 1) * -1 + 0.004 * np.sin(2 * np.pi * 5.2 * t))
    phase = 2 * np.pi * np.cumsum(pitch) / rate
    out = sum(np.sin(k * phase) / k**1.25 for k in range(1, 9))
    env = np.clip(t / 0.4, 0, 1) * np.clip((seconds - t) / 0.7, 0, 1)
    out = (out * env).astype(np.float32)
    return out / (float(np.abs(out).max()) or 1.0)


def soundtrack(film: SquirrelFilm) -> np.ndarray:
    voice, rate, cuts = film.voice, film.rate, film.cuts
    n = len(voice)
    drone = np.zeros(n, np.float32)
    plucks = [tone(rate, 3.0, [(f * k, 1 / k**1.2) for k in range(1, 8)], 0.55, 0.05) for f in (220.0, 293.66, 293.66, 146.83)]
    for i in range(int(n / rate / 0.72) + 1):
        add(drone, rate, i * 0.72, plucks[i % 4], 0.5)
    drone *= 10 ** (-37 / 20) / (float(np.sqrt(np.mean(drone**2))) or 1.0)
    sea = waves(n, rate) * 10 ** (-41 / 20)
    track = voice + drone + sea

    bell = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.45), (f * 5.4, 0.2)], 2.8, 0.004)
            for f in (587.33, 739.99, 880.0, 1174.66)}
    add(track, rate, 0.04, bell[587.33], 0.08)
    for cut in cuts[1:-1]:
        add(track, rate, cut + 0.03, bell[880.0], 0.030)
    add(track, rate, 0.15, squeak(rate), 0.045)

    # stones falling as the bridge grows
    d = cuts[2] - cuts[1]
    every = max(0.42, (d - 1.0) / 14)
    for i in range(14):
        when = cuts[1] + 0.55 + i * every * 0.55
        if when < cuts[2] - 0.2:
            add(track, rate, when, plop(rate, 20 + i), 0.055)
    water = cuts[2] + film.work_cues()["water"] + 0.35
    add(track, rate, water, plop(rate, 3, 0.6), 0.11)
    add(track, rate, water + 0.42, plop(rate, 4), 0.06)
    add(track, rate, cuts[2] + 0.45, squeak(rate), 0.04)
    add(track, rate, cuts[5] - 0.45, squeak(rate), 0.03)

    # a warm swell for Rama's hands, and chimes as the stripes are drawn
    for when, seconds, level in ((cuts[5] + (cuts[6] - cuts[5]) * 0.55, cuts[7] - cuts[5] - (cuts[6] - cuts[5]) * 0.55, 0.030),):
        t = np.arange(int(seconds * rate)) / rate
        pad = sum(np.sin(2 * np.pi * f * t) for f in (293.66, 369.99, 440.0, 587.33)) / 4
        pad *= np.clip(t / 2.0, 0, 1) * np.clip((seconds - t) / 1.2, 0, 1)
        add(track, rate, when, pad.astype(np.float32), level * 2.2)
    d7 = cuts[8] - cuts[7]
    for i, f in enumerate((587.33, 739.99, 880.0, 1174.66, 880.0, 1174.66)):
        add(track, rate, cuts[7] + d7 * 0.12 + i * d7 * 0.07, bell[f], 0.045)
    hail = cuts[8] + film.heard(8, "జై", 0.85)
    for i, f in enumerate((587.33, 739.99, 880.0, 1174.66)):
        add(track, rate, hail + 0.75 + 0.14 * i, bell[f], 0.075)
    add(track, rate, hail + 0.85, conch(rate), 0.075)
    if film.outro:  # the button pops up, then the bell rings twice
        pop, ring = film.button_times()
        add(track, rate, cuts[9] + pop, tone(rate, 0.25, [(620.0, 1.0), (930.0, 0.5)], 16, 0.004), 0.10)
        ding = tone(rate, 1.4, [(1318.5, 1.0), (1318.5 * 2.76, 0.4)], 3.2, 0.003)
        for again in (0.0, 0.17):
            add(track, rate, cuts[9] + ring + again, ding, 0.085)
    fade = int(0.9 * rate)
    track[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return track


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-8) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    ap.add_argument("--outro", type=Path, help="the squirrel's line: makes the YouTube version")
    args = ap.parse_args()
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    voice, rate, starts = voice_track(args.voices, scenes)
    outro = None
    if args.outro:
        outro, outro_rate = narration.read(str(args.outro))
        if outro_rate != rate:
            raise SystemExit(f"{args.outro} is {outro_rate} Hz, the story voices are {rate} Hz")
    film = SquirrelFilm(voice, rate, starts, args.ss, outro)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            import cv2

            cv2.imwrite(str(args.stills / f"at_{t:06.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times], "cuts", [round(c, 2) for c in film.cuts])
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="squirrel_"))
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
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000", "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
