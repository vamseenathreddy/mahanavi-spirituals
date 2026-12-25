"""Sri Krishna's family line, from Brahma to Krishna, as a toon cartoon (owner, 2026-12-25: "same like Rama"):
the fifty seven names of Srimad Bhagavatam, canto 9, a scene for each famous ancestor, a male narrator. A sample:
nothing here posts anything.

  python3 -m channels.stories.toon.krishna_vamsha_film --raw voice_raw.wav --out-dir DIR          (voice and cues)
  python3 -m channels.stories.toon.krishna_vamsha_film --audio voice_yt.wav --cues cues_yt.json --stills DIR --at hook:0.5
  python3 -m channels.stories.toon.krishna_vamsha_film --audio voice_yt.wav --cues cues_yt.json --work DIR --out film.mp4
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
from PIL import ImageDraw
from scipy.signal import resample_poly

from channels.engine import reels
from channels.stories import narration
from channels.stories.ganesha_fruit_film import Overlay
from channels.stories.toon import cast, family, homes, trance, upamanyu_cast
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import (
    F32,
    Renderer,
    Soup,
    ball,
    bead,
    camera,
    place,
    project,
    rgb,
    rz,
    tube,
    v3,
)
from channels.stories.toon.film import FPS, Shot, clamp, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY, DUSK
from mahanavi.video.rashi_2027_table import font

W, H = 1080, 1920
STORY = Path(__file__).parents[1] / "krishna_vamsha.json"
TIMES = Path(__file__).parents[1] / "krishna_vamsha_times.json"
LEAD, GAP, TAIL = 0.25, 0.35, 3.2

NAMES = ("బ్రహ్మ", "అత్రి", "చంద్రుడు", "బుధుడు", "పురూరవుడు", "ఆయువు", "నహుషుడు", "యయాతి", "యదువు", "క్రోష్టువు",
         "వృజినవంతుడు", "స్వాహితుడు", "విషద్గుడు", "చిత్రరథుడు", "శశబిందువు", "పృథుశ్రవుడు", "ధర్ముడు", "ఉశనుడు", "రుచకుడు",
         "జ్యామఘుడు", "విదర్భుడు", "క్రథుడు", "కుంతి", "వృష్ణి", "నిర్వృతి", "దశార్హుడు", "వ్యోముడు", "జీమూతుడు", "వికృతి",
         "భీమరథుడు", "నవరథుడు", "దశరథుడు", "శకుని", "కరంభి", "దేవరాతుడు", "దేవక్షత్రుడు", "మధువు", "కురువశుడు", "అనువు",
         "పురుహోత్రుడు", "ఆయువు", "సాత్వతుడు", "వృష్ణి", "యుధాజిత్తు", "అనమిత్రుడు", "వృష్ణి", "చిత్రరథుడు", "విదూరథుడు",
         "శూరుడు", "భజమానుడు", "శిని", "భోజుడు", "హృదికుడు", "దేవమీఢుడు", "శూరసేనుడు", "వసుదేవుడు", "శ్రీకృష్ణుడు")
TOTAL = len(NAMES)

ORDER = ("hook", "chain", "atri", "budha", "nahusha", "yayati", "yadu", "five", "shasha", "four", "jyamagha", "ten",
         "namesakes", "eight", "satvata", "vrishni", "anamitra", "more", "shurasena", "vasudeva", "krishna", "subscribe")

WHITE, YELLOW, INKED, GOLD_T, MAROON_T = vf.WHITE, vf.YELLOW, vf.INKED, vf.GOLD_T, vf.MAROON_T
GREYHAIR, WHITEHAIR = vc.GREYHAIR, vc.WHITEHAIR
BROWNHAIR = rgb(34, 22, 20)


# ---------------------------------------------------------------- words on the picture
def dots(d: ImageDraw.ImageDraw, upto: int, y: int = 484) -> None:
    """the fifty seven generations as a row of beads, lit up to this one"""
    d.line([(92, y), (988, y)], fill=(255, 226, 150, 150), width=4)
    for i in range(TOTAL):
        x = 92 + i * 896 / (TOTAL - 1)
        r = 12 if i == upto - 1 else 5.5
        fill = YELLOW if i < upto else (96, 62, 62, 255)
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=INKED, width=2 if i != upto - 1 else 3)


def badge(num: int, name: str) -> Overlay:
    def paint(d):
        f, _ = vf.fitted(name, 82, 640)
        wide = max(520, f.getlength(name) + 250)
        left, right = 540 - wide / 2, 540 + wide / 2
        d.rounded_rectangle([left, 312, right, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.ellipse([left + 8, 320, left + 128, 440], fill=GOLD_T, outline=INKED, width=4)
        d.text((left + 68, 380), str(num), font=font(70, 900), fill=MAROON_T, anchor="mm")
        d.text(((left + 138 + right - 20) / 2, 378), name, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INKED)
        dots(d, num)

    return vf.layer(paint)


def title(text: str, upto: int = 0, size: int = 84) -> Overlay:
    def paint(d):
        f, _ = vf.fitted(text, size, 780)
        wide = f.getlength(text) + 110
        d.rounded_rectangle([540 - wide / 2, 312, 540 + wide / 2, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.text((540, 378), text, font=f, fill=YELLOW, anchor="mm", stroke_width=3, stroke_fill=INKED)
        if upto:
            dots(d, upto)

    return vf.layer(paint)


def nameplate(text: str, at, size: int = 46, fill=WHITE) -> Overlay:
    """a small name on a dark pill, centred at a point of the screen"""

    def paint(d):
        f, _ = vf.fitted(text, size, 300)
        wide = f.getlength(text) + 44
        x, y = at
        d.rounded_rectangle([x - wide / 2, y - size * 0.82, x + wide / 2, y + size * 0.82], radius=size * 0.8,
                            fill=(58, 8, 22, 225), outline=GOLD_T, width=5)
        d.text((x, y), text, font=f, fill=fill, anchor="mm", stroke_width=2, stroke_fill=INKED)

    return vf.layer(paint)


# ---------------------------------------------------------------- faces for the roll calls
def specs() -> dict[int, dict]:
    """a different face for each king shown in a roll call"""
    skins = (rgb(248, 206, 170), rgb(232, 180, 140), rgb(214, 160, 122), rgb(244, 196, 150), rgb(198, 142, 106))
    cloths = (rgb(196, 40, 48), rgb(40, 120, 90), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130), rgb(240, 196, 40))
    black, grey, white = BROWNHAIR, rgb(150, 142, 136), rgb(236, 232, 224)
    beards = (None, black, None, grey, None, black, white, None, black, grey, None)
    nums = (*range(10, 15), *range(16, 20), *range(22, 34), *range(34, 42), *range(44, 47), *range(47, 55))
    out = {}
    for n, num in enumerate(nums):
        beard = beards[n % len(beards)]
        out[num] = {"skin": skins[(n * 2) % 5], "cloth": cloths[n % 6], "sash": cloths[(n + 3) % 6], "beard": beard,
                    "hair": beard if beard is not None and n % 2 else black, "beard_len": 0.03 + 0.03 * (n % 3),
                    "crown": (1.0, 0.86, 1.1, 0.94)[n % 4], "turn": (-0.22, 0.0, 0.22, -0.10, 0.12)[n % 5],
                    "sage": num in (38, 51)}
    return out


def medallions(renderer: Renderer, size: int = 360) -> dict[int, np.ndarray]:
    backs = (((150, 32, 56), (240, 120, 70)), ((20, 80, 120), (110, 190, 200)), ((56, 30, 110), (190, 110, 170)),
             ((20, 90, 62), (170, 200, 110)), ((150, 80, 20), (250, 196, 90)))
    return {num: vf.portrait(renderer, spec, *backs[n % len(backs)], size) for n, (num, spec) in enumerate(specs().items())}


def lady_portrait(renderer: Renderer, colours, top, low, size: int = 360) -> np.ndarray:
    """a woman's face in a gold ring, premultiplied BGRA"""
    eye, target = v3(0.0, 1.40, 5.6), v3(0.0, 1.34, 0.0)
    figure = family.woman(0.0, outfit="married", colours=colours, smile=0.8)
    image = renderer.render([figure.arrays()], camera(eye, target, 30), eye, (0, 1.3, 0), 2.0,
                            vf.look(top, low, start=40.0, sun=(0.56, 0.48, 0.42)))
    px = H / (2 * 5.6 * math.tan(math.radians(15)))
    cy, half = int(H / 2 - 0.01 * px), int(0.44 * px)
    return vf.ringed(cv2.resize(image[cy - half: cy + half, 540 - half: 540 + half], (size, size), interpolation=cv2.INTER_AREA))


def cradled(t: float) -> Soup:
    """the cradle with a baby in it, swinging together"""
    s = kc.cradle(t)
    lying = family.baby(t).moved(place((-0.21, 0.66, 0.10), 0.0, 0.92, 0.0, math.pi / 2))
    s.extend(lying.moved(cast.about((0, 1.90, 0), rz(0.10 * math.sin(t * 2.2)))))
    return s


# ---------------------------------------------------------------- the film
class Film(vf.Film):
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        starts = cues["starts"]
        self.order = ORDER[: len(starts)]
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.medals = medallions(self.renderer)
        self.words: list = []
        self.cache: dict = {}
        self.texts()

    def badges(self, name: str, pieces) -> None:
        ends = [p[0] for p in pieces[1:]] + [None]
        for (a, num), b in zip(pieces, ends, strict=True):
            self.say(name, a, b, badge(num, NAMES[num - 1]))

    def texts(self) -> None:
        m = self.mark
        self.chain_of("hook", [(0.0, "రావణుడినే\nబంధించిన వీరుడు!", 104, WHITE),
                               (m("hook", 1) - 0.1, "శ్రీకృష్ణుడి\nవంశంలో పుట్టాడు!", 104, YELLOW),
                               (m("hook", 2) - 0.1, "ఎవరో తెలుసా?", 112, WHITE)])
        self.say("hook", m("hook", 2), None, vf.layer(lambda d: vf.stroked(d, (540, 450), "?", 250, YELLOW)))

        self.say("chain", 0.0, m("chain", 3) - 0.1, title("శ్రీకృష్ణుడి వంశం"))
        self.chain_of("chain", [(0.0, "భాగవతం\n9వ స్కంధం ప్రకారం", 90, WHITE),
                                (m("chain", 1) - 0.1, "బ్రహ్మ నుంచి\nశ్రీకృష్ణుడి వరకు", 88, WHITE),
                                (m("chain", 3) - 0.1, "57 తరాలు!", 150, YELLOW)])

        self.badges("atri", [(0.0, 1), (m("atri", 1) - 0.1, 2), (m("atri", 3) - 0.1, 3)])
        self.chain_of("atri", [(0.0, "బ్రహ్మ కుమారుడు", 92, WHITE), (m("atri", 1) - 0.1, "అత్రి మహర్షి", 104, YELLOW),
                               (m("atri", 2) - 0.1, "ఆనందబాష్పాల\nనుంచి...", 92, WHITE),
                               (m("atri", 3) - 0.1, "చంద్రుడు!", 140, YELLOW),
                               (m("atri", 4) - 0.1, "చంద్రవంశం!\n(రాముడిది సూర్యవంశం)", 84, YELLOW)])

        self.badges("budha", [(m("budha", 0) - 0.1, 4), (m("budha", 1) - 0.1, 5), (m("budha", 3) - 0.1, 6)])
        self.chain_of("budha", [(0.0, "చంద్రుడి కుమారుడు", 90, WHITE), (m("budha", 0) - 0.1, "బుధుడు", 120, YELLOW),
                                (m("budha", 1) - 0.1, "పురూరవుడు", 120, WHITE),
                                (m("budha", 2) - 0.1, "ఊర్వశి మనసు\nగెలిచిన రాజు!", 96, YELLOW),
                                (m("budha", 3) - 0.6, "వారి కుమారుడు\nఆయువు", 96, WHITE)])

        self.badges("nahusha", [(m("nahusha", 0) - 0.1, 7)])
        self.chain_of("nahusha", [(0.0, "ఆయువు కుమారుడు", 90, WHITE), (m("nahusha", 1) - 0.1, "ఇంద్ర పదవే\nపొందాడు!", 104, YELLOW),
                                  (m("nahusha", 2) - 0.6, "ఋషులతో\nపల్లకీ మోయించాడు!", 92, WHITE),
                                  (m("nahusha", 3) - 0.6, "శాపంతో\nకొండచిలువ!", 120, YELLOW)])

        self.badges("yayati", [(m("yayati", 0) - 0.1, 8)])
        self.chain_of("yayati", [(0.0, "నహుషుడి కుమారుడు", 90, WHITE), (m("yayati", 1) - 0.1, "శుక్రాచార్యుడి\nశాపం!", 104, YELLOW),
                                 (m("yayati", 2) - 0.1, "యవ్వనంలోనే\nముసలితనం!", 100, WHITE),
                                 (m("yayati", 3) - 2.4, "యవ్వనం\nఇవ్వనన్నాడు...", 100, YELLOW),
                                 (m("yayati", 3) - 0.3, "పెద్ద కొడుకు\nయదువు!", 104, WHITE),
                                 (m("yayati", 4) - 0.6, "పూరుడు\nఇచ్చాడు!", 110, YELLOW),
                                 (m("yayati", 5) - 1.2, "పూరు వంశమే\nకౌరవ పాండవులు!", 92, WHITE)])

        self.badges("yadu", [(0.0, 9)])
        self.chain_of("yadu", [(0.0, "యదువు పేరుతోనే...", 88, WHITE), (m("yadu", 0) - 0.1, "యాదవ వంశం!", 118, YELLOW),
                               (m("yadu", 1) - 0.6, "సహస్రజిత్తు\nశాఖలో...", 92, WHITE),
                               (m("yadu", 2) - 0.1, "కార్తవీర్యార్జునుడు!", 92, YELLOW),
                               (m("yadu", 3) - 0.1, "వెయ్యి చేతుల\nవీరుడు!", 108, WHITE),
                               (m("yadu", 4) - 0.1, "రావణుడినే\nబంధించాడు!", 112, YELLOW)])

        self.say("five", 0.0, None, title("10 నుంచి 14 తరాలు", 14))

        self.badges("shasha", [(0.0, 15)])
        self.chain_of("shasha", [(m("shasha", 1) - 0.1, "14 మహారత్నాలు!", 104, YELLOW),
                                 (m("shasha", 2) - 0.2, "చక్రవర్తి!", 130, WHITE)])

        self.say("four", 0.0, None, title("16 నుంచి 19 తరాలు", 19))
        self.say("four", m("four", 2) - 0.1, m("four", 4) - 0.1, vf.caption("100 అశ్వమేధ యాగాలు!", 80, YELLOW, 1440))

        self.badges("jyamagha", [(0.0, 20), (m("jyamagha", 4) - 0.15, 21)])
        self.chain_of("jyamagha", [(0.0, "పిల్లలు లేరు...", 100, WHITE), (m("jyamagha", 1) - 0.4, "ఒక యువతిని\nఇంటికి తెస్తే...", 92, WHITE),
                                   (m("jyamagha", 2) - 0.4, "భార్యకు కోపం!", 112, YELLOW),
                                   (m("jyamagha", 3) - 0.2, "“ఈమె\nమన కోడలు!”", 110, WHITE),
                                   (m("jyamagha", 4) - 0.6, "విదర్భుడు\nపుట్టాడు!", 110, YELLOW),
                                   (m("jyamagha", 5) - 0.1, "ఆమెనే\nపెళ్లాడాడు!", 112, WHITE)])

        self.say("ten", 0.0, None, title("22 నుంచి 31 తరాలు", 31))

        self.say("namesakes", 0.0, None, title("32 · 33 తరాలు", 33))
        self.say("namesakes", m("namesakes", 2) - 0.1, None, vf.caption("వీళ్లు వేరు,\nవాళ్లు వేరు!", 100, YELLOW, 1330))

        self.say("eight", 0.0, None, title("34 నుంచి 41 తరాలు", 41))

        self.badges("satvata", [(0.0, 42)])
        self.say("satvata", m("satvata", 1) - 0.2, None, vf.caption("సాత్వతుడి కుమారుడు\nఅంధకుడి వంశం", 84, WHITE))

        self.badges("vrishni", [(0.0, 43)])
        self.chain_of("vrishni", [(0.0, "సాత్వతుడి\nమరో కుమారుడు", 90, WHITE), (m("vrishni", 0) - 0.1, "వృష్ణి!", 140, YELLOW),
                                  (m("vrishni", 1) - 0.1, "కృష్ణుడిది\nవృష్ణి వంశం!", 110, YELLOW)])

        self.say("anamitra", 0.0, None, title("44 · 45 · 46 తరాలు", 46))

        self.say("more", 0.0, None, title("47 నుంచి 54 తరాలు", 54))

        self.badges("shurasena", [(0.0, 55)])
        self.chain_of("shurasena", [(0.0, "55వ తరం\nశూరసేనుడు", 92, WHITE),
                                    (m("shurasena", 1) - 0.1, "కుంతీదేవి\nతండ్రి!", 112, YELLOW)])

        self.badges("vasudeva", [(0.0, 56)])
        self.chain_of("vasudeva", [(0.0, "ఆయన కుమారుడు\nవసుదేవుడు", 92, WHITE),
                                   (m("vasudeva", 1) - 0.1, "పుట్టగానే...", 100, WHITE),
                                   (m("vasudeva", 2) - 0.2, "దేవతల\nదుందుభులు!", 112, YELLOW)])

        self.badges("krishna", [(0.0, 57)])
        self.chain_of("krishna", [(0.0, "57వ తరం!", 130, WHITE), (m("krishna", 1) - 0.1, "శ్రీకృష్ణ\nపరమాత్మ!", 118, YELLOW),
                                  (m("krishna", 2) - 0.1, "చెరసాలలో\nపుట్టి...", 100, WHITE),
                                  (m("krishna", 3) - 0.1, "కంసుడిని\nవధించి...", 100, WHITE),
                                  (m("krishna", 4) - 0.8, "లోకానికి\nభగవద్గీత!", 104, YELLOW),
                                  (m("krishna", 5) - 0.1, "జై శ్రీకృష్ణ!", 148, YELLOW)])

        if "subscribe" in self.order:
            self.say("subscribe", 0.0, None, self.end_card(True), 0.25)
        else:
            end = self.length - 3.0 - self.cut("krishna")
            self.words = [(a, min(b, self.cut("krishna") + end), o, f) if a < self.cut("krishna") + end else (a, b, o, f)
                          for a, b, o, f in self.words]
            self.say("krishna", end, None, self.end_card(False), 0.25)

    def end_card(self, youtube: bool) -> Overlay:
        def paint(d):
            d.rounded_rectangle([40, 292, 944, 1496], radius=46, fill=(58, 8, 22, 240), outline=GOLD_T, width=8)
            vf.stroked(d, (492, 362), "శ్రీకృష్ణుడి వంశం · 57 తరాలు", 62, YELLOW, 820)
            d.line([(96, 414), (888, 414)], fill=GOLD_T, width=4)
            rows = math.ceil(TOTAL / 3)
            for i, name in enumerate(NAMES):
                col, row = divmod(i, rows)
                x, y = 60 + col * 297, 450 + row * 45
                d.text((x + 50, y), f"{i + 1}.", font=font(27, 800), fill=GOLD_T, anchor="rm")
                f, _ = vf.fitted(name, 32, 228)
                d.text((x + 58, y), name, font=f, fill=YELLOW if i in (0, 8, TOTAL - 1) else WHITE, anchor="lm")
            d.line([(96, 1298), (888, 1298)], fill=GOLD_T, width=4)
            if youtube:
                vf.stroked(d, (492, 1344), "ఇలాంటి పురాణ విశేషాల కోసం", 44, WHITE, 800)
                d.rounded_rectangle([192, 1386, 792, 1482], radius=48, fill=(214, 24, 32, 255), outline=WHITE, width=5)
                d.text((520, 1433), "సబ్‌స్క్రైబ్ చేయండి", font=font(48, 800), fill=WHITE, anchor="mm")
                d.polygon([(246, 1413), (246, 1455), (284, 1434)], fill=WHITE)
            else:
                vf.stroked(d, (492, 1420), reels.ASK, 48, YELLOW, 800)

        return vf.layer(paint)

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d) -> Shot:
        yadu, who = self.mark("hook", 1) - 0.3, self.mark("hook", 2) - 0.2
        back = ease((u - yadu) / 0.7)
        loom = ease((u - who) / 0.8)
        eye = mix(mix((0.15, 1.45, 7.9 - 0.5 * clamp(u / max(0.1, yadu))), (0.0, 1.85, 8.3), back), (0.0, 2.0, 8.0), loom)
        target = mix((0.05, 1.28, 0.0), (0.0, 1.62, -0.4), back)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.BLOOD
        shot.add(self.ground("blood", (112, 46, 36), (84, 34, 32)))
        shake = 0.03 * math.sin(t * 27) * (1 - back)
        captive = vc.ravana(t, open_mouth=0.4 + 0.35 * max(0, math.sin(t * 6)), left="down", right="down")
        captive.items = captive.items[:-3]  # his sword is gone
        captive.extend(kc.ropes(t, clamp(u / 1.0) + 0.01))
        shot.add(put(captive, mix((shake, 0, 0.3), (-0.72, 0, 0.25), back), 0.06 * math.sin(t * 2.0), 1.12 - 0.22 * back))
        if u > yadu:
            k = vf.pop(u - yadu)
            shot.add(put(kc.krishna(t, "flute"), (0.78, 0, 0.55), -0.18, 0.86 * k))
            shot.add(vc.halo(t, (0.78, 1.14, 0.2), 0.42 * min(1.0, k)))
        if u > who - 0.3:
            grow = ease((u - who + 0.3) / 0.9)
            figure = vc.person(t, "out", "out", crown_k=1.1, garland=False)
            figure.extend(kc.many_arms(t, rgb(60, 30, 40), spread=0.5 + 0.5 * grow))
            dark = Soup()
            dark.items = [(p, n, np.broadcast_to(rgb(46, 16, 40), c.shape).astype(F32), i, k) for p, n, c, i, k in figure.items]
            shot.add(put(dark, (0.0, -0.9 * (1 - grow) + 0.25, -2.3), 0.0, 2.05))
            for sx in (-1, 1):
                shot.glows.append(((sx * 0.14, 3.00 - 0.9 * (1 - grow), -1.95), 0.14, grow))
        return shot

    def shot_chain(self, t, u, d) -> Shot:
        down_at, count_at = self.mark("chain", 2), self.mark("chain", 3)
        down = ease((u - down_at + 0.6) / 1.1)
        out = ease((u - count_at + 0.35) / 1.1)
        eye = mix(mix((0.0, 4.2, 3.9 + 0.3 * clamp(u / 3)), (0.0, 1.45, 5.4), down), (0.0, 2.2, 11.6), out)
        target = mix(mix((0.0, 4.35, -1.4), (0.0, 1.10, 0.0), down), (0.0, 1.45, -0.4), out)
        shot = Shot(eye, target, 40, focus=(0, 1.0, 0), reach=5.0)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(put(vc.brahma(t), (0.0, 3.6, -1.6), 0.0, 0.95), vc.halo(t, (0.0, 4.75, -2.1), 0.95))
        shot.add(put(kc.krishna(t, "flute"), (0, 0, 0)), self.kept("cloud0", lambda: vc.clouds_under(0.0, 0.0, 9, 20, -0.2, 2.0)))
        lit = ease((u - count_at + 0.1) / 1.2) if u > count_at - 0.1 else 0.0
        links = Soup()
        for i in range(TOTAL):
            k = i / (TOTAL - 1)
            p = v3(0.74 * math.sin(k * math.pi * 4.2) * math.sin(math.pi * k) ** 0.5, 3.55 - 1.55 * k, -1.45 + 1.45 * k)
            on = k <= lit or (u < count_at - 0.1 and (k * 2 - t * 0.7) % 1 < 0.22)
            links.add(bead(p, 0.060 if on else 0.036), rgb(255, 214, 80) if on else rgb(150, 120, 140), 1)
        shot.add(links)
        return shot

    def shot_atri(self, t, u, d) -> Shot:
        atri_at, tear_at, moon_at, dynasty = (self.mark("atri", i) for i in range(1, 5))
        wide = ease((u - atri_at + 0.6) / 1.0)
        rise = ease((u - dynasty + 0.3) / 1.0)
        eye = mix(mix((0.0, 2.05, 4.8), (0.1, 1.85, 7.4), wide), (0.0, 1.9, 7.8), rise)
        target = mix(mix((0.0, 1.62, -0.9), (0.0, 1.35, -0.2), wide), (0.0, 1.55, -0.2), rise)
        shot = Shot(eye, target, 40, focus=(0, 0.9, 0), reach=4.5)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud1", lambda: vc.clouds_under(0.0, 0.0, 12, 26, -0.4, 2.2)))
        side = -0.08 * wide - 0.55 * rise
        shot.add(put(vc.brahma(t), (side, 0.78, -1.1), 0.0, 1.0), vc.halo(t, (side, 1.96, -1.65), 0.92))
        if u > atri_at - 0.2:
            k = vf.pop(u - atri_at + 0.2)
            sage = vc.rishi(t, "fold", "fold", closed=u > tear_at - 0.3, open_mouth=0.0)
            shot.add(put(sage, (-0.90, 0.0, 0.85), 0.34, 0.90 * k))
            shot.add(vf.burst((-0.90, 1.1, 1.0), u - atri_at + 0.2, rgb(255, 224, 130), 40, 0.8, 0.035, 3))
        spot = mix((0.62, 2.05, 0.2), (0.56, 2.34, 0.3), rise)
        if tear_at - 0.3 < u < moon_at + 0.9:
            eyes = ((-0.93, 1.225, 1.04), (-0.82, 1.225, 1.06))
            shot.add(kc.tears(t, eyes, spot, clamp((u - tear_at + 0.3) / 0.9)))
        if u > moon_at - 0.25:
            k = vf.pop(u - moon_at + 0.25)
            radius = (0.40 + 0.16 * rise) * max(0.05, k)
            shot.add(kc.moon(t, spot, radius))
            shot.add(vf.burst(spot + v3(0, 0, 0.2), u - moon_at + 0.25, rgb(250, 244, 200), 70, 1.2, 0.045, 5))
        return shot

    def shot_budha(self, t, u, d) -> Shot:
        budha_at, king_at, apsara, son = (self.mark("budha", i) for i in range(4))
        two = ease((u - king_at + 0.45) / 0.9)
        three = ease((u - son + 0.6) / 0.8)
        eye = mix(mix((0.3, 1.5, 5.3), (0.0, 1.65, 7.2), two), (0.0, 1.6, 6.9), three)
        target = mix((0.0, 1.22, 0.0), (0.0, 1.18, 0.0), two)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.NIGHT
        shot.add(self.kept("stars2", lambda: vc.stars(9, 360, -9.0, 9.0, -2.0, 12.0)))
        shot.add(self.kept("cloud3", lambda: vc.clouds_under(0.0, -0.1, 30, 22, -0.3, 2.2, (168, 180, 224))))
        shot.add(kc.moon(t, (1.34, 2.50, -2.6), 0.36))
        budha = vc.person(t, "bless", "down", dhoti=rgb(30, 140, 96), sash=rgb(250, 196, 60), skin=rgb(214, 196, 150))
        appear = vf.pop(u - budha_at + 0.6) if u > budha_at - 0.6 else 0.0
        if appear:
            shot.add(put(budha, mix((0.0, 0, 0.3), (-1.02, 0, -0.35), two), 0.22 * two, (1.05 - 0.17 * two) * appear))
        if u > king_at - 0.3:
            king = vc.person(t, "down", "bless" if u < apsara else "out", dhoti=rgb(196, 40, 48), sash=rgb(250, 196, 60), garland=True)
            shot.add(put(king, mix((-0.12, 0, 0.55), (-0.42, 0, 0.55), three), 0.20, 0.98 * min(1.04, vf.pop(u - king_at + 0.3))))
        if u > apsara - 0.8:
            come = ease((u - apsara + 0.8) / 1.0)
            urvashi = family.woman(t, "raise" if come < 0.9 else "chest", "down", outfit="married", smile=1.0,
                                   colours=(rgb(40, 170, 170), rgb(232, 74, 126)))
            p = mix((1.6, 2.0, 0.2), (0.62, 0.0, 0.55), come)
            shot.add(put(urvashi, p + v3(0, 0.03 * math.sin(t * 2.0), 0), -0.22, 1.05))
            shot.add(vf.sparks(np.stack([mix((1.9, 2.9, -0.2), p + v3(0, 1.0, 0.2), s) for s in np.linspace(0, 1, 16)]), t,
                               rgb(255, 232, 160), 24, 0.03, 0.8))
            shot.add(cast.petals((u - apsara + 0.8) * 0.8))
        if u > son - 0.3:
            boy = vc.person(t, "raise", "raise", dhoti=rgb(236, 150, 36), sash=rgb(30, 100, 130), moustache=None)
            k = vf.pop(u - son + 0.3)
            shot.add(put(boy, (0.10, 0, 1.45), 0.0, 0.58 * k), vf.burst((0.1, 0.8, 1.6), u - son + 0.3, rgb(255, 224, 130), 46, 0.8, 0.035, 7))
        return shot

    def shot_nahusha(self, t, u, d) -> Shot:
        king_at, indra, litter_at, snake_at = (self.mark("nahusha", i) for i in range(4))
        ride, turn = litter_at - 0.6, snake_at - 0.25
        if u < ride:
            k = ease(u / ride)
            shot = Shot(mix((0.7, 1.7, 6.6), (0.0, 1.55, 5.9), k), (0.0, 1.22, -0.2), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = vf.GOLDEN
            shot.add(self.kept("cloud2", lambda: vc.clouds_under(0.0, -0.05, 14, 30, -0.3, 2.4, (255, 232, 210))))
            shot.add(self.kept("throne", kc.throne))
            king = vc.person(t, "bless" if u > indra - 0.2 else "chest", "out" if u > indra - 0.2 else "down",
                             dhoti=rgb(120, 46, 140), sash=rgb(250, 196, 60), garland=u > indra - 0.2)
            shot.add(put(king, (0, 0, 0.42), 0.04 * math.sin(t), 1.05 + 0.05 * math.exp(-((u - king_at - 0.2) * 4) ** 2)))
            if u > indra - 0.2:
                shot.add(vc.halo(t, (0.0, 1.70, -0.20), 0.72 * min(1.0, vf.pop(u - indra + 0.2))))
                shot.add(vf.burst((0.0, 1.9, 0.0), u - indra + 0.2, rgb(255, 232, 140), 60, 1.3, 0.045, 13))
            return shot
        if u < turn:
            v = (u - ride) / (turn - ride)
            shot = Shot(mix((0.5, 2.0, 7.6), (-0.3, 1.8, 6.6), ease(v)), (0.0, 1.22, 0.0), 40, focus=(0, 0.8, 0), reach=5.0)
            shot.look = DAY
            shot.add(self.ground("sand", (228, 190, 128), (206, 162, 108)))
            shot.add(self.kept("far", lambda: homes.hills(-24.0, 9, (150, 130, 110))))
            bob = 0.030 * abs(math.sin(t * 6))
            group = Soup()
            group.extend(put(kc.palanquin(t), (0, bob, 0)))
            king = vc.person(t, "point" if math.sin(t * 3) > 0 else "raise", "down", dhoti=rgb(120, 46, 140), sash=rgb(250, 196, 60),
                             open_mouth=0.3 + 0.3 * max(0, math.sin(t * 9)), angry=True)
            upper = Soup()
            upper.items = [item for item in king.items if item[0][:, :, 1].mean() > 0.64]
            group.extend(put(upper, (0, 0.40 + bob, 0.0)))
            for i, (x, z) in enumerate(((-0.53, 0.82), (0.53, 0.82), (-0.53, -0.82), (0.53, -0.82))):
                sage = vc.rishi(t, "down", "down", dhoti=rgb(196, 90, 30) if i % 2 else vc.SAFFRON, beard=WHITEHAIR if i % 2 else GREYHAIR,
                                step=t * 6 + i * 1.3, nod=0.20)
                group.extend(put(sage, (x, 0, z), 0.0, 0.99))
            shot.add(put(group, (-0.25 + 0.5 * v, 0, -0.3), -0.62, 0.92))
            return shot
        v = u - turn
        shot = Shot(mix((0.6, 2.0, 5.4), (-0.3, 1.7, 5.0), ease(v / 2.0)), (0.0, 0.85, 0.0), 40, focus=(0, 0.6, 0), reach=4.0)
        shot.look = vf.BLOOD
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)))
        shot.add(self.kept("broken", self.broken))
        shot.add(put(kc.python_coil(t, 1.0), (0.0, 0.0, 0.1), 0.25, min(1.0, 0.35 + vf.pop(v) * 0.65)))
        shot.add(vf.burst((0.0, 1.0, 0.5), v, rgb(150, 210, 90), 110, 1.8, 0.055, 11))
        shot.glows.append(((0.0, 1.1, 0.4), 0.9, max(0.0, 1 - v / 0.8)))
        return shot

    def shot_yayati(self, t, u, d) -> Shot:
        _, curse, old_at, yadu_at, puru_at, clans = (self.mark("yayati", i) for i in range(6))
        ask = yadu_at - 2.3
        sons = ease((u - ask + 0.4) / 0.9)
        eye = mix((0.35, 1.5, 6.5 - 0.3 * clamp(u / curse)), (0.0, 1.75, 7.4), sons)
        target = mix((0.1, 1.18, 0.0), (0.0, 1.12, 0.0), sons)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.0)
        old = old_at - 0.2 < u < puru_at + 0.7
        shot.look = DUSK if curse - 0.2 < u < puru_at + 0.7 else DAY
        shot.add(self.kept("city", vc.city))
        hair = WHITEHAIR if old else BROWNHAIR
        king = vc.person(t, "chest" if old else "down", "hold" if old else "bless", dhoti=rgb(186, 40, 52), sash=rgb(250, 196, 60),
                         hair=hair, moustache=hair, beard=WHITEHAIR if old else None, nod=0.24 if old else 0.0, garland=not old,
                         closed=old and u < yadu_at)
        if old:
            king.add(tube([v3(0.30, 0.0, 0.34), v3(0.17, 0.86, 0.30)], 0.022, sides=8), rgb(146, 94, 46))
            king.add(bead(v3(0.17, 0.89, 0.30), 0.045), rgb(146, 94, 46))
        stoop = place((0.0, 0.0, 0.2), 0.0, 0.97 if old else 1.06, 0.07 if old else 0.0)
        shot.add(king.moved(stoop))
        for when, seed in ((old_at - 0.2, 21), (puru_at + 0.7, 23)):
            shot.add(vf.burst((0.0, 1.2, 0.6), u - when, rgb(190, 190, 210) if seed == 21 else rgb(255, 232, 140), 70, 1.2, 0.045, seed))
        if curse - 0.4 < u < ask:
            guru = vc.rishi(t, "raise", "hold", beard=WHITEHAIR, dhoti=rgb(214, 96, 30), angry=True,
                            open_mouth=0.35 * max(0, math.sin(t * 9)) if u < old_at else 0.0)
            k = vf.pop(u - curse + 0.4)
            shot.add(put(guru, (1.02, 0, 0.1), -0.45, 1.0 * min(1.03, k)))
            if u > curse:
                path = np.stack([mix((0.75, 1.55, 0.3), (0.05, 1.45, 0.45), s) + v3(0, 0.30 * math.sin(math.pi * s), 0)
                                 for s in np.linspace(0, 1, 18)])
                if u < old_at + 0.3:
                    shot.add(vf.sparks(path, t, rgb(255, 120, 60), 28, 0.045, 1.0))
        if u > ask - 0.2:
            refuse = clamp((u - yadu_at + 1.7) / 0.4)
            yadu = vc.person(t, "down", "down" if refuse else "bless", dhoti=rgb(46, 76, 160), sash=rgb(250, 196, 60),
                             turn=0.35 * math.sin(t * 9) * refuse * (u < yadu_at - 0.1))
            k = vf.pop(u - ask + 0.2)
            shot.add(put(yadu, (-0.98 - 0.08 * ease((u - yadu_at) / 1.0), 0, 0.25), 0.3 - 1.1 * ease((u - yadu_at + 0.1) / 0.8),
                         0.94 * min(1.03, k)))
        if u > puru_at - 0.9:
            give = u > puru_at - 0.1
            puru = vc.person(t, "fold" if not give else "out", "fold" if not give else "out", dhoti=rgb(30, 130, 90), sash=rgb(236, 90, 60),
                             moustache=None)
            k = vf.pop(u - puru_at + 0.9)
            shot.add(put(puru, (1.02, 0, 0.35), -0.35, 0.90 * min(1.03, k)))
            if puru_at - 0.1 < u < puru_at + 1.3:
                path = np.stack([mix((0.75, 1.1, 0.6), (0.05, 1.25, 0.5), s) + v3(0, 0.35 * math.sin(math.pi * s), 0)
                                 for s in np.linspace(0, 1, 18)])
                shot.add(vf.sparks(path, t, rgb(255, 224, 110), 34, 0.05, 1.1))
                shot.glows.append(((0.0, 1.2, 0.6), 0.5, 0.8 * clamp((u - puru_at) / 0.6)))
        if u > clans - 1.0:
            shot.add(put(self.kept("crowd", self.crowd), (0, -1.0 * (1 - ease((u - clans + 1.0) / 0.8)), 0)))
        return shot

    def crowd(self) -> Soup:
        """the princes who came after: two rows of small crowned figures"""
        s = Soup()
        shirts = (rgb(196, 40, 48), rgb(40, 120, 90), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130))
        for row in range(2):
            z = -1.4 - row * 0.6
            for i in range(10):
                x = (i - 4.5) * 0.40 + row * 0.2
                one = homes.person_far((0, -0.42, 0), shirts[(i + row) % 5], rgb(236, 186, 146), BROWNHAIR, 0.0, seated=False)
                one.add(ball((0, 1.10, -0.02), (0.085, 0.075, 0.085)), cast.GOLD)
                s.extend(one.moved(place((x, 0, z), 0.0, 0.80 + 0.12 * row)))
        return s

    def shot_yadu(self, t, u, d) -> Shot:
        clan, _, hero, arms, ravana_at = (self.mark("yadu", i) for i in range(5))
        if u < hero - 0.5:
            k = ease(u / max(0.5, hero - 0.5))
            shot = Shot(mix((0.6, 1.55, 6.0), (-0.3, 1.75, 7.0), k), (0.0, 1.08, 0.0), 40, focus=(0, 0.8, 0), reach=4.5)
            shot.look = DAY
            shot.add(self.ground("grass", (150, 176, 84), (120, 150, 70)))
            shot.add(self.kept("far2", lambda: homes.hills(-24.0, 4, (104, 140, 96))))
            yadu = vc.person(t, "raise", "bless" if u < clan else "out", dhoti=rgb(46, 76, 160), sash=rgb(250, 196, 60), garland=True)
            shot.add(put(yadu, (0, 0, 0.3), 0.04 * math.sin(t), 1.06))
            shot.add(vc.flag(t, (-0.42, 0, 0.3), 2.25, vc.SAFFRON, 1.0))
            if u > clan - 0.4:
                grow = vf.pop(u - clan + 0.4)
                shot.add(put(upamanyu_cast.cow(t), (1.02, 0, -0.1), -0.55, 0.82 * grow))
                shot.add(put(upamanyu_cast.cow(t + 1.3, calf=True), (-0.95, 0, 0.55), 0.6, 1.0 * grow))
                shot.add(vf.burst((0.0, 2.2, 0.2), u - clan + 0.4, rgb(255, 232, 140), 70, 1.6, 0.05, 25))
            return shot
        v = u - hero + 0.5
        caught = ease((u - ravana_at + 0.35) / 0.8)
        eye = mix((-0.3, 1.45, 6.0 + 1.6 * ease((u - arms + 0.3) / 0.8)), (0.25, 1.55, 8.1), caught)
        shot = Shot(eye, mix((0.0, 1.30, -0.2), (0.0, 1.22, 0.0), caught), 40, focus=(0, 0.8, 0), reach=5.0)
        shot.look = vf.GOLDEN
        shot.add(self.kept("cloud2", lambda: vc.clouds_under(0.0, -0.05, 14, 30, -0.3, 2.4, (255, 232, 210))))
        warrior = vc.person(t, "point" if u > ravana_at - 0.3 else "out", "raise", dhoti=rgb(196, 30, 44), sash=rgb(255, 190, 40),
                            crown_k=1.15, garland=True)
        warrior.extend(kc.many_arms(t, rgb(244, 196, 150), spread=0.45 + 0.55 * ease((u - arms + 0.2) / 0.8)))
        shot.add(put(warrior, (-0.32 * caught, 0.0, -0.35), 0.18 * caught, 1.18 * min(1.02, 0.3 + vf.pop(v) * 0.7)))
        shot.add(vc.halo(t, (-0.32 * caught, 1.95, -1.1), 1.0))
        shot.add(vf.burst((0.0, 1.5, 0.3), v, rgb(255, 224, 130), 60, 1.6, 0.05, 27))
        if u > ravana_at - 0.6:
            pull = ease((u - ravana_at + 0.6) / 0.7)
            captive = vc.ravana(t, open_mouth=0.5 + 0.3 * max(0, math.sin(t * 8)), left="down", right="down")
            captive.items = captive.items[:-3]
            captive.extend(kc.ropes(t, pull))
            shake = 0.025 * math.sin(t * 29)
            where = mix((2.2, 0.0, 0.8), (0.56, 0.0, 0.95), pull)
            shot.add(put(captive, where + v3(shake, 0, 0), -0.25, 0.54))
            rope = [mix((0.20, 1.20, 0.10), where + v3(0, 0.50, 0.05), s) + v3(0, -0.12 * math.sin(math.pi * s), 0)
                    for s in np.linspace(0, 1, 14)]
            line = Soup()
            line.add(tube(rope, 0.018, sides=6), kc.ROPE)
            shot.add(line)
        return shot

    def roll(self, t, u, spots, nums, times, colours, medal: float, text: int, name_at, name_wide: float):
        frame = vf.sunburst(t, *colours)
        for (x, y), num, when in zip(spots, nums, times, strict=True):
            k = vf.pop(u - when + 0.12)
            if k <= 0:
                continue
            bob = 4 * math.sin(t * 2.4 + num)
            vf.stamp(frame, self.medals[num], x, y + bob, k * medal / 360 * (1 + 0.012 * math.sin(t * 3 + num)))
            key = ("label", num, text)
            if key not in self.cache:
                self.cache[key] = vf.label("కుంతి రాజు" if num == 23 else NAMES[num - 1], text, name_wide)
                self.cache[("dot", num, medal)] = vf.number_dot(num, max(56, int(medal * 0.27)))
            vf.stamp(frame, self.cache[("dot", num, medal)], x - medal * 0.37, y - medal * 0.37 + bob, min(1.0, k))
            vf.stamp(frame, self.cache[key], x + name_at[0], y + name_at[1] + bob, min(1.0, k))
        return frame

    def shot_five(self, t, u, d):
        times = [self.mark("five", i) for i in range(5)]
        spots = ((300, 668), (726, 668), (300, 992), (726, 992), (512, 1290))
        return self.roll(t, u, spots, tuple(range(10, 15)), times, ((250, 170, 70), (110, 30, 60), (255, 230, 150)), 262, 60,
                         (0, 166), 380)

    def over_five(self, frame, t, u, d) -> None:
        away = self.mark("five", 0) - 0.3
        k = min(vf.pop(u - 0.05), 1.0 - ease((u - away + 0.25) / 0.25))
        if k <= 0:
            return
        if "yadu" not in self.cache:
            yadu = {"skin": rgb(244, 196, 150), "cloth": rgb(46, 76, 160), "sash": rgb(250, 196, 60), "beard": None,
                    "hair": BROWNHAIR, "beard_len": 0.0, "crown": 1.1, "turn": 0.0, "sage": False}
            self.cache["yadu"] = vf.portrait(self.renderer, yadu, (150, 32, 56), (240, 120, 70), 460)
            self.cache["yadu name"] = vf.label("యదువు", 76, 400)
            self.cache["yadu branch"] = vf.label("కృష్ణుడి శాఖ మాత్రం", 72, 800)
            self.cache["yadu son"] = vf.label("ఈయన కుమారుడిది!", 84, 800)
        vf.stamp(frame, self.cache["yadu"], 512, 830, k)
        vf.stamp(frame, self.cache["yadu name"], 512, 1112, min(1.0, k))
        vf.stamp(frame, self.cache["yadu branch"], 512, 1256, min(1.0, k))
        vf.stamp(frame, self.cache["yadu son"], 512, 1370, min(1.0, k))

    def shot_shasha(self, t, u, d) -> Shot:
        gems_at, king_at = self.mark("shasha", 1), self.mark("shasha", 2)
        k = ease(u / d)
        shot = Shot(mix((0.6, 1.8, 7.2), (-0.2, 1.6, 6.6), k), (0.0, 1.22, -0.1), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud4", lambda: vc.clouds_under(0.0, -0.05, 41, 24, -0.2, 2.2)))
        shot.add(self.kept("throne", kc.throne))
        king = vc.person(t, "bless", "out" if u > king_at - 0.3 else "chest", dhoti=rgb(236, 140, 30), sash=rgb(150, 24, 40), garland=True,
                         crown_k=1.1)
        shot.add(put(king, (0, 0, 0.42), 0.05 * math.sin(t), 1.05))
        colours = (rgb(224, 30, 60), rgb(30, 160, 90), rgb(46, 100, 220), rgb(250, 190, 40), rgb(160, 60, 190), rgb(40, 190, 200))
        for i in range(14):
            when = gems_at - 0.5 + i * 0.075
            if u > when:
                a = i * math.tau / 14 + t * 0.7
                p = v3(1.02 * math.cos(a), 1.32 + 0.78 * math.sin(a), 0.45 + 0.25 * math.sin(a * 2))
                shot.add(kc.gem(p, 1.25 * vf.pop(u - when), colours[i % 6]))
                shot.glows.append((tuple(p), 0.11, 0.45))
        return shot

    def shot_four(self, t, u, d):
        times = [self.mark("four", 0), self.mark("four", 1), self.mark("four", 2), self.mark("four", 4)]
        frame = self.roll(t, u, ((300, 712), (725, 712), (300, 1122), (725, 1122)), (16, 17, 18, 19), times,
                          ((70, 150, 160), (20, 36, 90), (180, 240, 230)), 300, 58, (0, 190), 380)
        said = self.mark("four", 3)
        if said - 0.3 < u < self.mark("four", 4) - 0.1:
            k = 1 + 0.05 * math.sin(t * 9)
            cv2.circle(frame, (300, 1122), int(172 * k), (50, 216, 255), 11, cv2.LINE_AA)
        return frame

    def shot_jyamagha(self, t, u, d) -> Shot:
        _, girl_at, angry_at, say_at, born, wed = (self.mark("jyamagha", i) for i in range(6))
        arrive, later = girl_at - 0.7, born - 0.7
        king_cloth = {"dhoti": rgb(40, 110, 90), "sash": rgb(236, 90, 60)}
        if u < arrive:
            k = ease(u / arrive)
            shot = Shot(mix((0.5, 1.45, 5.4), (0.2, 1.4, 4.9), k), (0.0, 1.16, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = DUSK
            shot.add(self.kept("city", vc.city))
            king = vc.person(t, "chest", "down", nod=0.26, closed=True, **king_cloth)
            shot.add(put(king, (0, 0, 0.2), 0.12, 1.06))
            shot.add(self.kept("lonely", self.empty_cradle))
            return shot
        if u < later:
            shot = Shot(mix((0.3, 1.7, 7.3), (-0.15, 1.55, 6.6), ease((u - angry_at + 0.6) / 1.2)), (0.0, 1.08, 0.0), 40,
                        focus=(0, 0.8, 0), reach=4.5)
            shot.look = DAY
            shot.add(self.kept("city", vc.city))
            come = ease((u - arrive) / 1.1)
            shy = u > angry_at - 0.3
            girl = family.woman(t, "chest" if shy else "down", "chest" if shy else "down", outfit="married", sindoor=False,
                                colours=(rgb(236, 110, 140), rgb(250, 196, 60)), smile=0.2 if shy and u < say_at else 0.8,
                                nod=0.14 if shy and u < say_at else 0.0)
            nervous = u > angry_at - 0.3
            king = vc.person(t, "out" if u > say_at - 0.1 else "down", "raise" if u > say_at - 0.1 else "hold", closed=False,
                             open_mouth=0.35 * max(0, math.sin(t * 10)) if say_at - 0.1 < u < say_at + 1.2 else 0.0,
                             turn=0.12 * math.sin(t * 8) if nervous and u < say_at else 0.0, **king_cloth)
            shot.add(put(king, mix((2.3, 0, 0.3), (0.30, 0, 0.2), come), -0.18, 1.0))
            shot.add(put(girl, mix((3.0, 0, 0.2), (1.00, 0, 0.45), come), -0.35, 1.06))
            if u > angry_at - 0.9:
                mad = u > angry_at - 0.2 and u < say_at + 0.5
                queen = family.woman(t, "raise" if mad and math.sin(t * 7) > 0 else "chest", "down", outfit="married",
                                     colours=(rgb(104, 46, 150), rgb(250, 190, 48)), smile=0.0 if mad else 0.7, sad=0.5 if mad else 0.0,
                                     mouth=0.35 + 0.3 * max(0, math.sin(t * 11)) if mad else 0.0,
                                     turn=0.06 * math.sin(t * 14) if mad else 0.0)
                crown = Soup()
                cast.crown(crown, (0.0, 1.468, -0.012), 0.55)
                if mad:
                    centre, radii = v3(0, 1.335, 0.012), (0.138, 0.160, 0.138)
                    for sx in (-1, 1):
                        crown.add(tube([cast.surface(centre, radii, sx * 0.020, 1.370, 0.020),
                                        cast.surface(centre, radii, sx * 0.086, 1.402, 0.018)], 0.0085, sides=6), rgb(36, 20, 20), 1)
                queen.extend(crown)
                shot.add(put(queen, (-0.82, 0, 0.45), 0.42, 1.12 * min(1.02, vf.pop(u - angry_at + 0.9))))
                if mad:
                    shot.glows.append(((-0.82, 1.62, 0.55), 0.30, 0.5))
            return shot
        v = u - later
        shot = Shot(mix((-0.3, 1.55, 6.6), (0.1, 1.6, 6.0), ease(v / max(0.5, d - later))), (0.0, 1.12, 0.0), 40,
                    focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.GOLDEN
        shot.add(self.kept("city", vc.city))
        shot.add(vc.toran(t, 2.75, -1.0, 1.9))
        if u < wed - 0.45:
            shot.add(cradled(t))
            shot.add(vf.burst((0.0, 1.0, 0.4), v, rgb(255, 232, 140), 80, 1.5, 0.05, 29))
        else:
            k = vf.pop(u - wed + 0.45)
            prince = vc.person(t, "bless", "chest", dhoti=rgb(196, 40, 48), sash=rgb(250, 196, 60), garland=True, moustache=None)
            bride = family.woman(t, "chest", "chest", outfit="bride", smile=1.0)
            shot.add(put(prince, (-0.48, 0, 0.5), 0.28, 1.0 * min(1.02, k)), put(bride, (0.52, 0, 0.5), -0.28, 1.07 * min(1.02, k)))
            shot.add(kc.garland_arc((-0.46, 1.14, 0.80), (0.50, 1.16, 0.80), 0.26))
            shot.add(cast.petals((u - wed + 0.45) * 1.1))
        return shot

    def empty_cradle(self) -> Soup:
        return put(kc.cradle(0.0), (0.72, 0.0, -0.75), -0.35, 0.76)

    def shot_ten(self, t, u, d):
        spots = [(x, 640 + row * 204) for row in range(5) for x in (150, 600)]
        times = [self.mark("ten", i) for i in range(10)]
        return self.roll(t, u, spots, tuple(range(22, 32)), times, ((200, 90, 120), (40, 16, 70), (255, 190, 210)), 184, 52,
                         (216, 6), 238)

    def shot_namesakes(self, t, u, d):
        times = [self.mark("namesakes", 0), self.mark("namesakes", 1)]
        return self.roll(t, u, ((296, 790), (726, 790)), (32, 33), times, ((110, 170, 90), (24, 60, 66), (220, 250, 190)), 380, 72,
                         (0, 236), 380)

    def over_namesakes(self, frame, t, u, d) -> None:
        for i, (x, text) in enumerate(((296, "రాముడి తండ్రి కాదు"), (726, "భారతంలో శకుని కాదు"))):
            when = self.mark("namesakes", 2 + i)
            k = vf.pop(u - when + 0.12)
            if k <= 0:
                continue
            key = ("not", i)
            if key not in self.cache:
                self.cache[key] = vf.label(text, 44, 390)
            vf.stamp(frame, self.cache[key], x, 1116, min(1.05, k))
            cv2.line(frame, (x + 92, 652), (x + 152, 712), (30, 30, 230), 16, cv2.LINE_AA)
            cv2.line(frame, (x + 152, 652), (x + 92, 712), (30, 30, 230), 16, cv2.LINE_AA)

    def shot_eight(self, t, u, d):
        spots = [(x, 672 + row * 244) for row in range(4) for x in (150, 600)]
        times = [self.mark("eight", i) for i in range(8)]
        return self.roll(t, u, spots, tuple(range(34, 42)), times, ((70, 110, 190), (20, 24, 80), (190, 214, 255)), 208, 54,
                         (224, 6), 238)

    def shot_satvata(self, t, u, d) -> Shot:
        _, branch, ugra, kamsa, devaki = (self.mark("satvata", i) for i in range(5))
        if u < ugra - 0.35:
            two = ease((u - branch + 0.45) / 0.7)
            shot = Shot(mix((0.5, 1.5, 5.8), (0.1, 1.45, 5.9), ease(u / max(0.5, ugra))), (0.0, 1.16, 0.0), 40, focus=(0, 0.8, 0),
                        reach=4.0)
            shot.look = vf.GOLDEN
            shot.add(self.kept("city", vc.city))
            king = vc.person(t, "bless", "down", dhoti=rgb(46, 96, 170), sash=rgb(250, 196, 60), garland=True)
            shot.add(put(king, (-0.55 * two, 0, 0.2), 0.05 * math.sin(t) + 0.2 * two, 1.08))
            shot.add(vc.halo(t, (-0.55 * two, 1.62, -0.4), 0.70))
            if u > branch - 0.2:
                heir = vc.person(t, "chest", "raise", dhoti=rgb(30, 130, 90), sash=rgb(236, 90, 60), moustache=None)
                shot.add(put(heir, (0.62, 0, 0.45), -0.22, 0.92 * min(1.03, vf.pop(u - branch + 0.2))))
                shot.add(vf.burst((0.62, 1.1, 0.7), u - branch + 0.2, rgb(255, 224, 130), 40, 0.8, 0.035, 43))
            return shot
        v = ease((u - ugra + 0.35) / 1.2)
        eye, target = mix((0.0, 1.55, 6.2), (0.0, 1.55, 7.4), v), v3(0.0, 1.22, 0.0)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = DUSK
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)))
        shot.add(self.kept("far", lambda: homes.hills(-24.0, 9, (150, 130, 110))))
        if u > ugra - 0.2:
            old = vc.person(t, "bless", "down", dhoti=rgb(40, 110, 90), sash=rgb(250, 196, 60), hair=WHITEHAIR, moustache=WHITEHAIR,
                            beard=WHITEHAIR)
            shot.add(put(old, (-0.98, 0, 0.0), 0.2, 0.96 * min(1.03, vf.pop(u - ugra + 0.2))))
        if u > kamsa - 0.2:
            grin = vc.person(t, "chest", "raise", dhoti=rgb(52, 30, 44), sash=rgb(160, 30, 40), angry=True, crown_k=1.05,
                             open_mouth=0.3 * max(0, math.sin(t * 7)), skin=rgb(198, 142, 106))
            shot.add(put(grin, (0.0, 0, 0.35), 0.0, 1.02 * min(1.03, vf.pop(u - kamsa + 0.2))))
        if u > devaki - 0.25:
            lady = family.woman(t, "chest", "down", outfit="married", smile=0.8, colours=(rgb(236, 120, 40), rgb(146, 40, 60)))
            shot.add(put(lady, (0.98, 0, 0.15), -0.2, 1.08 * min(1.03, vf.pop(u - devaki + 0.25))))
        self.cache["satvata_vp"] = camera(shot.eye, shot.target, shot.fov)
        return shot

    def over_satvata(self, frame, t, u, d) -> None:
        if u < self.mark("satvata", 1) - 0.2:
            return
        for i, (x, text) in enumerate(((-0.98, "ఉగ్రసేనుడు"), (0.0, "కంసుడు"), (0.98, "దేవకీదేవి"))):
            when = self.mark("satvata", 2 + i)
            k = vf.pop(u - when + 0.15)
            if k <= 0:
                continue
            key = ("side", text)
            if key not in self.cache:
                self.cache[key] = vf.label(text, 54, 300)
            px, _, _ = project(self.cache["satvata_vp"], v3(x, 2.0, 0.1))
            vf.stamp(frame, self.cache[key], float(px), 590 if i != 1 else 556, min(1.05, k))

    def shot_vrishni(self, t, u, d) -> Shot:
        king_at, krishna_at = self.mark("vrishni", 0), self.mark("vrishni", 1)
        up = ease((u - krishna_at + 0.4) / 1.0)
        eye = mix((-0.4, 1.5, 5.8), (0.0, 1.85, 7.4), up)
        target = mix((0.0, 1.15, 0.0), (0.0, 1.55, -0.5), up)
        shot = Shot(eye, target, 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.COSMIC if up > 0.5 else vf.GOLDEN
        shot.add(self.kept("city", vc.city))
        for x, z in ((-1.55, -0.6), (1.55, -0.6)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        king = vc.person(t, "bless", "chest", dhoti=rgb(196, 40, 48), sash=rgb(250, 196, 60), garland=True)
        shot.add(put(king, (-0.66 * up, 0, 0.55 - 0.3 * up), 0.05 * math.sin(t) + 0.2 * up, 1.02 + 0.05 * math.exp(-((u - king_at - 0.2) * 4) ** 2)))
        if u > krishna_at - 0.3:
            k = vf.pop(u - krishna_at + 0.3)
            shot.add(put(kc.krishna(t, "flute"), (0.62, 0.34, -0.2), -0.12, 1.08 * k), vc.halo(t, (0.62, 1.94, -0.7), 0.70 * min(1, k)))
            shot.add(put(vc.clouds_under(t, 0.0, 5, 8, 0.0, 0.55), (0.62, 0.31, -0.2)))
            shot.add(vf.burst((0.62, 1.9, 0.0), u - krishna_at + 0.3, rgb(255, 232, 140), 70, 1.5, 0.05, 31))
        return shot

    def shot_anamitra(self, t, u, d):
        times = [self.mark("anamitra", i) for i in range(3)]
        return self.roll(t, u, ((190, 706), (506, 706), (822, 706)), (44, 45, 46), times,
                         ((150, 90, 160), (44, 20, 70), (240, 200, 255)), 262, 52, (0, 172), 300)

    def over_anamitra(self, frame, t, u, d) -> None:
        if "satya" not in self.cache:
            self.cache["satya"] = lady_portrait(self.renderer, (rgb(204, 24, 58), rgb(250, 196, 60)), (150, 32, 56), (240, 120, 70))
            akrura = {"skin": rgb(232, 180, 140), "cloth": rgb(240, 196, 40), "sash": rgb(30, 100, 130), "beard": BROWNHAIR,
                      "hair": BROWNHAIR, "beard_len": 0.02, "crown": 0.82, "turn": -0.12, "sage": True}
            self.cache["akrura"] = vf.portrait(self.renderer, akrura, (20, 80, 120), (110, 190, 200), 360)
            self.cache["satya name"] = vf.label("సత్యభామ", 62, 340)
            self.cache["akrura name"] = vf.label("అక్రూరుడు", 62, 340)
            self.cache["branch"] = vf.label("ఈ శాఖలవారే:", 54, 420)
        first = self.mark("anamitra", 3)
        if u > first - 0.4:
            vf.stamp(frame, self.cache["branch"], 506, 1000, min(1.0, vf.pop(u - first + 0.4)))
        for i, (x, key) in enumerate(((300, "satya"), (712, "akrura"))):
            when = self.mark("anamitra", 3 + i)
            k = vf.pop(u - when + 0.12)
            if k <= 0:
                continue
            vf.stamp(frame, self.cache[key], x, 1185, k * 300 / 360)
            vf.stamp(frame, self.cache[f"{key} name"], x, 1388, min(1.0, k))

    def shot_more(self, t, u, d):
        spots = [(x, 672 + row * 244) for row in range(4) for x in (150, 600)]
        times = [self.mark("more", i) for i in range(8)]
        return self.roll(t, u, spots, tuple(range(47, 55)), times, ((230, 140, 40), (96, 30, 30), (255, 222, 140)), 208, 54,
                         (224, 6), 238)

    def shot_shurasena(self, t, u, d) -> Shot:
        daughter = self.mark("shurasena", 1)
        k = ease(u / d)
        shot = Shot(mix((0.5, 1.5, 5.8), (-0.2, 1.45, 5.2), k), (0.0, 1.14, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = DAY
        shot.add(self.kept("city", vc.city))
        two = ease((u - daughter + 0.5) / 0.8)
        king = vc.person(t, "bless", "chest", dhoti=rgb(40, 110, 90), sash=rgb(236, 90, 60), garland=True)
        shot.add(put(king, (-0.52 * two, 0, 0.3), 0.22 * two, 1.04))
        if u > daughter - 0.35:
            kunti = family.woman(t, "chest", "chest", outfit="married", smile=0.9, colours=(rgb(236, 228, 206), rgb(196, 56, 70)))
            shot.add(put(kunti, (0.60, 0, 0.4), -0.22, 1.08 * min(1.02, vf.pop(u - daughter + 0.35))))
            shot.add(vf.burst((0.6, 1.6, 0.6), u - daughter + 0.35, rgb(255, 224, 130), 40, 0.8, 0.035, 33))
        return shot

    def shot_vasudeva(self, t, u, d) -> Shot:
        born, drums = self.mark("vasudeva", 1), self.mark("vasudeva", 2)
        wide = ease((u - drums + 0.7) / 1.0)
        eye = mix((0.3, 1.55, 4.8), (0.0, 1.85, 7.6), wide)
        target = mix((0.0, 0.92, 0.0), (0.0, 1.55, -0.3), wide)
        shot = Shot(eye, target, 40, focus=(0, 0.7, 0), reach=4.0)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud1", lambda: vc.clouds_under(0.0, 0.0, 12, 26, -0.4, 2.2)))
        shot.add(put(cradled(t), (0, 0.34, 0.2)))
        if u > born - 0.2:
            shot.add(vf.burst((0.0, 0.9, 0.5), u - born + 0.2, rgb(255, 232, 140), 80, 1.6, 0.05, 35))
        if u > drums - 0.45:
            for sx, when in ((-1, drums - 0.45), (1, drums - 0.2)):
                if u > when:
                    k = vf.pop(u - when)
                    at = (sx * 0.92, 2.25, -0.3)
                    shot.add(kc.drum(t, at, 1.25 * k, phase=sx))
                    shot.add(vc.clouds_under(t, 1.93, 7 + sx, 5, 0.0, 0.3).moved(place((sx * 0.92, 0, -0.3))))
                    for j in range(3):
                        life = (t * 1.4 + j / 3) % 1.0
                        ring = Soup()
                        for i in range(36):
                            a = i * math.tau / 36
                            r = 0.42 + 0.45 * life
                            ring.add(bead(v3(at[0] + r * math.cos(a), at[1] + r * math.sin(a), at[2]), 0.016 * (1 - life)),
                                     rgb(255, 226, 130), 1)
                        shot.add(ring)
        return shot

    def shot_krishna(self, t, u, d) -> Shot:
        jail, fall, gita, hail = (self.mark("krishna", i) for i in (2, 3, 4, 5))
        jail, fall, gita, hail = jail - 0.15, fall - 0.15, gita - 0.9, hail - 0.2
        if u < jail:
            k = ease(u / jail)
            shot = Shot(mix((-0.6, 1.3, 5.2), (0.15, 1.5, 5.6), k), mix((0.0, 1.30, 0.0), (0.0, 1.22, 0.0), k), 40,
                        focus=(0, 0.8, 0), reach=4.0)
            shot.look = vf.COSMIC
            shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
            shot.add(self.kept("cloud0", lambda: vc.clouds_under(0.0, 0.0, 9, 20, -0.2, 2.0)))
            shot.add(put(kc.krishna(t, "flute"), (0, 0, 0.1), 0.0, 1.10 * min(1.02, 0.5 + 0.5 * vf.pop(u))))
            shot.add(vc.halo(t, (0.0, 1.62, -0.55), 0.82))
            shot.add(cast.petals(u * 0.8))
            shot.add(vf.burst((0.0, 1.6, 0.4), u, rgb(255, 236, 150), 110, 2.2, 0.055, 37))
            return shot
        if u < fall:
            v = (u - jail) / max(0.4, fall - jail)
            shot = Shot(mix((0.25, 1.35, 6.0), (-0.1, 1.2, 5.0), ease(v)), (0.0, 0.95, 0.0), 40, focus=(0, 0.7, 0), reach=4.0)
            shot.look = vf.NIGHT
            shot.add(self.kept("wall", kc.stone_wall))
            shot.add(self.ground("jail", (92, 80, 92), (76, 66, 80)))
            shot.add(self.kept("bars", kc.bars))
            father = vc.person(t, "hold", "hold", dhoti=rgb(236, 190, 70), sash=rgb(46, 76, 160), crown_k=0, nod=0.16)
            shot.add(put(father, (-0.50, -0.02, 0.05), 0.34, 0.98))
            mother = family.woman(t, "chest", "give", outfit="married", smile=0.6, colours=(rgb(236, 120, 40), rgb(146, 40, 60)), nod=0.16)
            shot.add(put(mother, (0.66, 0, 0.10), -0.42, 1.07))
            child = kc.baby_krishna(t).moved(place((0.0, 0.33, 0.0), 0.0, 0.82, -0.55, 0.0))
            holder = Soup()
            holder.extend(kc.basket(t))
            holder.extend(child)
            shot.add(put(holder, (0.02, 0.58, 0.55), 0.0, 0.80))
            shot.glows.append(((0.02, 0.93, 0.75), 0.75, 0.75 + 0.2 * math.sin(t * 4)))
            return shot
        if u < gita:
            v = u - fall
            shot = Shot(mix((-0.4, 1.65, 8.0), (0.0, 1.55, 7.3), ease(v / max(0.4, gita - fall))), (0.0, 1.12, -0.2), 40,
                        focus=(0, 0.8, 0), reach=5.0)
            shot.look = vf.BLOOD
            shot.add(self.ground("court", (130, 60, 52), (100, 44, 42)))
            shot.add(put(self.kept("throne", kc.throne), (0.68, 0, -0.8), -0.28))
            tip = ease((v - 0.30) / 0.7)
            tyrant = vc.person(t, "raise", "out", dhoti=rgb(52, 30, 44), sash=rgb(160, 30, 40), angry=True, open_mouth=0.6,
                               skin=rgb(198, 142, 106), crown_k=1.0 if tip < 0.15 else 0.0)
            shot.add(tyrant.moved(place((0.42, 0.14 * tip, 0.05 + 0.25 * tip), -0.25, 0.92, 0.0, -1.22 * tip)))
            if tip >= 0.15:
                flight = clamp((v - 0.42) / 1.1)
                diadem = Soup()
                cast.crown(diadem, (0.0, 0.0, 0.0), 0.95)
                at = mix((0.62, 1.55, 0.3), (1.05, 0.04, 0.85), flight) + v3(0, 1.0 * math.sin(math.pi * flight), 0)
                shot.add(diadem.moved(place(at, 0.0, 1.0, 0.0, -2.6 * flight)))
            hero = kc.krishna(t, "bless")
            shot.add(put(hero, (-0.66, 0, 0.55), 0.55, 1.0), vc.halo(t, (-0.72, 1.45, 0.05), 0.55))
            path = np.stack([mix((-0.42, 1.25, 0.85), (0.70, 1.3, 0.1), s) + v3(0, 0.25 * math.sin(math.pi * s), 0)
                             for s in np.linspace(0, 1, 18)])
            shot.add(vf.sparks(path, t, rgb(255, 232, 130), 30, 0.05, 1.3))
            shot.add(vf.burst((0.7, 1.3, 0.1), v - 0.45, rgb(255, 232, 140), 70, 1.6, 0.045, 39))
            return shot
        if u < hail:
            v = (u - gita) / max(0.5, hail - gita)
            shot = Shot(mix((-0.9, 1.75, 6.8), (0.35, 1.6, 6.2), ease(v)), (0.0, 1.20, 0.0), 40, focus=(0, 0.9, 0), reach=4.5)
            shot.look = vf.GOLDEN
            shot.add(self.ground("sand", (228, 190, 128), (206, 162, 108)))
            shot.add(self.kept("far", lambda: homes.hills(-24.0, 9, (150, 130, 110))))
            shot.add(self.kept("broken", self.broken))
            shot.add(put(vc.chariot(t), (0, 0.0, -0.1), 0.0, 1.12))
            teacher = kc.krishna(t, "teach")
            shot.add(put(teacher, (-0.32, 0.69, -0.20), 0.45, 0.82))
            arjuna = vc.person(t, "fold", "fold", dhoti=rgb(236, 236, 230), sash=rgb(46, 76, 160), nod=0.20, crown_k=0.8)
            arjuna.extend(vc.bow(t, (-0.42, 0.05, -0.10)))
            shot.add(put(arjuna, (0.45, 0.69, -0.20), -0.55, 0.80))
            shot.add(vc.halo(t, (-0.32, 1.98, -0.55), 0.40))
            for x, ph in ((-0.66, 0.0), (0.66, 2.0)):
                steed = vc.horse(t, cloth=rgb(200, 30, 40), phase=ph, gallop=0.10)
                shot.add(put(steed, (x, 0.0, 0.95), x * 0.35, 0.62))
            shot.add(vc.flag(t, (0.0, 0.6, -0.55), 2.0, vc.SAFFRON, 2.0))
            return shot
        v = u - hail
        shot = Shot(mix((0.3, 1.5, 6.0), (0.0, 1.55, 5.5), ease(v / max(0.5, d - hail))), (0.0, 1.30, 0.0), 40, focus=(0, 0.9, 0),
                    reach=4.0)
        shot.look = vf.GOLDEN
        shot.add(self.kept("cloud2", lambda: vc.clouds_under(0.0, -0.05, 14, 30, -0.3, 2.4, (255, 232, 210))))
        shot.add(vc.sun_disc(t, (0.0, 1.75, -2.6), 0.85))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(kc.krishna(t, "flute"), (0, 0, 0.2), 0.0, 1.16))
        shot.add(vc.halo(t, (0.0, 1.70, -0.55), 0.84))
        for i, x in enumerate((-0.95, -0.62, 0.62, 0.95)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 1.05 - 0.2 * (abs(x) > 0.8)), 0.0, 1.1))
        shot.add(cast.petals(v * 1.0 + 0.3))
        shot.add(vf.burst((0.0, 2.3, -0.4), v, rgb(255, 236, 150), 110, 2.2, 0.055, 41))
        return shot

    def shot_subscribe(self, t, u, d):
        if "backdrop" not in self.cache:  # behind the list of names: the last picture, held
            made = self.shot_krishna(self.cuts[-2] - 0.01, self.span("krishna"), self.span("krishna"))
            vp = camera(made.eye, made.target, made.fov)
            batches = [s.arrays() for s in made.soups if s.items]
            self.cache["backdrop"] = self.renderer.render(batches, vp, made.eye, made.focus, made.reach, made.look)
        frame = self.cache["backdrop"].copy()
        rng = np.random.default_rng(31)
        for x, y, phase in rng.uniform(0, 1, (90, 3)):
            px = int(x * W + 24 * math.sin(t * 2 + phase * 7))
            py = int((y * H + u * (150 + 120 * phase)) % H)
            cv2.ellipse(frame, (px, py), (13, 7), math.degrees(t * 2 + phase * 6), 0, 360,
                        (30, 160 + int(70 * phase), 252), -1, cv2.LINE_AA)
        return frame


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
    parts = [
        part(0.0, cut("chain"), ("Dm",), pad=1.0, bright=(0.14, 0.34), arp=0.45, step=2, kick=0.55, beat="half"),
        part(cut("chain"), at("chain", 3), ("Gm", "A"), pad=0.9, bright=(0.3, 0.85), arp=0.65, kick=0.75, beat="build"),
        part(at("chain", 3), cut("nahusha"), bright, pad=1.1, bright=(0.45, 0.7), arp=0.45, step=2, tune=theme, lead=0.45),
        part(cut("nahusha"), at("nahusha", 3) - 0.3, dark, pad=0.9, bright=(0.3, 0.6), arp=0.55, bass=0.5, kick=0.65),
        part(at("nahusha", 3) - 0.3, cut("yayati"), ("Dm",), pad=1.1, bright=(0.14, 0.5), tune=(("A4", 2), ("F4", 2), ("D4", 4)), keys=0.9),
        part(cut("yayati"), at("yayati", 4) - 0.6, minor, pad=1.0, bright=(0.14, 0.34), tune=theme, keys=0.9),
        part(at("yayati", 4) - 0.6, cut("yadu"), bright, pad=1.0, bright=(0.4, 0.7), arp=0.55, bass=0.5, kick=0.6, beat="half"),
        part(cut("yadu"), at("yadu", 2), bright, pad=0.9, bright=(0.4, 0.65), arp=0.5, bass=0.5, kick=0.55, beat="half", tune=lift,
             lead=0.35),
        part(at("yadu", 2), cut("five"), dark, pad=1.2, bright=(0.4, 0.8), arp=0.6, bass=0.7, kick=0.8, hats=0.4),
        part(cut("five"), cut("jyamagha"), bright, pad=0.8, bright=(0.4, 0.65), arp=0.7, bass=0.6, kick=0.7, beat="half", hats=0.4),
        part(cut("jyamagha"), at("jyamagha", 4) - 0.6, minor, pad=0.9, bright=(0.3, 0.55), arp=0.55, step=2, keys=0.9),
        part(at("jyamagha", 4) - 0.6, cut("ten"), bright, pad=1.0, bright=(0.45, 0.7), arp=0.5, tune=lift, lead=0.5),
        part(cut("ten"), cut("satvata"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.8, kick=0.8, hats=0.6, clap=0.4),
        part(cut("satvata"), cut("vrishni"), minor, pad=1.0, bright=(0.2, 0.45), tune=theme, keys=0.9),
        part(cut("vrishni"), cut("anamitra"), ("Bb", "C"), pad=1.1, bright=(0.3, 0.75), arp=0.6, kick=0.7, beat="build"),
        part(cut("anamitra"), cut("shurasena"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.8, kick=0.8, hats=0.6,
             clap=0.4),
        part(cut("shurasena"), cut("krishna"), ("F", "C", "Bb", "F"), pad=1.2, bright=(0.4, 0.8), arp=0.6, bass=0.6, kick=0.6,
             beat="half", tune=lift, lead=0.4),
        part(cut("krishna"), at("krishna", 2) - 0.2, ("F", "C", "Bb", "F"), pad=1.2, bright=(0.55, 0.85), arp=0.7, bass=0.7,
             kick=0.75, hats=0.5, tune=lift, lead=0.6),
        part(at("krishna", 2) - 0.2, at("krishna", 3) - 0.2, ("Dm", "Am"), pad=1.1, bright=(0.14, 0.3),
             tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.95),
        part(at("krishna", 3) - 0.2, at("krishna", 5) - 0.2, ("Bb", "C", "Dm", "C"), pad=1.0, bright=(0.35, 0.95), arp=0.75, bass=0.7,
             kick=0.8, beat="build"),
        part(at("krishna", 5) - 0.2, seconds, ("D",), pad=1.3, bright=(0.75, 1.0), arp=0.9, bass=0.9, kick=0.85, hats=0.7,
             clap=0.5, tune=(("D5", 1.5), ("F#5", 1.5), ("A5", 1), ("B5", 1), ("A5", 3)), lead=0.9),
    ]
    hits = [("impact", 0.02, 0.5), ("impact", at("hook", 1), 0.45), ("impact", at("hook", 2), 0.6), ("swell", cut("chain"), 1.4),
            ("crash", at("chain", 3), 0.7), ("impact", at("chain", 3), 0.5), ("swell", cut("atri"), 1.4),
            ("impact", at("atri", 3), 0.5), ("swell", cut("nahusha"), 1.2), ("impact", at("nahusha", 3) - 0.25, 0.7),
            ("impact", at("yayati", 2), 0.5), ("swell", cut("yadu"), 1.4), ("impact", at("yadu", 2), 0.6),
            ("crash", at("yadu", 4), 0.7), ("impact", at("yadu", 4), 0.6), ("swell", cut("jyamagha"), 1.2),
            ("impact", at("jyamagha", 2), 0.4), ("swell", cut("satvata"), 1.2), ("swell", cut("vrishni"), 1.4),
            ("impact", at("vasudeva", 2), 0.55), ("riser", cut("krishna") - 1.8, 1.8), ("crash", cut("krishna"), 0.9),
            ("impact", cut("krishna"), 0.6), ("impact", at("krishna", 3) + 0.3, 0.55), ("impact", at("krishna", 5) - 0.2, 0.6),
            ("crash", at("krishna", 5) - 0.2, 1.0)]
    return trance.render(seconds, parts, hits, [(at("nahusha", 3) - 0.75, at("nahusha", 3) - 0.35)])


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= ducking(tune, voice, rate, under=10.0)[:, None]
    bells = np.zeros(n, np.float32)
    names = [("five", tuple(range(5))), ("four", (0, 1, 2, 4)), ("ten", tuple(range(10))), ("namesakes", (0, 1)),
             ("eight", tuple(range(8))), ("anamitra", tuple(range(5))), ("more", tuple(range(8)))]
    scale = (587.33, 659.25, 739.99, 880.0, 987.77, 1174.66, 1318.5, 1479.98, 1760.0, 1975.5)
    for scene, marks in names:
        for order, i in enumerate(marks):
            a = int(max(0.0, film.cues[scene][i] - 0.12) * rate)
            piece = vf.chime(rate, scale[order % len(scale)])[: n - a]
            bells[a: a + len(piece)] += piece * 0.060
    both = voice + bells * 0.8
    track = tune + np.stack([both + 0.10 * room(voice, rate, 41), both + 0.10 * room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


# ---------------------------------------------------------------- the voice and its timing
def cues_from(raw: Path, out: Path) -> None:
    """cuts the raw reading into the scenes listed in the times file, closes up the long silences, and writes the
    voice with its cues twice: without the last line (for Facebook and Instagram) and with it (for YouTube)"""
    scenes = json.loads(STORY.read_text(encoding="utf-8"))["scenes"]
    times = json.loads(TIMES.read_text(encoding="utf-8"))["scenes"]
    x, rate = narration.read(str(raw))
    out.mkdir(parents=True, exist_ok=True)
    for name, count in (("", len(scenes) - 1), ("_yt", len(scenes))):
        spans = [tuple(times[s["key"]]["span"]) for s in scenes[:count]]
        voice, starts = narration.assemble(x, rate, spans, gap=GAP, lead=LEAD, tail=TAIL)
        total = len(voice) / rate
        cues: dict = {"total": round(total, 2), "starts": [round(s, 2) for s in starts]}
        for scene, (a, b), start in zip(scenes, spans, starts, strict=False):
            first = max(0, int((a - 0.06) * rate))
            piece = x[first: int((b + 0.12) * rate)]
            cut = [(int((q + 0.14) * rate), int((r - 0.14) * rate)) for q, r in narration.quiet_runs(piece, rate, -50, 0.30)]
            marks = []
            for when in times[scene["key"]]["marks"]:
                at = int(when * rate) - first
                at -= sum(max(0, min(at, r) - q) for q, r in cut)
                marks.append(round(start + max(0, at) / rate, 2))
            cues[scene["key"]] = marks
        narration.write(str(out / f"voice{name}.wav"), voice, rate)
        (out / f"cues{name}.json").write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{name or 'follow'}: {total:.2f} s")


# ---------------------------------------------------------------- files
def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", type=Path, help="the raw reading: write voice and cues into --out-dir, and stop")
    ap.add_argument("--out-dir", type=Path)
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--cues", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of name:share, or seconds, for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    if args.raw:
        cues_from(args.raw, args.out_dir)
        return 0
    voice, rate = narration.read(str(args.audio))
    cues = json.loads(args.cues.read_text(encoding="utf-8"))
    cues["starts"] = cues["starts"] if args.audio.stem.endswith("_yt") else cues["starts"][: len(ORDER) - 1]
    film = Film(voice, rate, cues, args.ss)

    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            t = film.cut(name) + float(share) * film.span(name) if share else float(name)
            cv2.imwrite(str(args.stills / (f"{name}_{share or 'at'}.jpg")), film.frame(t), [cv2.IMWRITE_JPEG_QUALITY, 88])
        print("cuts", {name: round(c, 2) for name, c in zip(film.order, film.cuts, strict=False)})
        return 0

    work = args.work or Path(tempfile.mkdtemp(prefix="krishna_"))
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
            part = work / f"shot{k:02d}.part.mp4"
            encode(film, first, last, part)
            part.rename(parts[-1])
            print(f"shot {k} {film.order[k]}: {last - first} frames", flush=True)
    if mine:
        return 0
    (work / "list.txt").write_text("".join(f"file '{p.name}'\n" for p in parts))
    vf.write_stereo(work / "sound.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"),
                    "-i", str(work / "sound.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {frames[-1]} frames, {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
