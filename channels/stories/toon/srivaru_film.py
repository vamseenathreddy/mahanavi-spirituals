"""Sri Venkateswara Swamy: the stories few people know, as a toon cartoon (owner, 2026-12-25). Temple traditions told
devotionally. A sample: nothing here posts anything.

  python3 -m channels.stories.toon.vamsha_timing --story channels/stories/srivaru.json --raw voice_raw.wav --out DIR
  python3 -m channels.stories.toon.srivaru_film --audio voice_yt.wav --cues cues_yt.json --stills DIR --at hook:0.5
  python3 -m channels.stories.toon.srivaru_film --audio voice_yt.wav --cues cues_yt.json --work DIR --out film.mp4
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

from channels.engine import reels
from channels.stories import narration
from channels.stories.toon import cast, family, homes, trance
from channels.stories.toon import srivaru_cast as sc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Renderer, Soup, ball, bead, tube, camera, place, rgb, rx, ry, rz, v3
from channels.stories.toon.film import FPS, Shot, clamp, ease, encode, mix, put
from channels.stories.toon.krishna_vamsha_film import title
from channels.stories.toon.nanna_film import ducking, room
from channels.stories.toon.shore import DAY, DUSK

STORY = Path(__file__).parents[1] / "srivaru.json"
ORDER = ("hook", "golla", "garden", "boy", "bleed", "today", "potter", "pot", "padi", "annamayya", "pride", "govinda",
         "subscribe")
WHITE, YELLOW = vf.WHITE, vf.YELLOW

SANCTUM = vf.look((24, 8, 20), (150, 70, 34), (80, 30, 24), sun=(0.70, 0.54, 0.34), sky=(0.66, 0.56, 0.62),
                  ground=(0.62, 0.42, 0.30), start=14.0)
DAWN = vf.look((40, 40, 104), (255, 160, 110), (170, 110, 130), sun=(0.56, 0.44, 0.40), sky=(0.60, 0.56, 0.74),
               ground=(0.50, 0.40, 0.40), start=18.0, scale=60.0)


def lamps(t: float, spots) -> Soup:
    s = Soup()
    for i, at in enumerate(spots):
        s.extend(cast.diya(t, i * 1.7).moved(place(at, 0.0, 1.35)))
    return s


class Film(vf.Film):
    def __init__(self, voice: np.ndarray, rate: int, cues: dict, ss: float = 1.5):
        self.voice, self.rate, self.cues = voice, rate, cues
        self.length = len(voice) / rate
        starts = cues["starts"]
        self.order = ORDER[: len(starts)]
        self.cuts = [0.0] + [s - 0.2 for s in starts[1:]] + [self.length]
        self.renderer = Renderer(ss=ss)
        self.words: list = []
        self.cache: dict = {}
        self.texts()

    # ------------------------------------------------ words
    def lines(self, name: str, pieces) -> None:
        """(marked word or None for the start, words, size, colour)"""
        self.chain_of(name, [(0.0 if i is None else self.mark(name, i) - 0.1, words, size, fill) for i, words, size, fill in pieces])

    def texts(self) -> None:
        self.lines("hook", [(None, "శ్రీవారి చిబుకంపై", 96, WHITE), (1, "తెల్లని\nపచ్చకర్పూరం...", 104, YELLOW),
                            (2, "ఒక భక్తుడి\nదెబ్బకు గుర్తు!", 100, WHITE), (3, "మీకు తెలుసా?", 112, YELLOW)])
        self.say("golla", 0.0, None, title("తొలి దర్శనం"))
        self.lines("golla", [(None, "తిరుమలలో\nప్రతి ఉదయం", 92, WHITE), (1, "రాజు కాదు...\nధనవంతుడు కాదు", 90, WHITE),
                             (2, "సన్నిధి గొల్ల!", 112, YELLOW), (3, "యాదవ భక్తుడి\nవంశం!", 104, YELLOW)])
        self.say("garden", 0.0, None, title("అనంతాళ్వాన్ కథ"))
        self.lines("garden", [(None, "రామానుజుల ఆజ్ఞ", 92, WHITE), (1, "స్వామి పూలతోటకు\nచెరువు తవ్వకం", 86, WHITE),
                              (2, "నిండు గర్భిణి భార్య", 90, YELLOW), (3, "మట్టి మోస్తోంది", 96, WHITE)])
        self.say("boy", 0.0, None, title("ఆ బాలుడు ఎవరు?"))
        self.lines("boy", [(None, "ఒక చిన్న బాలుడు\nసాయం చేశాడు", 88, WHITE), (1, "కోపంతో...", 104, WHITE),
                           (2, "గునపం విసిరాడు!", 104, YELLOW), (3, "చిబుకానికి\nతగిలింది!", 104, WHITE)])
        self.lines("bleed", [(None, "గుడిలోకి\nవెళ్ళి చూస్తే...", 92, WHITE), (1, "స్వామి చిబుకం\nనుంచి రక్తం!", 100, WHITE),
                             (2, "ఆ బాలుడు...\nశ్రీనివాసుడే!", 110, YELLOW), (3, "కన్నీళ్ళతో\nకర్పూరం అద్దాడు", 92, WHITE)])
        self.lines("today", [(None, "ఈ రోజుకీ...", 108, YELLOW), (1, "స్వామికి\nఆ కర్పూరం", 100, WHITE),
                             (2, "ఆ గునపం\nఆలయ ద్వారం దగ్గరే!", 86, YELLOW)])
        self.say("potter", 0.0, None, title("పేద కుమ్మరి భీముడు"))
        self.lines("potter", [(None, "భీముడనే\nపేద కుమ్మరి", 96, WHITE), (1, "బంగారం లేదు...", 100, WHITE),
                              (2, "మట్టితోనే పూలు!", 104, YELLOW), (3, "రాజు బంగారు\nపూల పక్కన...", 92, WHITE),
                              (4, "ఆ మట్టిపూలే!", 116, YELLOW)])
        self.lines("pot", [(None, "అందుకే\nఈ రోజుకీ...", 100, WHITE), (1, "బంగారు పాత్రలు\nఎన్ని ఉన్నా", 90, WHITE),
                           (2, "శ్రీవారికి\nపెరుగన్నం", 104, YELLOW), (3, "మట్టి ఓడులోనే!", 112, YELLOW)])
        self.say("padi", 0.0, None, title("కులశేఖర ఆళ్వారు"))
        self.lines("padi", [(None, "ఒక మహారాజు...", 96, WHITE), (1, "స్వామీ...", 112, WHITE),
                            (2, "నీ గుడిలో గడపనై\nపడి ఉన్నా చాలు!", 84, YELLOW), (3, "గర్భాలయం\nముందున్న గడపే...", 88, WHITE),
                            (4, "కులశేఖర పడి!", 116, YELLOW)])
        self.say("annamayya", 0.0, None, title("అన్నమయ్య"))
        self.lines("annamayya", [(None, "స్వామిపై...", 100, WHITE), (1, "32,000\nసంకీర్తనలని ప్రతీతి", 92, YELLOW),
                                 (2, "రాగిరేకులపై\nచెక్కిన పాటలు", 96, WHITE), (3, "గుడిలోనే దాగి\nమళ్ళీ దొరికాయి!", 92, YELLOW)])
        self.lines("pride", [(None, "రాజ్యాలు మారాయి\nయుగాలు గడిచాయి", 86, WHITE), (1, "ఏడుకొండలవాడిపై\nభక్తి చెక్కుచెదరలేదు!", 80, WHITE),
                             (2, "ఇది మన\nవారసత్వం!", 116, YELLOW), (3, "మన గర్వం!", 130, YELLOW)])
        self.lines("govinda", [(None, "కళ్ళు మూసుకుని\nఒక్కసారి పిలవండి...", 84, WHITE), (1, "ఏడుకొండలవాడా!", 108, YELLOW),
                               (2, "వెంకటరమణా!", 112, YELLOW), (3, "గోవిందా...\nగోవిందా!", 140, YELLOW)])
        if "subscribe" in self.order:
            self.say("subscribe", 0.0, None, vf.caption("భక్తి విశేషాల కోసం\nసబ్‌స్క్రైబ్ చేయండి", 92, YELLOW))
        else:
            self.say("govinda", self.span("govinda") - 3.0, None, vf.caption(reels.ASK.replace(" కోసం ", " కోసం\n"), 56, WHITE, 1465))

    # ------------------------------------------------ shared sets
    def sanctum(self, t: float, eye, target, fov=40, *, camphor=1.0, drop=0.0, flowers=True, arch=True, focus=(0, 1.3, 0),
                reach=3.0) -> Shot:
        shot = Shot(eye, target, fov, focus=focus, reach=reach)
        shot.look = SANCTUM
        shot.add(sc.venkateswara(t, camphor=camphor, drop=drop, flowers=flowers))
        if arch:
            shot.add(self.kept("arch", lambda: sc.prabhavali(0.0)))
        shot.add(self.kept("floor", lambda: homes.ground(rgb(120, 70, 50), rgb(96, 52, 40), zs=(-6.0, 6.0), y=-0.04, seed=4)))
        shot.add(lamps(t, [(sx * x, 0.0, z) for sx in (-1, 1) for x, z in ((0.62, 0.55), (0.98, 0.20), (0.40, 0.90))]))
        shot.glows.extend(((sx * 0.98, 0.20, 0.25), 0.30, 0.55 + 0.1 * math.sin(t * 7 + sx)) for sx in (-1, 1))
        return shot

    # ------------------------------------------------ pictures
    def shot_hook(self, t, u, d) -> Shot:
        chin, ask = self.mark("hook", 1), self.mark("hook", 3)
        near = ease(u / max(chin, 1.0))
        back = ease((u - ask + 0.4) / 1.4)
        eye = mix(mix((0.55, 1.75, 2.9), (0.0, 1.66, 1.55), near), (0.0, 1.55, 5.6), back)
        target = mix(mix((0.0, 1.75, 0), (0.0, 1.68, 0.1), near), (0.0, 1.35, 0), back)
        shot = self.sanctum(t, eye, target, 38)
        if u > chin - 0.2:
            shot.glows.append(((0.0, 1.590, 0.19), 0.075 + 0.02 * math.sin(t * 6), 0.55 * (1 - back)))
        return shot

    def shot_golla(self, t, u, d) -> Shot:
        opens = self.mark("golla", 2) - 0.1
        o = ease((u - opens) / 2.4)
        go = ease((u - opens - 0.6) / (d - opens - 0.6))
        shot = Shot(mix((0.9, 1.7, 7.4), (0.0, 1.55, 5.0), ease(u / d * 0.5 + go * 0.5)), mix((0, 1.45, 0), (0, 1.40, -1.0), go), 40,
                    focus=(0, 1.0, 0.3), reach=4.0)
        shot.look = SANCTUM
        shot.add(self.kept("frame", sc.door_frame))
        for side in (-1, 1):
            shot.add(sc.door_leaf(side, o))
        shot.add(self.kept("floor2", lambda: homes.ground(rgb(130, 92, 70), rgb(104, 72, 56), zs=(-6.0, 8.0), y=-0.03, seed=6)))
        if o > 0.02:
            shot.add(put(sc.venkateswara(t), (0, 0, -1.5)))
            shot.add(self.kept("arch_b", lambda: sc.prabhavali(0.0).moved(place((0, 0, -1.5)))))
            shot.glows.append(((0, 1.75, -1.3), 1.1, 0.30 * o))
        came = ease(u / 1.6)
        man = vc.person(t, left="hold" if u < opens else "fold", right="hold" if u < opens else "fold", skin=cast.FAIR, crown_k=0,
                        dhoti=cast.CREAM, sash=rgb(196, 40, 44), step=u * 6 if came < 0.95 else 0.0)
        shot.add(put(man, (-1.9 + 1.05 * came, 0, 1.25), 0.9 * (1 - came) + (math.pi - 0.55) * ease((u - 1.6) / 0.6)))
        shot.add(lamps(t, [(sx * 1.25, 0.0, 0.75) for sx in (-1, 1)]))
        return shot

    def garden_set(self) -> Soup:
        def build():
            s = homes.ground(rgb(176, 132, 84), rgb(130, 150, 76), zs=(-24.0, 8.0), seed=9)
            s.extend(sc.seven_hills(-22.0))
            rng = np.random.default_rng(6)
            for _ in range(150):
                x, z = rng.uniform(-4.5, 4.5), rng.uniform(-5.0, -0.9)
                c = (rgb(236, 70, 90), rgb(252, 190, 30), rgb(250, 250, 245), rgb(150, 80, 190))[rng.integers(4)]
                s.add(bead(v3(x, 0.24 + rng.uniform(0, 0.08), z), 0.055), c)
                s.add(bead(v3(x, 0.10, z), 0.11), rgb(60, 128, 66), cast.FOLIAGE)
            for i in range(22):  # earth thrown up around the pit
                a = i * math.tau / 22
                s.add(bead(v3(-0.80 + 0.62 * math.cos(a), 0.0, 0.55 + 0.45 * math.sin(a)), 0.11 + 0.03 * (i % 3)), rgb(140, 92, 58))
            s.extend(homes.ground(rgb(84, 58, 44), rgb(70, 46, 34), xs=(-1.28, -0.32), zs=(0.22, 0.88), y=0.006, seed=2, n=12))
            s.extend(homes.palm(-3.4, -4.0, 3.0, 0.2, 5))
            s.extend(homes.palm(3.6, -5.0, 3.6, -0.25, 7))
            return s

        return self.kept("garden", build)

    def alwar(self, t, **kw) -> Soup:
        return vc.person(t, skin=cast.FAIR, crown_k=0, dhoti=cast.CREAM, sash=rgb(236, 118, 30), beard=vc.GREYHAIR,
                         moustache=vc.GREYHAIR, hair=vc.GREYHAIR, **kw)

    def wife(self, t, walk: float, carry: bool = True, sad: float = 0.0) -> Soup:
        s = family.woman(t, outfit="married", colours=(rgb(190, 40, 90), rgb(240, 190, 40)), walk=walk, smile=0.6 - sad,
                         sad=sad, left_at=(-0.20, 1.66, 0.05) if carry else None, right_at=(0.20, 1.66, 0.05) if carry else None)
        from channels.stories.toon.engine import ball

        s.add(ball((0, 0.84, 0.115), (0.135, 0.150, 0.125)), rgb(190, 40, 90), cast.CLOTH)
        if carry:
            s.extend(sc.basket((0, 1.66, 0.0), 1.0))
        return s

    def digging(self, shot, t, at=(-1.05, 0, -0.15)) -> None:
        swing = math.sin(t * 5.0)
        man = self.alwar(t, left=((0.26, 0.80, 0.18), (0.08, 0.80 + 0.12 * swing, 0.34)),
                         right=((0.26, 0.86, 0.18), (0.08, 0.98 + 0.12 * swing, 0.30)))
        man.extend(sc.crowbar((0.0, 1.20 + 0.12 * swing, 0.24), (0.0, 0.18 + 0.20 * max(0.0, swing), 0.60)))
        shot.add(put(man, at, 0.55))

    def shot_garden(self, t, u, d) -> Shot:
        k = ease(u / d)
        near = ease((u - self.mark("garden", 2) + 0.5) / 1.2)
        shot = Shot(mix(mix((-0.8, 2.1, 7.4), (0.1, 1.8, 6.4), k), (0.1, 1.65, 5.9), near),
                    mix((-0.1, 0.95, 0.0), (-0.1, 1.05, 0.4), near), 40, focus=(0, 0.6, 0.2), reach=4.5)
        shot.look = {**DAY}
        shot.add(self.garden_set())
        self.digging(shot, t)
        go = ease(u / (d * 0.95))
        shot.add(put(self.wife(t, t * 5.0), (-0.25 + 0.95 * go, 0, 0.75), 0.55))
        return shot

    def shot_boy(self, t, u, d) -> Shot:
        angry, throw, hit = self.mark("boy", 1), self.mark("boy", 2), self.mark("boy", 3)
        k = ease(u / d)
        close = ease((u - hit) / 0.5)
        shot = Shot(mix(mix((0.5, 1.7, 6.4), (0.2, 1.6, 5.8), k), (0.70, 1.20, 3.4), close), mix((0.05, 0.95, 0.3), (0.62, 0.92, 0.7), close),
                    40, focus=(0, 0.6, 0.3), reach=4.0)
        shot.look = {**DAY} if u < angry else {**DUSK}
        shot.add(self.garden_set())
        came = ease(u / 1.3)
        boy_at = (1.85 - 1.05 * came, 0, 0.75)
        flinch = ease((u - hit) / 0.25)
        boy = vc.person(t, left="raise" if u < hit else "chest", right="raise" if u < hit else "down", skin=cast.FAIR, crown_k=0,
                        moustache=None, dhoti=rgb(252, 196, 36), sash=rgb(30, 110, 180), step=u * 7 if came < 0.95 else 0.0,
                        nod=-0.25 * flinch)
        if came > 0.9 and u < hit:
            boy.extend(sc.basket((0, 1.70, 0.0), 0.95))
        shot.add(put(boy, boy_at, -0.5, 0.64))
        shot.add(put(self.wife(t, 0.0, carry=came < 0.9, sad=0.5 * ease((u - throw) / 0.4)), (-0.35, 0, -1.3), 0.25))
        if u < angry:
            self.digging(shot, t, (-1.45, 0, -0.4))
        else:
            up = ease((u - angry) / max(throw - angry, 0.3))
            thrown = u >= throw - 0.05
            man = self.alwar(t, angry=True, left="down" if thrown else "point", right="point" if thrown else "raise", open_mouth=0.6)
            if not thrown:
                man.extend(sc.crowbar((0.30, 1.20 + 0.3 * up, -0.35), (0.42, 1.55 + 0.1 * up, 0.45)))
            shot.add(put(man, (-0.82, 0, 0.45), 1.15))
            if thrown:
                g = clamp((u - throw + 0.05) / max(hit - throw + 0.05, 0.25))
                chin = v3(boy_at[0], 0.82, 0.85)
                if g >= 1.0:  # it falls at his feet
                    f = ease((u - hit) / 0.35)
                    a, b = mix(chin + v3(-0.6, 0.0, 0), v3(0.55, 0.05, 1.15), f), mix(chin + v3(-0.02, 0, 0), v3(1.15, 0.05, 1.05), f)
                else:
                    head = mix(v3(-0.55, 1.55, 0.60), chin, g) + v3(0, 0.45 * math.sin(math.pi * g), 0)
                    a, b = head - v3(0.62, -0.10, 0), head
                shot.add(sc.crowbar(a, b))
        if 0 <= u - hit < 0.7:
            shot.add(vf.burst((boy_at[0], 0.85, 0.9), u - hit, rgb(255, 245, 200), 40, 0.7, 0.030, 11))
        return shot

    def shot_bleed(self, t, u, d) -> Shot:
        blood, lord, camphor = self.mark("bleed", 1), self.mark("bleed", 2), self.mark("bleed", 3)
        near = ease((u - blood + 0.7) / 0.9)
        wide = ease((u - lord + 0.1) / 1.0)
        again = ease((u - camphor + 0.3) / 0.9)
        eye = mix(mix(mix((0.9, 1.6, 5.8), (0.02, 1.62, 1.45), near), (0.0, 1.55, 4.6), wide), (0.35, 1.72, 2.6), again)
        target = mix(mix(mix((0.0, 1.35, 0), (0.0, 1.66, 0.1), near), (0.0, 1.45, 0), wide), (0.0, 1.55, 0.1), again)
        dab = ease((u - camphor - 0.25) / 0.6)
        shot = self.sanctum(t, eye, target, 38, camphor=dab, drop=ease((u - blood + 0.2) / 0.8) * (1 - dab))
        if u > lord:
            shot.add(put(self.kept("halo_l", lambda: vc.halo(0.0, (0, 0, 0), 0.55)), (0, 1.90, -0.25)))
            if u - lord < 1.4:
                shot.add(vf.burst((0.0, 1.8, 0.3), u - lord, rgb(255, 232, 140), 70, 1.5, 0.035, 17))
        if u > camphor - 0.2:
            man = self.alwar(t, left="fold", right="raise" if u < camphor + 1.2 else "fold", closed=True, nod=0.18)
            shot.add(put(man, (-0.62, -0.20, 0.72), math.pi - 0.75, 0.92))
            shot.glows.append(((0.0, 1.590, 0.19), 0.085, 0.7 * dab))
        return shot

    def shot_today(self, t, u, d) -> Shot:
        bar = self.mark("today", 2) - 0.25
        if u < bar:
            k = ease(u / bar)
            shot = self.sanctum(t, mix((-0.45, 1.75, 2.5), (0.0, 1.62, 1.7), k), mix((0, 1.68, 0), (0, 1.66, 0.1), k), 38)
            shot.glows.append(((0.0, 1.590, 0.19), 0.085 + 0.015 * math.sin(t * 5), 0.65))
            return shot
        k = ease((u - bar) / (d - bar))
        shot = Shot(mix((0.5, 1.45, 4.8), (0.0, 1.55, 3.9), k), (0.0, 1.55, 0.0), 40, focus=(0, 1.4, 0), reach=3.0)
        shot.look = SANCTUM
        shot.add(self.kept("wall", lambda: _wall()))
        shot.add(sc.crowbar((-0.85, 1.55, 0.14), (0.80, 1.98, 0.14)))
        for x, y in ((-0.45, 1.65), (0.40, 1.87)):
            shot.add(vc.moved(vc.halo(t, (0, 0, 0), 0.055, 6), (x, y, 0.16)))
        shot.add(self.kept("toran", lambda: _toran()))
        shot.add(lamps(t, [(sx * 0.52, 0.98, 0.45) for sx in (-1, 1)]))
        shot.add(put(self.potter_man(t, left="fold", right="fold", closed=True, nod=0.12), (-0.28, -0.35, 0.75), math.pi - 0.35, 0.95))
        shot.glows.append(((0.05, 1.77, 0.3), 0.75, 0.22 + 0.05 * math.sin(t * 4)))
        return shot

    def potter_man(self, t, **kw) -> Soup:
        return vc.person(t, skin=rgb(198, 142, 106), crown_k=0, dhoti=rgb(230, 214, 180), sash=rgb(150, 70, 40), **kw)

    def shot_potter(self, t, u, d) -> Shot:
        clay, king, those = self.mark("potter", 2), self.mark("potter", 3), self.mark("potter", 4)
        if u < king - 0.2:
            k = ease(u / king)
            close = ease((u - clay + 0.4) / 0.8)
            shot = Shot(mix(mix((-1.0, 1.7, 5.2), (-0.3, 1.5, 4.6), k), (0.2, 1.55, 3.6), close), mix((0, 0.85, 0.3), (0.05, 0.70, 0.6), close),
                        40, focus=(0, 0.5, 0.3), reach=3.5)
            shot.look = vf.GOLDEN
            shot.add(self.ground("potter", (188, 140, 96), (164, 116, 80)))
            shot.add(self.kept("hut", lambda: homes.house().moved(place((-1.9, 0, -4.2), 0.35, 0.8))))
            man = self.potter_man(t, left=((0.30, 0.82, 0.20), (0.14, 0.72 + 0.03 * math.sin(t * 5), 0.42)),
                                  right=((0.30, 0.82, 0.20), (0.14, 0.72 - 0.03 * math.sin(t * 5), 0.42)), nod=0.22)
            shot.add(put(man, (0.0, -0.20, 0.0)))
            shot.add(sc.wheel((0.0, 0.26, 0.62), t * 7))
            shot.add(sc.pot((0.0, 0.34, 0.62), 0.95, t * 9, 0.7 + 0.3 * ease(u / clay)))
            for i, (x, z) in enumerate(((-0.78, 0.75), (-1.05, 0.35), (0.82, 0.45), (1.02, 0.85))):
                shot.add(sc.pot((x, 0.0, z), 0.85 + 0.1 * (i % 2)))
            n = int(clamp((u - clay) / 1.6) * 7 + 0.99) if u > clay else 0
            for i in range(n):
                shot.add(sc.clay_flower((-0.55 + i * 0.185, 0.04, 1.25 + 0.06 * (i % 2)), 1.25))
            return shot
        k = ease((u - king) / (d - king))
        close = ease((u - those + 0.4) / 0.7)
        shot = self.sanctum(t, mix(mix((0.7, 2.0, 6.4), (0.3, 1.8, 5.6), k), (0.0, 0.95, 2.1), close),
                            mix((-0.1, 1.15, 0.2), (0.0, 0.17, 0.55), close), 40, focus=(0, 0.6, 0.3))
        rng = np.random.default_rng(8)
        for i in range(34):  # the king's golden flowers
            x, z = rng.uniform(-0.75, 0.75), rng.uniform(0.42, 0.85)
            if abs(x) > 0.27:
                shot.add(sc.clay_flower((x, 0.02, z), 0.95, sc.BRIGHT))
        show = ease((u - those + 0.3) / 0.4)
        for i, (x, z) in enumerate(((-0.17, 0.62), (0.13, 0.55), (0.0, 0.78), (-0.02, 0.47), (0.2, 0.75))):
            if show > 0.05:
                shot.add(sc.clay_flower((x, 0.04, z), 1.25 * show))
        if show > 0:
            shot.glows.append(((0.0, 0.10, 0.65), 0.34, 0.45 * show))
        raja = vc.person(t, left="fold", right="fold", nod=0.12 + 0.2 * close, dhoti=rgb(196, 40, 60))
        shot.add(put(raja, (-0.62 - 0.8 * close, 0, 1.15), math.pi - 0.75, 0.9))
        return shot

    def shot_pot(self, t, u, d) -> Shot:
        gold, food, mud = self.mark("pot", 1), self.mark("pot", 2), self.mark("pot", 3)
        k = ease((u - food + 0.6) / 1.0)
        push = ease((u - mud + 0.2) / 1.2)
        eye = mix(mix((-0.7, 1.7, 5.0), (0.0, 1.35, 3.9), k), (0.0, 1.25, 3.0), push)
        shot = self.sanctum(t, eye, mix((0.0, 1.05, 0.2), (0.0, 0.72, 0.7), k), 40, focus=(0, 0.7, 0.5))
        for sx in (-1, 1):  # the golden vessels, to one side
            if u > gold - 0.3:
                shot.add(_gold_pot((sx * 0.72, 0.0, 0.95)))
        rise = ease((u - food + 0.5) / 0.7)
        if rise > 0.02:
            shot.add(sc.odu((0.0, 0.30 * rise - 0.02, 1.05), 1.05 * rise))
            shot.add(vc.moved(vc.lotus((0, 0, 0), 0.62), (0.0, 0.0, 1.05)))
            shot.glows.append(((0.0, 0.50, 1.15), 0.48, 0.30 * rise))
        return shot

    def shot_padi(self, t, u, d) -> Shot:
        lord, step, inner, name = (self.mark("padi", i) for i in (1, 2, 3, 4))
        if u < inner - 0.25:
            k = ease(u / inner)
            bow = ease((u - step + 0.3) / 1.0)
            shot = Shot(mix((-0.9, 1.8, 5.8), (0.15, 1.5, 5.0), k), (0.0, 0.95 - 0.15 * bow, 0.2), 40, focus=(0, 0.6, 0.3), reach=3.5)
            shot.look = SANCTUM
            shot.add(self.kept("frame", sc.door_frame).moved(place((0, 0, -1.3))))
            shot.add(put(sc.venkateswara(t), (0, 0, -2.6)))
            shot.add(self.kept("floor2", lambda: homes.ground(rgb(130, 92, 70), rgb(104, 72, 56), zs=(-6.0, 8.0), y=-0.03, seed=6)))
            off = ease((u - lord + 0.2) / 0.9)
            man = vc.person(t, left="fold", right="fold", closed=u > lord, crown_k=0 if off > 0.3 else 1.0, dhoti=rgb(196, 40, 60),
                            sash=cast.YELLOW, nod=0.3 * bow)
            shot.add(man.moved(cast.about((0, 0.1, 0), rx(0.55 * bow))).moved(place((0, -0.30 * bow, 0.75), math.pi)))
            if off > 0.3:
                shot.add(vc.moved(_crown_on_floor(), (-0.62 * ease((off - 0.3) / 0.7), 0.02, 1.25)))
            return shot
        k = ease((u - inner) / (d - inner))
        low = ease((u - name + 0.5) / 0.9)
        shot = self.sanctum(t, mix(mix((0.0, 2.1, 6.2), (0.0, 1.6, 5.4), k), (0.0, 1.05, 4.2), low), mix((0.0, 1.1, 0.2), (0.0, 0.62, 0.8), low),
                            40, focus=(0, 0.7, 0.6))
        shot.add(self.kept("step", _threshold))
        shot.glows.append(((0.0, 0.22, 1.62), 0.55, 0.35 * low * (1 + 0.2 * math.sin(t * 5))))
        return shot

    def shot_annamayya(self, t, u, d) -> Shot:
        plates, hidden = self.mark("annamayya", 2), self.mark("annamayya", 3)
        k = ease(u / d)
        close = ease((u - plates + 0.4) / 0.8)
        back = ease((u - hidden + 0.3) / 1.0)
        eye = mix(mix(mix((0.9, 1.7, 5.4), (0.2, 1.6, 4.9), k), (0.55, 1.55, 3.4), close), (0.1, 1.75, 5.6), back)
        target = mix(mix((0.1, 1.05, 0.2), (0.6, 0.55, 0.9), close), (0.0, 1.05, 0.0), back)
        shot = Shot(eye, target, 40, focus=(0, 0.6, 0.3), reach=4.0)
        shot.look = vf.COSMIC
        shot.add(self.kept("stars", lambda: vc.stars(2, 380, -9.0, 9.0, -3.0, 13.0)))
        shot.add(put(sc.venkateswara(t), (-0.25, 0.25, -1.9)))
        shot.add(self.kept("halo_a", lambda: vc.halo(0.0, (-0.25, 1.85, -2.25), 1.25)))
        shot.add(self.kept("cloud_a", lambda: vc.clouds_under(0.0, 0.0, 14, 26, -0.6, 2.6)))
        sway = 0.06 * math.sin(t * 2.2)
        singer = vc.person(t, skin=cast.FAIR, crown_k=0, dhoti=cast.CREAM, sash=rgb(236, 118, 30), beard=vc.WHITEHAIR,
                           moustache=vc.WHITEHAIR, hair=vc.WHITEHAIR, left="hold", right="raise" if math.sin(t * 1.7) > 0.3 else "chest",
                           closed=True, open_mouth=max(0.0, math.sin(t * 9)) * 0.8, nod=-0.08 + sway, garland=True)
        singer.extend(sc.tambura((-0.30, 0.78, 0.30)))
        shot.add(put(singer, (-0.72, 0, 0.55), 0.35))
        for i in range(30):  # the songs rising
            life = (t * 0.16 + i / 30) % 1.0
            p = v3(-0.55 + 0.55 * math.sin(i * 2.3 + life * 4) * life, 1.3 + 1.9 * life, 0.5 - 1.6 * life)
            shot.add(_spark(p, 0.028 * (1 - life)))
        if u > plates - 0.5:
            rise = ease((u - plates + 0.5) / 0.7)
            shot.add(vc.moved(self.kept("plates", lambda: sc.plates((0, 0, 0))), (0.72, 0.10 + 0.22 * rise, 1.0), -0.25, rise))
            shot.glows.append(((0.72, 0.75, 1.0), 0.45, 0.45 * rise))
        return shot

    def hill_town(self) -> Soup:
        def build():
            s = homes.ground(rgb(196, 150, 104), rgb(150, 140, 92), zs=(-30.0, 8.0), seed=12)
            s.extend(sc.seven_hills(-19.0))
            s.extend(sc.gopuram(0.0, -5.5, 1.0))
            for sx in (-1, 1):
                s.extend(vc.tower(sx * 3.4, -7.0, 1.5, 0.9, roof=(250, 190, 50)))
            return s

        return self.kept("hill_town", build)

    def shot_pride(self, t, u, d) -> Shot:
        ours = self.mark("pride", 2)
        k = ease(u / d)
        up = ease((u - ours + 0.5) / 1.6)
        shot = Shot(mix(mix((2.4, 3.2, 12.0), (0.3, 2.3, 9.6), k), (0.0, 1.9, 8.2), up), mix((0.0, 1.9, -5.0), (0.0, 2.3, -5.0), up), 42,
                    focus=(0, 1.0, -2.0), reach=8.0)
        shot.look = DAWN
        shot.add(self.hill_town())
        shot.add(vc.moved(vc.sun_disc(t), (0.0, 3.1, -26.0), 0, 4.2))
        for i, (x, z) in enumerate(((-2.0, -1.2), (2.0, -1.2), (-3.0, -3.0), (3.0, -3.0))):
            shot.add(vc.flag(t, (x, 0, z), 2.0, phase=i))
        for row in range(4):
            for i in range(11):
                x = (i - 5) * 0.52 + 0.13 * (row % 2)
                if abs(x) < 0.3:
                    continue
                shirt = (rgb(236, 118, 30), rgb(250, 242, 218), rgb(196, 40, 60), rgb(40, 120, 90), rgb(252, 196, 36))[(i + row * 2) % 5]
                shot.add(homes.person_far((x, 0.0, -0.4 - row * 0.85), shirt, cast.FAIR, cast.HAIR, t + i * 0.3 + row,
                                          clap=ease((u - ours) / 0.5), seated=False))
        if u > ours:
            shot.add(cast.petals(u - ours, centre=(0, 0, 1.0)))
        return shot

    def shot_govinda(self, t, u, d) -> Shot:
        first, last = self.mark("govinda", 1), self.mark("govinda", 3)
        back = ease((u - first + 0.6) / 2.0)
        push = ease((u - last) / max(d - last, 1.0))
        eye = mix(mix((0.0, 1.72, 2.2), (0.0, 1.55, 6.3), back), (0.0, 1.62, 5.4), push)
        shot = self.sanctum(t, eye, mix((0.0, 1.70, 0), (0.0, 1.45, 0), back), 40)
        shot.add(put(self.kept("halo_g", lambda: vc.halo(0.0, (0, 0, 0), 1.45, 54)), (0, 1.55, -0.55)))
        if u > first - 0.2:
            shot.add(cast.petals(u - first + 0.6, centre=(0, 0, 0.7)))
        # the harati going round
        a = t * 3.1
        h = v3(0.34 * math.cos(a), 1.00 + 0.30 * math.sin(a), 0.95)
        if u > first:
            shot.add(cast.diya(t, 0.4).moved(place(h, 0.0, 1.7)))
            shot.glows.append((h + v3(0, 0.12, 0), 0.26, 0.75))
        return shot

    def shot_subscribe(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = self.sanctum(t, mix((0.0, 1.55, 6.2), (0.0, 1.55, 5.7), k), (0.0, 1.15, 0), 40)
        shot.add(cast.petals(u, centre=(0, 0, 0.7)))
        return shot


def _toran() -> Soup:
    """gold posts, a lintel and a mango-leaf string around the crowbar."""
    s = Soup()
    gold, leaf = rgb(236, 180, 40), rgb(60, 140, 60)
    for sx in (-1, 1):
        s.add(tube([v3(sx * 0.66, 0.3, 0.14), v3(sx * 0.66, 2.55, 0.14)], [0.05, 0.05], sides=12), gold)
    s.add(tube([v3(-0.72, 2.55, 0.14), v3(0.72, 2.55, 0.14)], [0.055, 0.055], sides=12), gold)
    for i in range(17):
        x = -0.62 + i * 0.0775
        y = 2.46 - 0.07 * math.sin((i % 4 + 0.5) / 4 * math.pi)
        s.add(ball((x, y, 0.17), (0.028, 0.065, 0.012)), leaf, cast.FOLIAGE)
        s.add(bead(v3(x, y + 0.075, 0.18), 0.026), rgb(252, 170, 30))
    return s


def _wall() -> Soup:
    from channels.stories.toon.engine import box

    s = Soup()
    s.add(box((0, 1.6, -0.1), (5.0, 3.6, 0.2)), rgb(150, 118, 94))
    for row in range(9):
        s.add(box((0, 0.2 + row * 0.40, 0.012), (5.0, 0.018, 0.01)), rgb(110, 82, 66), cast.FLAT)
        for i in range(9):
            s.add(box((-2.2 + i * 0.55 + 0.27 * (row % 2), 0.40 + row * 0.40, 0.012), (0.016, 0.40, 0.01)), rgb(110, 82, 66), cast.FLAT)
    s.add(box((0, 2.55, 0.05), (2.5, 0.12, 0.1)), cast.GOLD)
    s.add(box((0, 1.10, 0.05), (2.5, 0.08, 0.1)), cast.GOLD)
    return s


def _gold_pot(at) -> Soup:
    from channels.stories.toon.engine import lathe

    s = Soup()
    s.add(lathe([(0.0, 0.0), (0.11, 0.0), (0.19, 0.09), (0.19, 0.18), (0.11, 0.27), (0.085, 0.30), (0.13, 0.35)], at, sides=28,
                smooth=True), cast.GOLD)
    s.add(lathe([(0.0, 0.30), (0.10, 0.33), (0.05, 0.42), (0.0, 0.46)], at, sides=20), sc.BRIGHT)
    return s


def _crown_on_floor() -> Soup:
    s = Soup()
    cast.crown(s, (0.0, 0.0, 0.0), 1.05)
    return s


def _threshold() -> Soup:
    from channels.stories.toon.engine import box

    s = Soup()
    s.add(box((0, 0.06, 1.55), (2.3, 0.16, 0.36)), cast.GOLD)
    s.add(box((0, 0.15, 1.55), (2.2, 0.035, 0.30)), sc.BRIGHT)
    for i in range(15):
        x = -0.98 + i * 0.14
        s.add(bead(v3(x, 0.075, 1.745), 0.035), sc.BRIGHT if i % 2 else cast.RED)
    for sx in (-1, 1):
        s.add(box((sx * 1.28, 1.2, 1.5), (0.22, 2.4, 0.26)), rgb(214, 150, 44))
    return s


def _spark(p, r: float) -> Soup:
    s = Soup()
    if r > 0.004:
        s.add(bead(p, r), rgb(255, 222, 120), cast.FLAT)
    return s


# ---------------------------------------------------------------- sound
def score(film: Film, seconds: float) -> np.ndarray:
    """a slow trance-like devotional bed that follows the story"""

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    def at(name: str, i: int) -> float:
        return film.cues[name][i]

    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    part, theme, lift = trance.Part, trance.THEME, trance.LIFT
    parts = [
        part(0.0, cut("golla"), ("Dm",), pad=1.0, bright=(0.14, 0.4), arp=0.35, step=2),
        part(cut("golla"), cut("garden"), bright, pad=1.1, bright=(0.3, 0.6), arp=0.4, step=2, tune=theme, lead=0.35),
        part(cut("garden"), at("boy", 1), minor, pad=0.9, bright=(0.3, 0.5), arp=0.5, step=2, bass=0.4),
        part(at("boy", 1), cut("bleed"), ("Gm", "A"), pad=0.9, bright=(0.3, 0.9), arp=0.65, kick=0.7, beat="build"),
        part(cut("bleed"), at("bleed", 2), ("Dm",), pad=1.2, bright=(0.12, 0.3)),
        part(at("bleed", 2), cut("potter"), bright, pad=1.3, bright=(0.45, 0.8), tune=lift, lead=0.45, kick=0.45, beat="half"),
        part(cut("potter"), at("potter", 4), dark, pad=0.9, bright=(0.2, 0.5), arp=0.45, step=2, bass=0.4),
        part(at("potter", 4), cut("padi"), bright, pad=1.2, bright=(0.4, 0.7), arp=0.45, step=2, tune=theme, lead=0.4),
        part(cut("padi"), cut("pride"), minor, pad=1.1, bright=(0.3, 0.65), arp=0.45, step=2, bass=0.45, tune=theme, lead=0.3),
        part(cut("pride"), cut("govinda"), bright, pad=1.1, bright=(0.45, 0.9), arp=0.6, bass=0.6, kick=0.7, tune=lift, lead=0.5),
        part(cut("govinda"), seconds, bright, pad=1.4, bright=(0.6, 0.8), arp=0.45, step=2, bass=0.5, kick=0.6, beat="half",
             tune=lift, lead=0.4),
    ]
    hits = [("riser", at("boy", 2), 2.0), ("impact", at("boy", 3), 1.0), ("swell", at("bleed", 2), 2.0), ("crash", at("pride", 2), 1.0),
            ("crash", at("govinda", 1), 1.0)]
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
    for scene, i, pitch, gain in (("hook", 1, 880.0, 0.08), ("golla", 2, 587.33, 0.14), ("today", 0, 659.25, 0.10),
                                  ("potter", 4, 1174.66, 0.08), ("padi", 4, 880.0, 0.10), ("govinda", 1, 587.33, 0.14),
                                  ("govinda", 2, 659.25, 0.14), ("govinda", 3, 880.0, 0.14)):
        a = int(max(0.0, film.cues[scene][i] - 0.1) * rate)
        piece = vf.chime(rate, pitch)[: n - a]
        bells[a: a + len(piece)] += piece * gain
    both = voice + bells
    track = tune + np.stack([both + 0.11 * room(voice, rate, 41), both + 0.11 * room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", type=Path, required=True)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--work", type=Path, help="folder that keeps one file per shot")
    ap.add_argument("--only", default="", help="comma list of shot numbers to render again")
    ap.add_argument("--shots", default="", help="render only these shot files into --work, and stop")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--at", default="", help="comma list of name:share for --stills")
    ap.add_argument("--ss", type=float, default=1.5)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.audio))
    cues = json.loads(args.cues.read_text(encoding="utf-8"))
    cues["starts"] = cues["starts"] if args.audio.stem.endswith("_yt") else cues["starts"][: len(ORDER) - 1]
    film = Film(voice, rate, cues, args.ss)
    if args.stills:
        args.stills.mkdir(parents=True, exist_ok=True)
        for item in filter(None, args.at.split(",")):
            name, _, share = item.partition(":")
            cv2.imwrite(str(args.stills / f"{name}_{share}.jpg"), film.frame(film.cut(name) + float(share) * film.span(name)))
        return 0
    work = args.work or Path(tempfile.mkdtemp(prefix="srivaru_"))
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
