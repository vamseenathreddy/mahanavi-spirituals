"""The story of Upamanyu as a 3D cartoon: a mother's voice tells it, a second voice is Indra and Shiva.
The first twenty seconds are the hook. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.upamanyu_film --voices DIR --out film.mp4
  python3 -m channels.stories.toon.upamanyu_film --voices DIR --stills DIR [--at 1,2]

--voices holds aoede.wav and charon.wav (voice-sample workflow, --voice cast) and, for the YouTube
version, outro.wav (the "youtube_outro" line). TIMES marks each phrase in those two recordings.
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

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone, write_wav
from channels.stories.toon import cast, vamsha_cast
from channels.stories.toon import upamanyu_cast as up
from channels.stories.toon.engine import F32, Renderer, Soup, camera, rgb, ry, unit, v3
from channels.stories.toon.film import (
    FPS,
    Film,
    Shot,
    chunks,
    clamp,
    ease,
    encode,
    lettering,
    mix,
    put,
    timed,
)
from channels.stories.toon.squirrel_film import (
    bell_icon,
    levelled,
    stamp,
    stretched,
    subscribe_button,
)

STORY = Path(__file__).parents[1] / "upamanyu.json"
SAY_Y, TITLE_Y, MANTRA_Y = 1330, 420, 390

# (from, to) of every phrase in its voice recording, in story order
TIMES = {
    "confess": [(0.95, 1.77), (2.63, 3.86), (5.06, 5.93), (6.80, 8.05)],
    "hook": [(9.80, 11.62), (11.62, 13.29), (13.65, 15.39), (15.96, 16.78)],
    "taste": [(18.24, 19.90), (20.27, 22.11), (22.33, 23.51)],
    "flour": [(24.19, 26.32), (26.97, 29.38), (29.83, 31.03), (31.72, 33.92), (34.40, 34.76)],
    "mantra": [(35.99, 37.55), (38.26, 40.10), (40.37, 40.75), (40.75, 42.20)],
    "tapas": [(43.29, 46.05), (46.38, 47.57), (47.57, 48.46), (48.46, 49.34)],
    "test": [(50.30, 51.35), (51.76, 53.39), (53.39, 55.29)],
    "offer": [(0.00, 0.99), (1.41, 2.55), (3.03, 4.76)],
    "choice": [(56.31, 57.91), (58.39, 59.62), (59.85, 60.17)],
    "mock": [(5.38, 5.87), (6.62, 8.33), (8.33, 9.21), (9.63, 11.19)],
    "anger": [(61.10, 62.45), (63.02, 63.75), (63.75, 65.06)],
    "bless": [(12.24, 13.08), (13.76, 15.12), (15.93, 17.96)],
    "home": [(66.42, 67.07), (67.07, 68.33)],
    "moral": [(69.03, 72.26), (74.35, 75.60), (76.61, 79.17), (79.97, 81.09), (81.09, 82.22)],
    "outro": [(0.00, 1.71), (1.97, 3.51)],
}
# the longest pause kept after each phrase, inside a scene
PAUSES = {
    "confess": (0.3, 0.55, 0.3), "hook": (0.18, 0.2, 0.2), "flour": (0.42, 0.42, 0.55, 0.30), "mantra": (0.45, 0.3, 0.1),
    "mock": (0.45, 0.2, 0.35), "bless": (0.55, 0.6), "home": (0.2,), "moral": (0.8, 0.62, 0.4, 0.0),
}
GAPS = {"confess": 0.34, "hook": 0.45, "mantra": 0.36, "test": 0.36, "anger": 0.36, "home": 0.50}  # after a scene
SLOW = {"tapas": 0.90, "test": 0.94, "home": 0.90}  # lines the voice hurried through
LEAD, TAIL = 0.08, 1.75

WHITE, YELLOW = (255, 255, 255, 255), (255, 214, 46, 255)
INDRA, SHIVA_SAYS, BOY_SAYS, AMMA_SAYS = (255, 170, 66, 255), (150, 232, 255, 255), (176, 255, 140, 255), (255, 196, 214, 255)
SPEAKER = {"offer": INDRA, "mock": INDRA, "bless": SHIVA_SAYS}
QUOTES = {"నా బిడ్డని": AMMA_SAYS, "నేను మోసం": AMMA_SAYS, "పాలిచ్చేది": AMMA_SAYS, "అమ్మా, ఇవి": BOY_SAYS,
          "శివభక్తి": BOY_SAYS, "నా శివుడిని": BOY_SAYS, "ఒక్క మాట": BOY_SAYS}
KEY_WORDS = ("మోసం", "దేవతలనే", "శ్రీకృష్ణుడికే", "గురువ", "ఉపమన్యు", "నమః", "మండిపోయాయి", "పాల సముద్రం", "మంత్రం")


# ---------------------------------------------------------------- the voices
def voice_track(folder: Path, scenes: list[dict]):
    """the phrases cut out of the two recordings and laid end to end. Returns the sound, its rate and, for
    each scene, the (start, end) of every phrase in the new clip"""
    clips, rate = {}, 0
    for voice in dict.fromkeys(s["voice"] for s in scenes):
        clips[voice], rate = narration.read(str(folder / f"{voice.lower()}.wav"))
    out, said, at = [np.zeros(int(LEAD * rate), np.float32)], {}, LEAD
    for n, scene in enumerate(scenes):
        key, clip = scene["key"], clips[scene["voice"]]
        times, pauses = TIMES[key], PAUSES.get(key, ())
        if len(times) != len(scene["phrases"]):
            raise SystemExit(f"{key}: {len(times)} times for {len(scene['phrases'])} phrases")
        piece, marks = scene_sound(clip, rate, times, pauses, SLOW.get(key, 1.0))
        said[key] = [(at + a, at + b) for a, b in marks]
        out.append(piece)
        at += len(piece) / rate
        if n < len(scenes) - 1:
            gap = GAPS.get(key, 0.27)
            out.append(np.zeros(int(gap * rate), np.float32))
            at += len(out[-1]) / rate
    out.append(np.zeros(int(TAIL * rate), np.float32))
    return np.concatenate(out).astype(np.float32), rate, said


def scene_sound(clip: np.ndarray, rate: int, times, pauses, tempo: float):
    """one scene's phrases with their pauses trimmed; returns the sound and each phrase's (start, end) in it"""
    groups: list[list[int]] = [[0]]
    for i in range(1, len(times)):
        if times[i][0] - times[i - 1][1] < 0.04:  # no pause between them: one piece
            groups[-1].append(i)
        else:
            groups.append([i])
    before, after = 0.03, 0.07
    parts, marks, at = [], [None] * len(times), 0.0
    for g, group in enumerate(groups):
        a, b = times[group[0]][0], times[group[-1]][1]
        piece = clip[max(0, int((a - before) * rate)): int((b + after) * rate)].copy()
        fade = int(0.008 * rate)
        piece[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        piece[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        piece = stretched(piece, rate, tempo)
        for i in group:
            marks[i] = (at + (times[i][0] - a + before) / tempo, at + (times[i][1] - a + before) / tempo)
        parts.append(piece)
        at += len(piece) / rate
        if g < len(groups) - 1:
            last = group[-1]
            source = times[last + 1][0] - times[last][1]
            keep = min(source, pauses[last] if last < len(pauses) else 0.4)
            quiet = np.zeros(int(max(0.02, keep - before - after) * rate), np.float32)
            parts.append(quiet)
            at += len(quiet) / rate
    return levelled(np.concatenate(parts), rate), marks


# ---------------------------------------------------------------- light
def look(sun=(0.56, 0.50, 0.40), sky=(0.60, 0.66, 0.78), ground=(0.56, 0.47, 0.42), top=(128, 190, 232), low=(226, 240, 240),
         fog=(188, 215, 228), start=9.0, scale=30.0, to_sun=None) -> dict:
    out = {"sun": v3(*sun), "sky_light": v3(*sky), "ground_light": v3(*ground), "top": rgb(*top), "low": rgb(*low),
           "fog": rgb(*fog), "fog_start": start, "fog_scale": scale}
    if to_sun is not None:
        out["to_sun"] = unit(v3(*to_sun))
    return out


DAY = look(sun=(0.60, 0.52, 0.38), top=(110, 178, 236), low=(232, 242, 236), fog=(206, 224, 222), start=10, scale=34)
DUSK = look(sun=(0.70, 0.42, 0.22), sky=(0.46, 0.40, 0.62), ground=(0.46, 0.32, 0.28), top=(48, 36, 96), low=(236, 130, 90),
            fog=(128, 82, 108), start=7, scale=26, to_sun=(-0.75, 0.42, 0.50))
NIGHT = look(sun=(0.46, 0.42, 0.56), sky=(0.46, 0.48, 0.70), ground=(0.40, 0.32, 0.36), top=(10, 14, 46), low=(62, 72, 136),
             fog=(52, 60, 108), start=8, scale=30, to_sun=(0.5, 0.70, 0.45))
FIRE = look(sun=(0.86, 0.36, 0.12), sky=(0.72, 0.30, 0.22), ground=(0.60, 0.26, 0.14), top=(92, 10, 16), low=(255, 126, 34),
            fog=(196, 74, 36), start=5, scale=22, to_sun=(-0.45, 0.45, 0.60))
HEAVEN = look(sun=(0.60, 0.50, 0.40), sky=(0.68, 0.62, 0.82), ground=(0.62, 0.50, 0.50), top=(84, 108, 212), low=(255, 204, 168),
              fog=(240, 196, 196), start=10, scale=30)
GOLDEN = look(sun=(0.68, 0.54, 0.30), sky=(0.72, 0.66, 0.70), ground=(0.64, 0.52, 0.40), top=(96, 138, 228), low=(255, 222, 150),
              fog=(255, 216, 168), start=11, scale=40)
SEA = look(sun=(0.52, 0.40, 0.22), sky=(0.56, 0.56, 0.72), ground=(0.52, 0.44, 0.40), top=(92, 132, 224), low=(255, 214, 146),
           fog=(255, 214, 170), start=12, scale=44)
DARSHAN = dict(GOLDEN, to_sun=unit(v3(0.12, 0.60, 0.80)))
STORM = look(sun=(0.52, 0.38, 0.50), sky=(0.46, 0.42, 0.62), ground=(0.42, 0.34, 0.42), top=(40, 30, 74), low=(148, 108, 150),
             fog=(104, 82, 122), start=8, scale=28)


# ---------------------------------------------------------------- sets that never move
def home_set() -> Soup:
    s = up.ground(grass=rgb(118, 150, 62), seed=3)
    s.extend(up.hut((-1.55, 0, -2.35), 1.0, seed=2))
    s.extend(up.tree((1.75, 0, -2.9), 1.15, seed=4))
    s.extend(up.tree((-4.4, 0, -6.0), 1.5, seed=9))
    s.extend(up.tree((4.6, 0, -7.5), 1.7, seed=12))
    s.extend(up.pot((1.25, 0, -1.25), k=1.15))
    s.extend(up.pot((1.56, 0, -1.02), k=0.8))
    s.extend(up.pot((-0.78, 0, -1.40), k=0.9))
    tulasi = Soup()  # the holy basil on its little pillar
    tulasi.add(up.box((0, 0.20, 0), (0.30, 0.40, 0.30)), rgb(222, 120, 66))
    tulasi.add(up.box((0, 0.42, 0), (0.38, 0.06, 0.38)), rgb(250, 232, 196))
    rng = np.random.default_rng(6)
    oid = None
    for _ in range(36):
        p = v3(rng.normal(0, 0.075), 0.56 + rng.uniform(-0.07, 0.17), rng.normal(0, 0.075))
        oid = tulasi.add(cast.ball(p, (0.045, 0.030, 0.045), detail=(8, 6)), rgb(66, 134, 56) * rng.uniform(0.85, 1.15), 7, oid=oid)
    s.extend(up.moved(tulasi, (-1.02, 0, -0.55)))
    return s


def uncle_set() -> Soup:
    s = up.ground(colour=rgb(188, 150, 96), grass=rgb(128, 158, 60), seed=17)
    s.extend(up.hut((1.45, 0, -2.45), 1.05, seed=5))
    s.extend(up.tree((-1.9, 0, -3.1), 1.2, seed=21))
    s.extend(up.tree((4.2, 0, -6.5), 1.6, seed=22))
    s.extend(up.pot((0.62, 0, -1.15), colour=up.BRASS, k=0.9))
    hay = Soup()
    rng = np.random.default_rng(3)
    hay.add(cast.ball((0, 0.16, 0), (0.45, 0.24, 0.36)), rgb(224, 180, 76), 7)
    for _ in range(70):
        a = rng.uniform(0, 2 * math.pi)
        p = v3(math.cos(a) * 0.42 * rng.uniform(0.3, 1), rng.uniform(0.15, 0.40), math.sin(a) * 0.32 * rng.uniform(0.3, 1))
        hay.add(cast.capsule(p, p + v3(rng.uniform(-0.12, 0.12), 0.07, rng.uniform(-0.1, 0.1)), 0.008, 0.004, sides=5),
                rgb(236, 196, 90), 7)
    s.extend(up.moved(hay, (-1.35, 0, -1.55)))
    return s


def guru_set() -> Soup:
    s = up.ground(colour=rgb(160, 130, 92), grass=rgb(112, 146, 66), seed=29)
    s.extend(up.tree((-0.55, 0, -2.5), 1.55, seed=41, leaf=rgb(70, 132, 72)))
    s.extend(up.tree((2.9, 0, -5.0), 1.5, seed=42))
    s.extend(up.tree((-3.3, 0, -5.5), 1.7, seed=43))
    s.extend(up.dais((-0.26, 0, -0.62), 1.0))
    return s


def far_peaks() -> Soup:
    s = Soup()
    rng = np.random.default_rng(14)
    for x, z, r, h in ((-20, -55, 14, 11), (2, -70, 18, 17), (22, -58, 13, 10), (-42, -48, 12, 8), (40, -50, 12, 9)):
        s.extend(cast._mountain(rng, x, z, r, h))
    return s


# ---------------------------------------------------------------- the film
def kneel_local(world, pos, yaw: float, lean: float = 0.0) -> np.ndarray:
    """where a kneeling woman's hand must be given so that it ends up at a point of the scene"""
    p = ry(-yaw) @ (np.asarray(world, F32) - np.asarray(pos, F32))
    p = p - v3(0, -0.300, -0.030) - v3(0, 0.70, 0)
    a = -(0.20 + lean)
    c, s = math.cos(a), math.sin(a)
    return v3(p[0], c * p[1] - s * p[2], s * p[1] + c * p[2]) + v3(0, 0.70, 0)


class UpamanyuFilm(Film):
    def __init__(self, voice: np.ndarray, rate: int, said: dict, ss: float = 1.5, outro: np.ndarray | None = None):
        self.voice, self.rate, self.said = voice, rate, said
        self.length = len(voice) / rate
        self.renderer = Renderer(ss=ss)
        scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
        self.sets = {"home": home_set().arrays(), "uncle": uncle_set().arrays(), "hills": cast.kailasa().arrays(),
                     "guru": guru_set().arrays(), "peaks": far_peaks().arrays(), "sky": None}
        self.words = []
        for scene in scenes:
            key = scene["key"]
            for phrase, (a, b) in zip(scene["phrases"], said[key], strict=True):
                colour = SPEAKER.get(key)
                if colour is None:
                    colour = next((c for start, c in QUOTES.items() if phrase.startswith(start)),
                                  YELLOW if any(w in phrase for w in KEY_WORDS) else WHITE)
                size = 112 if key in ("confess", "hook") or any(w in phrase for w in KEY_WORDS) else 98
                for start, end, text in timed(voice, rate, a, b, chunks(phrase)):
                    if key == "mantra" and text.startswith("నమః"):  # it stands large above them instead
                        continue
                    self.words.append([start, end, lettering(text, SAY_Y, size, colour)])
        self.words.sort(key=lambda w: w[0])
        for one, following in itertools.pairwise(self.words):  # a word stays until the next, if that is soon
            one[1] = following[0] if following[0] - one[1] < 0.45 else one[1] + 0.30
        self.words[-1][1] = self.length
        self.title = lettering("ఉపమన్యుడు", TITLE_Y, 150, YELLOW)
        self.mantra = lettering("నమః శివాయ", MANTRA_Y, 134, (255, 228, 120, 255))
        self.om = lettering("ఓం నమః శివాయ", TITLE_Y, 112, YELLOW)
        self.ask = lettering(reels.ASK, 1460, 54, YELLOW)
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))
        self.plan()
        self.outro = outro is not None
        if outro is not None:
            self.add_outro(outro)

    # ------------------------------------------------ when each shot starts
    def at(self, key: str, i: int = 0) -> float:
        return self.said[key][i][0]

    def plan(self) -> None:
        s = self.at
        starts = [
            ("face", 0.0), ("sip", s("confess", 2) - 0.12),
            ("meditate_flash", s("hook") - 0.12), ("devas_flash", s("hook", 1) - 0.08), ("krishna_flash", s("hook", 2) - 0.08),
            ("title", s("hook", 3) - 0.08),
            ("uncle", s("taste") - 0.18), ("ask", s("flour") - 0.15), ("mix", s("flour", 1) - 0.12), ("fake", s("flour", 2) - 0.12),
            ("grief", s("mantra") - 0.18), ("teach", s("mantra", 1) - 0.15),
            ("climb", s("tapas") - 0.15), ("penance", s("tapas", 1) - 0.12), ("heat", s("tapas", 2) - 0.08),
            ("plead", s("test") - 0.18), ("arrive", s("test", 2) - 0.12),
            ("offer", s("offer") - 0.14), ("choice", s("choice") - 0.14), ("mock", s("mock") - 0.14),
            ("anger", s("anger") - 0.16), ("reveal", s("bless") - 0.16), ("sea", s("bless", 2) - 0.12),
            ("run", s("home") - 0.18), ("give", s("moral") - 0.20), ("touch", s("moral", 1) - 0.18), ("guru", s("moral", 2) - 0.20),
        ]
        self.SHOTS = tuple(name for name, _ in starts)
        self.cuts = [start for _, start in starts] + [self.length]

    def add_outro(self, clip: np.ndarray) -> None:
        """the YouTube ending: the boy and his mother ask for a subscribe (clip is at the voices' rate)"""
        line = json.loads(STORY.read_text(encoding="utf-8"))["youtube_outro"]
        rate = self.rate
        piece, marks = scene_sound(clip, rate, TIMES["outro"], (0.25,), 1.0)
        start = self.length - 0.6
        cut = int(start * rate)
        self.voice = np.concatenate([self.voice[:cut], piece, np.zeros(int(1.3 * rate), np.float32)]).astype(np.float32)
        self.length = len(self.voice) / rate
        self.cuts[-1] = start - 0.15
        self.cuts.append(self.length)
        self.SHOTS = (*self.SHOTS, "outro")
        self.ask = None  # "follow" is for Facebook and Instagram
        self.words[-1][1] = start - 0.15
        for i, (phrase, (a, b)) in enumerate(zip(line["phrases"], marks, strict=True)):
            end = start + marks[i + 1][0] if i + 1 < len(marks) else self.length
            colour = YELLOW if "సబ్" in phrase else SHIVA_SAYS
            self.words.append([start + a, end, lettering(phrase, SAY_Y, 100 if "సబ్" in phrase else 92, colour)])
        self.button, self.bell = subscribe_button(), bell_icon()

    def heard(self, key: str, i: int = 0) -> float:
        """seconds into the running shot at which a phrase starts"""
        return self.at(key, i) - self.begin

    def mouth(self, t: float) -> float:
        n = int(self.rate * 0.03)
        i = max(0, int(t * self.rate) - n // 2)
        piece = self.voice[i: i + n]
        if not piece.size:
            return 0.0
        db = 20 * math.log10(float(np.sqrt(np.mean(piece**2))) + 1e-9)
        return clamp((db + 36) / 20)

    def speaking(self, key: str, i: int, t: float) -> float:
        a, b = self.said[key][i]
        return self.mouth(t) if a - 0.02 <= t <= b + 0.05 else 0.0

    # ------------------------------------------------ the hook
    def shot_face(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.16, 1.40, 1.16), (0.06, 1.37, 1.36), k), mix((0.0, 1.265, 0.0), (0.0, 1.255, 0.0), k), 34,
                    focus=(0, 1.0, 0), reach=2.6)
        shot.set, shot.look = "home", DUSK
        talk = self.speaking("confess", 0, t) + self.speaking("confess", 1, t)
        shot.add(put(up.mother(t, "chest", "down", mouth=talk, smile=0.0, sad=1.0, tears=1.0, nod=0.10, tilt=0.07,
                               closed=1.05 < u < 1.45), (0, 0, 0), 0.06))
        shot.add(put(up.drops(t, (0, 0, -0.9), n=26, spread=0.9, high=1.6, seed=21), (0, 0.3, -0.2), 0.0, 0.32))
        shot.glows.append(((-0.72, 1.22, -0.55), 0.24, 0.55))
        shot.add(put(cast.diya(t, 0.4), (-0.72, 1.06, -0.55), 0.0, 1.0))
        return shot

    def shot_sip(self, t, u, d) -> Shot:
        k = ease(u / d)
        drink = ease((u - 0.55) / 0.7)
        shot = Shot(mix((0.10, 0.88, 1.60), (0.52, 1.14, 2.55), k), mix((0.03, 0.78, 0.15), (0.0, 0.74, -0.08), k), 36,
                    focus=(0, 0.6, 0), reach=2.6)
        shot.set, shot.look = "home", DUSK
        boy_at, yaw = v3(0.08, 0, 0.26), -0.28
        mouth_y = 0.783
        tip = 0.05 * drink
        cup = v3(0, 0.612 + (mouth_y - 0.055 - 0.612) * drink + tip, 0.235 - 0.045 * drink)
        hands = [v3(sx * 0.066, cup[1] - 0.004, cup[2]) for sx in (-1, 1)]
        child = up.boy(t, "hold", "hold", closed=drink > 0.6, smile=1.0, nod=-0.14 * drink, left_at=hands[0], right_at=hands[1],
                       milk=False)
        child.extend(up.bowl((0, float(cup[1]) - 0.020, float(cup[2])), level=0.9 - 0.3 * drink))
        shot.add(put(child, boy_at, yaw))
        shot.add(put(up.mother(t, "chest", "down", legs="kneel", smile=0.15, sad=0.9, tears=1.0, nod=0.22, tilt=-0.10,
                               mouth=self.speaking("confess", 2, t) + self.speaking("confess", 3, t)),
                     (-0.40, 0, -0.30), 0.55))
        shot.add(put(cast.diya(t, 1.1), (0.70, 0.0, -0.15), 0.0, 1.2))
        shot.glows.append(((0.70, 0.20, -0.15), 0.20, 0.55))
        return shot

    def meditating(self, t, shot, *, at=(-0.17, 0, 0.05), yaw=0.55, closed=True, linga=True, aura=1.0, **kw):
        """the boy at his penance in front of the clay linga"""
        shot.add(put(up.boy(t, "namaste", "namaste", legs="sit", closed=closed, ash=True, rudraksha=True,
                            smile=kw.pop("smile", 0.5), **kw), at, yaw))
        if linga:
            shot.add(put(up.linga(), (0.30, 0, 0.44), -0.35, 0.95))
        if aura > 0:
            shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.30, 28), (at[0] - 0.05, 0.60, at[2] - 0.16), 0.0, 1.0))
            shot.glows.append(((at[0], 0.62, at[2] - 0.1), 0.45, 0.5 * aura))

    def shot_meditate_flash(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.34, 0.95, 2.75), (0.02, 0.76, 2.05), k), mix((0.0, 0.52, 0.10), (-0.06, 0.55, 0.08), k), 38,
                    focus=(0, 0.3, 0), reach=3.0)
        shot.set, shot.look = "hills", NIGHT
        self.meditating(t, shot, aura=1.2)
        shot.add(up.rings((-0.17, 0.02, 0.05), u + 0.6, rgb(150, 190, 255), n=3, r0=0.3, r1=1.4))
        shot.add(vamsha_cast.stars(seed=4, n=170, z=-14.0, wide=10, low=1.5, high=12))
        return shot

    def devas(self, t, shot, *, shake=0.0, spots=(((-0.50, 0, 0.05), 0.42), ((0.02, 0, -0.42), 0.0), ((0.54, 0, 0.08), -0.42))):
        colours = ((rgb(236, 190, 60), rgb(196, 40, 40)), (rgb(40, 140, 110), rgb(240, 130, 40)), (rgb(200, 60, 120), rgb(60, 80, 180)))
        for i, ((at, yaw), (dhoti, sash)) in enumerate(zip(spots, colours, strict=True)):
            jitter = v3(math.sin(u_ := t * 47 + i * 2) * shake, 0, math.cos(u_ * 1.3) * shake)
            god = vamsha_cast.person(t + i, "fold", "fold", dhoti=dhoti, sash=sash, crown_k=0.85, garland=i == 1,
                                     open_mouth=0.55 if shake else 0.0, nod=-0.12 if shake else 0.06)
            shot.add(put(god, v3(*at) + jitter, yaw, 0.82))

    def shot_devas_flash(self, t, u, d) -> Shot:
        shake = 0.022
        wobble = v3(math.sin(u * 61) * 0.018, math.cos(u * 53) * 0.018, 0)
        k = ease(u / d)
        shot = Shot(mix((0.0, 1.35, 4.4), (0.0, 1.30, 3.7), k) + wobble, v3(0, 0.98, -0.1) + wobble, 40,
                    focus=(0, 0.6, 0), reach=3.6)
        shot.set, shot.look = "sky", FIRE
        self.devas(t, shot, shake=shake)
        shot.add(vamsha_cast.clouds_under(t, 0.05, seed=12, n=34, z=-0.3, wide=2.6, colour=(255, 196, 160)))
        shot.add(up.embers(t + 2, 1.0, n=150))
        return shot

    def guru_tableau(self, t, shot, *, petals: float = 0.0):
        shot.add(put(up.sage_upamanyu(t), (-0.26, 0.33, -0.62), 0.42))
        shot.add(put(up.krishna(t, nod=0.34, closed=True), (0.46, 0, 0.05), -1.05, 0.92))
        shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.40, 34), (-0.30, 1.28, -0.86), 0.0, 1.0))
        shot.glows.append(((-0.28, 1.25, -0.80), 0.55, 0.40))
        if petals > 0:
            # none falls across a face
            shot.add(cast.petals(petals, centre=(0, 0, -0.3), n=140, keep=lambda p: p[2] < -0.75 or abs(p[0] - 0.1) > 0.85 or p[1] < 0.45))

    def shot_krishna_flash(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.55, 1.20, 3.45), (0.36, 1.08, 2.80), k), mix((0.08, 0.72, -0.20), (0.08, 0.74, -0.20), k), 40,
                    focus=(0, 0.6, -0.2), reach=3.2)
        shot.set, shot.look = "guru", GOLDEN
        self.guru_tableau(t, shot, petals=u + 0.8)
        return shot

    def shot_title(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.0, 1.05, 5.0), (0.0, 1.10, 4.35), k), mix((0, 1.45, -0.4), (0, 1.40, -0.4), k), 40,
                    focus=(0, 0.8, -0.4), reach=3.8)
        shot.set, shot.look = "hills", DARSHAN
        come = ease(u / (d * 0.85))
        y = 1.75 - 1.0 * come
        shot.add(put(cast.shiva(t, closed=False, pose="bless"), (0.0, y, -0.55), 0.0, 0.92))
        shot.add(vamsha_cast.clouds_under(t, y + 0.02, seed=6, n=8, z=-0.45, wide=0.75))
        shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.72, 40), (0.0, y + 0.98, -0.90), 0.0, 1.0))
        shot.glows.append(((0.0, y + 0.95, -0.80), 0.95, 0.75))
        shot.flash = 0.85 * max(0.0, 1 - u / 0.28)
        return shot

    # ------------------------------------------------ the story
    def shot_uncle(self, t, u, d) -> Shot:
        k = ease(u / d)
        sip = self.heard("taste", 2)
        shot = Shot(mix((-0.30, 1.35, 4.4), (0.34, 1.02, 2.65), k), mix((-0.20, 0.72, -0.2), (0.06, 0.68, 0.0), k), 40,
                    focus=(0, 0.4, 0), reach=4.0)
        shot.set, shot.look = "uncle", DAY
        shot.add(put(up.cow(t), (-0.86, 0, -0.55), 0.92, 0.92))
        shot.add(put(up.cow(t + 1.7, calf=True), (-0.45, 0, -1.25), 0.55, 1.0))
        man = vamsha_cast.person(t, "down", "bless", dhoti=rgb(240, 236, 224), sash=rgb(46, 120, 96), crown_k=0)
        shot.add(put(man, (0.56, 0, -1.10), -0.36, 0.92))
        drinking = ease((u - sip + 0.25) / 0.45) * (1 - ease((u - sip - 0.85) / 0.35))
        cup = v3(0, 0.600 + 0.135 * drinking, 0.230 - 0.035 * drinking)
        hands = [v3(sx * 0.062, cup[1] - 0.004, cup[2]) for sx in (-1, 1)]
        after = u > sip + 0.95
        child = up.boy(t, "hold", "hold", closed=drinking > 0.6, smile=1.0, nod=-0.14 * drinking, left_at=hands[0],
                       right_at=hands[1], milk=after, turn=0.0, tilt=0.09 * math.sin(u * 6) if after else 0.0)
        child.extend(up.bowl((0, float(cup[1]) - 0.020, float(cup[2])), level=0.9 if not after else 0.25, size=0.86))
        hop = abs(math.sin((u - sip - 0.95) * 8)) * 0.045 if after else 0.0
        shot.add(put(child, (0.14, hop, 0.34), -0.18))
        if after:
            shot.glows.append(((0.14, 0.85 + hop, 0.45), 0.20, 0.35))
        return shot

    def shot_ask(self, t, u, d) -> Shot:
        k = ease(u / d)
        go = ease(u / 1.05)
        shot = Shot(mix((-0.55, 1.20, 3.75), (-0.05, 1.12, 3.15), k), mix((-0.22, 0.80, 0), (0.04, 0.82, 0), k), 40,
                    focus=(0, 0.5, 0), reach=3.4)
        shot.set, shot.look = "home", DAY
        start, stop = v3(-1.55, 0, 0.40), v3(-0.18, 0, 0.10)
        where = mix(start, stop, go)
        running = go < 0.97
        arrived = not running
        reach = "reach" if arrived else "down"
        shot.add(put(up.boy(t, reach, reach, walk=u * 15 if running else 0.0, mouth=self.mouth(t) * 0.7 if arrived else 0.0,
                            smile=1.0, nod=-0.30 if arrived else 0.0),
                     where + v3(0, abs(math.sin(u * 7)) * 0.07 if arrived else 0.0, 0), 1.10 if arrived else 1.55))
        shot.add(put(up.mother(t, "down", "down", smile=0.6, sad=0.2, nod=0.34, turn=0.0), (0.40, 0, -0.05), -1.05))
        return shot

    def shot_mix(self, t, u, d) -> Shot:
        k = ease(u / d)
        fill = ease((u - 0.35) / (d * 0.55))
        shot = Shot(mix((0.45, 1.66, 2.95), (0.16, 1.48, 2.48), k), mix((-0.06, 0.50, 0.15), (-0.02, 0.46, 0.20), k), 40,
                    focus=(0, 0.3, 0.2), reach=2.8)
        shot.set, shot.look = "home", DAY
        shot.add(put(up.grinder((0, 0, 0)), (-0.02, 0, 0.36), 0.0))
        pos, yaw = v3(0.02, 0, -0.14), 0.0
        stir = v3(0.34 + 0.045 * math.cos(u * 9), 0.22, 0.34 + 0.040 * math.sin(u * 9))
        roll = v3(-0.10 + 0.03 * math.sin(u * 7), 0.17, 0.33)
        shot.add(put(up.mother(t, "low", "low", legs="kneel", smile=0.2, sad=0.75, tears=0.4, nod=0.30,
                               left_at=kneel_local(roll, pos, yaw), right_at=kneel_local(stir, pos, yaw)), pos, yaw))
        shot.add(up.bowl((0.34, 0.0, 0.34), level=0.15 + 0.85 * fill, colour=up.CLAY, size=1.35))
        if fill < 0.96:  # the flour water swirls
            swirl = v3(0.34 + 0.05 * math.cos(u * 9 + 2), 0.062 + 0.02 * fill, 0.34 + 0.05 * math.sin(u * 9 + 2))
            drop = Soup()
            drop.add(cast.ball(swirl, (0.022, 0.008, 0.022), detail=(8, 6)), up.MILK, cast.FLAT)
            shot.add(drop)
        shot.add(put(up.boy(t, "lap", "lap", legs="sit", smile=1.0, turn=-0.2, nod=0.05, tilt=0.06 * math.sin(u * 3)),
                     (-0.25, 0, 0.72), 0.85))
        return shot

    def shot_fake(self, t, u, d) -> Shot:
        k = ease(u / d)
        lower = self.heard("flour", 3) - 0.35
        drink = ease((u - 0.10) / 0.40) * (1 - ease((u - lower) / 0.40))
        sad = ease((u - lower) / 0.5)
        say = self.speaking("flour", 3, t)
        shot = Shot(mix((0.20, 0.98, 2.05), (0.03, 0.90, 1.66), k), mix((-0.05, 0.74, 0.08), (0.02, 0.75, 0.12), k), 36,
                    focus=(0, 0.6, 0), reach=2.6)
        shot.set, shot.look = "home", DAY
        cup = v3(0, 0.560 + 0.175 * drink, 0.250 - 0.055 * drink)
        hands = [v3(sx * 0.066, cup[1] - 0.004, cup[2]) for sx in (-1, 1)]
        child = up.boy(t, "hold", "hold", closed=drink > 0.6, mouth=say, smile=0.8 - 0.7 * sad, sad=0.95 * sad,
                       tears=0.8 * sad, nod=-0.14 * drink - 0.10 * sad, turn=-0.42 * sad, left_at=hands[0], right_at=hands[1])
        child.extend(up.bowl((0, float(cup[1]) - 0.020, float(cup[2])), level=0.85 - 0.3 * clamp((u - 0.5) / 0.6), colour=up.CLAY))
        shot.add(put(child, (0.04, 0, 0.14), 0.14))
        shot.add(put(up.mother(t, "chest", "down", legs="kneel", smile=0.2, sad=0.4 + 0.6 * sad, tears=sad, nod=0.18 + 0.1 * sad,
                               tilt=-0.08), (-0.36, 0, -0.36), 0.60))
        return shot

    def shot_grief(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.20, 1.08, 1.55), (-0.08, 1.05, 1.30), k), mix((0.0, 0.93, 0.05), (0.0, 0.95, 0.05), k), 34,
                    focus=(0, 0.8, 0), reach=2.4)
        shot.set, shot.look = "home", DUSK
        shot.add(put(up.mother(t, "chest", "chest", legs="kneel", smile=0.0, sad=1.0, tears=1.0, closed=u > d * 0.45,
                               nod=0.16, tilt=0.06 * ease(u / d)), (0, 0, 0), -0.10))
        return shot

    def shot_teach(self, t, u, d) -> Shot:
        k = ease(u / d)
        point = self.heard("mantra", 1)
        pray = self.heard("mantra", 3) - 0.2
        praying = u > pray
        shot = Shot(mix((0.20, 1.02, 3.25), (0.0, 1.10, 2.85), k), mix((0.02, 0.86, 0), (0.02, 0.92, 0), k), 40,
                    focus=(0, 0.6, 0), reach=3.0)
        shot.set, shot.look = "home", DUSK
        amma, yaw = v3(0.36, 0, -0.04), -0.82
        arms = ("chest", "chest") if praying else ("raise", "chest") if u < self.heard("mantra", 2) else ("chest", "chest")
        say = self.speaking("mantra", 1, t) + (self.speaking("mantra", 3, t) if praying else 0.0)
        shot.add(put(up.mother(t, *arms, legs="kneel", mouth=say, smile=0.55, sad=0.35, tears=0.6,
                               nod=-0.22 if point < u < point + 1.2 else 0.10, closed=praying), amma, yaw))
        shot.add(put(up.boy(t, "namaste" if praying else "down", "namaste" if praying else "down", smile=0.8,
                            mouth=self.speaking("mantra", 3, t), closed=praying, ash=praying, nod=-0.28 if not praying else 0.0,
                            turn=0.0), (-0.32, 0, 0.10), 0.95))
        if praying:
            shot.glows.append(((0.0, 0.95, 0.05), 0.55, 0.5 * ease((u - pray) / 0.4)))
            shot.add(up.rings((0.02, 0.03, 0.05), u - pray, rgb(255, 214, 120), n=3, r0=0.4, r1=1.6))
        return shot

    def shot_climb(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.55, 0.70, 3.55), (0.30, 1.30, 3.85), k), mix((-0.05, 0.85, -1.0), (-0.05, 1.45, -2.6), k), 46,
                    focus=(0, 0.3, 0), reach=4.5)
        shot.set, shot.look = "hills", look(sun=(0.62, 0.48, 0.36), top=(84, 130, 214), low=(255, 214, 180), fog=(214, 208, 226),
                                            start=14, scale=60)
        go = u / d
        where = mix((0.45, 0, 1.45), (-0.10, 0, -0.55), go)
        shot.add(put(up.boy(t, "down", "down", walk=u * 9, ash=True, rudraksha=True), where, math.pi + 0.38))
        return shot

    def shot_penance(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.75, 0.90, 2.35), (0.10, 0.86, 2.10), k), mix((0.0, 0.50, 0.10), (-0.04, 0.52, 0.10), k), 38,
                    focus=(0, 0.3, 0), reach=3.0)
        shot.set, shot.look = "hills", look(sun=(0.60, 0.48, 0.38), top=(78, 120, 206), low=(255, 210, 190), fog=(214, 206, 228),
                                            start=12, scale=44)
        self.meditating(t, shot, aura=0.6 * ease(u / d))
        return shot

    def shot_heat(self, t, u, d) -> Shot:
        k = ease(u / d)
        burst = self.heard("tapas", 3)
        hot = ease((u - burst + 0.1) / 0.3)
        shake = hot * (1 - clamp((u - burst - 0.9) / 0.5))
        wobble = v3(math.sin(u * 59) * 0.02 * shake, math.cos(u * 47) * 0.02 * shake, 0)
        shot = Shot(mix((0.16, 0.80, 2.00), (0.10, 1.65, 4.3), k) + wobble, mix((-0.08, 0.55, 0.05), (-0.05, 0.95, 0.0), k) + wobble,
                    40, focus=(0, 0.3, 0), reach=4.0)
        shot.set, shot.look = "hills", FIRE
        self.meditating(t, shot, aura=0.8)
        shot.add(up.rings((-0.17, 0.03, 0.05), u * 1.6, rgb(255, 160, 50), n=4, r0=0.35, r1=1.6 + 2.2 * hot, thick=0.035))
        shot.add(up.embers(t, 0.35 + 0.65 * ease(u / d * 1.6), n=230))
        shot.glows.append(((-0.17, 0.9, -0.35), 0.45 + 0.35 * hot, 0.30 + 0.20 * hot))
        shot.flash = 0.32 * max(0.0, 1 - abs(u - burst - 0.05) / 0.18)
        return shot

    def shot_plead(self, t, u, d) -> Shot:
        k = ease(u / d)
        know = self.heard("test", 1)
        shot = Shot(mix((0.55, 1.65, 4.75), (0.05, 1.45, 3.65), k), mix((0.0, 1.02, -0.4), (0.0, 1.12, -0.5), k), 40,
                    focus=(0, 0.6, -0.3), reach=3.8)
        shot.set, shot.look = "sky", HEAVEN
        shot.add(put(cast.shiva(t, closed=u < know - 0.1, pose="bless", nod=0.06 * ease((u - know) / 0.4)), (0.0, 0.30, -0.95), 0.0, 0.98))
        shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.70, 40), (0.0, 1.30, -1.28), 0.0, 1.0))
        shot.glows.append(((0.0, 1.28, -1.20), 0.80, 0.5))
        for i, (at, yaw, dhoti, sash) in enumerate((((-0.56, 0, 0.30), 2.30, rgb(236, 190, 60), rgb(196, 40, 40)),
                                                    ((0.58, 0, 0.32), -2.30, rgb(40, 140, 110), rgb(240, 130, 40)))):
            god = vamsha_cast.person(t + i, "fold", "fold", dhoti=dhoti, sash=sash, crown_k=0.85, open_mouth=0.0, nod=0.16)
            shot.add(put(god, at, yaw, 0.70))
        shot.add(vamsha_cast.clouds_under(t, 0.05, seed=12, n=30, z=-0.4, wide=2.6))
        shot.add(vamsha_cast.clouds_under(t + 4, 0.34, seed=3, n=6, z=-0.9, wide=0.8))
        return shot

    def indra_on_airavata(self, t, shot, pos, yaw, *, mouth=0.0, nod=0.0, turn=0.0, left="down", right="raise"):
        ride = up.elephant(t)
        king = up.indra(t, left, right, mouth=mouth, nod=nod, turn=turn)
        ride.extend(up.moved(king, (0, 1.02, -0.22), 0.0, 0.92))
        seat = Soup()
        seat.add(up.box((0, 1.66, -0.52), (0.66, 0.30, 0.09)), rgb(250, 190, 50))
        seat.add(up.box((0, 1.66, -0.57), (0.54, 0.22, 0.06)), rgb(196, 36, 40), cast.CLOTH)
        for sx in (-1, 1):
            seat.add(cast.ball((sx * 0.33, 1.83, -0.52), (0.055, 0.075, 0.055)), rgb(250, 190, 50))
        ride.extend(seat)
        shot.add(put(ride, pos, yaw))

    def shot_arrive(self, t, u, d) -> Shot:
        k = ease(u / d)
        down = ease(u / (d * 0.92))
        shot = Shot(mix((1.05, 1.05, 5.3), (0.65, 1.00, 4.85), k), mix((0.0, 2.05, -0.7), (0.0, 1.45, -0.7), k), 44,
                    focus=(0, 0.6, -0.4), reach=4.4)
        shot.set, shot.look = "hills", HEAVEN
        high = 2.6 * (1 - down)
        self.indra_on_airavata(t, shot, (0.34, high, -0.95), -0.42)
        if high > 0.05:
            shot.add(vamsha_cast.clouds_under(t, high + 0.06, seed=8, n=9, z=-0.9, wide=0.9))
        self.meditating(t, shot, at=(-0.56, 0, 0.80), yaw=1.15, linga=False, aura=0.4)
        shot.glows.append(((0.3, 1.9 + high, -0.9), 1.1, 0.55 * (1 - down * 0.7)))
        shot.flash = 0.9 * max(0.0, 1 - u / 0.3)
        return shot

    def shot_offer(self, t, u, d) -> Shot:
        k = ease(u / d)
        ask = self.heard("offer", 2)
        shot = Shot(mix((0.85, 0.95, 4.55), (0.50, 1.00, 3.95), k), mix((0.02, 1.40, -0.6), (0.06, 1.55, -0.7), k), 44,
                    focus=(0, 0.6, -0.3), reach=4.2)
        shot.set, shot.look = "hills", HEAVEN
        big = "out" if u > ask - 0.1 else "bless"
        self.indra_on_airavata(t, shot, (0.34, 0, -0.95), -0.42, mouth=self.mouth(t), nod=0.20, turn=-0.15, left=big)
        self.meditating(t, shot, at=(-0.28, 0, 0.94), yaw=1.20, linga=False, aura=0.3, closed=u < 1.2, nod=-0.32 * ease((u - 1.2) / 0.5))
        return shot

    def shot_choice(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.16, 0.80, 1.62), (0.06, 0.74, 1.28), k), mix((0.0, 0.54, 0.03), (0.0, 0.56, 0.03), k), 36,
                    focus=(0, 0.3, 0), reach=2.6)
        shot.set, shot.look = "hills", GOLDEN
        say = self.speaking("choice", 1, t)
        shot.add(put(up.boy(t, "namaste", "namaste", legs="sit", ash=True, rudraksha=True, mouth=say, smile=1.0,
                            closed=u > self.heard("choice", 2) - 0.1, nod=-0.14), (0, 0, 0.04), 0.06))
        shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.30, 28), (0, 0.60, -0.14), 0.0, 1.0))
        shot.glows.append(((0, 0.66, -0.12), 0.40, 0.45))
        shot.add(put(up.linga(), (0.60, 0, 0.0), -0.45, 0.9))
        return shot

    def shot_mock(self, t, u, d) -> Shot:
        k = ease(u / d)
        away = self.heard("mock", 3) - 0.1
        laugh = 1 - ease((u - self.heard("mock", 1) + 0.15) / 0.2)
        shot = Shot(mix((0.85, 2.10, 2.55), (0.45, 2.05, 2.00), k), mix((0.12, 1.98, -0.9), (0.14, 2.02, -0.95), k), 42,
                    focus=(0, 1.8, -0.9), reach=3.0)
        shot.set, shot.look = "hills", STORM
        shaking = math.sin(u * 30) * 0.05 * laugh
        self.indra_on_airavata(t, shot, (0.30, shaking * 0.3, -0.95), -0.42, mouth=max(self.mouth(t), laugh * 0.9),
                               nod=-0.20 * laugh + 0.14 * (1 - laugh), turn=0.30 * math.sin(u * 9) * ease((u - away) / 0.2),
                               left="out" if u > away else "chest")
        return shot

    def shot_anger(self, t, u, d) -> Shot:
        k = ease(u / d)
        rise = ease(u / 0.55)
        say = self.speaking("anger", 1, t) + self.speaking("anger", 2, t)
        shot = Shot(mix((0.34, 0.66, 2.55), (0.07, 0.86, 1.42), ease((u - 0.2) / (d - 0.2))),
                    mix((-0.02, 0.62, 0.1), (0.0, 0.80, 0.1), k), 38, focus=(0, 0.4, 0), reach=2.8)
        shot.set, shot.look = "hills", FIRE if u > 0.6 else STORM
        angry = ease((u - 0.25) / 0.4)
        child = up.boy(t, "straps" if u > self.heard("anger", 1) else "down", "up" if u > self.heard("anger", 2) else "down",
                       mouth=say, smile=0.6 - 2.1 * angry, sad=-0.95 * angry, ash=True, rudraksha=True, nod=-0.16 * angry,
                       legs="stand")
        shot.add(put(child, (0.0, -0.26 * (1 - rise), 0.10), 0.10))
        shot.add(put(up.linga(), (0.62, 0, -0.1), -0.45, 0.9))
        shot.glows.append(((0.0, 0.80, -0.20), 0.55, 0.65 * angry))
        shot.add(up.embers(t, angry, n=90, seed=31, spread=1.6))
        return shot

    def divine(self, t, shot, *, say=0.0, high=0.0, nod=0.05, pose="bless"):
        shot.add(put(cast.shiva(t, closed=False, pose=pose, nod=nod, open_mouth=say), (-0.32, high, -0.70), 0.14))
        shot.add(put(cast.parvati(t, pose="bless", nod=nod), (0.44, high, -0.66), -0.30, 0.94))
        shot.add(put(vamsha_cast.halo(t, (0, 0, 0), 0.66, 40), (-0.32, high + 1.08, -1.05), 0.0, 1.0))
        shot.glows.append(((-0.30, high + 1.05, -0.98), 0.9, 0.45))

    def shot_reveal(self, t, u, d) -> Shot:
        k = ease(u / d)
        say = self.speaking("bless", 0, t) + self.speaking("bless", 1, t)
        shot = Shot(mix((0.0, 1.18, 3.20), (-0.18, 1.22, 2.65), k), mix((0.04, 0.98, -0.6), (-0.10, 1.02, -0.65), k), 40,
                    focus=(0, 0.6, -0.4), reach=3.4)
        shot.set, shot.look = "hills", DARSHAN
        self.divine(t, shot, say=say)
        shot.add(cast.petals(u * 0.7 + 0.4, centre=(0, 0.1, -0.3), n=110))
        shot.flash = max(0.0, 1 - u / 0.45)
        return shot

    def shot_sea(self, t, u, d) -> Shot:
        k = ease(u / d)
        flood = ease(u / (d * 0.55))
        shot = Shot(mix((0.30, 1.20, 3.20), (0.0, 2.05, 5.10), k), mix((0.0, 0.85, 0.0), (0.0, 0.92, -0.9), k), 42,
                    focus=(0, 0.3, -0.5), reach=4.5)
        shot.set, shot.look = "peaks", SEA
        shot.add(up.milk_sea(t * 1.2, level=-0.75 + 0.70 * flood, near=2.6, swell=1.0 + 1.6 * (1 - flood)))
        rock_ = Soup()
        rock_.add(cast.rock((0, 0.02, 0), (0.36, 0.17, 0.30), np.random.default_rng(91), rough=0.12, levels=2),
                  rgb(168, 148, 134), cast.ROCK)
        shot.add(put(rock_, (0, 0, 0.55)))
        cheer = ease((u - 0.3) / 0.4)
        arms = "up" if cheer > 0.5 else "down"
        hop = abs(math.sin(u * 5.5)) * 0.06 * cheer
        shot.add(put(up.boy(t, arms, arms, smile=1.0, sad=0.35, mouth=0.6 * cheer, tears=0.7, ash=True, rudraksha=True),
                     (0, 0.17 + hop, 0.55), 0.12))
        self.divine(t, shot, high=1.05 + 0.06 * math.sin(u * 2))
        shot.add(vamsha_cast.clouds_under(t, 1.08, seed=16, n=14, z=-0.65, wide=1.3))
        for i, (x, z) in enumerate(((-0.85, 0.9), (0.95, 0.55), (-1.35, -0.3), (1.45, -0.5), (0.62, 1.55), (-0.55, 1.75))):
            shot.add(up.lotus_float((x, -0.73 + 0.73 * flood + 0.02 * math.sin(t * 2 + i), z), 0.62))
        shot.add(up.drops(t, (0, -0.05, -0.2), n=80, spread=2.2, high=1.3 * flood))
        return shot

    def shot_run(self, t, u, d) -> Shot:
        k = ease(u / d)
        go = ease(u / (d * 0.90))
        shot = Shot(mix((-0.30, 1.05, 3.45), (0.06, 1.02, 2.95), k), mix((-0.30, 0.74, 0.1), (0.02, 0.76, 0.05), k), 40,
                    focus=(0, 0.5, 0), reach=3.4)
        shot.set, shot.look = "home", GOLDEN
        where = mix((-1.45, 0, 0.55), (-0.20, 0, 0.14), go)
        cup = v3(0, 0.600, 0.245)
        hands = [v3(sx * 0.070, cup[1] - 0.004, cup[2]) for sx in (-1, 1)]
        child = up.boy(t, "hold", "hold", walk=u * 15 if go < 0.97 else 0.0, smile=1.0, mouth=0.4, ash=True, rudraksha=True,
                       left_at=hands[0], right_at=hands[1])
        child.extend(up.bowl((0, 0.580, 0.245), level=1.0, size=1.1))
        shot.add(put(child, where, 1.45))
        shot.add(put(up.mother(t, "hug", "hug", smile=1.0, sad=0.2, tears=0.7, nod=0.30), (0.34, 0, -0.04), -1.05))
        return shot

    def mother_and_son(self, t, shot):
        """she takes the bowl of milk from him, kneeling, in tears of joy"""
        amma, yaw = v3(0.30, 0, -0.02), -0.95
        cup, side = v3(0.01, 0.52, 0.17), ry(yaw) @ v3(0.075, 0, 0)
        shot.add(put(up.mother(t, "give", "give", legs="kneel", smile=1.0, sad=0.25, tears=1.0, nod=0.16, tilt=-0.07,
                               left_at=kneel_local(cup - side, amma, yaw), right_at=kneel_local(cup + side, amma, yaw)),
                     amma, yaw))
        shot.add(put(up.boy(t, "reach", "reach", smile=1.0, ash=True, rudraksha=True, nod=-0.22), (-0.22, 0, 0.24), 1.05))
        shot.add(up.bowl((float(cup[0]), float(cup[1]) - 0.03, float(cup[2])), level=1.0, size=1.15))

    def shot_give(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.02, 1.16, 2.90), (-0.20, 1.02, 2.00), k), mix((0.02, 0.70, 0.05), (0.02, 0.72, 0.08), k), 38,
                    focus=(0, 0.6, 0), reach=2.8)
        shot.set, shot.look = "home", DUSK
        self.mother_and_son(t, shot)
        return shot

    def shot_touch(self, t, u, d) -> Shot:
        """he sits before her with folded hands and she lays her hand on his head"""
        k = ease(u / d)
        put_ = ease(u / 0.60)
        shot = Shot(mix((0.10, 1.10, 3.00), (0.0, 1.02, 2.66), k), mix((-0.01, 0.66, 0.05), (-0.03, 0.68, 0.08), k), 38,
                    focus=(0, 0.6, 0), reach=2.6)
        shot.set, shot.look = "home", DUSK
        amma, yaw = v3(0.31, 0, -0.04), -0.95
        son, son_yaw = v3(-0.17, 0, 0.22), 1.02
        head_top = son + ry(son_yaw) @ v3(0.0, 0.752, 0.026)
        lap = kneel_local(v3(0.12, 0.52, 0.12), amma, yaw)
        hand_at = mix(lap, kneel_local(head_top + v3(0, 0.03 * (1 - put_), 0), amma, yaw), put_)
        bend = (v3(0.152, 1.06, 0.0) + hand_at) / 2 + v3(0.08, -0.08, 0.0)
        shot.add(put(up.mother(t, "chest", "give", legs="kneel", smile=1.0, sad=0.25, tears=1.0, closed=u > 0.9, nod=0.24,
                               tilt=-0.07, right_at=hand_at, right_elbow=bend), amma, yaw))
        shot.add(put(up.boy(t, "namaste", "namaste", legs="sit", smile=0.9, ash=True, rudraksha=True, closed=u > 0.45,
                            nod=0.15 * put_), son, son_yaw))
        shot.glows.append((tuple(head_top + v3(0, 0.02, 0)), 0.30, 0.50 * put_))
        shot.add(up.rings((float(son[0]), 0.03, float(son[2])), u + 0.2, rgb(255, 214, 120), n=3, r0=0.3, r1=1.3))
        return shot

    def shot_guru(self, t, u, d) -> Shot:
        k = ease(u / (d * 0.85))
        shot = Shot(mix((1.00, 1.30, 3.85), (0.18, 1.14, 3.10), k), mix((0.02, 0.80, -0.3), (0.06, 0.84, -0.3), k), 40,
                    focus=(0, 0.6, -0.2), reach=3.4)
        shot.set, shot.look = "guru", GOLDEN
        self.guru_tableau(t, shot, petals=max(0.01, u - self.heard("moral", 3) + 0.5))
        shot.flash = 0.8 * max(0.0, 1 - u / 0.35)
        return shot

    def shot_outro(self, t, u, d) -> Shot:
        k = ease(u / 1.2)
        shot = Shot(mix((0.45, 1.20, 3.90), (0.05, 1.12, 3.45), k), mix((0.0, 0.92, 0), (0.0, 0.95, 0), k), 40,
                    focus=(0, 0.6, 0), reach=3.4)
        shot.set, shot.look = "home", GOLDEN
        wave = v3(0.29 + 0.05 * math.sin(u * 9), 0.86, 0.06)
        shot.add(put(up.boy(t, "down", "up", smile=1.0, mouth=self.mouth(t) * 0.0, ash=True, rudraksha=True, right_at=wave,
                            tilt=0.08 * math.sin(u * 3)), (-0.24, 0, 0.42), 0.14))
        shot.add(put(up.mother(t, "down", "raise", smile=1.0, mouth=self.mouth(t), nod=0.12), (0.36, 0, -0.12), -0.20))
        return shot

    # ------------------------------------------------ a frame
    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(self.SHOTS)) if t >= self.cuts[i] - 1e-6)
        name = self.SHOTS[k]
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        self.begin = self.cuts[k]
        shot = getattr(Shot, "_blank", None)
        shot = getattr(self, "shot_" + name)(t, u, d)
        vp = camera(shot.eye, shot.target, shot.fov)
        batches = [s.arrays() for s in shot.soups if s.items]
        image = self.renderer.render(batches, vp, shot.eye, shot.focus, shot.reach, shot.look, still=self.sets[shot.set])
        self.shine(image, vp, shot, t)
        flash = getattr(shot, "flash", 0.0)
        if flash > 0.01:
            image = (image * (1 - flash) + 255 * flash).astype(np.uint8)
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        if name == "title":
            self.title.over(image, ease(u / 0.2))
        mantra = {"teach": self.heard("mantra", 3) - 0.1, "touch": 0.15}.get(name) if name in ("teach", "touch") else None
        if mantra is not None and u > mantra:
            self.mantra.over(image, ease((u - mantra) / 0.3))
        if name == "guru":
            over = t - self.said["moral"][-1][1]
            if over > -0.1:
                self.om.over(image, ease((over + 0.1) / 0.4))
            if self.ask and over > 0.35:
                self.ask.over(image, ease((over - 0.35) / 0.3))
        if name == "outro":
            pop, ring = self.button_times()
            if u > pop:
                grow = ease((u - pop) / 0.3)
                size = grow * (1 + 0.18 * math.sin(math.pi * clamp((u - pop - 0.1) / 0.35)) + 0.025 * math.sin((u - pop) * 7))
                stamp(image, self.button, 540, 470, size)
                swing = 22 * math.sin((u - ring) * 24) * max(0.0, 1 - (u - ring) / 1.3) if u > ring else 0.0
                bell = self.bell.rotate(swing, center=(self.bell.width / 2, 16))
                stamp(image, bell, 540 + 222 * size, 470, size * 0.95)
        return image

    def button_times(self) -> tuple[float, float]:
        """seconds into the last shot at which the button appears and the bell rings"""
        return 0.55, max(1.1, self.words[-1][0] - self.cuts[-2] + 0.2)


# ---------------------------------------------------------------- sound
def noise(n: int, rate: int, centre: float, width: float, seed: int) -> np.ndarray:
    spectrum = np.fft.rfft(np.random.default_rng(seed).standard_normal(n))
    freqs = np.fft.rfftfreq(n, 1 / rate)
    spectrum *= np.exp(-(((freqs - centre) / width) ** 2))
    out = np.fft.irfft(spectrum, n).astype(np.float32)
    return out / (float(np.abs(out).max()) or 1.0)


def swell(rate: int, seconds: float, freqs, rise: float = 0.8, fall: float = 1.0) -> np.ndarray:
    t = np.arange(int(seconds * rate)) / rate
    pad = sum(np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * f * 2.003 * t) for f in freqs) / len(freqs)
    pad *= np.clip(t / rise, 0, 1) * np.clip((seconds - t) / fall, 0, 1)
    return (pad / (np.abs(pad).max() or 1.0)).astype(np.float32)


def drum(rate: int, seconds: float = 0.9) -> np.ndarray:
    """a deep soft beat, like a mridangam's bass side"""
    t = np.arange(int(seconds * rate)) / rate
    pitch = 62 + 40 * np.exp(-t * 28)
    out = np.sin(2 * np.pi * np.cumsum(pitch) / rate) * np.exp(-t * 6.5) * np.clip(t / 0.004, 0, 1)
    return out.astype(np.float32)


def soundtrack(film: UpamanyuFilm) -> np.ndarray:
    voice, rate = film.voice, film.rate
    n = len(voice)
    cut = {name: film.cuts[i] for i, name in enumerate(film.SHOTS)}
    drone = np.zeros(n, np.float32)
    plucks = [tone(rate, 3.0, [(f * k, 1 / k**1.2) for k in range(1, 8)], 0.55, 0.05) for f in (220.0, 293.66, 293.66, 146.83)]
    for i in range(int(n / rate / 0.72) + 1):
        add(drone, rate, i * 0.72, plucks[i % 4], 0.5)
    drone *= 10 ** (-37 / 20) / (float(np.sqrt(np.mean(drone**2))) or 1.0)
    track = voice + drone

    bell = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.45), (f * 5.4, 0.2)], 2.8, 0.004) for f in (587.33, 739.99, 880.0, 1174.66)}
    beat = drum(rate)
    add(track, rate, 0.02, beat, 0.22)
    add(track, rate, 0.02, swell(rate, cut["meditate_flash"], (146.83, 174.61, 220.0), 1.2, 0.3), 0.035)  # a sorrowful chord
    for name in ("meditate_flash", "devas_flash", "krishna_flash", "title"):
        add(track, rate, cut[name], beat, 0.30)
    add(track, rate, cut["devas_flash"], noise(int(1.6 * rate), rate, 90, 70, 3) * np.linspace(1, 0, int(1.6 * rate), dtype=np.float32), 0.14)
    add(track, rate, cut["title"] + 0.02, bell[587.33], 0.12)
    add(track, rate, cut["title"] + 0.02, swell(rate, cut["uncle"] - cut["title"] + 0.5, (293.66, 440.0, 587.33), 0.25, 0.6), 0.07)
    for name in ("uncle", "ask", "teach", "climb", "plead", "give", "guru"):
        add(track, rate, cut[name] + 0.03, bell[880.0], 0.028)
    add(track, rate, cut["uncle"] + 0.15, tone(rate, 1.1, [(150.0, 1.0), (300.0, 0.6), (452.0, 0.35)], 2.2, 0.12), 0.05)  # the cow
    start = cut["teach"] + (film.said["mantra"][3][0] - cut["teach"]) - 0.05
    add(track, rate, start, swell(rate, 2.6, (293.66, 369.99, 440.0), 0.4, 1.2), 0.055)
    add(track, rate, start, bell[587.33], 0.09)

    # the heat: a rumble that grows, then breaks
    seconds = cut["plead"] - cut["penance"]
    rumble = noise(int(seconds * rate), rate, 70, 80, 9) + 0.35 * noise(int(seconds * rate), rate, 900, 700, 10)
    rumble *= np.linspace(0, 1, len(rumble), dtype=np.float32) ** 1.6
    rumble[-int(0.25 * rate):] *= np.linspace(1, 0, int(0.25 * rate), dtype=np.float32)
    add(track, rate, cut["penance"], rumble, 0.13)
    add(track, rate, film.said["tapas"][3][0], beat, 0.34)

    add(track, rate, cut["arrive"], noise(int(2.0 * rate), rate, 75, 60, 12) * np.exp(-np.arange(int(2.0 * rate)) / rate * 1.6).astype(np.float32), 0.22)
    add(track, rate, cut["arrive"] + 0.02, noise(int(1.2 * rate), rate, 4200, 2600, 13) * np.exp(-np.arange(int(1.2 * rate)) / rate * 4).astype(np.float32), 0.05)
    add(track, rate, cut["mock"], swell(rate, cut["anger"] - cut["mock"], (110.0, 116.54), 0.6, 0.3), 0.045)
    add(track, rate, cut["anger"] + 0.1, beat, 0.30)
    add(track, rate, cut["reveal"], swell(rate, cut["run"] - cut["reveal"], (293.66, 369.99, 440.0, 587.33), 0.3, 1.2), 0.075)
    for i, f in enumerate((587.33, 739.99, 880.0, 1174.66, 880.0, 1174.66)):
        add(track, rate, cut["reveal"] + 0.05 + i * 0.16, bell[f], 0.065)
    sea_len = cut["run"] - cut["sea"] + 0.4
    surf = noise(int(sea_len * rate), rate, 420, 500, 15)
    t_ = np.arange(len(surf)) / rate
    surf *= (np.clip(t_ / 0.5, 0, 1) * np.clip((sea_len - t_) / 0.6, 0, 1) * (0.65 + 0.35 * np.sin(2 * np.pi * t_ / 2.2))).astype(np.float32)
    add(track, rate, cut["sea"], surf, 0.075)
    add(track, rate, cut["give"], swell(rate, film.length - cut["give"], (293.66, 369.99, 440.0), 1.6, 0.03), 0.040)
    for i, f in enumerate((587.33, 739.99, 880.0, 1174.66)):
        add(track, rate, film.said["moral"][-1][1] + 0.05 + 0.14 * i, bell[f], 0.070)
    if film.outro:  # the button pops up, then the bell rings twice
        pop, ring = film.button_times()
        add(track, rate, cut["outro"] + pop, tone(rate, 0.25, [(620.0, 1.0), (930.0, 0.5)], 16, 0.004), 0.10)
        ding = tone(rate, 1.4, [(1318.5, 1.0), (1318.5 * 2.76, 0.4)], 3.2, 0.003)
        for again in (0.0, 0.17):
            add(track, rate, cut["outro"] + ring + again, ding, 0.085)
    fade = int(0.02 * rate)  # only enough not to click: a hard cut, never a fade-out
    track[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
    return track


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    ap.add_argument("--outro", action="store_true", help="add outro.wav and the subscribe button: the YouTube version")
    args = ap.parse_args()
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    voice, rate, said = voice_track(args.voices, scenes)
    outro = None
    if args.outro:
        outro, outro_rate = narration.read(str(args.voices / "outro.wav"))
        if outro_rate != rate:
            raise SystemExit(f"outro.wav is {outro_rate} Hz, the story voices are {rate} Hz")
    film = UpamanyuFilm(voice, rate, said, args.ss, outro)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            import cv2

            cv2.imwrite(str(args.stills / f"at_{t:06.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times])
        print("shots", [(name, round(c, 2)) for name, c in zip(film.SHOTS, film.cuts, strict=False)], round(film.length, 2))
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="upamanyu_"))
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
            print(f"shot {k} {film.SHOTS[k]}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    write_wav(work / "sound.wav", soundtrack(film), rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000", "-c:a", "aac",
                    "-b:a", "128k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
