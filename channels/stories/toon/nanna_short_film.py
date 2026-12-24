"""Nanna in under three minutes: the grown daughter's film (nanna_grown_film) cut down, with a new opening
that asks the viewer whether their father has eaten, holds back what she saw one night, and only then goes
back to her childhood. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.nanna_short_film --voices DIR --new DIR --opening DIR --out film.mp4 [--work DIR]
  python3 -m channels.stories.toon.nanna_short_film --voices DIR --new DIR --opening DIR --stills DIR [--at 1,2]

--voices and --new are as for nanna_grown_film; --opening holds aoede_j.wav (the lines of nanna_short.json).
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
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.ganesha_fruit_film import add, tone
from channels.stories.toon import cast, climax, family, office, trance, wedding
from channels.stories.toon import nanna_child_film as cf
from channels.stories.toon import nanna_film as nf
from channels.stories.toon import nanna_grown_film as gf
from channels.stories.toon.engine import rx, ry, v3
from channels.stories.toon.film import FPS, Shot, ease, encode, lettering, mix, put

STORY = Path(__file__).parents[1] / "nanna_short.json"
OPENING = ("ate", "asked", "notice", "until", "lastlie")
ORDER = (*OPENING, "hook", "curry", "truth", "chest", "rare", "plea", "call", "answer", "door", "feed", "full", "meal",
         "fall", "bed", "repu", "doctor", "wrong", "phone", "cry", "want", "sorry", "again")
# lines cut down: the second (of the line as recorded) near which a pause is cut, and the phrases that stay
CUT = {"curry": (2.75, slice(2, None)), "truth": (2.98, slice(1, None)), "bed": (7.70, slice(0, 2))}
GRIEF = ("repu", "doctor", "wrong", "phone", "cry", "want", "sorry", "again")  # these keep longer silences
HOLDS = {"hook": 0.4, "rare": 0.2, "call": 0.15, "door": 0.25, "full": 0.2, "meal": 0.45, "fall": 0.2, "bed": 0.3,
         "repu": 0.35, "doctor": 0.3, "wrong": 0.2, "phone": 0.45, "cry": 0.5, "want": 0.3, "sorry": 0.25, "again": 0.2}
AFTER = {"chest": 0.2, "fall": 0.25, "bed": 0.3, "repu": 0.4, "meal": 0.3}  # a picture stays this long (0.1)
FIRST_HOLD, HOLD, TAIL = 0.1, 0.12, 2.8
NIGHT, WARM, DESK, DAD = nf.NIGHT, nf.WARM, nf.DESK, nf.DAD
BIG = ("తిన్నారా", "చివరి అబద్ధం", "గమనించారా", "రాత్రి దాకా")  # opening words written largest, in yellow
PLATE = (0.015, DESK + 0.001, 0.045)


def lines() -> list[dict]:
    """the opening's words (the file's last line is only for the YouTube copy, made when it is posted)"""
    return json.loads(STORY.read_text(encoding="utf-8"))["scenes"]


def scenes_in_order() -> list[dict]:
    have = {s["key"]: s for s in nf.story()} | {s["key"]: s for s in gf.story()} | {s["key"]: s for s in lines()}
    for key, (_, keep) in CUT.items():
        phrases = have[key]["phrases"][keep]
        have[key] = have[key] | {"phrases": phrases, "say": " ".join(phrases)}
    return [have[key] for key in ORDER]


def cut_down(piece: np.ndarray, rate: int, near: float, keep: slice) -> np.ndarray:
    """one end of a line cut off in the middle of the pause nearest `near`"""
    runs = narration.quiet_runs(piece, rate, -42, 0.25)
    a, b = min(runs, key=lambda run: abs((run[0] + run[1]) / 2 - near))
    middle = (a + b) / 2
    return piece[int((middle - 0.15) * rate):] if keep.start else piece[: int((middle + 0.12) * rate)]


def pieces_of(old: Path, new: Path, opening: Path) -> tuple[dict[str, np.ndarray], int]:
    """every line's sound by name: the long film's, the grown daughter's and the new opening's"""
    long, rate, _, starts, ends = nf.voice_track(old)
    have = {s["key"]: long[round(a * rate): round(b * rate)] for s, a, b in zip(nf.story(), starts, ends, strict=True)}
    have.update(gf.new_pieces(new, rate))
    have.update(gf.new_pieces(opening, rate, lines(), keep=0.5))
    for key, (near, keep) in CUT.items():
        have[key] = cut_down(have[key], rate, near, keep)
    out = {}
    for key in ORDER:
        piece = have[key]
        if key not in OPENING:
            piece = narration.shorten_silence(piece, rate, keep=0.6 if key in GRIEF else 0.45)
        piece = piece.astype(np.float32).copy()
        fade = int(0.02 * rate)
        piece[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
        piece[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        out[key] = piece
    return out, rate


def voice_track(old: Path, new: Path, opening: Path) -> tuple[np.ndarray, int, list[float], list[float], list[float]]:
    """the lines in the film's order: the sound, its rate, and for every scene the second its picture starts
    and its words start and end"""
    pieces, rate = pieces_of(old, new, opening)
    joined, cuts, starts, ends, at = [], [], [], [], 0.0
    for i, key in enumerate(ORDER):
        hold = FIRST_HOLD if i == 0 else HOLD + HOLDS.get(key, 0.0)
        cuts.append(0.0 if i == 0 else at + AFTER.get(ORDER[i - 1], 0.1))
        joined += [np.zeros(int(hold * rate), np.float32), pieces[key]]
        at += int(hold * rate) / rate
        starts.append(at)
        at += len(pieces[key]) / rate
        ends.append(at)
    joined.append(np.zeros(int(TAIL * rate), np.float32))
    return np.concatenate(joined).astype(np.float32), rate, cuts, starts, ends


class ShortFilm(gf.GrownFilm):
    SHOTS = ORDER
    aged = False  # the meals after her wedding and the night his head splits: he is grey by then

    def __init__(self, voice: np.ndarray, rate: int, cuts: list[float], starts: list[float], ends: list[float], ss: float = 1.5):
        super().__init__(voice, rate, cuts, starts, ends, ss)
        self.sets["both"] = cf.shrine_both(family.bust()).arrays()  # the photograph of him as he was at the end

    def captions(self, voice, rate, starts, ends) -> None:
        new = {s["key"] for s in gf.story()} | set(OPENING)
        super().captions(voice, rate, starts, ends, scenes_in_order(), new)
        opening_ends = self.cuts[len(OPENING)]
        self.words = [word for word in self.words if word[0] >= opening_ends]
        said = [(s, e, text, k) for k in range(len(OPENING)) for s, e, text in self.said[k]]
        said[0] = (0.0, *said[0][1:])  # the question is there on the first frame
        stacked = []
        for i, (s, e, text, k) in enumerate(said):
            until = min(said[i + 1][0] if i + 1 < len(said) else e, self.ends[k] + 0.3)
            big = any(word in text for word in BIG)
            colour = cf.BLUE if "తిన్నానమ్మా" in text or "అంటారు" in text else cf.YELLOW if big else cf.WHITE
            y, size = cf.SAY_Y, 126 if big else 112
            if i == 0:  # the first words stay above the question they begin
                stacked.append(i)
                y, size = 1200, 124
                until = next(s2 for s2, _, t2, _ in said if "తెలుసా" in t2 or "మీకు" in t2)
            elif k == 0 and "తెలుసా" not in text and "మీకు" not in text:
                y = 1345
            self.words.append((s, until, lettering(text, y, size, colour)))
        self.words.sort(key=lambda word: word[0])
        clipped = []  # no line of words stays on into the next picture
        for start, end, words in self.words:
            after = next((c for c in self.cuts if c > start + 0.05), self.length)
            clipped.append((start, end if after >= self.length else min(end, after), words))
        self.words = clipped

    # ------------------------------------------------ he is grey in these
    def at_desk(self, t: float, **kw):
        if self.aged:
            kw.setdefault("old", True)
        return super().at_desk(t, **kw)

    def older(self, shot, t, u, d) -> Shot:
        before, self.aged = self.aged, True
        try:
            return shot(t, u, d)
        finally:
            self.aged = before

    def shot_answer(self, t, u, d) -> Shot:
        return self.older(super().shot_answer, t, u, d)

    def shot_door(self, t, u, d) -> Shot:
        return self.older(super().shot_door, t, u, d)

    def fed_now(self, t, v, d) -> Shot:
        return self.older(super().fed_now, t, v, d)

    def shot_full(self, t, u, d) -> Shot:
        return self.older(super().shot_full, t, u, d)

    def shot_doctor(self, t, u, d) -> Shot:
        return self.older(super().shot_doctor, t, u, d)

    # ------------------------------------------------ the opening
    def old_dad(self, t: float, **kw):
        return self.at_desk(t, typing=False, old=True, **kw)

    def evening(self, shot: Shot, t: float) -> None:
        """what stands on his table at night, and the rain at the window"""
        shot.add(climax.thali(PLATE), office.mug((0.40, DESK, -0.08)), office.clock((-0.14, 1.86, -2.02), 1.55, 0.13))
        shot.add(climax.rain(t), office.teddy((0.78, 0.60, -1.46), -0.5))
        shot.lamps = [((0.55, 1.38, 0.05), 0.55, 0.55, False), ((0.0, 0.98, 0.20), 0.30, 0.40, False),
                      ((0.62, 1.62, -1.9), 0.55, 0.30, True)]
        shot.dark = 0.38

    def shot_ate(self, t, u, d) -> Shot:
        """his wet eyes first; then the camera draws back to the plate he has not touched"""
        k = ease((u - 0.9) / max(1.0, d - 1.6))
        shot = self.shot("flat", NIGHT, mix((0.30, 1.22, 0.50), (0.36, 1.45, 1.20), k), mix((0.02, 1.045, -0.42), (0.02, 0.93, -0.34), k),
                         37, focus=mix((0.0, 1.13, -0.40), (0.0, 0.92, -0.20), k), reach=1.5)
        shot.add(self.old_dad(t, left="lap", right="phone", smile=0.45, sad=0.75, tears=0.9, tired=0.8,
                              closed=(u % 2.7) > 2.55, turn=0.08, tilt=-0.07, nod=0.06))
        shot.add(wedding.phone(DAD + v3(0.176, 1.078, 0.040), -1.15, 0.22))
        self.evening(shot, t)
        return shot

    def cold_plate(self, t, k: float) -> Shot:
        """the full plate, gone cold, his hand beside it and the dark phone"""
        shot = self.shot("flat", NIGHT, mix((0.18, 1.55, 0.72), (0.09, 1.34, 0.48), k), (0.02, 0.775, 0.030), 40,
                         focus=(0.02, 0.79, 0.05), reach=1.0)
        rest = nf.seated(DAD).local((0.150, DESK + 0.040, -0.105))
        shot.grade = "cold"
        shot.add(self.old_dad(t, left="lap", right="type", tired=1.0, sad=0.7, smile=0.2, nod=0.2, right_at=rest))
        phone_at = v3(-0.215, DESK + 0.008, 0.040)
        shot.add(climax.thali(PLATE))
        shot.add(wedding.phone(phone_at, 0.0).moved(cast.about(tuple(phone_at), rx(-math.pi / 2))))
        shot.suns.append((tuple(phone_at + v3(0, 0.02, 0)), 90, (220, 170, 110), 0.22))
        shot.lamps = [((0.05, 1.10, 0.12), 0.40, 0.60, False)]
        shot.dark = 0.42
        return shot

    def shot_asked(self, t, u, d) -> Shot:
        but = self.heard("asked", "కానీ", 0.62) - 0.12
        if u >= but:  # what is really on the table
            return self.cold_plate(t, ease((u - but) / max(0.5, d - but)))
        k = ease(u / but)  # smiling into the phone: "I have eaten"
        shot = self.shot("flat", NIGHT, mix((0.42, 1.40, 1.26), (0.30, 1.31, 0.88), k), mix((0.02, 1.01, -0.40), (0.02, 1.09, -0.42), k),
                         36, focus=(0.0, 1.12, -0.36), reach=1.5)
        shot.add(self.old_dad(t, left="lap", right="phone", mouth=self.mouth(t), smile=0.95, sad=0.25, tears=0.45, tired=0.6,
                              closed=(u % 2.7) > 2.55, turn=0.10, tilt=-0.08))
        shot.add(wedding.phone(DAD + v3(0.176, 1.078, 0.040), -1.15, 0.22))
        self.evening(shot, t)
        return shot

    def shot_notice(self, t, u, d) -> Shot:
        """his torn collar, then his sore eyes, then all of him, alone over the work"""
        eyes = self.heard("notice", "ఎర్రబడ్డ", 0.40) - 0.45
        ever = self.heard("notice", "ఎప్పుడైనా", 0.68) - 0.15
        if u < eyes:
            k = ease(u / eyes)
            shot = self.shot("flat", NIGHT, mix((0.36, 1.17, 1.22), (0.27, 1.07, 0.92), k), mix((0.02, 0.98, -0.38), (0.04, 0.96, -0.38), k),
                             30, focus=(0.05, 0.93, -0.34), reach=0.7)
            shot.add(self.old_dad(t, left="lap", right="lap", outfit="office", smile=0.6, sad=0.4, tired=0.55, torn=True,
                                  nod=-0.06, turn=-0.06, closed=(u % 2.9) > 2.75))
            shot.suns.append(((0.075, 0.862, -0.320), 110, (150, 215, 255), 0.14 + 0.06 * math.sin(t * 4)))
            shot.lamps = [((0.10, 1.00, -0.10), 0.42, 0.65, False)]
            shot.dark = 0.32
            return shot
        if u < ever:
            v = u - eyes
            k = ease(v / max(0.5, ever - eyes))
            shot = self.shot("flat", NIGHT, mix((0.16, 1.27, 0.50), (0.10, 1.25, 0.36), k), (0.0, 1.17, -0.44), 30,
                             focus=(0.0, 1.19, -0.40), reach=0.7)
            shot.add(self.old_dad(t, left="lap", right="lap", tired=1.0, smile=0.0, sad=0.8, tears=0.6, nod=0.04,
                                  closed=0.55 < v < 0.75))
            shot.lamps = [((0.05, 1.05, 0.15), 0.55, 0.85, False)]
            shot.dark = 0.34
            return shot
        v = u - ever
        k = ease(v / max(0.5, d - ever))
        wrist = family.ARMS["eye"][1]
        shot = self.shot("flat", NIGHT, mix((0.30, 1.42, 1.20), (0.40, 1.50, 1.60), k), (0.0, 1.02, -0.47), 40,
                         focus=(0, 0.95, -0.5), reach=2.4)
        shot.add(self.old_dad(t, left="eye", tired=1.0, closed=True, smile=0.0, sad=0.8, nod=0.14,
                              left_at=v3(-wrist[0] + 0.008 * math.sin(v * 12), wrist[1], wrist[2])))
        shot.add(put(office.laptop(), nf.LAPTOP), office.clock((-0.14, 1.86, -2.02), 2.25, 0.13), office.mug((0.37, DESK, -0.02)))
        shot.lamps = [self.screen(1.05)]
        shot.dark = 0.36
        return shot

    def shot_until(self, t, u, d) -> Shot:
        """the night she came home without telling him: rain, the door, and her face as she sees"""
        k = ease(u / d)
        shot = self.shot("doorway", NIGHT, mix((0.16, 1.40, 3.10), (0.02, 1.38, 1.05), k), mix((0.0, 1.16, -0.32), (0.0, 1.27, -0.32), k),
                         44, focus=(0.0, 1.3, -0.3), reach=2.6)
        seen = ease((u - d * 0.62) / 0.7)
        hand = mix(v3(*family.WOMAN_ARMS["phone"][1]), v3(0.055, 0.990, 0.215), seen)
        her = v3(0.0, 0.0, -0.36)
        shot.add(put(family.woman(t, "down", "phone", outfit="married", smile=0.20 * (1 - seen), sad=0.20 + 0.70 * seen,
                                  tears=0.9 * seen, mouth=0.30 * seen, closed=(u % 3.1) > 2.98, nod=0.03, right_at=hand), her))
        shot.add(wedding.phone(her + hand + v3(-0.010, 0.048, 0.014), -1.0 + 0.9 * seen, 0.20 * (1 - seen)))
        shot.add(climax.open_box(her + v3(-0.210, 0.545, 0.075), 0.0), climax.bag((0.44, 0.0, -0.04), -0.45))
        shot.add(climax.rain(t, -0.56, 0.56, 0.05, 2.20, -0.90, 80))
        shot.suns += [((0.40, 2.02, -0.55), 110, (60, 160, 255), 0.45), ((0.0, 1.36, -0.75), 330, (60, 130, 210), 0.20)]
        shot.lamps = [((0.0, 1.55, 0.45), 0.60, 0.55, False), ((0.40, 1.90, -0.45), 0.55, 0.45, False)]
        shot.dark = 0.30 + 0.12 * seen
        return shot

    def shot_lastlie(self, t, u, d) -> Shot:
        """afterwards: she still calls him, and cries"""
        k = ease(u / d)
        shot = self.shot("herhome", NIGHT, mix((0.55, 1.46, 1.50), (0.38, 1.28, 0.70), k), (0.06, 1.06, -0.45), 35,
                         focus=(0.06, 1.1, -0.45), reach=1.8)
        her, yaw = v3(0.05, 0, -0.45), -0.08
        shot.add(put(family.woman(t, "lap", "phone", legs="step", outfit="plain", smile=0.0, sad=1.0, tears=1.0,
                                  closed=(u % 2.7) > 2.4 or u > d - 1.0, turn=0.16, tilt=-0.11, nod=0.14), her, yaw))
        shot.add(wedding.phone(her + ry(yaw) @ v3(0.163, 1.040, 0.048), -1.15, 0.22))
        shot.add(climax.rain(t, -1.02, -0.22, 1.17, 2.02))
        shot.grade = "cold"
        if u > 0.3:
            shot.stamps.append((self.ring_note, 540, 430 + 6 * math.sin(t * 2.4), nf.pop(u - 0.3), 1.0))
        shot.lamps = [((1.16, 1.45, -1.5), 0.7, 0.45, False), ((0.24, 1.22, -0.1), 0.45, 0.45, False)]
        shot.dark = 0.34
        return shot

    # ------------------------------------------------ the frame
    def frame(self, t: float) -> np.ndarray:
        k = max(i for i in range(len(ORDER)) if t >= self.cuts[i] - 1e-6)
        u, d = t - self.cuts[k], self.cuts[k + 1] - self.cuts[k]
        image = self.picture(getattr(self, "shot_" + ORDER[k])(t, u, d), t)
        if ORDER[k] == "hook":  # back to when she was little: a warm flash, and the film's name
            flash = 0.9 * (1 - ease(u / 0.5))
            if flash > 0.01:
                image = cv2.addWeighted(image, 1 - flash, np.full_like(image, (205, 232, 255)), flash, 0)
            for line in self.title:
                line.over(image, ease((2.9 - u) / 0.4))
        for start, end, words in self.words:
            if start <= t < end:
                words.over(image)
        show = self.ends[-1] + 0.7  # once her last words have left the screen
        if k == len(ORDER) - 1 and t > show:
            for line in self.ask:
                line.over(image, ease((t - show) / 0.3))
        return image


# ---------------------------------------------------------------- the sounds of the places
def effects(film: ShortFilm, voice: np.ndarray, rate: int) -> np.ndarray:
    """a clock and rain under the opening, then each place as it comes: all made here"""
    n = len(voice)
    track = np.zeros(n, np.float32)
    t = np.arange(n) / rate
    rng = np.random.default_rng(3)
    window, noise_band = nf.window, nf.noise_band

    def cut(name: str) -> float:
        return film.cuts[ORDER.index(name)]

    def end(name: str) -> float:
        return film.cuts[ORDER.index(name) + 1]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    but = at("asked", "కానీ", 0.62) - 0.12
    speak_at = at("call", "నాన్నా", 0.68) - 0.12
    plate_at = at("door", "పళ్ళెంలో", 0.58) - 0.20
    alone_at = at("meal", "చివరి", 0.65) - 0.9
    never = at("repu", "ఆ రేపన్నదే", 0.50)
    rings = at("phone", "నీ నంబర్", 0.25) + 1.1
    asks = at("phone", "తిన్నావా", 0.72) - 0.20

    nights = sum(window(n, rate, a, b) for a, b in (
        (0.0, cut("hook")), (cut("truth"), end("rare")), (cut("answer"), cut("door")), (alone_at, cut("bed")),
        (cut("cry"), end("want"))))  # crickets far off
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-56 / 20)).astype(np.float32)

    clock = tone(rate, 0.07, [(1700.0, 1.0), (2900.0, 0.6)], 75, 0.001)
    thud = tone(rate, 0.30, [(58.0, 1.0), (87.0, 0.5)], 14, 0.008)
    ring = np.arange(int(0.40 * rate)) / rate
    ring = (np.sin(2 * np.pi * 400 * ring) * (0.55 + 0.45 * np.sin(2 * np.pi * 25 * ring))
            * np.clip(ring / 0.02, 0, 1) * np.clip((0.40 - ring) / 0.02, 0, 1)).astype(np.float32)

    # the opening: a clock while he says he has eaten, her heart at the cold plate and at the door, the call
    when = 0.35
    while when < cut("until") - 0.3:
        add(track, rate, when, clock, 0.028)
        when += 1.0
    for name_from, name_to, gap, level in ((but, end("asked"), 0.95, 0.15), (cut("until") + 0.4, end("until"), 0.85, 0.17)):
        when = name_from
        while when < name_to - 0.25:
            add(track, rate, when, thud, level)
            add(track, rate, when + 0.24, thud, level * 0.7)
            when += gap
    for when in (cut("lastlie") + 0.35, cut("lastlie") + 0.95, cut("lastlie") + 2.85, cut("lastlie") + 3.45):
        add(track, rate, when, ring, 0.020)

    temple = tone(rate, 4.5, [(392.0, 1.0), (523.3, 0.5), (785.0, 0.4), (1046.5, 0.2)], 1.1, 0.004)
    for when, level in ((cut("hook") + 0.05, 0.060), (cut("wrong") + 0.15, 0.070), (cut("sorry") + 0.1, 0.050)):
        add(track, rate, when, temple, level)

    serve = at("curry", "కూరలో", 0.34) - 0.25
    for i in range(len(cf.CURRY)):  # each piece landing
        add(track, rate, serve + 0.20 * i + 0.24, tone(rate, 0.16, [(1900.0 + 130 * i, 1.0), (3100.0, 0.5)], 34, 0.001), 0.040)
    desk_at = at("truth", "ఎర్రబడ్డ", 0.55) - 0.02
    nf.typing_clicks(track, rate, desk_at + 1.1, cut("chest"), 0.026, 6)
    add(track, rate, at("chest", "అస్సలు", 0.2) - 0.1 + 1.2, tone(rate, 0.25, [(1500.0, 1.0), (2300.0, 0.5)], 22, 0.001), 0.055)

    jingle = sum(tone(rate, 0.16, [(f, 1.0), (f * 1.51, 0.5)], 24, 0.001) for f in (2960.0, 3520.0, 4180.0)) / 3
    for when in (cut("plea") + 0.25, cut("plea") + 0.47, cut("plea") + 1.15):  # her anklets at the door
        add(track, rate, when, jingle.astype(np.float32), 0.030)
    for when in (cut("call") + 0.20, cut("call") + 0.80):  # it rings at her father's end
        add(track, rate, when, ring, 0.024)
    for i, f in enumerate((880.0, 1318.5)):  # and he picks up
        add(track, rate, speak_at - 0.50 + 0.12 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.026)

    wet = window(n, rate, 0.0, cut("notice"), 0.5) * 0.8 + window(n, rate, cut("until"), cut("hook"), 0.4) * 0.9
    wet += window(n, rate, cut("answer"), end("door"), 0.6) * 1.0 + window(n, rate, cut("feed") + 2.0, cut("meal"), 0.8) * 0.35
    wet += window(n, rate, alone_at, cut("fall"), 0.8) * 0.45 + window(n, rate, cut("phone"), rings, 0.4) * 0.6
    wet += window(n, rate, asks, end("phone"), 0.4) * 0.6 + window(n, rate, cut("cry"), at("want", "ఒక్కసారి", 0.35), 0.8) * 0.7
    patter = noise_band(n, rate, 2600, 2200, 71) * (0.75 + 0.25 * noise_band(n, rate, 6, 5, 72))
    track += (patter * wet * 10 ** (-47 / 20)).astype(np.float32)  # rain

    when = cut("answer") + 0.4
    while when < end("answer") - 0.2:  # the clock, while the plate waits
        add(track, rate, when, clock, 0.030)
        when += 1.0
    when, gap = plate_at - 0.15, 0.95
    while when < end("door") - 0.25:  # her heart, as she sees it
        add(track, rate, when, thud, 0.16)
        add(track, rate, when + 0.24, thud, 0.11)
        when += gap
    clink = tone(rate, 0.5, [(2093.0, 1.0), (3140.0, 0.6), (4700.0, 0.3)], 11, 0.001)
    for when in (at("feed", "ఈ రోజు", 0.55) - 0.05, cut("feed") + 0.15):
        add(track, rate, when, clink, 0.022)
    when, gap = alone_at + 0.3, 1.0
    while when < end("meal") - 0.2:  # their last meal: the clock, each tick slower
        add(track, rate, when, clock, 0.026)
        when, gap = when + gap, gap * 1.22

    # the fall: the office still talking, his heart, the floor, the phone clattering
    heart = tone(rate, 0.22, [(58.0, 1.0), (87.0, 0.6)], 16.0, 0.008)
    a, b = at("fall", "నాన్న", 0.55), at("fall", "పడిపోయారు", 0.8) + 0.6
    when = a
    while when < b:
        add(track, rate, when, heart, 0.20)
        add(track, rate, when + 0.17, heart, 0.14)
        when += float(np.interp(when, [a, b], [0.66, 0.42]))
    down = at("fall", "పడిపోయారు", 0.8)
    add(track, rate, down + 0.68, tone(rate, 0.7, [(52.0, 1.0), (78.0, 0.7), (131.0, 0.3)], 7.0, 0.004), 0.30)
    clatter = (noise_band(int(0.09 * rate), rate, 2600, 1500, 13) * np.exp(-np.arange(int(0.09 * rate)) / rate * 55)).astype(np.float32)
    for i, gap in enumerate((0.0, 0.14, 0.23)):
        add(track, rate, a + 0.85 + gap, clatter, 0.09 / (i + 1))

    ward = window(n, rate, cut("bed"), never - 0.3, 0.8)  # the hospital hum and beat, weakening as he drifts off
    track += (noise_band(n, rate, 300, 220, 81) * ward * 10 ** (-52 / 20)).astype(np.float32)
    beep = tone(rate, 0.12, [(988.0, 1.0), (1976.0, 0.18)], 14, 0.004)
    when = cut("bed") + 0.35
    while when < never - 0.4:
        weak = ease((when - end("bed") + 2.4) / 2.4)
        add(track, rate, when, beep, 0.030 * (1 - 0.7 * weak))
        when += 1 / 0.9
    when = never + 0.3
    while when < end("repu") - 0.3:  # birds at dawn, over the empty bed
        base = rng.uniform(2400, 3600)
        for i in range(int(rng.integers(2, 5))):
            length = int(0.07 * rate)
            sweep = base + 900 * np.sin(np.linspace(0, math.pi, length))
            peep = (np.sin(2 * np.pi * np.cumsum(sweep) / rate) * np.hanning(length)).astype(np.float32)
            add(track, rate, when + 0.11 * i, peep, 0.010)
        when += float(rng.uniform(0.8, 1.6))
    buzz = tone(rate, 0.42, [(160.0, 1.0), (320.0, 0.6), (480.0, 0.3)], 1.0, 0.02)
    for when in (cut("doctor") + 0.05, cut("doctor") + 0.80):
        add(track, rate, when, buzz, 0.042)
    ding = tone(rate, 0.6, [(1318.5, 1.0), (1976.0, 0.5)], 7.0, 0.003)
    for i in range(5):
        add(track, rate, cut("doctor") + 0.16 * i, ding, 0.030)
    flat = np.sin(2 * np.pi * 988.0 * t) * window(n, rate, at("doctor", "నాన్న గుండె", 0.28) + 1.0, at("doctor", "డాక్టర్", 0.7), 0.3)
    track += (flat * 10 ** (-44 / 20)).astype(np.float32)

    # every night: it rings for her, and on his empty desk it buzzes and buzzes
    for when in (cut("phone") + 0.45, cut("phone") + 1.05, cut("phone") + 2.95, cut("phone") + 3.55, asks + 0.35, asks + 0.95):
        add(track, rate, when, ring, 0.020)
    hum_t = np.arange(int(0.72 * rate)) / rate
    vib = (np.sign(np.sin(2 * np.pi * 155 * hum_t)) * 0.35 + np.sin(2 * np.pi * 310 * hum_t) * 0.3)
    vib = (vib * np.clip(hum_t / 0.03, 0, 1) * np.clip((0.72 - hum_t) / 0.05, 0, 1)).astype(np.float32)
    notes = [tone(rate, 0.30, [(f, 1.0), (f * 2, 0.25)], 8.0, 0.004) for f in (1318.5, 1568.0, 1975.5)]
    start = rings
    while start < asks - 0.3:
        add(track, rate, start, vib, 0.060)
        for i, note in enumerate(notes):
            add(track, rate, start + 0.16 * i, note, 0.022)
        start += 1.25
    drop = tone(rate, 0.22, [(425.0, 1.0)], 3.0, 0.004)
    for i in range(3):  # nobody answered
        add(track, rate, end("phone") - 1.15 + 0.34 * i, drop, 0.020)
    return track


# ---------------------------------------------------------------- the score
def score(film: ShortFilm, seconds: float) -> np.ndarray:
    """trance: a pulse under the question, building to the night she came home, hushed for the last lie,
    then the shape of the grown daughter's score"""

    def cut(name: str) -> float:
        return film.cuts[ORDER.index(name)]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    but = at("asked", "కానీ", 0.62) - 0.12
    pain = at("chest", "గుండెల్లో", 0.72) - 0.25
    sudden = at("fall", "నాన్న", 0.55) - 0.15
    down = at("fall", "పడిపోయారు", 0.80) - 0.15
    never = at("repu", "ఆ రేపన్నదే", 0.50) - 0.25
    heart = at("doctor", "నాన్న గుండె", 0.28) - 0.2
    told = at("doctor", "డాక్టర్", 0.70) - 0.2
    said = film.ends[-1]
    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    part = trance.Part
    theme, lift = trance.THEME, trance.LIFT
    parts = [
        part(0.0, but, ("Dm",), pad=0.8, bright=(0.16, 0.26), arp=0.40, step=2, kick=0.50, beat="half"),
        part(but, cut("notice"), ("Gm",), pad=0.9, bright=(0.10, 0.18)),
        part(cut("notice"), cut("until"), ("Dm", "Bb"), pad=0.8, bright=(0.25, 0.50), arp=0.60, step=2, kick=0.60, beat="half"),
        part(cut("until"), cut("lastlie"), ("Gm", "A"), pad=0.9, bright=(0.25, 0.90), arp=0.70, kick=0.80, beat="build"),
        part(cut("lastlie"), cut("hook"), ("Dm",), pad=1.1, bright=(0.12, 0.22), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.9),
        # her childhood
        part(cut("hook"), cut("curry"), minor, pad=1.0, bright=(0.20, 0.45), arp=0.40, step=2, tune=theme, keys=0.9,
             tune_from=0.5),
        part(cut("curry"), cut("truth"), bright, pad=0.7, bright=(0.45, 0.65), arp=0.75, bass=0.8, kick=0.75, hats=0.7,
             clap=0.5, tune=lift, lead=0.35),
        part(cut("truth"), cut("chest"), dark, pad=0.8, bright=(0.18, 0.30), arp=0.55, bass=0.55, kick=0.6, beat="half"),
        part(cut("chest"), pain, ("Gm", "Dm"), pad=0.8, bright=(0.15, 0.22), arp=0.45, step=2, kick=0.45, beat="half"),
        part(pain, cut("rare"), ("Gm",), pad=0.7, bright=(0.06, 0.06)),
        part(cut("rare"), cut("plea"), ("F", "C", "Bb", "F"), pad=1.0, bright=(0.35, 0.65), tune=lift, lead=0.55),
        # married
        part(cut("plea"), cut("call"), ("Bb", "F", "Gm", "Am"), pad=1.2, bright=(0.4, 0.7), arp=0.35, step=2, tune=theme,
             lead=0.55),
        part(cut("call"), cut("door"), ("F", "C", "Dm", "Bb"), pad=0.8, bright=(0.3, 0.45), arp=0.45, bass=0.5, kick=0.5,
             beat="half"),
        part(cut("door"), cut("feed"), ("Gm", "Dm"), pad=0.8, bright=(0.12, 0.3), arp=0.4, step=2, kick=0.55, beat="half"),
        part(cut("feed"), cut("meal"), bright, pad=1.1, bright=(0.4, 0.7), arp=0.5, tune=theme, lead=0.6),
        part(cut("meal"), cut("fall"), dark, pad=0.9, bright=(0.18, 0.3), tune=theme, keys=1.0, tune_from=0.4),
        # the call, the pain, the fall
        part(cut("fall"), sudden, ("Dm",), pad=0.7, bright=(0.14, 0.20), kick=0.45, beat="half"),
        part(sudden, down, ("Dm",), pad=1.0, bright=(0.2, 0.95), arp=0.7, kick=0.8, beat="build"),
        part(down + 1.2, cut("bed"), ("Dm",), pad=0.6, bright=(0.04, 0.04)),
        part(cut("bed"), never, ("F", "C", "Dm", "Bb"), pad=0.6, bright=(0.20, 0.32), arp=0.30, step=1),
        part(never + 1.0, cut("doctor"), ("Dm",), pad=0.7, bright=(0.08, 0.25), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.9),
        part(cut("doctor"), heart + 0.8, ("Dm",), pad=0.8, bright=(0.3, 0.9), arp=0.7, bass=0.7, kick=0.75),
        part(told, cut("wrong"), ("Gm", "Dm"), pad=0.8, bright=(0.12, 0.25)),
        part(cut("wrong"), cut("phone"), minor, pad=1.25, bright=(0.45, 0.8), arp=0.35, step=2, tune=theme, lead=0.75),
        # after him
        part(cut("phone"), cut("cry"), ("Bb", "F", "Gm", "Am"), pad=0.9, bright=(0.3, 0.55), arp=0.55, kick=0.45, beat="half"),
        part(cut("cry"), cut("sorry"), minor, pad=1.0, bright=(0.3, 0.45), tune=lift, keys=0.8),
        part(cut("sorry"), cut("again"), ("Bb", "C", "Dm", "Dm"), pad=1.0, bright=(0.35, 0.75)),
        part(cut("again"), said + 0.3, ("Bb", "F", "Gm", "A"), pad=0.9, bright=(0.35, 0.55), arp=0.3, step=2, tune=theme,
             keys=0.8),
        part(said + 0.3, seconds, ("D",), pad=1.3, bright=(0.75, 1.0), arp=0.95, bass=1.0, kick=0.95, hats=0.8, clap=0.6,
             tune=(("D5", 1.5), ("F#5", 1.5), ("A5", 1), ("B5", 1), ("A5", 3)), lead=1.0),
    ]
    hits = [("impact", 0.02, 0.45), ("riser", cut("until"), cut("lastlie") - cut("until")), ("impact", cut("lastlie"), 0.6),
            ("swell", cut("hook"), 1.6), ("crash", cut("hook"), 0.55), ("swell", cut("plea"), 1.6), ("crash", cut("plea"), 0.5),
            ("swell", cut("wrong"), 1.8), ("crash", cut("wrong"), 0.7), ("impact", cut("wrong") + 0.02, 0.45),
            ("riser", sudden, max(0.5, down - sudden)), ("impact", down + 0.66, 1.0), ("riser", said - 1.5, 1.8),
            ("crash", said + 0.3, 1.0), ("impact", said + 0.3, 0.55)]
    hushes = [(but - 0.05, but + 0.35), (down, down + 1.15), (never, never + 0.95), (heart + 0.8, told - 0.1)]
    return trance.render(seconds, parts, hits, hushes)


def soundtrack(film: ShortFilm) -> tuple[np.ndarray, int]:
    """the voices in a small room, the score ducking under them, and the sounds of the places: stereo at 48 kHz"""
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= nf.ducking(tune, voice, rate, under=9.0)[:, None]
    after = np.clip((np.arange(n) / rate - film.ends[-1] - 0.25) / 0.6, 0, 1).astype(np.float32)
    tune *= (1 + 1.3 * after)[:, None]  # once she has finished, the music has the room
    both = voice + 0.75 * effects(film, voice, rate)
    track = tune + np.stack([both + 0.13 * nf.room(voice, rate, 41), both + 0.13 * nf.room(voice, rate, 42)], axis=1)
    edge = int(0.6 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))  # no clipping before the loudness pass
    return track.astype(np.float32), rate


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--voices", type=Path, required=True, help="the long film's takes")
    ap.add_argument("--new", type=Path, required=True, help="the grown daughter's takes")
    ap.add_argument("--opening", type=Path, required=True, help="the new opening's take")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times, or name:share, for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate, cuts, starts, ends = voice_track(args.voices, args.new, args.opening)
    film = ShortFilm(voice, rate, cuts, starts, ends, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = []
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            k = ORDER.index(name) if share else 0
            times.append(film.cuts[k] + float(share) * (film.cuts[k + 1] - film.cuts[k]) if share else float(name))
        for t in times or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]:
            cv2.imwrite(str(args.stills / f"at_{t:06.2f}.png"), film.frame(t))
        print("cuts", {name: round(c, 2) for name, c in zip(ORDER, film.cuts, strict=False)})
        print("length", round(film.length, 2))
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="nanna_short_"))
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
            partial = work / f"part_{k}.mp4"  # a stopped render must not pass for a finished shot
            encode(film, first, last, partial)
            partial.replace(parts[-1])
            print(f"shot {k} {ORDER[k]}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    nf.write_wav(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
