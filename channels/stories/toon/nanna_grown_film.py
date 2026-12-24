"""Nanna, told by his grown daughter: a home without a mother, what nobody notices, she grows up and
marries, and then she loses him. The childhood is the little daughter's film (nanna_child_film), her
growing up and his last meal are the long film's (nanna_film), and the ending is the owner's. No child's
voice. A sample for the owner to judge: nothing here posts anything.

  python3 -m channels.stories.toon.nanna_grown_film --voices DIR --new DIR --out film.mp4 [--work DIR]
  python3 -m channels.stories.toon.nanna_grown_film --voices DIR --new DIR --stills DIR [--at 1,2]

--voices holds the long film's takes (aoede_a..f, charon_a..c, leda_a); --new holds aoede_g.wav to
aoede_i.wav for the lines of nanna_grown.json. The score is trance, synthesised in trance.py.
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
from channels.stories.toon import cast, climax, family, homes, office, trance, wedding
from channels.stories.toon import nanna_child_film as cf
from channels.stories.toon import nanna_film as nf
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    box,
    place,
    rgb,
    rx,
    rz,
    v3,
)
from channels.stories.toon.film import (
    FPS,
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

STORY = Path(__file__).parents[1] / "nanna_grown.json"
ORDER = (  # childhood without a mother, his work, she grows and marries, the last days, after him
    "hook", "amma", "braid", "note", "curry", "frock", "ptm", "calls", "lie", "truth", "photo", "health", "chest", "rare",
    "degree", "turn", "wedding", "plea", "brave", "alone", "call", "answer", "door", "seen", "feed", "full", "meal",
    "fall", "bed", "repu", "doctor", "last", "wrong", "phone", "cry", "want", "sorry", "again")
HOLDS = {"calls": 0.25, "rare": 0.45, "degree": 0.35, "wedding": 0.3, "plea": 0.15, "alone": 0.3, "call": 0.3, "answer": 0.25,
         "door": 0.45, "seen": 0.2, "feed": 0.3, "full": 0.45, "meal": 0.9, "fall": 0.35, "bed": 0.6, "repu": 0.5,
         "doctor": 0.5, "last": 0.45, "wrong": 0.35, "phone": 0.9, "cry": 1.2, "want": 0.6, "sorry": 0.45, "again": 0.35}
AFTER = {"chest": 0.55, "fall": 0.65, "bed": 0.4, "repu": 0.6, "meal": 0.4, "want": 0.2}  # a picture stays this long (0.1)
FIRST_HOLD, HOLD, TAIL = 0.2, 0.15, 3.0
CAPTION_Y = nf.CAPTION_Y | {"sorry": 1420}  # under her face
DESK = nf.DESK


def story() -> list[dict]:
    return json.loads(STORY.read_text(encoding="utf-8"))["scenes"]


def scenes_in_order() -> list[dict]:
    """each scene's words, from the new lines where there are new ones"""
    have = {s["key"]: s for s in nf.story()} | {s["key"]: s for s in story()}
    return [have[key] for key in ORDER]


def new_pieces(folder: Path, rate_wanted: int, lines: list[dict] | None = None, keep: float | None = None) -> dict[str, np.ndarray]:
    """the new recordings cut into their lines, slowed like the long film's quicker takes; a pause is left
    at most `keep` seconds long"""
    scenes, pieces = lines or story(), {}
    for take in dict.fromkeys(s["take"] for s in scenes):
        clip, rate = narration.read(str(folder / f"aoede_{take}.wav"))
        if rate != rate_wanted:
            raise SystemExit(f"aoede_{take}.wav is at {rate} Hz, not {rate_wanted}")
        mine = [s for s in scenes if s["take"] == take]
        says, before = [s["say"] for s in mine], 0.0
        spans = nf.sobs_move_on(clip, rate, nf.scene_spans(clip, rate, says), says)
        for scene, (a, b) in zip(mine, spans, strict=True):
            pace = len(narration.words_only(scene["say"])) / (b - a)
            if scene["say"].startswith("<"):
                a = nf.lead_in(clip, rate, before, a)
            before = b
            piece = clip[max(0, int((a - 0.06) * rate)): int((b + 0.15) * rate)]
            piece = levelled(stretched(piece, rate, max(0.80, min(1.0, nf.PACE / pace))), rate)
            piece = narration.shorten_silence(piece, rate, keep=keep or (0.8 if take == "i" else 0.6)).copy()
            fade = int(0.02 * rate)
            piece[:fade] *= np.linspace(0, 1, fade)
            piece[-fade:] *= np.linspace(1, 0, fade)
            pieces[scene["key"]] = piece
    return pieces


def voice_track(old: Path, new: Path) -> tuple[np.ndarray, int, list[float], list[float], list[float]]:
    """her lines in the film's order with room to feel them: the sound, its rate, and for every scene the
    second its picture starts and its words start and end"""
    long, rate, _, starts_old, ends_old = nf.voice_track(old)
    pieces = {s["key"]: long[round(a * rate): round(b * rate)] for s, a, b in zip(nf.story(), starts_old, ends_old, strict=True)}
    pieces.update(new_pieces(new, rate))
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


class GrownFilm(cf.ChildFilm):
    SHOTS = ORDER

    def __init__(self, voice: np.ndarray, rate: int, cuts: list[float], starts: list[float], ends: list[float], ss: float = 1.5):
        self.voice, self.rate = voice, rate
        self.length = len(voice) / rate
        self.cuts = [*cuts, self.length]
        self.starts, self.ends = starts, ends
        self.renderer = Renderer(ss=ss)
        builders = {"flat": office.flat_set, "kitchen": cf.kitchen_set, "stage": homes.stage_set, "hall": homes.hall_set,
                    "mandapam": wedding.mandapam_set, "home": lambda: homes.home_set(lit=True), "herhome": wedding.her_home_set,
                    "doorway": climax.doorway_set, "ward": climax.ward_set, "memorial": climax.memorial_set,
                    "amma": lambda: climax.memorial_set(picture=family.amma_bust(), forehead=1.420), "both": cf.shrine_both}
        self.sets = {name: build().arrays() for name, build in builders.items()}
        self.captions(voice, rate, starts, ends)
        self.title = (lettering("అమ్మ లేని ఇంట్లో", 420, 100, cf.WHITE), lettering("నాన్న", 590, 190, cf.YELLOW))
        self.ask = (lettering("మరిన్ని వీడియోల కోసం", 1320, 80, cf.WHITE), lettering("ఫాలో అవ్వండి", 1430, 104, cf.YELLOW))
        yy, xx = np.mgrid[0:H, 0:W].astype(F32)
        edge = np.clip(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H * 0.47) / (H * 0.62)) ** 2 - 0.22, 0, 1)
        self.vignette = np.repeat((128 * (1 - 0.46 * edge)).astype(np.uint8)[..., None], 3, -1)
        self.memory = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((0.86, 6), (0.98, 6), (1.07, 10))],
                               -1).astype(np.uint8)[:, None, :]
        self.cold = np.stack([np.clip(np.arange(256) * k + lift, 0, 255) for k, lift in ((1.06, 6), (0.94, 2), (0.82, 0))],
                             -1).astype(np.uint8)[:, None, :]
        self.sparkle = np.random.default_rng(5).uniform(0, 1, (9, 3))
        self.notes = [(nf.bubble(text, dot), dx, dy) for text, dot, dx, dy in nf.NOTIFICATIONS]
        self.honk = nf.bubble("బీప్! బీప్!", (251, 188, 5, 255), 68)
        self.call_note = nf.bubble("US client call", (52, 168, 83, 255), 48)
        self.time_note = nf.bubble("రాత్రి 1:00", (66, 133, 244, 255), 48)
        self.ring_note = nf.bubble("Calling నాన్న...", (52, 168, 83, 255), 56)
        self.her_note = nf.bubble("బంగారు తల్లి calling...", (52, 168, 83, 255), 56)
        self.chit_note, self.chit_wet, self.sticky = cf.chit_sprite(), cf.chit_sprite(spot=True), cf.sticky_sprite()
        self.tags = {name: nf.bubble(name, colour, 60) for name, colour in
                     (("నాకు", (236, 72, 140, 255)), ("నాన్నకి", (66, 133, 244, 255)))}
        self.calls = [nf.bubble(text, colour, 54) for text, colour in
                      (("Deadline: today!", (234, 67, 53, 255)), ("Manager calling...", (52, 168, 83, 255)),
                       ("Urgent: client issue", (234, 67, 53, 255)), ("Meeting in 5 min", (66, 133, 244, 255)),
                       ("Where is the report?", (251, 188, 5, 255)))]
        self.school = nf.bubble("Parents' Meeting", (66, 133, 244, 255), 56)
        self.paper_tag = nf.bubble("Health Report", (234, 67, 53, 255), 56)

    def captions(self, voice, rate, starts, ends, scenes: list[dict] | None = None, new: set[str] | None = None) -> None:
        """the words on screen: new lines marked like the daughter's film, the others like the long film"""
        new = new or {s["key"] for s in story()}
        self.words, self.said = [], []
        for scene, a, b in zip(scenes or scenes_in_order(), starts, ends, strict=True):
            key = scene["key"]
            mine = phrase_captions(voice, rate, a, b, scene["phrases"], scene["say"].startswith("<"))
            self.said.append(mine)
            for s, e, text in mine:
                if key in new:
                    heavy = any(word in text for word in cf.HEAVY)
                    marked = heavy or any(word in text for word in cf.KEY)
                    colour = (cf.BLUE if any(word in text for word in cf.HIS) else cf.PINK
                              if any(word in text for word in cf.TO_HIM) else cf.YELLOW if marked else cf.WHITE)
                    size = 116 if heavy else 106 if marked else 96
                else:
                    heavy = any(word in text for word in nf.HEAVY.get(key, ()))
                    marked = heavy or any(word in text for word in nf.KEY_WORDS)
                    colour = nf.SPEAKER.get(key, cf.YELLOW if marked else cf.WHITE)
                    if key == "call" and ("నాన్నా" in text or "తిన్నావా" in text):
                        colour = cf.PINK
                    big = ("తప్పు", "అలాగే", "నిండిందమ్మా", "తిన్నావా", "చూడలేనేమో")
                    size = (124 if heavy or any(w in text for w in big) else 112 if "అబద్ధం" in text or "అలసట లేద" in text
                            else 104 if marked else 96)
                y = CAPTION_Y.get(key, cf.SAY_Y)
                self.words.append((s, min(e, b + 0.3), lettering(text, y, size, colour)))
        last_s, _, last = self.words[-1]
        self.words[-1] = (last_s, ends[-1] + 1.0, last)
        self.words = [(a, min(b, after[0]), words) for (a, b, words), after in zip(self.words, self.words[1:], strict=False)
                      ] + self.words[-1:]  # one line of words at a time

    # ------------------------------------------------ the long film's pictures, under these names
    shot_door = nf.NannaFilm.shot_door  # she comes home at night and finds his plate
    shot_wrong = nf.NannaFilm.shot_final  # his photograph, the petals falling

    # ------------------------------------------------ he falls, alone in the house
    def fallen(self, t) -> Soup:
        pos = v3(*self.FALLEN)
        him = family.nanna(t, "down", "down", outfit="tee", old=True, glasses=False, slippers=None, tired=1.0, smile=0.0,
                           sad=0.5, closed=True)
        return put(him, pos, 0.12).moved(cast.about(tuple(pos), rz(1.50))).moved(place((0.0, 0.17, 0.0)))

    def alone_on_floor(self, t, v, d) -> Shot:
        """nobody there: his spectacles beside him, the call still on"""
        k = ease(v / d)
        shot = self.shot("flat", NIGHT, mix((-2.12, 1.36, 1.84), (-1.96, 1.04, 1.30), k), mix((-1.50, 0.30, -0.02), (-1.40, 0.14, 0.20), k),
                         42, focus=(-1.45, 0.20, 0.20), reach=0.9)
        shot.add(self.fallen(t), office.spectacles((-1.66, 0.012, 0.50), 0.7))
        shot.add(wedding.phone((-1.22, 0.010, 0.44), -0.9, 0.3).moved(cast.about((-1.22, 0.010, 0.44), rx(-math.pi / 2))))
        shot.suns.append(((-1.22, 0.035, 0.44), 150, (240, 190, 130), 0.20 + 0.14 * math.sin(t * 7)))
        shot.lamps = [((-1.45, 0.85, 0.55), 0.55, 0.45, False)]
        shot.dark = 0.48 + 0.10 * k
        return shot

    def shot_fall(self, t, u, d) -> Shot:
        sudden = self.word("fall", "నాన్న", 0.55) - 0.15
        down = self.word("fall", "పడిపోయారు", 0.80) - 0.15
        if u > down + 1.15:
            return self.alone_on_floor(t, u - down - 1.15, max(0.6, d - down - 1.15))
        grip = ease((u - sudden) / 0.45)
        drop = clamp((u - down) / 0.85)
        fall = 1.50 * drop * drop
        settle = ease((u - down + 0.35) / 1.1)
        eye = mix((0.10, 1.48, 2.90), (-0.85, 1.62, 3.45), settle)
        target = mix((-0.18, 0.92, 0.05), (-1.02, 0.42, 0.14), settle)
        if 0.85 < u - down < 1.25:  # the floor takes him
            jolt = 0.020 * math.sin((u - down) * 55) * (1.25 - (u - down)) / 0.4
            eye, target = eye + v3(0, jolt, 0), target + v3(0, jolt, 0)
        shot = self.shot("flat", NIGHT, eye, target, 40, focus=(-0.6, 0.8, 0.1), reach=2.6)
        pos = v3(*self.FALLEN)
        sway = 0.05 * grip * math.sin(u * 6) * (1 - drop)
        talking = u < sudden and math.sin(t * 2.3) > -0.55
        hands = {"right_at": mix((0.175, 1.290, 0.075), (0.020, 0.995, 0.215), grip)}
        if drop > 0.05:
            hands = {"right_at": mix((0.020, 0.995, 0.215), (0.300, 1.230, 0.150), drop),
                     "left_at": mix((-0.262, 0.700, 0.060), (-0.420, 1.150, 0.120), drop)}
        him = family.nanna(t, "down", "phone", outfit="tee", old=True, glasses=True, slippers=None, tired=1.0, sad=0.4 + 0.6 * grip,
                           smile=0.0, mouth=0.55 * abs(math.sin(t * 9.3)) if talking else 0.35 * grip,
                           closed=grip > 0.7, nod=0.18 * grip * (1 - drop), tilt=-0.12 * (1 - grip), lean=0.16 * grip * (1 - drop),
                           **hands)
        shot.add(put(him, pos, 0.12).moved(cast.about(tuple(pos), rz(fall + sway * 0.6))).moved(place((0.0, 0.17 * drop * drop, 0.0))))
        held = nf.Placed(pos, 0.12).world((0.175, 1.292, 0.050))
        if u < sudden + 0.25:
            shot.add(wedding.phone(held, -1.1, 0.2))
        else:  # the phone slips from his hand, the other side still talking
            slip = clamp((u - sudden - 0.25) / 0.6)
            at = mix(held, (-0.20, 0.010, 0.48), slip) + v3(0.0, 0.25 * math.sin(math.pi * slip), 0.0)
            phone = wedding.phone(at, -0.5, 0.3 + 5.0 * slip * (1 - slip))
            shot.add(phone.moved(cast.about(tuple(at), rx(-math.pi / 2 * ease((slip - 0.6) / 0.4)))))
            if slip >= 1:
                shot.suns.append((tuple(at + v3(0, 0.02, 0)), 130, (240, 190, 130), 0.22 + 0.12 * math.sin(t * 7)))
        shot.add(put(office.laptop(), nf.LAPTOP), office.mug((0.37, DESK, -0.02)), office.clock((-0.14, 1.86, -2.02), 11.6, 0.13))
        if grip > 0.2 and drop < 0.4:
            shot.pain = ((-0.36, 0.98, 0.24), 0.85 * grip * (1 - drop / 0.4) * (0.75 + 0.25 * math.sin(u * 10)))
        shot.lamps = [self.screen(0.7), ((-0.70, 1.30, 0.70), 0.90, 0.45, False)]
        shot.dark = 0.30 + 0.16 * settle
        return shot

    # ------------------------------------------------ the tomorrow that never came
    def shot_repu(self, t, u, d) -> Shot:
        never = self.word("repu", "ఆ రేపన్నదే", 0.50) - 0.25
        if u < never:  # as he said it, his eyes already shut
            k = ease(u / never)
            shot = self.held("bed")
            shot.eye = mix(shot.eye, shot.eye + (shot.target - shot.eye) * 0.22, k)
            return shot
        v = u - never
        k = ease(v / max(1.0, d - never))
        shot = self.shot("ward", cf.DAWN, mix((0.60, 1.66, 0.96), (0.80, 1.86, 1.70), k), mix((0.24, 0.98, -0.86), (0.24, 0.90, -0.76), k),
                         46, focus=(0.3, 1.0, -0.6), reach=2.2)
        dawn = Soup()
        dawn.add(box((-0.78, 1.62, -2.030), (0.66, 0.68, 0.004)), rgb(176, 214, 250), 1)
        dawn.add(box((-0.78, 1.46, -2.027), (0.66, 0.34, 0.002)), rgb(255, 212, 160), 1)
        for dx, w, h_ in ((-0.33, 0.035, 0.72), (0.0, 0.035, 0.72), (0.33, 0.035, 0.72)):
            dawn.add(box((-0.78 + dx, 1.62, -2.022), (w, h_, 0.010)), rgb(240, 240, 236))
        for dy in (-0.34, 0.34):
            dawn.add(box((-0.78, 1.62 + dy, -2.020), (0.70, 0.035, 0.010)), rgb(240, 240, 236))
        shot.add(dawn)
        shot.add(put(family.woman(t, "chest", "down", outfit="married", sad=1.0, smile=0.0, tears=1.0, nod=0.18,
                                  turn=0.35 * ease((v - 1.2) / 1.2), closed=(v % 3.0) > 2.8), (0.64, 0.0, -0.42), -2.05))
        shot.add(climax.heartbeat(0.0, 0.0))
        shot.lamps = [((-0.30, 1.30, -1.30), 0.66, 0.16, False), ((0.60, 1.20, -0.42), 0.45, 0.30, False)]
        shot.dark = 0.26
        return shot

    # ------------------------------------------------ the pressure was too much
    def shot_doctor(self, t, u, d) -> Shot:
        told = self.word("doctor", "డాక్టర్", 0.70) - 0.2
        if u < told:  # the calls on top of him, then the line goes flat
            return cf.ChildFilm.shot_doctor(self, t, u, d)
        v = u - told
        k = ease(v / max(1.0, d - told))
        shot = self.shot("ward", nf.WARD, mix((-0.50, 1.62, 2.30), (-0.54, 1.52, 1.94), k), (-0.62, 1.12, 0.22), 39,
                         focus=(-0.6, 1.1, 0.3), reach=1.4)
        his, hers, yaw = v3(-0.94, 0.0, 0.10), v3(-0.36, 0.0, 0.30), 0.90
        shoulder = hers + v3(-0.20, 1.085, 0.020)
        stands = nf.Placed(his, yaw)
        shot.add(put(family.nanna(t, "give", "lap", old=True, outfit="doctor", slippers="formal", glasses=False, mustache=False,
                                  smile=0.05, sad=0.85, nod=0.16, turn=0.05, left_at=stands.local(shoulder),
                                  closed=(v % 2.8) > 2.62), his, yaw))
        shot.add(put(family.woman(t, "chest", "down", outfit="married", sad=1.0, smile=0.0, tears=1.0, turn=0.10,
                                  nod=-0.06 + 0.24 * ease((v - 0.6) / 0.8), closed=v > 1.4), hers, -0.72))
        shot.add(climax.heartbeat(0.0, 0.0))
        shot.lamps = [((-0.45, 1.55, 0.85), 0.75, 0.45, False)]
        shot.dark = 0.30
        return shot

    # ------------------------------------------------ his medicines unopened, her last slip
    def shot_last(self, t, u, d) -> Shot:
        slip = self.word("last", "పక్కనే", 0.36) - 0.25
        if u < slip:
            k = ease(u / slip)
            shot = self.shot("flat", NIGHT, mix((0.22, 1.42, 0.74), (0.12, 1.30, 0.55), k), (0.0, 0.76, 0.02), 36,
                             focus=(0.0, 0.77, 0.02), reach=0.8)
            shot.add(cf.medicine_box((-0.13, DESK, 0.00), 0.25), cf.medicine_box((0.04, DESK, -0.06), -0.2, rgb(40, 160, 110)),
                     cf.medicine_box((-0.02, DESK + 0.052, -0.03), 0.05, rgb(230, 130, 40)))
            for x, z, yaw in ((0.13, 0.07, 0.4), (0.06, 0.13, -0.15)):
                shot.add(office.pills((x, DESK + 0.005, z), yaw).moved(cast.about((x, DESK + 0.005, z), rx(-math.pi / 2))))
            shot.add(office.spectacles((-0.14, DESK + 0.010, 0.13), 0.45))
            shot.lamps = [((0.0, 1.05, 0.12), 0.40, 0.60, False)]
            shot.dark = 0.44
            return shot
        v = u - slip
        k = ease(v / max(1.0, d - slip))
        box_at = v3(-0.30, 0.878, 0.43)
        shot = self.shot("kitchen", NIGHT, mix((-0.20, 1.62, 1.32), (-0.27, 1.50, 1.06), k), (-0.29, 0.92, 0.42), 38,
                         focus=(-0.3, 0.9, 0.43), reach=0.8)
        shot.add(climax.open_box(box_at, 1.0), cf.chit(box_at + v3(0.02, 0.100, 0.0), 0.1))
        read = self.word("last", "బాగా తిను", 0.70) - slip - 0.6
        if v > read:
            shot.stamps.append((self.chit_wet, 540, 700 + 6 * math.sin(v * 1.6), nf.pop(v - read), 1.0))
        shot.lamps = [((-0.30, 1.20, 0.60), 0.45, 0.55, False)]
        shot.dark = 0.46
        return shot

    # ------------------------------------------------ forgive me, both of you watching
    def shot_sorry(self, t, u, d) -> Shot:
        lack = self.word("sorry", "అమ్మ లేని", 0.34) - 0.2
        k = ease(u / d)
        shot = self.shot("both", nf.LAMPLIT, mix((0.0, 1.38, 2.60), (0.0, 1.26, 2.12), k), mix((0.0, 0.74, -0.30), (0.0, 0.76, -0.32), k),
                         44, focus=(0.0, 0.9, -0.2), reach=1.6)
        for i, at in enumerate(cf.LAMPS_AT):
            shot.add(cf.little_flame(v3(*at), t + i))
            shot.suns.append((tuple(v3(*at) + v3(0, 0.03, 0.02)), 150, (50, 140, 245), 0.42 + 0.05 * math.sin(t * 11 + i * 2)))
        up = ease((u - lack) / 1.0) * (1 - ease((u - d + 1.3) / 0.8))
        bow = 0.30 * (1 - up)
        shot.add(put(family.woman(t, "chest", "chest", legs="kneel", outfit="plain", sad=1.0, smile=0.0, tears=1.0,
                                  nod=bow - 0.08 * up, turn=0.42 * up, lean=0.10 * (1 - up), mouth=self.mouth(t),
                                  closed=bow > 0.2 or (u % 2.8) > 2.62, left_at=(-0.012, 0.955, 0.200),
                                  right_at=(0.012, 0.955, 0.200)), (0.0, -0.28, 0.34), math.pi * 0.0))
        shot.lamps = [((0.0, 1.20, -0.30), 0.75, 0.45, False), ((0.0, 0.80, 0.50), 0.45, 0.50, False)]
        shot.dark = 0.38
        return shot

    # ------------------------------------------------ be born to me
    def cradle(self, t, u, d) -> Shot:
        """she kneels with a sleeping newborn in her arms: the one she will be mother to"""
        k = ease(u / d)
        shot = self.shot("flat", nf.WARM, mix((-0.46, 1.25, 2.00), (-0.56, 1.12, 1.58), k), mix((-0.72, 0.65, 0.26), (-0.71, 0.68, 0.30), k),
                         38, focus=(-0.70, 0.75, 0.46), reach=0.9)
        hers = v3(-0.72, -0.02, 0.22)
        rock = 0.018 * math.sin(t * 2.4)
        lift = 0.005 * math.sin(t * 4.8)
        baby = hers + v3(0.085 + rock, 0.725 + lift, 0.270)
        shot.add(put(family.baby(t), baby, 0.0, 0.50, -0.34, -1.30 + rock * 1.5))
        kneels = nf.Placed(hers, 0.0, 0.20, shift=(0.0, -0.300, -0.030))  # how family.woman lowers her
        under_head = kneels.local(baby + v3(0.035, -0.075, -0.015))
        under_body = kneels.local(baby + v3(-0.190, -0.085, 0.000))
        open_ = ease((u - self.word("again", "నిన్ను", 0.80) - 0.2) / 0.6)
        shot.add(put(family.woman(t, "hold", "hold", legs="kneel", outfit="plain", smile=0.95, sad=0.20, tears=1.0,
                                  nod=0.16 + 0.02 * math.sin(t * 2.4) - 0.10 * open_, tilt=0.13 + rock, turn=0.12,
                                  closed=u < d - 1.1 and (u % 3.2) > 0.9 and open_ < 0.5, mouth=self.mouth(t),
                                  left_at=under_body, right_at=under_head,
                                  left_elbow=kneels.local(hers + v3(-0.250, 0.600, 0.150)),
                                  right_elbow=kneels.local(hers + v3(0.250, 0.610, 0.150))), hers, 0.0))
        shot.suns.append(((-0.67, 0.74, 0.46), 430, (70, 150, 235), 0.14 + 0.08 * ease(u / d)))
        shot.lamps = [((-0.62, 1.20, 0.72), 0.55, 0.55, False), ((-0.72, 0.80, 0.0), 0.35, 0.35, False)]
        shot.dark = 0.34
        return shot


NIGHT = nf.NIGHT


# ---------------------------------------------------------------- the sounds of the places
def effects(film: GrownFilm, voice: np.ndarray, rate: int) -> np.ndarray:
    """crickets, birds, the stove, the school bell, keys, the wedding, the phone, rain, the ward, the temple
    bell: all made here"""
    n = len(voice)
    track = np.zeros(n, np.float32)
    t = np.arange(n) / rate
    rng = np.random.default_rng(3)
    window, noise_band = nf.window, nf.noise_band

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
    alone_at = at("meal", "చివరి", 0.65) - 0.9
    dont = at("bed", "నువ్వు", 0.72) - 0.35
    rings = at("phone", "నీ నంబర్", 0.25) + 1.1
    asks = at("phone", "తిన్నావా", 0.72) - 0.20

    nights = sum(window(n, rate, a, b) for a, b in (
        (cut("calls"), end("rare")), (home_at, cut("call")), (cut("answer"), cut("door")), (cut("seen"), cut("meal")),
        (alone_at, cut("bed")), (cut("cry"), end("want"))))  # crickets far off
    chirp = np.sin(2 * np.pi * 4300 * t) * (np.sin(2 * np.pi * 31 * t) > 0.2) * (np.sin(2 * np.pi * 1.7 * t) > -0.2)
    track += (chirp * nights * 10 ** (-56 / 20)).astype(np.float32)

    for a, b, level in ((cut("braid"), end("note"), 0.020), (cut("repu") + film.heard("repu", "ఆ రేపన్నదే", 0.5), end("repu"), 0.010)):
        when = a + 0.3
        while when < b - 0.3:  # birds
            base = rng.uniform(2400, 3600)
            for i in range(int(rng.integers(2, 5))):
                length = int(0.07 * rate)
                sweep = base + 900 * np.sin(np.linspace(0, math.pi, length))
                peep = (np.sin(2 * np.pi * np.cumsum(sweep) / rate) * np.hanning(length)).astype(np.float32)
                add(track, rate, when + 0.11 * i, peep, level)
            when += float(rng.uniform(0.8, 1.6))
    stove = window(n, rate, cut("braid"), at("braid", "నా కోసం", 0.34) - 0.2) + window(n, rate, cut("note"), at("note", "బాగా", 0.66))
    crackle = noise_band(n, rate, 5200, 2200, 8) * (noise_band(n, rate, 9, 6, 9) ** 2)
    track += (np.clip(crackle, -3, 3) * stove * 10 ** (-52 / 20)).astype(np.float32)

    serve = at("curry", "కూరలో", 0.34) - 0.25
    for i in range(len(cf.CURRY)):  # each piece landing
        add(track, rate, serve + 0.20 * i + 0.24, tone(rate, 0.16, [(1900.0 + 130 * i, 1.0), (3100.0, 0.5)], 34, 0.001), 0.040)
    for i, f in enumerate((587.3, 880.0, 1174.7)):  # the new frock
        add(track, rate, cut("frock") + 0.3 + 0.16 * i, tone(rate, 0.8, [(f, 1.0), (f * 2, 0.3)], 5.0, 0.004), 0.030)
    clap = (noise_band(int(0.05 * rate), rate, 1400, 900, 12) * np.exp(-np.arange(int(0.05 * rate)) / rate * 90)).astype(np.float32)
    for i in range(8):
        add(track, rate, cut("frock") + 0.55 + 0.349 * i, clap, 0.045)
    bell = tone(rate, 1.3, [(880.0, 1.0), (2217.0, 0.6), (3520.0, 0.3)], 4.0, 0.002)  # the school bell
    for i in range(3):
        add(track, rate, cut("ptm") + 0.1 + 0.30 * i, bell, 0.050)
    hum = window(n, rate, cut("ptm"), end("ptm"), 0.3)
    track += (noise_band(n, rate, 520, 380, 11) * (0.6 + 0.4 * np.sin(2 * np.pi * 3.1 * t)) * hum * 10 ** (-46 / 20)).astype(np.float32)

    for i, f in enumerate((880.0, 1318.5)):  # the call connects
        add(track, rate, cut("calls") + 0.12 + 0.14 * i, tone(rate, 0.25, [(f, 1.0)], 7.0, 0.005), 0.040)
    desk_at = at("truth", "ఎర్రబడ్డ", 0.55) - 0.02
    close_at = at("turn", "లాప్‌టాప్", 0.45) - 0.35
    for a, b, level, seed in ((cut("calls"), cut("lie"), 0.022, 5), (desk_at + 1.1, cut("photo"), 0.026, 6),
                              (cut("turn"), close_at, 0.022, 8)):
        nf.typing_clicks(track, rate, a, b, level, seed)
    add(track, rate, at("chest", "అస్సలు", 0.2) - 0.1 + 1.2, tone(rate, 0.25, [(1500.0, 1.0), (2300.0, 0.5)], 22, 0.001), 0.055)

    chime = {f: tone(rate, 1.6, [(f, 1.0), (f * 2.76, 0.4)], 2.8, 0.004) for f in (783.99, 1046.5, 1318.5, 1568.0)}
    add(track, rate, 0.05, chime[783.99], 0.045)
    items = at("health", "నా", 0.34) - 0.15
    for i, f in enumerate((783.99, 1046.5, 1318.5, 1568.0)):  # one burden after another
        add(track, rate, items + 0.36 * i, chime[f], 0.024)

    burst = noise_band(int(0.05 * rate), rate, 1500, 900, 9) * np.exp(-np.arange(int(0.05 * rate)) / rate * 120).astype(np.float32)
    claps = np.zeros(n, np.float32)
    for when in rng.uniform(cut("degree") + 0.5, end("degree") - 0.3, int((end("degree") - cut("degree")) * 40)):
        add(claps, rate, float(when), burst, float(rng.uniform(0.016, 0.044)))
    clap_at = film.heard("degree", "అందరూ", 0.46)
    hands = window(n, rate, cut("degree") + 0.5, end("degree") - 0.3, 0.5)
    louder = 0.45 + 0.55 * window(n, rate, cut("degree") + clap_at - 0.2, cut("degree") + clap_at + 2.2, 0.4)
    track += claps * hands * louder
    shut = (noise_band(int(0.09 * rate), rate, 500, 450, 14) * np.exp(-np.arange(int(0.09 * rate)) / rate * 60)).astype(np.float32)
    add(track, rate, close_at + 0.86, shut, 0.15)  # the lid comes down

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
    wet += window(n, rate, alone_at, cut("fall"), 0.8) * 0.45 + window(n, rate, cut("phone"), rings, 0.4) * 0.6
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

    ward = window(n, rate, cut("bed"), at("repu", "ఆ రేపన్నదే", 0.5) - 0.3, 0.8)  # the hospital hum and beat
    track += (noise_band(n, rate, 300, 220, 81) * ward * 10 ** (-52 / 20)).astype(np.float32)
    beep = tone(rate, 0.12, [(988.0, 1.0), (1976.0, 0.18)], 14, 0.004)
    when = cut("bed") + 0.35
    while when < at("repu", "ఆ రేపన్నదే", 0.5) - 0.4:
        weak = ease((when - dont - 0.8) / max(0.8, end("bed") - dont - 1.2))
        add(track, rate, when, beep, 0.030 * (1 - 0.7 * weak))
        when += 1 / 0.9
    buzz = tone(rate, 0.42, [(160.0, 1.0), (320.0, 0.6), (480.0, 0.3)], 1.0, 0.02)
    for when in (cut("doctor") + 0.05, cut("doctor") + 0.80):
        add(track, rate, when, buzz, 0.042)
    ding = tone(rate, 0.6, [(1318.5, 1.0), (1976.0, 0.5)], 7.0, 0.003)
    for i in range(5):
        add(track, rate, cut("doctor") + 0.16 * i, ding, 0.030)
    flat = np.sin(2 * np.pi * 988.0 * t) * window(n, rate, at("doctor", "నాన్న గుండె", 0.28) + 1.0, at("doctor", "డాక్టర్", 0.7), 0.3)
    track += (flat * 10 ** (-44 / 20)).astype(np.float32)

    temple = tone(rate, 4.5, [(392.0, 1.0), (523.3, 0.5), (785.0, 0.4), (1046.5, 0.2)], 1.1, 0.004)
    for when, level in ((cut("amma") + 0.2, 0.050), (cut("wrong") + 0.15, 0.070), (cut("sorry") + 0.1, 0.050)):
        add(track, rate, when, temple, level)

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
def score(film: GrownFilm, seconds: float) -> np.ndarray:
    """trance under her story: soft keys at first, a beat for her childhood and her graduation, the theme
    for the wedding and for feeding him, nothing when he falls or when tomorrow does not come, and the
    theme in full once she has finished"""

    def cut(name: str) -> float:
        return film.cuts[film.SHOTS.index(name)]

    def at(name: str, word: str, fallback: float) -> float:
        return cut(name) + film.heard(name, word, fallback)

    pain = at("chest", "గుండెల్లో", 0.72) - 0.25
    sudden = at("fall", "నాన్న", 0.55) - 0.15
    down = at("fall", "పడిపోయారు", 0.80) - 0.15
    never = at("repu", "ఆ రేపన్నదే", 0.50) - 0.25
    heart = at("doctor", "నాన్న గుండె", 0.28) - 0.2
    told = at("doctor", "డాక్టర్", 0.70) - 0.2
    clap = at("degree", "అందరూ", 0.46) - 0.2
    said = film.ends[-1]
    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    part = trance.Part
    theme, lift = trance.THEME, trance.LIFT
    parts = [
        part(0.0, cut("braid"), minor, pad=0.9, bright=(0.10, 0.40), arp=0.40, step=2, tune=theme, keys=0.9, tune_from=0.7),
        # her childhood: the beat comes in
        part(cut("braid"), cut("calls"), bright, pad=0.7, bright=(0.45, 0.65), arp=0.75, bass=0.8, kick=0.75, hats=0.7, clap=0.5),
        part(cut("curry"), cut("calls"), bright, tune=lift, lead=0.35),
        # his work and the lie: slower and darker
        part(cut("calls"), cut("photo"), dark, pad=0.8, bright=(0.18, 0.30), arp=0.55, bass=0.55, kick=0.6, beat="half"),
        part(cut("photo"), cut("health"), minor, pad=1.0, bright=(0.22, 0.42), tune=theme, keys=0.9),
        part(cut("health"), cut("chest"), dark, pad=0.8, bright=(0.22, 0.34), arp=0.45, bass=0.5, kick=0.55, beat="half"),
        part(cut("chest"), pain, ("Gm", "Dm"), pad=0.8, bright=(0.15, 0.22), arp=0.45, step=2, kick=0.45, beat="half"),
        part(pain, cut("rare"), ("Gm",), pad=0.7, bright=(0.06, 0.06)),
        part(cut("rare"), cut("degree"), ("F", "C", "Bb", "F"), pad=1.0, bright=(0.35, 0.65), tune=lift, lead=0.55),
        # she grows up
        part(cut("degree"), clap, ("F", "C"), pad=0.9, bright=(0.3, 0.9), arp=0.6, kick=0.7, beat="build"),
        part(clap, cut("turn"), bright, pad=0.7, bright=(0.6, 0.85), arp=0.85, bass=0.9, kick=0.85, hats=0.8, clap=0.6,
             tune=lift, lead=0.55),
        part(cut("turn"), cut("wedding"), bright, pad=0.9, bright=(0.3, 0.5), arp=0.5, tune=theme, keys=0.8),
        # married: the send-off
        part(cut("wedding"), cut("alone"), ("Bb", "F", "Gm", "Am"), pad=1.2, bright=(0.4, 0.7), arp=0.35, step=2, tune=theme,
             lead=0.55),
        part(cut("alone"), cut("call"), minor, pad=1.0, bright=(0.2, 0.35), tune=lift, keys=0.85),
        part(cut("call"), cut("door"), ("F", "C", "Dm", "Bb"), pad=0.8, bright=(0.3, 0.45), arp=0.45, bass=0.5, kick=0.5,
             beat="half"),
        part(cut("door"), cut("seen"), ("Gm", "Dm"), pad=0.8, bright=(0.12, 0.3), arp=0.4, step=2, kick=0.55, beat="half"),
        part(cut("seen"), cut("meal"), bright, pad=1.1, bright=(0.4, 0.7), arp=0.5, tune=theme, lead=0.6),
        part(cut("meal"), cut("fall"), dark, pad=0.9, bright=(0.18, 0.3), tune=theme, keys=1.0, tune_from=0.4),
        # the call, the pain, the fall
        part(cut("fall"), sudden, ("Dm",), pad=0.7, bright=(0.14, 0.20), kick=0.45, beat="half"),
        part(sudden, down, ("Dm",), pad=1.0, bright=(0.2, 0.95), arp=0.7, kick=0.8, beat="build"),
        part(down + 1.2, cut("bed"), ("Dm",), pad=0.6, bright=(0.04, 0.04)),
        # the ward and his promise, and the tomorrow that did not come
        part(cut("bed"), never, ("F", "C", "Dm", "Bb"), pad=0.6, bright=(0.20, 0.32), arp=0.30, step=1),
        part(never + 1.0, cut("doctor"), ("Dm",), pad=0.7, bright=(0.08, 0.25), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.9),
        part(cut("doctor"), heart + 0.8, ("Dm",), pad=0.8, bright=(0.3, 0.9), arp=0.7, bass=0.7, kick=0.75),
        part(told, cut("last"), ("Gm", "Dm"), pad=0.8, bright=(0.12, 0.25)),
        part(cut("last"), cut("wrong"), dark, pad=0.8, bright=(0.2, 0.3), tune=theme, keys=1.0, tune_from=0.5),
        part(cut("wrong"), cut("phone"), minor, pad=1.25, bright=(0.45, 0.8), arp=0.35, step=2, tune=theme, lead=0.75),
        # after him
        part(cut("phone"), cut("cry"), ("Bb", "F", "Gm", "Am"), pad=0.9, bright=(0.3, 0.55), arp=0.55, kick=0.45, beat="half"),
        part(cut("cry"), cut("sorry"), minor, pad=1.0, bright=(0.3, 0.45), tune=lift, keys=0.8),
        part(cut("sorry"), cut("again"), ("Bb", "C", "Dm", "Dm"), pad=1.0, bright=(0.35, 0.75)),
        part(cut("again"), said + 0.3, ("Bb", "F", "Gm", "A"), pad=0.9, bright=(0.35, 0.55), arp=0.3, step=2, tune=theme,
             keys=0.8),
        # and then it opens out
        part(said + 0.3, seconds, ("D",), pad=1.3, bright=(0.75, 1.0), arp=0.95, bass=1.0, kick=0.95, hats=0.8, clap=0.6,
             tune=(("D5", 1.5), ("F#5", 1.5), ("A5", 1), ("B5", 1), ("A5", 3)), lead=1.0),
    ]
    hits = [("swell", cut("braid"), 1.6), ("crash", cut("braid"), 0.6), ("swell", clap, 1.6), ("crash", clap, 0.7),
            ("swell", cut("wedding"), 1.6), ("crash", cut("wedding"), 0.5), ("swell", cut("wrong"), 1.8),
            ("crash", cut("wrong"), 0.7), ("impact", cut("wrong") + 0.02, 0.45), ("riser", sudden, max(0.5, down - sudden)),
            ("impact", down + 0.66, 1.0), ("riser", said - 1.5, 1.8), ("crash", said + 0.3, 1.0), ("impact", said + 0.3, 0.55)]
    hushes = [(down, down + 1.15), (never, never + 0.95), (heart + 0.8, told - 0.1)]
    return trance.render(seconds, parts, hits, hushes)


def soundtrack(film: GrownFilm) -> tuple[np.ndarray, int]:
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
    ap.add_argument("--new", type=Path, required=True, help="the new lines' takes")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers (0-37) to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of times for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate, cuts, starts, ends = voice_track(args.voices, args.new)
    film = GrownFilm(voice, rate, cuts, starts, ends, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        times = [float(x) for x in args.at.split(",") if x] or [a + (b - a) * 0.6 for a, b in itertools.pairwise(film.cuts)]
        for t in times:
            cv2.imwrite(str(args.stills / f"at_{t:06.2f}.png"), film.frame(t))
        print("stills", [round(t, 2) for t in times])
        print("cuts", [round(c, 2) for c in film.cuts])
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="nanna_grown_"))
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
    nf.write_wav(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
