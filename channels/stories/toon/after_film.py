"""The line after Sri Rama, Kusha to Sumitra, as a toon cartoon (owner, 2026-12-27), in the style of the first
family line film (vamsha_film). A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.after_film --dir out/after --end yt --stills out/after/st --at intro:0.5
  python3 -m channels.stories.toon.after_film --dir out/after --end yt --out out/after/yt.mp4
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import ImageDraw
from scipy.signal import resample_poly

from channels.stories import narration
from channels.stories.toon import cast, homes, ramayana, trance
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, box, camera, rgb, tube, v3
from channels.stories.toon.film import FPS, Shot, clamp, ease, encode, mix, put
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY, DUSK
from mahanavi.video.rashi_2027_table import font

NAMES = ("కుశుడు", "అతిథి", "నిషధుడు", "నభుడు", "పుండరీకుడు", "క్షేమధన్వుడు", "దేవానీకుడు", "అనీహుడు", "పారియాత్రుడు",
         "బలస్థలుడు", "వజ్రనాభుడు", "సగణుడు", "విధృతి", "హిరణ్యనాభుడు", "పుష్యుడు", "ధ్రువసంధి", "సుదర్శనుడు", "అగ్నివర్ణుడు",
         "శీఘ్రుడు", "మరువు", "ప్రసుశ్రుతుడు", "సంధి", "అమర్షణుడు", "మహస్వంతుడు", "విశ్వబాహువు", "ప్రసేనజిత్తు", "తక్షకుడు",
         "బృహద్బలుడు", "బృహద్రణుడు", "ఉరుక్రియుడు", "వత్సవృద్ధుడు", "ప్రతివ్యోముడు", "భానువు", "దివాకుడు", "సహదేవుడు",
         "బృహదశ్వుడు", "భానుమంతుడు", "ప్రతీకాశ్వుడు", "సుప్రతీకుడు", "మరుదేవుడు", "సునక్షత్రుడు", "పుష్కరుడు", "అంతరిక్షుడు",
         "సుతపుడు", "అమిత్రజిత్తు", "బృహద్రాజు", "బర్హి", "కృతంజయుడు", "రణంజయుడు", "సంజయుడు", "శాక్యుడు", "శుద్ధోదుడు",
         "లాంగలుడు", "ప్రసేనజిత్తు", "క్షుద్రకుడు", "రణకుడు", "సురథుడు", "సుమిత్రుడు")
TOTAL = len(NAMES)
vf.NAMES = NAMES  # the roll calls of the first film write their names from this list

W, H, WHITE, YELLOW = vf.W, vf.H, vf.WHITE, vf.YELLOW
MAROON_T, GOLD_T, INKED = vf.MAROON_T, vf.GOLD_T, vf.INKED
ROLLS = (*range(3, 14), *range(21, 28))


def dots(d: ImageDraw.ImageDraw, upto: int, y: int = 484) -> None:
    d.line([(92, y), (988, y)], fill=(255, 226, 150, 150), width=4)
    for i in range(TOTAL):
        x = 92 + i * 896 / (TOTAL - 1)
        r = 12 if i == upto - 1 else 5.5
        d.ellipse([x - r, y - r, x + r, y + r], fill=YELLOW if i < upto else (96, 62, 62, 255), outline=INKED, width=2)


def badge(num: int):
    def paint(d):
        name = NAMES[num - 1]
        f, _ = vf.fitted(name, 82, 640)
        wide = max(520, f.getlength(name) + 250)
        left, right = 540 - wide / 2, 540 + wide / 2
        d.rounded_rectangle([left, 312, right, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.ellipse([left + 8, 320, left + 128, 440], fill=GOLD_T, outline=INKED, width=4)
        d.text((left + 68, 380), str(num), font=font(70, 900), fill=MAROON_T, anchor="mm")
        d.text(((left + 138 + right - 20) / 2, 378), name, font=f, fill=WHITE, anchor="mm", stroke_width=3, stroke_fill=INKED)
        dots(d, num)

    return vf.layer(paint)


def title(text: str, upto: int = 0):
    def paint(d):
        f, _ = vf.fitted(text, 84, 780)
        wide = f.getlength(text) + 110
        d.rounded_rectangle([540 - wide / 2, 312, 540 + wide / 2, 448], radius=68, fill=MAROON_T, outline=GOLD_T, width=8)
        d.text((540, 378), text, font=f, fill=YELLOW, anchor="mm", stroke_width=3, stroke_fill=INKED)
        if upto:
            dots(d, upto)

    return vf.layer(paint)


def faces(renderer: Renderer) -> dict:
    skins = (rgb(248, 206, 170), rgb(232, 180, 140), rgb(214, 160, 122), rgb(244, 196, 150), rgb(198, 142, 106))
    cloths = (rgb(196, 40, 48), rgb(40, 120, 90), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130), rgb(240, 196, 40))
    black, grey, white = rgb(34, 22, 20), rgb(150, 142, 136), rgb(236, 232, 224)
    beards = (None, black, None, grey, black, white, None, black, grey, None, None)
    backs = (((150, 32, 56), (240, 120, 70)), ((20, 80, 120), (110, 190, 200)), ((56, 30, 110), (190, 110, 170)),
             ((20, 90, 62), (170, 200, 110)), ((150, 80, 20), (250, 196, 90)))
    out = {}
    for n, num in enumerate(ROLLS):
        beard = beards[n % len(beards)]
        spec = {"skin": skins[(n * 2) % 5], "cloth": cloths[n % 6], "sash": cloths[(n + 3) % 6], "beard": beard,
                "hair": beard if beard is not None and n % 2 else black, "beard_len": 0.03 + 0.03 * (n % 3),
                "crown": (1.0, 0.86, 1.1, 0.94)[n % 4], "turn": (-0.22, 0.0, 0.22, -0.10, 0.12)[n % 5], "sage": False}
        out[num] = vf.portrait(renderer, spec, *backs[n % len(backs)], 320)
    return out


def throne() -> Soup:
    s = Soup()
    gold, red = rgb(230, 176, 50), rgb(160, 28, 44)
    s.add(box((0, 0.20, -0.10), (1.05, 0.40, 0.70)), gold)
    s.add(box((0, 0.43, -0.08), (0.90, 0.08, 0.60)), red)
    s.add(box((0, 0.98, -0.44), (0.92, 1.10, 0.10)), red)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.50, 0.30, -0.44), v3(sx * 0.50, 1.55, -0.44)], 0.055, sides=10), gold)
        s.add(ball(v3(sx * 0.50, 1.66, -0.44), (0.10, 0.12, 0.10)), gold)
    s.add(ball(v3(0, 1.56, -0.44), (0.30, 0.20, 0.08)), gold)
    return s


class Film(vf.Film):
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        self.order = tuple(cues["order"])
        self.cuts = [0.0] + [s - 0.2 for s in cues["starts"][1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.medals = faces(self.renderer)
        self.words: list = []
        self.cache: dict = {}
        self.texts()

    def plates(self, name: str, pieces) -> None:
        ends = [p[0] for p in pieces[1:]] + [None]
        for (a, num), b in zip(pieces, ends, strict=True):
            self.say(name, a, b, badge(num))

    def texts(self) -> None:
        m, say, chain = self.mark, self.say, self.chain_of

        say("intro", 0.0, None, title("రాముడి తర్వాత?"))
        chain("intro", [(0.0, "రాముడి వరకు\nవంశం చూశాం", 92, WHITE), (m("intro", 1) - 0.1, "తర్వాతి తరాలు?", 112, YELLOW),
                        (m("intro", 2) - 0.1, "చాలామంది అడిగారు!", 92, WHITE)])
        chain("hook", [(0.0, "వంశం\nఎక్కడ ఆగింది?", 112, YELLOW), (m("hook", 1) - 0.1, "మహాభారత యుద్ధంలో\nఎవరి పక్షం?", 90, WHITE),
                       (m("hook", 2) - 0.1, "చివరి వరకు\nచూడండి!", 112, YELLOW)])
        say("hook", m("hook", 1), None, vf.layer(lambda d: vf.stroked(d, (540, 450), "?", 250, YELLOW)))

        chain("lavakusha", [(0.0, "సీతారాముల\nకవలలు", 100, WHITE), (m("lavakusha", 0) - 0.1, "లవకుశులు!", 130, YELLOW),
                            (m("lavakusha", 1) - 0.1, "వాల్మీకి ఆశ్రమంలో\nరామాయణ గానం", 86, WHITE),
                            (m("lavakusha", 2) - 0.1, "వంశం\nకుశుడి ద్వారా", 100, YELLOW)])

        self.plates("return", [(0.0, 1)])
        chain("return", [(0.0, "అయోధ్య\nబోసిపోయింది", 100, WHITE), (m("return", 1) - 0.3, "నగర దేవత\nవేడుకుంది", 100, YELLOW),
                         (m("return", 2) - 0.1, "కుశుడు తిరిగి\nవైభవం తెచ్చాడు", 92, WHITE)])
        self.plates("war", [(0.0, 1)])
        chain("war", [(0.0, "నాగకన్య కుముద్వతితో\nవివాహం", 84, WHITE), (m("war", 1) - 0.1, "ఇంద్రుడికి\nసహాయం", 100, WHITE),
                      (m("war", 2) - 0.2, "వీరమరణం", 130, YELLOW)])

        self.plates("atithi", [(0.0, 2)])
        chain("atithi", [(0.0, "కుశుడి కొడుకు", 100, WHITE), (m("atithi", 1) - 0.1, "ప్రజలే\nకన్నబిడ్డలు", 108, YELLOW)])

        say("list1", 0.0, None, title("3 నుంచి 13 తరాలు", 13))

        self.plates("yogi", [(0.0, 14)])
        chain("yogi", [(0.0, "రాజు మాత్రమే కాదు...", 88, WHITE), (m("yogi", 1) - 0.2, "గొప్ప\nయోగాచార్యుడు!", 108, YELLOW),
                       (m("yogi", 2) - 0.1, "యాజ్ఞవల్క్యుడికి\nగురువు", 96, WHITE)])

        self.plates("child", [(0.0, 15), (m("child", 1) - 0.1, 16), (m("child", 2) - 0.1, 17)])
        chain("child", [(m("child", 3) - 0.2, "పసితనంలోనే\nసింహాసనం!", 108, YELLOW)])

        self.plates("agni", [(0.0, 18)])
        chain("agni", [(0.0, "భోగాలలో మునిగి\nప్రజలను మరిచాడు", 86, WHITE), (m("agni", 1) - 0.1, "రోగాల పాలై\nమరణం", 100, WHITE),
                       (m("agni", 2) - 0.1, "బాధ్యత మరిస్తే\nపతనం తప్పదు!", 96, YELLOW)])

        self.plates("maru", [(0.0, 19), (m("maru", 1) - 0.1, 20)])
        chain("maru", [(m("maru", 2) - 0.1, "యోగసిద్ధి!", 120, YELLOW), (m("maru", 3) - 0.1, "ఇప్పటికీ\nకలాప గ్రామంలో!", 96, WHITE),
                       (m("maru", 4) - 0.1, "సూర్యవంశాన్ని\nమళ్ళీ నిలబెడతాడు", 86, YELLOW)])

        say("list2", 0.0, None, title("21 నుంచి 27 తరాలు", 27))

        self.plates("bala", [(0.0, 28)])
        chain("bala", [(m("bala", 1) - 0.1, "రాముడి తర్వాత\n28వ తరం", 100, WHITE), (m("bala", 2) - 0.1, "కౌరవుల పక్షం!", 112, YELLOW),
                       (m("bala", 3) - 0.1, "అభిమన్యుడి చేతిలో\nవీరమరణం", 86, WHITE)])

        say("total", 0.0, None, title("రాముడి తర్వాత", TOTAL))
        chain("total", [(m("total", 0) - 0.2, "58 తరాలు!", 150, YELLOW), (m("total", 1) - 0.4, "రామనామం\nఎప్పటికీ నిలిచే ఉంది", 82, WHITE)])

        say("source", 0.0, None, self.source_card(), 0.25)
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("నాతో కలిసి చెప్పండి"), 0.2)
            after = m(end, 1) - 0.15
            say(end, 0.0, after, vf.caption("జై శ్రీరామ్!", 165, YELLOW, 1385))
            if youtube:
                say(end, after, m(end, 2) - 0.1, vf.caption("కామెంట్‌లో\nజై శ్రీరామ్ రాయండి", 92, YELLOW))
                say(end, m(end, 2) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి 🔔".replace(" 🔔", ""), 112, WHITE))
            else:
                say(end, after, None, vf.caption("దయచేసి\nఫాలో అవ్వండి", 112, WHITE))

    def source_card(self):
        def paint(d):
            d.rounded_rectangle([60, 520, 932, 1330], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
            for text, y, size, colour in (("ఆధారం", 640, 110, YELLOW), ("శ్రీమద్భాగవతం", 830, 92, WHITE),
                                          ("9వ స్కంధం, 12వ అధ్యాయం", 950, 58, GOLD_T), ("కాళిదాసు రఘువంశం", 1140, 80, WHITE),
                                          ("కుశుడు, అతిథి, సుదర్శనుడు, అగ్నివర్ణుడు", 1250, 44, GOLD_T)):
                vf.stroked(d, (496, y), text, size, colour, 810)
            d.line([(130, 1040), (862, 1040)], fill=GOLD_T, width=4)

        return vf.layer(paint)

    # ------------------------------------------------ shots
    def palace(self, shot: Shot) -> None:
        shot.add(self.kept("city", vc.city))

    def stars_and_cloud(self, shot: Shot, key: str) -> None:
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept(key, lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))

    def shot_intro(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.6, 1.4, 5.8), (0.4, 1.7, 6.6), k), (0.0, 1.22, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.GOLDEN
        self.palace(shot)
        for x, z in ((-1.7, -1.0), (1.7, -1.0), (-2.7, -3.4), (2.7, -3.4)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(ramayana.rama(t, "bless"), (0, 0, 0.2), 0.0, 1.14), vc.halo(t, (0.0, 1.70, -0.55), 0.80))
        for i, x in enumerate((-0.95, -0.62, 0.62, 0.95)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 1.05 - 0.2 * (abs(x) > 0.8)), 0.0, 1.1))
        shot.add(cast.petals(u * 0.9))
        return shot

    def warrior(self, t, x, yaw, dhoti, sash, pose="point", size=1.0, **kw) -> list:
        king = vc.person(t, pose, "hold", dhoti=rgb(*dhoti), sash=rgb(*sash), **kw)
        king.extend(put(vc.bow(t, (0, 0, 0)), (-0.50, 0.40, 0.42), -0.3, 0.80))
        return [put(king, (x, 0, 0.3), yaw, size)]

    def shot_hook(self, t, u, d) -> Shot:
        war = self.mark("hook", 1)
        k = ease((u - war + 0.6) / 1.0)
        eye = mix((0.0, 1.4, 6.6 - 0.6 * clamp(u / war)), (0.5, 2.0, 8.0), k)
        shot = Shot(eye, mix((0.0, 1.2, 0.0), (0.0, 1.3, -0.4), k), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.BLOOD
        shot.add(self.ground("blood", (112, 46, 36), (84, 34, 32)), self.kept("broken", self.broken))
        if u < war - 0.4:
            shot.add(put(vc.person(t, "chest", "bless", dhoti=rgb(236, 190, 70), sash=rgb(160, 30, 40)), (0, 0, 0.3), 0.0, 1.1),
                     vc.halo(t, (0.0, 1.75, -0.3), 0.55))
        else:
            shot.add(*self.warrior(t, -0.80, 0.55, (196, 40, 48), (250, 196, 60)))
            shot.add(*self.warrior(t, 0.80, -0.55, (46, 76, 160), (250, 196, 60)))
        return shot

    def shot_lavakusha(self, t, u, d) -> Shot:
        sage_at = self.mark("lavakusha", 1)
        wide = ease((u - sage_at + 0.5) / 1.0)
        eye = mix((0.3, 1.2, 4.8), (-0.2, 1.7, 6.6), wide)
        shot = Shot(eye, mix((0.0, 0.75, 0.6), (0.0, 0.95, 0.0), wide), 40, focus=(0, 0.6, 0.3), reach=4.0)
        shot.look = DAY
        shot.add(self.kept("forest", self.forest))
        for x, seed, cloth in ((-0.48, 1, (236, 150, 36)), (0.48, 2, (240, 196, 40))):
            boy = vc.person(t + seed, "chest", "out", dhoti=rgb(*cloth), sash=rgb(160, 30, 40), crown_k=0, moustache=None,
                            open_mouth=0.35 * max(0, math.sin(t * 7 + seed)), jata=True)
            shot.add(put(boy, (x, 0, 0.9), -x * 0.3, 0.64))
        if u > sage_at - 0.2:
            k = pop_safe(u - sage_at + 0.2)
            shot.add(put(vc.rishi(t, "bless", "hold", dhoti=rgb(214, 96, 30)), (0.0, 0.0, -0.35), 0.0, 1.05 * k))
        return shot

    def shot_return(self, t, u, d) -> Shot:
        dev, back = self.mark("return", 1), self.mark("return", 2)
        if u < back - 0.2:
            come = ease((u - dev + 0.5) / 1.0)
            shot = Shot(mix((0.3, 1.8, 7.0), (-0.3, 1.6, 6.4), come), (0.0, 1.25, -0.3), 40, focus=(0, 0.8, 0), reach=4.5)
            shot.look = vf.NIGHT
            self.palace(shot)
            shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
            king = vc.person(t, "fold", "fold", dhoti=rgb(46, 76, 160), sash=rgb(250, 196, 60), closed=u < dev)
            shot.add(put(king, (-0.62, 0, 0.8), 0.45, 0.95))
            if u > dev - 0.4:
                k = pop_safe(u - dev + 0.4)
                shot.add(put(cast.parvati(t), (0.55, 0.75, -0.2), -0.3, 1.0 * k), vc.halo(t, (0.55, 1.95, -0.6), 0.55 * min(1, k)))
                shot.add(vf.burst((0.55, 1.5, 0.0), u - dev + 0.4, rgb(255, 232, 140), 50, 1.2, 0.04, 4))
                shot.glows.append(((0.55, 1.6, -0.3), 0.8, 0.45))
            return shot
        v = u - back + 0.2
        k = ease(v / (d - back))
        shot = Shot(mix((-0.6, 1.5, 6.0), (0.4, 2.1, 7.6), k), (0.0, 1.15, -0.3), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.palace(shot)
        for x, z in ((-1.6, -0.9), (1.6, -0.9)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(vc.person(t, "raise", "bless", dhoti=rgb(46, 76, 160), sash=rgb(250, 196, 60), garland=True), (0, 0, 0.4), 0.0, 1.08))
        shot.add(cast.petals(v * 0.9))
        return shot

    def shot_war(self, t, u, d) -> Shot:
        war, fall = self.mark("war", 1), self.mark("war", 2)
        if u < war - 0.2:
            shot = Shot(mix((0.5, 1.5, 6.0), (-0.2, 1.5, 5.4), ease(u / war)), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = DAY
            self.palace(shot)
            shot.add(put(vc.person(t, "bless", "out", dhoti=rgb(46, 76, 160), sash=rgb(250, 196, 60), garland=True), (-0.55, 0, 0.5), 0.3, 1.02))
            shot.add(put(cast.parvati(t), (0.55, 0, 0.5), -0.3, 1.05))
            shot.add(cast.petals(u * 0.8))
            return shot
        dying = ease((u - fall + 0.2) / 1.2)
        shot = Shot(mix((0.6, 1.9, 7.2), (0.0, 1.6, 6.2), ease((u - war) / (d - war))), (0.0, 1.3, -0.3), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.BLOOD
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)), self.kept("broken", self.broken))
        demon = vc.demon(t, open_mouth=0.7 + 0.2 * math.sin(t * 8))
        shot.add(put(demon, (0.75, -1.9 * dying, -0.7), -0.3, 1.3))
        shot.add(*self.warrior(t, -0.70, 0.75, (46, 76, 160), (250, 196, 60), size=max(0.02, 0.98)))
        if u > fall:
            shot.add(vf.burst((-0.6, 1.6, 0.6), u - fall, rgb(255, 232, 140), 70, 1.4, 0.05, 8))
            shot.add(vc.halo(t, (-0.70, 1.7 + 0.5 * dying, 0.0), 0.55 * dying + 0.02))
        return shot

    def shot_atithi(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.8, 2.1, 7.2), (-0.3, 1.8, 6.4), k), (0.0, 1.0, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.palace(shot)
        shot.add(put(vc.person(t, "bless", "bless", dhoti=rgb(40, 120, 90), sash=rgb(250, 196, 60), garland=True), (0, 0, -0.3), 0.0, 1.18))
        shirts = (rgb(196, 40, 48), rgb(46, 76, 160), rgb(232, 140, 30), rgb(120, 46, 130))
        for i, x in enumerate((-1.25, -0.72, 0.72, 1.25)):
            one = vc.person(t + i, "fold", "fold", crown_k=0, dhoti=shirts[i], sash=shirts[(i + 1) % 4], tilak=True)
            shot.add(put(one, (x, 0, 0.8 + 0.25 * (abs(x) < 1)), math.pi + x * 0.5, 0.72))
        return shot

    def shot_list1(self, t, u, d):
        spots = [(x, 632 + row * 160) for row in range(6) for x in (160, 590)][:11]
        times = [self.mark("list1", i) for i in range(11)]
        return self.roll(t, u, spots, tuple(range(3, 14)), times, ((200, 90, 120), (40, 16, 70), (255, 190, 210)), 150, 50,
                         (200, 4), 260)

    def shot_list2(self, t, u, d):
        spots = [(x, 660 + row * 215) for row in range(4) for x in (165, 595)][:7]
        times = [self.mark("list2", i) for i in range(7)]
        return self.roll(t, u, spots, tuple(range(21, 28)), times, ((70, 150, 160), (20, 36, 90), (180, 240, 230)), 196, 46,
                         (222, 4), 250)

    def shot_yogi(self, t, u, d) -> Shot:
        pupil = self.mark("yogi", 2)
        wide = ease((u - pupil + 0.6) / 1.0)
        shot = Shot(mix((0.3, 1.6, 5.4), (-0.1, 1.9, 7.0), wide), mix((0.0, 1.1, 0.0), (0.0, 0.95, 0.2), wide), 40,
                    focus=(0, 0.6, 0), reach=4.0)
        shot.look = vf.COSMIC
        self.stars_and_cloud(shot, "cloud5")
        guru = vc.person(t, "bless", "chest", dhoti=rgb(236, 118, 30), sash=rgb(160, 30, 40), closed=u < pupil - 0.5,
                         rudraksha=True)
        shot.add(put(guru, (-0.35 * wide, 0, -0.1), 0.25 * wide, 1.12), vc.halo(t, (-0.35 * wide, 1.75, -0.6), 0.72))
        if u > pupil - 0.25:
            k = pop_safe(u - pupil + 0.25)
            shot.add(put(vc.rishi(t, "fold", "fold", beard=vc.GREYHAIR, dhoti=rgb(196, 70, 36)), (0.70, 0, 0.8), -0.5, 0.82 * k))
        return shot

    def shot_child(self, t, u, d) -> Shot:
        boy_at, small = self.mark("child", 2), self.mark("child", 3)
        k = ease(u / d)
        shot = Shot(mix((-0.7, 1.7, 6.6), (0.3, 1.45, 5.2), k), (0.0, 1.05, 0.0), 40, focus=(0, 0.7, 0), reach=4.0)
        shot.look = DAY
        self.palace(shot)
        shot.add(self.kept("throne", throne))
        if u < boy_at - 0.1:
            shot.add(put(vc.person(t, "bless", "down", dhoti=rgb(120, 46, 130), sash=rgb(250, 196, 60)), (0, 0.0, 0.65), 0.0, 0.98))
        else:
            boy = vc.person(t, "bless", "hold", dhoti=rgb(232, 140, 30), sash=rgb(40, 120, 90), moustache=None, garland=True)
            shot.add(put(boy, (0, 0.42, 0.12), 0.0, 0.66 * pop_safe(u - boy_at + 0.1)))
            if u > small - 0.2:
                shot.add(cast.petals((u - small) * 0.9))
        return shot

    def shot_agni(self, t, u, d) -> Shot:
        ill, lesson = self.mark("agni", 1), self.mark("agni", 2)
        dim = ease((u - ill + 0.2) / 1.0)
        shot = Shot(mix((0.6, 1.5, 5.2), (-0.4, 2.0, 7.0), ease(u / d)), (0.0, 1.0, 0.0), 40, focus=(0, 0.7, 0), reach=4.0)
        shot.look = DUSK if u < ill - 0.2 else vf.NIGHT
        self.palace(shot)
        shot.add(self.kept("throne", throne))
        if u < lesson - 0.2:
            king = vc.person(t, "chest", "out", dhoti=rgb(150, 30, 110), sash=rgb(250, 196, 60), garland=u < ill,
                             closed=u > ill, nod=0.25 * dim)
            shot.add(put(king, (0, 0.10 - 0.10 * dim, 0.45), 0.15, 1.0))
        for i, x in enumerate((-1.1, -0.78, 0.78, 1.1)):
            shot.add(put(cast.diya(t, i * 1.7, max(0.0, 1.0 - dim * (0.5 + 0.2 * i))), (x, 0, 1.0), 0.0, 1.2))
        if u < ill - 0.2:
            shot.add(cast.petals(u * 0.7))
        return shot

    def shot_maru(self, t, u, d) -> Shot:
        second, siddhi, still, end = (self.mark("maru", i) for i in (1, 2, 3, 4))
        near = ease((u - still + 0.5) / 1.2)
        shot = Shot(mix((-0.8, 1.6, 6.8), (0.3, 1.4, 5.0), near), mix((0.0, 1.2, 0.0), (0.0, 0.95, 0.2), near), 40,
                    focus=(0, 0.7, 0), reach=4.0)
        shot.look = vf.NIGHT if u < end - 0.3 else vf.GOLDEN
        shot.add(self.kept("kailasa", lambda: cast.kailasa()))
        calm = u > siddhi - 0.3
        sage = vc.person(t, "fold", "fold", dhoti=rgb(236, 150, 36), sash=rgb(160, 30, 40), crown_k=0 if calm else 1.0,
                         jata=calm, rudraksha=calm, closed=calm, beard=vc.WHITEHAIR if u > still else None,
                         moustache=vc.WHITEHAIR if u > still else vf.cast.HAIR, hair=vc.WHITEHAIR if u > still else vf.cast.HAIR)
        shot.add(put(sage, (0, 0, 0.3), 0.0, 1.05))
        if u > siddhi - 0.3:
            shot.add(vc.halo(t, (0.0, 1.65, -0.25), 0.62))
        if u > end - 0.3:
            shot.add(vc.sun_disc(t, (0.0, 2.1, -3.0), 1.1 * ease((u - end + 0.3) / 1.0) + 0.05))
        return shot

    def shot_bala(self, t, u, d) -> Shot:
        field, foe = self.mark("bala", 2), self.mark("bala", 3)
        meet = ease((u - foe + 0.5) / 1.0)
        eye = mix(mix((0.2, 1.5, 5.6), (-0.2, 1.9, 7.2), ease((u - field + 0.5) / 1.0)), (0.3, 1.8, 7.6), meet)
        shot = Shot(eye, (0.0, 1.2, -0.2), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.BLOOD
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)), self.kept("broken", self.broken))
        hit = foe + 1.6
        down = ease((u - hit) / 0.8)
        shot.add(*self.warrior(t, -0.75 * meet, 0.65 * meet, (196, 40, 48), (250, 196, 60), size=1.05 - 0.12 * down))
        if u < foe - 0.2:
            shot.add(vc.flag(t, (-1.5, 0, -0.8), 2.2, rgb(150, 24, 36), 0.3), vc.flag(t, (1.5, 0, -0.8), 2.2, rgb(150, 24, 36), 1.9))
        else:
            shot.add(*self.warrior(t, 0.80, -0.65, (232, 170, 40), (46, 76, 160), size=0.82, moustache=None))
            flight = clamp((u - hit + 0.45) / 0.45)
            if 0 < flight < 1:
                a, b = v3(0.55, 1.05, 0.7), v3(-0.60, 1.20, 0.6)
                tip = mix(a, b, flight)
                back = (a - b) / np.linalg.norm(a - b)
                arrow = Soup()
                arrow.add(tube([tip + back * 0.5, tip], 0.018, sides=6), rgb(255, 214, 90), 1)
                shot.add(arrow)
                shot.glows.append((tuple(tip), 0.25, 1.0))
            if u > hit:
                shot.add(vf.burst((-0.6, 1.25, 0.6), u - hit, rgb(255, 232, 140), 70, 1.3, 0.05, 21))
        return shot

    def shot_future(self, t, u, d):
        """the thirty kings of Kali Yuga, each name lit in turn under the narration"""
        first, last = self.mark("future", 1), self.mark("future", 2)
        frame = vf.sunburst(t, (90, 60, 130), (18, 12, 46), (200, 180, 255))
        upto = 0 if u < first - 0.1 else min(29, 1 + int(clamp((u - first) / max(0.5, last - first - 0.3)) * 28))
        if u >= last - 0.1:
            upto = 30
        key = ("future", upto)
        if key not in self.cache:
            def paint(dr):
                dr.rounded_rectangle([54, 300, 938, 1496], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
                vf.stroked(dr, (496, 372), "కలియుగ రాజులు · 29 నుంచి 58", 58, YELLOW, 800)
                dr.line([(110, 428), (882, 428)], fill=GOLD_T, width=4)
                for i in range(upto):
                    x, y = (96, 486 + i * 66) if i < 15 else (520, 486 + (i - 15) * 66)
                    dr.text((x + 58, y), f"{i + 29}.", font=font(34, 800), fill=GOLD_T, anchor="rm")
                    name = NAMES[28 + i]
                    f, _ = vf.fitted(name, 44, 330)
                    lit = i == upto - 1 and upto < 30 or i + 29 == 58
                    dr.text((x + 72, y), name, font=f, fill=YELLOW if lit else WHITE, anchor="lm")

            self.cache[key] = vf.layer(paint)
        self.cache[key].over(frame, 1.0)
        return frame

    def shot_total(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.0, 2.2, 8.6), (0.0, 1.5, 5.6), k), mix((0.0, 1.4, -0.3), (0.0, 1.25, 0.0), k), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.COSMIC
        self.stars_and_cloud(shot, "cloud6")
        shot.add(put(ramayana.rama(t, "bless"), (0, 0, 0.2), 0.0, 1.14), vc.halo(t, (0.0, 1.70, -0.55), 0.82))
        shot.add(cast.petals(u * 0.8))
        return shot

    def held(self, key: str) -> np.ndarray:
        if key not in self.cache:
            made = self.shot_intro(3.0, 3.0, 8.0)
            vp = camera(made.eye, made.target, made.fov)
            self.cache[key] = self.renderer.render([s.arrays() for s in made.soups if s.items], vp, made.eye, made.focus,
                                                   made.reach, made.look)
        return self.cache[key].copy()

    def shot_source(self, t, u, d):
        return self.held("backdrop")

    def shot_end(self, t, u, d) -> Shot:
        shot = self.shot_intro(t, u, d)
        shot.add(vf.burst((0.0, 2.3, -0.4), u - 1.2, rgb(255, 236, 150), 110, 2.2, 0.055, 19))
        return shot

    shot_end_yt = shot_end
    shot_end_meta = shot_end


def pop_safe(x: float) -> float:
    """pop(), never quite nothing: a model of no size cannot be lit"""
    return max(0.03, vf.pop(x))


# ---------------------------------------------------------------- sound
def score(film: Film, seconds: float) -> np.ndarray:
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p, theme, lift = trance.Part, trance.THEME, trance.LIFT
    parts = [
        p(0.0, cut("hook"), bright, pad=1.1, bright=(0.45, 0.65), arp=0.45, step=2, tune=theme, lead=0.4),
        p(cut("hook"), cut("lavakusha"), ("Dm",), pad=1.0, bright=(0.15, 0.6), arp=0.55, kick=0.75, beat="build"),
        p(cut("lavakusha"), cut("war"), bright, pad=1.0, bright=(0.35, 0.6), arp=0.5, bass=0.4, tune=lift, lead=0.3),
        p(cut("war"), cut("atithi"), dark, pad=1.0, bright=(0.2, 0.7), arp=0.55, bass=0.6, kick=0.7, beat="half"),
        p(cut("atithi"), cut("list1"), bright, pad=0.9, bright=(0.45, 0.7), arp=0.5, kick=0.55, beat="half"),
        p(cut("list1"), cut("yogi"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.7, kick=0.75, hats=0.5),
        p(cut("yogi"), cut("agni"), bright, pad=1.1, bright=(0.3, 0.55), tune=theme, lead=0.4, arp=0.3, step=2),
        p(cut("agni"), cut("maru"), minor, pad=1.1, bright=(0.14, 0.3), tune=(("A4", 2), ("F4", 2), ("D4", 8)), keys=0.95),
        p(cut("maru"), cut("list2"), ("Gm", "Dm"), pad=1.2, bright=(0.3, 0.7), arp=0.45, step=2, tune=lift, lead=0.4),
        p(cut("list2"), cut("bala"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.7, kick=0.75, hats=0.5),
        p(cut("bala"), cut("future"), dark, pad=1.0, bright=(0.2, 0.8), arp=0.65, bass=0.6, kick=0.85, beat="build"),
        p(cut("future"), cut("total"), bright, pad=0.9, bright=(0.45, 0.8), arp=0.7, bass=0.6, kick=0.65, beat="half"),
        p(cut("total"), seconds, ("D",), pad=1.3, bright=(0.7, 1.0), arp=0.7, bass=0.7, kick=0.55, beat="half"),
    ]
    hits = [("impact", 0.02, 0.5), ("impact", cut("hook"), 0.6), ("swell", cut("lavakusha"), 1.4), ("crash", cut("return"), 0.5),
            ("impact", film.cues["war"][2], 0.6), ("swell", cut("list1"), 1.4), ("swell", cut("list2"), 1.4),
            ("impact", cut("bala"), 0.6), ("swell", cut("total"), 1.6), ("crash", cut("total"), 0.7)]
    return trance.render(seconds, parts, hits)


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)
    tune = score(film, n / rate)[:n]
    tune = np.pad(tune, ((0, n - len(tune)), (0, 0)))
    tune *= 10 ** (-24.0 / 20) / (float(np.sqrt(np.mean(tune**2))) or 1.0)
    tune *= ducking(tune, voice, rate, under=10.0)[:, None]
    bells = np.zeros(n, np.float32)
    scale = (587.33, 659.25, 739.99, 880.0, 987.77, 1174.66, 1318.5, 1479.98, 1760.0, 1975.5, 2349.3)
    for scene, count in (("list1", 11), ("list2", 7)):
        for i in range(count):
            a = int(max(0.0, film.cues[scene][i] - 0.12) * rate)
            piece = vf.chime(rate, scale[i % len(scale)])[: n - a]
            bells[a: a + len(piece)] += piece * 0.07
    both = voice + bells * 0.8
    track = tune + np.stack([both + 0.10 * room(voice, rate, 41), both + 0.10 * room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--end", choices=("yt", "meta"), required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="")
    ap.add_argument("--shots", default="", help="render only these shot numbers, and stop")
    ap.add_argument("--only", default="", help="render these shot numbers again")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / f"voice_{args.end}.wav"))
    cues = json.loads((args.dir / f"cues_{args.end}.json").read_text(encoding="utf-8"))
    film = Film(voice, rate, cues, args.ss)
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            t = film.cut(name) + float(share) * film.span(name)
            cv2.imwrite(str(args.stills / f"{name}_{share}.jpg"), film.frame(t))
        return 0
    # the two endings share every scene but the last one, so they share those scene files
    work = args.dir / "work"
    work.mkdir(parents=True, exist_ok=True)
    frames = [round(c * FPS) for c in film.cuts[:-1]] + [math.ceil(film.length * FPS)]
    mine = {int(x) for x in args.shots.split(",") if x}
    again = {int(x) for x in args.only.split(",") if x}
    parts = []
    for k, (first, last) in enumerate(itertools.pairwise(frames)):
        name = film.order[k]
        parts.append(work / f"{k:02d}_{name}.mp4")
        if mine and k not in mine:
            continue
        if not parts[-1].exists() or k in again:
            temp = parts[-1].with_name("tmp_" + parts[-1].name)
            encode(film, first, last, temp)
            temp.rename(parts[-1])
            print(f"shot {k} {name}: {last - first} frames", flush=True)
    if mine:
        return 0
    listing = work / f"list_{args.end}.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in parts))
    vf.write_stereo(work / f"sound_{args.end}.wav", *soundtrack(film))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-i", str(work / f"sound_{args.end}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(args.out)], check=True)
    print(f"{args.out}: {film.length:.1f} s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
