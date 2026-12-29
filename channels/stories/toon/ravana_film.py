"""Ravana's family, Brahma to Indrajit, as a toon cartoon (owner, 2026-12-29), built on the film of the line after
Rama. Source: Valmiki Ramayana, Uttara Kanda. Posts nothing.

  python3 -m channels.stories.toon.ravana_film --timing --takes out/ravana --out out/ravana
  python3 -m channels.stories.toon.ravana_film --dir out/ravana --end yt --out out/ravana/youtube.mp4
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, family, trance
from channels.stories.toon import harischandra_timing as timing
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import rgb
from channels.stories.toon.film import Shot, ease, mix, put
from channels.stories.toon.shore import DAY, DUSK

STORY = Path(__file__).parents[1] / "ravana_vamsha.json"
af.ROLLS = ()
W, WHITE, YELLOW, GOLD_T = vf.W, vf.WHITE, vf.YELLOW, vf.GOLD_T
PINK = (255, 190, 210, 255)
GOLD, RED, DARK = rgb(250, 196, 60), rgb(196, 40, 48), rgb(34, 22, 20)


def woman(t, saree, blouse, **kw):
    return family.woman(t, "chest", "chest", outfit="married", colours=(rgb(*saree), rgb(*blouse)), **kw)


def rakshasa(t, left="down", right="down", skin=(150, 112, 104), dhoti=(96, 30, 40), **kw):
    kw.setdefault("moustache", DARK)
    return vc.person(t, left, right, skin=rgb(*skin), dhoti=rgb(*dhoti), sash=GOLD, **kw)


def card(rows):
    """the family tree as a card: (words, y, size, colour)"""
    def paint(d):
        d.rounded_rectangle([54, 460, 938, 1330], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
        for text, y, size, colour in rows:
            vf.stroked(d, (496, y), text, size, colour, 830)

    return vf.layer(paint)


TREE = (("బ్రహ్మదేవుడు", 525, 60, YELLOW), ("↓ పులస్త్యుడు", 605, 54, WHITE), ("↓ విశ్రవసుడు", 685, 54, WHITE),
        ("దేవవర్ణినితో: కుబేరుడు", 780, 50, GOLD_T), ("కైకసితో:", 850, 46, PINK),
        ("రావణుడు · కుంభకర్ణుడు", 925, 58, YELLOW), ("శూర్పణఖ · విభీషణుడు", 1000, 58, YELLOW),
        ("రావణుడి కుమారులు: ఇంద్రజిత్తు,", 1100, 44, WHITE), ("అతికాయుడు, అక్షయకుమారుడు మొదలైన", 1165, 44, WHITE),
        ("కుంభకర్ణుడి కుమారులు: కుంభ, నికుంభ", 1260, 44, GOLD_T))


class Film(af.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        part("hook", "రావణ వంశం", [("బ్రహ్మదేవుడి\nముని మనవడు!", 112, YELLOW), ("రాక్షసుడు\nఎలా అయ్యాడు?", 108, WHITE),
                                   ("కుబేరుడు\nఏమవుతాడు?", 112, PINK), ("చివరి వరకు\nచూడండి!", 112, YELLOW)])
        part("pulastya", "బ్రహ్మ నుంచి", [("మానస పుత్రుడు", 100, WHITE), ("పులస్త్య మహర్షి", 100, YELLOW), ("ఆయన కుమారుడు\nవిశ్రవసుడు", 100, YELLOW)])
        part("kubera", "కుబేరుడు", [("విశ్రవసుడు +\nదేవవర్ణిని", 100, WHITE), ("వారి కుమారుడే\nకుబేరుడు!", 112, YELLOW),
                                  ("బంగారు లంక\nఏలాడు", 108, WHITE), ("పుష్పక విమానం\nఆయనదే!", 100, YELLOW)])
        part("sumali", "సుమాలి పథకం", [("రాక్షస రాజు\nసుమాలి", 108, WHITE), ("కుబేరుడి\nవైభవం చూశాడు", 96, WHITE),
                                       ("కుమార్తె\nకైకసి", 120, PINK), ("విశ్రవసుడి\nదగ్గరికి!", 108, YELLOW)])
        part("sandhya", "సంధ్యా సమయం", [("భయంకరమైన\nసంధ్యా వేళ", 108, WHITE), ("పిల్లలు\nక్రూరులు!", 120, YELLOW),
                                        ("కైకసి\nవేడుకుంది", 108, PINK), ("చివరివాడు\nధర్మాత్ముడు", 108, YELLOW)])
        part("children", "నలుగురు సంతానం", [("రావణుడు", 130, YELLOW), ("కుంభకర్ణుడు", 130, WHITE), ("శూర్పణఖ", 130, PINK),
                                           ("విభీషణుడు", 130, YELLOW)])
        part("tapas", "ఘోర తపస్సు", [("రావణుడి\nతపస్సు", 120, WHITE), ("బ్రహ్మ వరం!", 130, YELLOW),
                                    ("దేవ దానవులతో\nమరణం లేదు", 100, WHITE), ("మనుషులను\nలెక్కచేయలేదు!", 100, YELLOW)])
        part("lanka", "లంకాధిపతి", [("అన్ననే\nతరిమాడు!", 120, WHITE), ("లంక\nలాక్కున్నాడు", 112, YELLOW),
                                   ("పుష్పక విమానం\nకూడా!", 100, WHITE)])
        part("name", "ఆ పేరు ఎలా?", [("కైలాసాన్నే\nఎత్తబోయాడు!", 108, WHITE), ("శివుడు\nబొటనవేలు!", 116, YELLOW),
                                     ("గట్టిగా\nఅరిచాడు!", 120, WHITE), ("అందుకే పేరు\nరావణుడు", 108, YELLOW)])
        part("sons", "రావణుడి కుటుంబం", [("భార్య\nమండోదరి", 120, PINK), ("పెద్ద కుమారుడు\nమేఘనాదుడు", 96, WHITE),
                                         ("ఇంద్రజిత్తు!", 140, YELLOW), ("అతికాయుడు,\nఅక్షయకుమారుడు...", 84, WHITE)])
        part("others", "తమ్ముళ్లు, చెల్లి", [("కుంభకర్ణుడు:\nకుంభ, నికుంభ", 92, WHITE), ("విభీషణుడి\nభార్య సరమ", 100, YELLOW),
                                            ("శూర్పణఖ భర్త\nవిద్యుజ్జిహ్వుడు", 92, PINK)])
        part("fall", "లంక పతనం", [("సీతాపహరణం!", 120, WHITE), ("శ్రీరాముడి చేతిలో\nఅంతం", 100, YELLOW),
                                  ("లంకకు రాజు\nవిభీషణుడు", 108, WHITE), ("చిరంజీవి!", 140, YELLOW)])
        say("tree", 0.0, None, title("రావణ వంశవృక్షం"))
        say("tree", 0.0, None, card(TREE))
        chain("tree", [(0.0, "సేవ్ చేసుకోండి!", 80, WHITE), (m("tree", 1) - 0.1, "విద్య, బలం\nఎంత ఉన్నా", 70, WHITE),
                       (m("tree", 2) - 0.1, "అహంకారం = పతనం", 76, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("ఆధారం: ఉత్తరకాండ"), 0.2)
            first = "సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి"
            last = "కామెంట్‌లో\nజై శ్రీరామ్ రాయండి" if youtube else "జై శ్రీరామ్!"
            say(end, 0.0, m(end, 1) - 0.1, vf.caption(first, 112, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption(last, 96, YELLOW))

    # ------------------------------------------------ sets
    def cam(self, t, u, d, look, a=(0.5, 1.7, 6.8), b=(-0.3, 1.6, 5.8)) -> Shot:
        shot = Shot(mix(a, b, ease(u / d)), (0.0, 1.05, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = look
        return shot

    def court(self, shot, t) -> None:
        self.palace(shot)
        for x in (-1.6, 1.6):
            shot.add(vc.flag(t, (x, 0, -0.9), 2.1, rgb(150, 24, 36), x))

    def ten_heads(self, t, size=1.0, at=(0.0, 0, 0.2), mouth=0.0):
        return put(vc.ravana(t, open_mouth=mouth, left="out", right="raise"), at, 0.0, size)

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        kubera = self.mark("hook", 2)
        shot = self.cam(t, u, d, vf.BLOOD, a=(0.0, 1.5, 7.4), b=(0.0, 1.6, 6.2))
        self.court(shot, t)
        if u < kubera - 0.2 or u > self.mark("hook", 3):
            shot.add(self.ten_heads(t, 1.05))
        else:
            shot.add(put(self.kubera(t), (-0.6, 0, 0.3), 0.4, 1.0), put(vc.ravana(t, left="down", right="down"), (0.55, 0, -0.1), -0.35, 0.9))
        return shot

    def kubera(self, t):
        return vc.person(t, "bless", "hold", dhoti=rgb(30, 130, 90), sash=GOLD, garland=True)

    def shot_pulastya(self, t, u, d):
        son = self.mark("pulastya", 2)
        shot = self.cam(t, u, d, vf.COSMIC)
        self.stars_and_cloud(shot, "cloud-p")
        if u < self.mark("pulastya", 1) - 0.2:
            shot.add(put(vc.brahma(t), (0.0, 0, 0.0), 0.0, 1.05), vc.halo(t, (0.0, 1.7, -0.6), 0.75))
        else:
            shot.add(put(vc.rishi(t, "bless", "hold", beard=vc.WHITEHAIR), (-0.55 if u > son - 0.2 else 0.0, 0, 0.2), 0.2, 1.02))
            if u > son - 0.2:
                shot.add(put(vc.rishi(t, "fold", "fold", beard=DARK), (0.62, 0, 0.45), -0.45, 0.92 * af.pop_safe(u - son + 0.2)))
        return shot

    def shot_kubera(self, t, u, d):
        born, lanka, car = (self.mark("kubera", i) for i in (1, 2, 3))
        if u < born - 0.2:
            shot = self.cam(t, u, d, DAY)
            shot.add(self.kept("forest", self.forest))
            shot.add(put(vc.rishi(t, "bless", "hold", beard=DARK), (-0.55, 0, 0.3), 0.45, 1.0))
            shot.add(put(woman(t, (40, 120, 90), (232, 140, 30)), (0.55, 0, 0.45), -0.45, 1.05))
            return shot
        shot = self.cam(t, u - born, d - born, vf.GOLDEN, a=(0.4, 2.0, 7.8), b=(-0.3, 1.6, 6.2))
        self.court(shot, t)
        shot.add(put(self.kubera(t), (0.0, 0, 0.3), 0.0, 1.12), vc.halo(t, (0.0, 1.7, -0.4), 0.65))
        if u > car - 0.2:
            shot.add(put(vc.chariot(t), (1.0, 1.55 + 0.08 * math.sin(t * 2), -0.9), -0.5, 0.45 * af.pop_safe(u - car + 0.2)))
        shot.add(cast.petals(u * 0.7))
        return shot

    def shot_sumali(self, t, u, d):
        saw, daughter, go = (self.mark("sumali", i) for i in (1, 2, 3))
        shot = self.cam(t, u, d, vf.NIGHT if u < go - 0.2 else DUSK)
        if u < go - 0.2:
            shot.add(self.ground("patala", (88, 52, 70), (64, 40, 60)), self.kept("broken", self.broken))
        else:
            shot.add(self.kept("forest", self.forest))
        king = rakshasa(t, "point", "hold", angry=True, beard=DARK)
        if u < go - 0.2:
            shot.add(put(king, (-0.55 if u > daughter - 0.2 else 0.0, 0, 0.3), 0.25, 1.05))
            if saw - 0.2 < u < daughter - 0.2:
                shot.add(put(vc.chariot(t), (0.7, 1.7, -0.9), -0.5, 0.45))
        if u > daughter - 0.2:
            shot.add(put(woman(t, (160, 30, 90), (60, 30, 90)), (0.5, 0, 0.5), -0.4, 1.05 * min(1.0, af.pop_safe(u - daughter + 0.2))))
        return shot

    def shot_sandhya(self, t, u, d):
        beg, boon = self.mark("sandhya", 2), self.mark("sandhya", 3)
        shot = self.cam(t, u, d, DUSK if u < boon - 0.2 else vf.GOLDEN)
        shot.add(self.kept("forest", self.forest))
        shot.add(put(vc.rishi(t, "bless" if u > boon else "out", "hold", beard=DARK), (-0.6, 0, 0.25), 0.5, 1.02))
        shot.add(put(woman(t, (160, 30, 90), (60, 30, 90), sad=1.0 if beg - 0.2 < u < boon else 0.0), (0.6, 0, 0.45), -0.5, 1.04))
        return shot

    def shot_children(self, t, u, d):
        times = [0.0] + [self.mark("children", i) - 0.2 for i in (1, 2, 3)]
        shot = self.cam(t, u, d, vf.BLOOD if u < times[3] else vf.GOLDEN, a=(0.0, 1.7, 7.6), b=(0.0, 1.7, 7.0))
        self.court(shot, t)
        who = (lambda: vc.ravana(t, left="down", right="down"),
               lambda: rakshasa(t, "out", "out", skin=(120, 140, 120), dhoti=(60, 50, 80), crown_k=0.8, angry=True),
               lambda: woman(t, (70, 30, 80), (150, 30, 40)),
               lambda: vc.person(t, "fold", "fold", dhoti=rgb(46, 76, 160), sash=GOLD))
        spots = ((-0.55, -0.35, 0.82), (0.68, -0.5, 1.22), (-0.68, 0.75, 0.82), (0.5, 0.8, 0.78))
        for when, make, (x, z, size) in zip(times, who, spots, strict=True):
            if u >= when:
                shot.add(put(make(), (x, 0, z), -0.2 * x, size * min(1.0, af.pop_safe(u - when))))
        return shot

    def shot_tapas(self, t, u, d):
        boon = self.mark("tapas", 1)
        shot = self.cam(t, u, d, vf.NIGHT if u < boon - 0.2 else vf.GOLDEN)
        self.stars_and_cloud(shot, "cloud-t")
        shot.add(put(vc.ravana(t, left="chest", right="chest"), (-0.4 if u > boon - 0.2 else 0.0, 0, 0.3), 0.15, 0.92))
        if u > boon - 0.2:
            shot.add(put(vc.brahma(t), (0.72, 0.2, -0.3), -0.3, 0.9 * min(1.0, af.pop_safe(u - boon + 0.2))),
                     vc.halo(t, (0.72, 1.9, -0.8), 0.65))
        return shot

    def shot_lanka(self, t, u, d):
        car = self.mark("lanka", 2)
        shot = self.cam(t, u, d, vf.BLOOD)
        self.court(shot, t)
        away = ease((u - 0.6) / 2.0)
        shot.add(self.ten_heads(t, 1.0, (-0.45, 0, 0.4), 0.6))
        shot.add(put(self.kubera(t), (0.7 + 0.5 * away, 0, 0.1 - 0.6 * away), -0.5, 0.9 - 0.2 * away))
        if u > car - 0.2:
            shot.add(put(vc.chariot(t), (0.9, 1.7, -0.9), -0.5, 0.45 * min(1.0, af.pop_safe(u - car + 0.2))))
        return shot

    def shot_name(self, t, u, d):
        press, cry, so = (self.mark("name", i) for i in (1, 2, 3))
        shot = self.cam(t, u, d, vf.NIGHT if u < so - 0.2 else vf.BLOOD, a=(0.3, 1.8, 7.8), b=(-0.2, 1.6, 6.4))
        shot.add(self.kept("kailasa", lambda: cast.kailasa()))
        if press - 0.2 < u < cry - 0.2:
            shot.add(put(cast.shiva(t, closed=False), (0.0, 0.55, -0.4), 0.0, 0.95), vc.halo(t, (0.0, 1.9, -0.9), 0.7))
        else:
            shot.add(self.ten_heads(t, 0.95, (0.0, 0, 0.4), 0.9 if cry - 0.2 < u < so else 0.0))
        return shot

    def shot_sons(self, t, u, d):
        eldest, indra, rest = (self.mark("sons", i) for i in (1, 2, 3))
        shot = self.cam(t, u, d, vf.GOLDEN)
        self.court(shot, t)
        if u < eldest - 0.2:
            shot.add(put(vc.ravana(t, left="down", right="bless"), (-0.55, 0, 0.0), 0.3, 0.9))
            shot.add(put(woman(t, (196, 40, 48), (40, 120, 90)), (0.6, 0, 0.55), -0.4, 1.05))
            return shot
        shot.add(put(rakshasa(t, "point", "raise", skin=(128, 132, 176), dhoti=(40, 40, 110), angry=True), (0.0, 0, 0.6), 0.0, 1.08))
        if u > rest - 0.2:
            for i, x in enumerate((-1.3, -0.75, 0.75, 1.3)):
                son = rakshasa(t + i, "hold", "raise", skin=(140, 116, 150), dhoti=((150, 30, 50), (40, 120, 90))[i % 2])
                shot.add(put(son, (x, 0, -0.35 - 0.2 * (abs(x) > 1)), -x * 0.2, 0.74 * min(1.0, af.pop_safe(u - rest - i * 0.15 + 0.2))))
        return shot

    def shot_others(self, t, u, d):
        vib, sur = self.mark("others", 1), self.mark("others", 2)
        shot = self.cam(t, u, d, DAY)
        self.court(shot, t)
        if u < vib - 0.2:
            shot.add(put(rakshasa(t, "out", "out", skin=(120, 140, 120), dhoti=(60, 50, 80), angry=True), (0.0, 0, -0.1), 0.0, 1.22))
            for x in (-0.8, 0.8):
                shot.add(put(rakshasa(t + x, "hold", "raise", skin=(130, 140, 126)), (x, 0, 0.7), -x * 0.3, 0.74))
        elif u < sur - 0.2:
            shot.add(put(vc.person(t, "fold", "fold", dhoti=rgb(46, 76, 160), sash=GOLD), (-0.5, 0, 0.3), 0.35, 1.02))
            shot.add(put(woman(t, (232, 170, 40), (40, 120, 90)), (0.5, 0, 0.5), -0.35, 1.04))
        else:
            shot.add(put(woman(t, (70, 30, 80), (150, 30, 40)), (-0.5, 0, 0.5), 0.35, 1.04))
            shot.add(put(rakshasa(t, "down", "bless", skin=(116, 120, 100)), (0.55, 0, 0.3), -0.35, 1.0))
        return shot

    def shot_fall(self, t, u, d):
        rama, king = self.mark("fall", 1), self.mark("fall", 2)
        if u < king - 0.2:
            shot = self.cam(t, u, d, vf.BLOOD, a=(0.3, 1.8, 7.4), b=(-0.2, 1.6, 6.4))
            shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)), self.kept("broken", self.broken))
            down = ease((u - rama - 1.0) / 1.4)
            shot.add(put(vc.ravana(t, open_mouth=0.5, left="out", right="raise"), (0.6 if u > rama - 0.2 else 0.0, -1.7 * down, -0.2), -0.25, 1.05))
            if u > rama - 0.2:
                shot.add(*self.warrior(t, -0.8, 0.7, (232, 170, 40), (46, 76, 160), size=0.95, moustache=None))
            return shot
        shot = self.cam(t, u - king, d - king, vf.GOLDEN)
        self.court(shot, t)
        shot.add(put(vc.person(t, "bless", "hold", dhoti=rgb(46, 76, 160), sash=GOLD, garland=True), (0.0, 0, 0.4), 0.0, 1.1),
                 vc.halo(t, (0.0, 1.72, -0.3), 0.62))
        shot.add(cast.petals((u - king) * 0.9))
        return shot

    def shot_tree(self, t, u, d):
        shot = self.cam(t, u, d, vf.COSMIC)
        self.stars_and_cloud(shot, "cloud-r")
        return shot

    def shot_end_yt(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.0), b=(0.0, 1.7, 6.8))
        self.court(shot, t)
        shot.add(put(af.ramayana.rama(t, "bless"), (0.0, 0, 0.2), 0.0, 1.12), vc.halo(t, (0.0, 1.7, -0.55), 0.8))
        shot.add(cast.petals(u * 0.8))
        return shot

    shot_end_meta = shot_end_yt


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p = trance.Part
    parts = [p(0.0, cut("pulastya"), dark, pad=1.0, bright=(0.2, 0.7), arp=0.55, kick=0.75, beat="build"),
             p(cut("pulastya"), cut("sumali"), bright, pad=1.1, bright=(0.4, 0.65), arp=0.5, step=2),
             p(cut("sumali"), cut("tapas"), dark, pad=1.0, bright=(0.2, 0.6), arp=0.5, bass=0.5),
             p(cut("tapas"), cut("sons"), dark, pad=1.0, bright=(0.3, 0.8), arp=0.65, bass=0.6, kick=0.8, beat="half"),
             p(cut("sons"), cut("fall"), bright, pad=0.8, bright=(0.4, 0.7), arp=0.7, bass=0.6, kick=0.7),
             p(cut("fall"), n / rate, bright, pad=1.2, bright=(0.4, 0.9), arp=0.55, bass=0.4)]
    hits = [("impact", 0.02, 0.6), ("impact", cut("children"), 0.6), ("impact", cut("name"), 0.6), ("swell", cut("tree"), 1.4)]
    music = trance.render(n / rate, parts, hits)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music *= 10 ** (-23.0 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0)
    music *= af.ducking(music, voice, rate, under=10.0)[:, None]
    track = music + np.stack([voice + 0.10 * af.room(voice, rate, 41), voice + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track *= min(1.0, 0.95 / (float(np.abs(track).max()) or 1.0))
    return track.astype(np.float32), rate


if __name__ == "__main__":
    if "--timing" in sys.argv:
        sys.argv.remove("--timing")
        timing.STORY, timing.GAP = STORY, 0.25
        raise SystemExit(timing.main())
    af.Film, af.soundtrack = Film, soundtrack
    raise SystemExit(af.main())
