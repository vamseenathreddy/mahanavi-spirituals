"""The line after the Pandavas, Abhimanyu to Kshemaka, as a toon cartoon (owner, 2026-12-28), built on the
film of the line after Rama. A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.pandava_film --dir out/pandava --end yt --out out/pandava/youtube.mp4
"""
from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, family, trance
from channels.stories.toon.cast import FLAT
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, rgb, tube, v3
from channels.stories.toon.film import Shot, clamp, ease, mix, put
from channels.stories.toon.shore import DAY

NAMES = ("అభిమన్యుడు", "పరీక్షిత్తు", "జనమేజయుడు", "శతానీకుడు", "సహస్రానీకుడు", "అశ్వమేధజుడు", "అసీమకృష్ణుడు", "నేమిచక్రుడు",
         "చిత్రరథుడు", "శుచిరథుడు", "వృష్టిమంతుడు", "సుషేణుడు", "సునీథుడు", "నృచక్షువు", "సుఖీనలుడు", "పరిప్లవుడు", "సునయుడు",
         "మేధావి", "నృపంజయుడు", "దూర్వుడు", "తిమి", "బృహద్రథుడు", "సుదాసుడు", "శతానీకుడు", "దుర్దమనుడు", "మహీనరుడు",
         "దండపాణి", "నిమి", "క్షేమకుడు")
af.NAMES, af.TOTAL, af.ROLLS = NAMES, len(NAMES), (5, 6, 7, *range(9, 30))
vf.NAMES = NAMES
W, WHITE, YELLOW, GOLD_T = vf.W, vf.WHITE, vf.YELLOW, vf.GOLD_T
RED, GOLD = (196, 40, 48), (250, 196, 60)
ARJUNA = {"dhoti": rgb(236, 190, 70), "sash": rgb(46, 76, 160)}
ROLL_A = ((200, 90, 120), (40, 16, 70), (255, 190, 210))
ROLL_B = ((70, 150, 160), (20, 36, 90), (180, 240, 230))


def flood(t: float, level: float) -> Soup:
    """a river that has burst its banks: a moving sheet of water at this height"""
    s = Soup()
    gx, gz = np.meshgrid(np.linspace(-14, 14, 120), np.linspace(-16, 3.5, 90))
    gy = level + 0.07 * np.sin(gx * 2.1 + t * 2.6) * np.sin(gz * 1.6 + t * 1.9) + 0.05 * np.sin(gx * 0.8 - gz + t * 1.5)
    pts = np.stack([gx, gy, gz], -1).reshape(-1, 3).astype(np.float32)
    cols = gx.shape[1]
    i = (np.arange(gx.shape[0] - 1)[:, None] * cols + np.arange(cols - 1)).ravel()
    faces = np.concatenate([np.stack([i, i + cols, i + cols + 1], -1), np.stack([i, i + cols + 1, i + 1], -1)])
    band = np.clip(np.sin(pts[:, 2] * 3.0 + np.sin(pts[:, 0]) + t * 2.0) * 3 - 2, 0, 1)[:, None]
    colour = (rgb(38, 132, 190) * (1 - band) + rgb(190, 236, 250) * band).astype(np.float32)
    s.add((pts, None, faces), colour, FLAT)
    return s


def snake(t: float, at, lean: float, phase: float) -> Soup:
    """a serpent rearing over the sacrificial fire"""
    s = Soup()
    path = [v3(at[0] + lean * k + 0.13 * math.sin(k * 9 + t * 4 + phase) * k, at[1] + 1.25 * k, at[2]) for k in np.linspace(0, 1, 20)]
    s.add(tube(path, np.linspace(0.02, 0.075, 20), sides=10), rgb(46, 132, 78))
    head = path[-1]
    s.add(ball(head, (0.13, 0.10, 0.11)), rgb(56, 150, 88))
    for sx in (-1, 1):
        s.add(ball(head + v3(sx * 0.055, 0.03, 0.095), (0.022, 0.022, 0.022)), rgb(255, 214, 70), FLAT)
    return s


def yajna(t: float) -> Soup:
    s = Soup()
    for k, (wide, y) in enumerate(((0.55, 0.06), (0.43, 0.17), (0.31, 0.28))):
        s.add(box((0, y, 0.55), (wide * 2, 0.11, wide * 1.4)), rgb(178, 82, 52) if k % 2 == 0 else rgb(214, 122, 66))
    for i in range(11):
        a, tall = i * 0.57, 0.28 + 0.20 * abs(math.sin(t * 7 + i * 1.9))
        at = v3(0.19 * math.cos(a), 0.34, 0.55 + 0.10 * math.sin(a))
        s.add(tube([at, at + v3(0.03 * math.sin(t * 9 + i), tall, 0)], [0.075, 0.004], sides=8),
              rgb(255, 120, 30) if i % 2 else rgb(255, 210, 60), FLAT)
    return s


class Film(af.Film):
    def texts(self) -> None:
        m, say, chain, title, badge = self.mark, self.say, self.chain_of, af.title, af.badge
        say("hook", 0.0, None, title("పాండవుల తర్వాత?"))
        chain("hook", [(0.0, "పాండవుల వంశం\nఎక్కడ ఆగింది?", 100, YELLOW), (m("hook", 1) - 0.1, "హస్తినాపురం\nమునిగిపోయింది!", 100, WHITE),
                       (m("hook", 2) - 0.1, "చివరి వరకు\nచూడండి!", 112, YELLOW)])
        say("intro", 0.0, None, title("పాండవుల వంశం"))
        chain("intro", [(0.0, "రాముడి వంశం\nచూశాం", 92, WHITE), (m("intro", 1) - 0.1, "మరి పాండవుల\nతర్వాత?", 112, YELLOW),
                        (m("intro", 2) - 0.1, "చాలామంది అడిగారు!", 92, WHITE)])

        self.plates("abhimanyu", [(0.0, 1)])
        chain("abhimanyu", [(0.0, "అర్జునుడి కుమారుడు", 92, WHITE), (m("abhimanyu", 1) - 0.1, "పద్మవ్యూహంలో\nవీరమరణం", 100, YELLOW),
                            (m("abhimanyu", 2) - 0.1, "అప్పటికి ఉత్తర\nగర్భవతి", 96, WHITE)])
        say("parikshit", m("parikshit", 2) - 0.1, None, badge(2))
        say("parikshit", 0.0, m("parikshit", 2) - 0.1, title("పరీక్షిత్తు జననం", 2))
        chain("parikshit", [(0.0, "అశ్వత్థామ\nబ్రహ్మాస్త్రం!", 108, WHITE), (m("parikshit", 1) - 0.1, "శ్రీకృష్ణుడు\nకాపాడాడు!", 112, YELLOW),
                            (m("parikshit", 3) - 0.1, "తక్షకుడి శాపం", 100, WHITE),
                            (m("parikshit", 4) - 0.1, "7 రోజుల్లో\nభాగవత శ్రవణం", 100, YELLOW)])
        self.plates("janamejaya", [(0.0, 3)])
        chain("janamejaya", [(0.0, "పరీక్షిత్తు కొడుకు", 92, WHITE), (m("janamejaya", 1) - 0.1, "సర్పయాగం!", 150, YELLOW),
                             (m("janamejaya", 2) - 0.1, "ఆస్తీకుడు\nఆపాడు", 108, WHITE),
                             (m("janamejaya", 3) - 0.1, "మహాభారతం\nవిన్నది ఈయనే!", 96, YELLOW)])
        self.plates("shatanika", [(0.0, 4)])
        chain("shatanika", [(m("shatanika", 1) - 0.1, "వేదాలు:\nయాజ్ఞవల్క్యుడు", 92, WHITE),
                            (m("shatanika", 2) - 0.1, "అస్త్రవిద్య:\nకృపాచార్యుడు", 92, YELLOW),
                            (m("shatanika", 3) - 0.1, "ఆత్మజ్ఞానం:\nశౌనకుడు", 92, WHITE)])

        say("three", 0.0, None, title("5 · 6 · 7 తరాలు", 7))
        self.plates("nemi", [(0.0, 8)])
        chain("nemi", [(m("nemi", 1) - 0.1, "గంగ పొంగింది!", 120, YELLOW), (m("nemi", 3) - 0.1, "హస్తినాపురం\nకొట్టుకుపోయింది", 96, WHITE),
                       (m("nemi", 2) - 0.1, "కొత్త రాజధాని\nకౌశాంబి", 100, YELLOW)])
        say("list1", 0.0, None, title("9 నుంచి 19 తరాలు", 19))
        say("list2", 0.0, None, title("20 నుంచి 26 తరాలు", 26))
        say("last", 0.0, None, title("27 · 28 · 29 తరాలు", 29))
        chain("last", [(m("last", 3) - 0.1, "చివరి రాజు\nక్షేమకుడు", 104, YELLOW)])
        say("devapi", 0.0, None, title("కథ ముగియలేదు!"))
        chain("devapi", [(m("devapi", 1) - 0.1, "శంతనుడి అన్న\nదేవాపి", 100, WHITE), (m("devapi", 2) - 0.1, "ఇప్పటికీ\nకలాప గ్రామంలో!", 100, YELLOW),
                         (m("devapi", 3) - 0.1, "చంద్రవంశాన్ని\nమళ్ళీ నిలబెడతాడు", 90, YELLOW)])

        say("total", 0.0, None, title("అర్జునుడి తర్వాత", len(NAMES)))
        chain("total", [(m("total", 0) - 0.2, "29 తరాలు!", 150, YELLOW), (m("total", 1) - 0.4, "ధర్మం\nఎప్పటికీ నిలుస్తుంది", 88, WHITE)])
        say("source", 0.0, None, self.source_card(), 0.25)
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("నాతో కలిసి చెప్పండి"), 0.2)
            after = m(end, 1) - 0.15
            say(end, 0.0, after, vf.caption("జై శ్రీకృష్ణ!", 165, YELLOW, 1385))
            if youtube:
                say(end, after, m(end, 2) - 0.1, vf.caption("కామెంట్‌లో\nజై శ్రీకృష్ణ రాయండి", 92, YELLOW))
                say(end, m(end, 2) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి", 112, WHITE))
            else:
                say(end, after, None, vf.caption("దయచేసి\nఫాలో అవ్వండి", 112, WHITE))

    def source_card(self):
        def paint(d):
            d.rounded_rectangle([60, 520, 932, 1330], radius=46, fill=(58, 8, 22, 238), outline=GOLD_T, width=8)
            for text, y, size, colour in (("ఆధారం", 640, 110, YELLOW), ("శ్రీమద్భాగవతం", 830, 92, WHITE),
                                          ("9వ స్కంధం, 22వ అధ్యాయం", 950, 58, GOLD_T), ("మహాభారతం", 1140, 80, WHITE),
                                          ("అభిమన్యుడు, సర్పయాగం విశేషాలు", 1250, 44, GOLD_T)):
                vf.stroked(d, (496, y), text, size, colour, 810)
            d.line([(130, 1040), (862, 1040)], fill=GOLD_T, width=4)

        return vf.layer(paint)

    # ------------------------------------------------ shots
    def field(self, shot: Shot) -> None:
        shot.look = vf.BLOOD
        shot.add(self.ground("field", (196, 120, 80), (160, 90, 66)), self.kept("broken", self.broken))

    def shot_hook(self, t, u, d) -> Shot:
        water = self.mark("hook", 1)
        if u < water - 0.2:
            shot = Shot(mix((0.0, 1.5, 7.6), (0.5, 1.9, 6.6), ease(u / water)), (0.0, 1.2, -0.3), 40, focus=(0, 0.7, 0), reach=4.5)
            self.field(shot)
            shot.add(*self.warrior(t, -0.80, 0.55, RED, GOLD))
            shot.add(*self.warrior(t, 0.80, -0.55, (46, 76, 160), GOLD))
            return shot
        v = u - water + 0.2
        shot = Shot(mix((-0.6, 2.4, 8.4), (0.5, 3.0, 9.6), ease(v / (d - water))), (0.0, 1.0, -1.5), 40, focus=(0, 0.8, -1), reach=6.0)
        shot.look = vf.NIGHT
        self.palace(shot)
        shot.add(flood(t, -0.15 + 1.25 * ease(v / (d - water))))
        return shot

    def shot_intro(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((-0.6, 1.4, 5.8), (0.4, 1.7, 6.6), k), (0.0, 1.22, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.GOLDEN
        self.palace(shot)
        for x, z in ((-1.7, -1.0), (1.7, -1.0), (-2.7, -3.4), (2.7, -3.4)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(kc.krishna(t, "bless"), (0, 0, 0.2), 0.0, 1.10), vc.halo(t, (0.0, 1.70, -0.55), 0.80))
        for i, x in enumerate((-0.95, -0.62, 0.62, 0.95)):
            shot.add(put(cast.diya(t, i * 1.7), (x, 0, 1.05 - 0.2 * (abs(x) > 0.8)), 0.0, 1.1))
        shot.add(cast.petals(u * 0.9))
        return shot

    def shot_abhimanyu(self, t, u, d) -> Shot:
        trap, wife = self.mark("abhimanyu", 1), self.mark("abhimanyu", 2)
        if u < wife - 0.2:
            k = ease(u / max(1.0, wife))
            shot = Shot(mix((0.0, 1.8, 6.4), (0.4, 3.6, 7.8), k), (0.0, 0.95, -0.2), 40, focus=(0, 0.7, 0), reach=4.5)
            self.field(shot)
            shot.add(*self.warrior(t, 0.0, 0.0, (232, 170, 40), (46, 76, 160), size=0.92, moustache=None))
            close = 2.1 - 0.55 * ease((u - trap + 0.2) / 1.8)
            if u > trap - 0.3:
                for i in range(8):
                    a = i * math.tau / 8 + 0.12 * (u - trap) + 0.39
                    foe = vc.person(t + i, "hold", "raise", dhoti=rgb(92, 40, 70), sash=rgb(*RED), crown_k=0.6)
                    shot.add(put(foe, (close * math.sin(a), 0, 0.3 + close * 0.8 * math.cos(a)), a + math.pi, 0.66))
            return shot
        shot = Shot(mix((0.4, 1.5, 5.4), (-0.3, 1.6, 6.0), ease((u - wife) / (d - wife))), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
        shot.look = vf.NIGHT
        self.palace(shot)
        shot.add(put(cast.parvati(t), (0.0, 0, 0.5), 0.0, 1.08), vc.halo(t, (0.0, 1.6, -0.3), 0.55))
        for i, x in enumerate((-0.85, 0.85)):
            shot.add(put(cast.diya(t, i * 2.1), (x, 0, 0.9), 0.0, 1.2))
        return shot

    def shot_parikshit(self, t, u, d) -> Shot:
        saved, born, curse, heard = (self.mark("parikshit", i) for i in (1, 2, 3, 4))
        if u < curse - 0.2:
            shot = Shot(mix((0.3, 1.6, 6.6), (-0.2, 1.4, 5.4), ease(u / curse)), (0.0, 1.05, 0.0), 40, focus=(0, 0.8, 0), reach=4.0)
            shot.look = vf.COSMIC
            self.stars_and_cloud(shot, "cloud7")
            shot.add(put(kc.krishna(t, "bless"), (-0.42, 0, 0.1), 0.2, 1.05), vc.halo(t, (-0.42, 1.65, -0.5), 0.70))
            child = put(family.baby(t), (0.58, 0.62, 0.75), -0.3, 1.15)
            shot.add(child)
            shot.glows.append(((0.58, 0.85, 0.7), 0.75, 0.7 if u > saved else 0.25))
            if u > born - 0.2:
                shot.add(vf.burst((0.58, 0.9, 0.7), u - born + 0.2, rgb(255, 232, 140), 50, 0.9, 0.035, 5))
            return shot
        shot = Shot(mix((0.6, 1.9, 6.8), (-0.3, 1.6, 6.0), ease((u - curse) / (d - curse))), (0.0, 0.95, 0.1), 40, focus=(0, 0.6, 0), reach=4.0)
        shot.look = DAY
        shot.add(self.kept("forest", self.forest))
        sage = vc.person(t, "bless", "hold", dhoti=rgb(236, 190, 70), sash=rgb(160, 30, 40), crown_k=0, moustache=None, jata=True, rudraksha=True)
        shot.add(put(sage, (-0.62, 0, 0.3), 0.5, 1.0))
        king = vc.person(t, "fold", "fold", dhoti=rgb(46, 76, 160), sash=rgb(*GOLD), closed=u > heard)
        shot.add(put(king, (0.66, 0, 0.6), -0.55, 0.95))
        return shot

    def shot_janamejaya(self, t, u, d) -> Shot:
        fire, stop, heard = (self.mark("janamejaya", i) for i in (1, 2, 3))
        if u < heard - 0.2:
            shot = Shot(mix((0.6, 1.7, 6.8), (-0.3, 2.0, 6.2), ease(u / heard)), (0.0, 1.05, 0.1), 40, focus=(0, 0.6, 0.4), reach=4.0)
            shot.look = vf.BLOOD if u < stop - 0.2 else vf.GOLDEN
            shot.add(self.ground("yaga", (150, 92, 70), (120, 72, 60)))
            king = vc.person(t, "bless", "out", dhoti=rgb(*RED), sash=rgb(*GOLD), angry=fire < u < stop)
            shot.add(put(king, (-0.90, 0, 0.3), 0.55, 0.98), yajna(t))
            shot.glows.append(((0.0, 0.6, 0.55), 1.2, 0.8 if u < stop else 0.3))
            if fire - 0.3 < u:
                rise = clamp((u - fire + 0.3) / 0.8) * (1 - ease((u - stop) / 1.2))
                if rise > 0.02:
                    for i, x in enumerate((-0.30, 0.05, 0.36)):
                        shot.add(snake(t, (x, 0.3 - 1.3 * (1 - rise), 0.35), 0.25 * (i - 1), i * 2.1))
            if u > stop - 0.3:
                boy = vc.person(t, "raise", "chest", dhoti=rgb(236, 150, 36), sash=rgb(160, 30, 40), crown_k=0, moustache=None, jata=True)
                shot.add(put(boy, (0.90, 0, 0.4), -0.55, 0.80 * af.pop_safe(u - stop + 0.3)))
            return shot
        shot = Shot(mix((0.3, 1.7, 6.6), (-0.2, 1.6, 5.8), ease((u - heard) / max(0.5, d - heard))), (0.0, 0.95, 0.2), 40, focus=(0, 0.6, 0), reach=4.0)
        shot.look = DAY
        shot.add(self.kept("forest", self.forest))
        shot.add(put(vc.rishi(t, "bless", "hold", dhoti=rgb(214, 96, 30), beard=vc.GREYHAIR), (-0.62, 0, 0.3), 0.5, 1.0))
        shot.add(put(vc.person(t, "fold", "fold", dhoti=rgb(*RED), sash=rgb(*GOLD)), (0.66, 0, 0.6), -0.55, 0.95))
        return shot

    def shot_shatanika(self, t, u, d) -> Shot:
        veda, astra, atma = (self.mark("shatanika", i) for i in (1, 2, 3))
        k = ease(u / d)
        shot = Shot(mix((0.6, 1.7, 6.8), (-0.4, 1.5, 6.0), k), (0.0, 1.0, 0.1), 40, focus=(0, 0.6, 0), reach=4.0)
        shot.look = DAY if u < atma - 0.2 else vf.GOLDEN
        shot.add(self.kept("forest", self.forest))
        if astra - 0.2 < u < atma - 0.2:
            shot.add(*self.warrior(t, 0.55, -0.45, (40, 120, 90), GOLD))
        else:
            shot.add(put(vc.person(t, "fold", "fold", dhoti=rgb(40, 120, 90), sash=rgb(*GOLD)), (0.60, 0, 0.5), -0.5, 1.0))
        looks = ((214, 96, 30), vc.GREYHAIR) if u < astra - 0.2 else ((232, 224, 204), vc.WHITEHAIR)
        shot.add(put(vc.rishi(t, "bless", "hold", dhoti=rgb(*looks[0]), beard=looks[1]), (-0.62, 0, 0.3), 0.45, 1.02))
        return shot

    def shot_three(self, t, u, d):
        times = [self.mark("three", i) for i in range(3)]
        return self.roll(t, u, ((290, 695), (290, 1000), (290, 1305)), (5, 6, 7), times, ROLL_A, 290, 76, (380, 0), 460)

    def shot_nemi(self, t, u, d) -> Shot:
        river, city = self.mark("nemi", 1), self.mark("nemi", 2)
        if u < city - 0.2:
            rise = ease((u - river + 0.2) / max(1.0, city - river - 0.6))
            shot = Shot(mix((-0.4, 2.4, 8.2), (0.6, 3.2, 9.6), ease(u / city)), (0.0, 1.0, -1.5), 40, focus=(0, 0.8, -1), reach=6.0)
            shot.look = DAY if u < river - 0.2 else vf.NIGHT
            self.palace(shot)
            shot.add(flood(t, -0.3 + 1.55 * rise))
            return shot
        shot = Shot(mix((0.5, 2.0, 7.6), (-0.2, 1.6, 6.4), ease((u - city) / max(0.5, d - city))), (0.0, 1.1, -0.2), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.palace(shot)
        for x, z in ((-1.6, -0.9), (1.6, -0.9)):
            shot.add(vc.flag(t, (x, 0, z), 2.1, vc.SAFFRON, x))
        shot.add(vc.toran(t, 2.95, -1.3, 2.0))
        shot.add(put(vc.person(t, "raise", "bless", dhoti=rgb(46, 76, 160), sash=rgb(*GOLD), garland=True), (0, 0, 0.4), 0.0, 1.08))
        return shot

    def shot_list1(self, t, u, d):
        spots = [(x, 632 + row * 160) for row in range(6) for x in (160, 590)][:11]
        times = [self.mark("list1", i) for i in range(11)]
        return self.roll(t, u, spots, tuple(range(9, 20)), times, ROLL_A, 150, 50, (200, 4), 260)

    def shot_list2(self, t, u, d):
        spots = [(x, 660 + row * 215) for row in range(4) for x in (165, 595)][:7]
        times = [self.mark("list2", i) for i in range(7)]
        return self.roll(t, u, spots, tuple(range(20, 27)), times, ROLL_B, 196, 46, (222, 4), 250)

    def shot_last(self, t, u, d):
        times = [self.mark("last", i) for i in range(3)]
        times[1] = max(times[1], times[0] + 0.3)
        return self.roll(t, u, ((290, 660), (290, 910), (290, 1160)), (27, 28, 29), times, ROLL_B, 230, 76, (360, 0), 460)

    def shot_devapi(self, t, u, d) -> Shot:
        still, dawn = self.mark("devapi", 2), self.mark("devapi", 3)
        near = ease((u - still + 0.5) / 1.2)
        shot = Shot(mix((-0.8, 1.6, 6.8), (0.3, 1.4, 5.0), near), mix((0.0, 1.2, 0.0), (0.0, 0.95, 0.2), near), 40, focus=(0, 0.7, 0), reach=4.0)
        shot.look = vf.NIGHT if u < dawn - 0.3 else vf.GOLDEN
        shot.add(self.kept("kailasa", lambda: cast.kailasa()))
        shot.add(put(vc.rishi(t, "fold", "fold", dhoti=rgb(236, 150, 36), beard=vc.WHITEHAIR, closed=True), (0, 0, 0.3), 0.0, 1.05),
                 vc.halo(t, (0.0, 1.65, -0.25), 0.62))
        if u > dawn - 0.3:
            shot.add(kc.moon(t, (0.0, 2.45, -3.0), 0.85 * ease((u - dawn + 0.3) / 1.0) + 0.05))
        return shot

    def shot_total(self, t, u, d) -> Shot:
        k = ease(u / d)
        shot = Shot(mix((0.0, 2.2, 8.6), (0.0, 1.5, 5.6), k), mix((0.0, 1.4, -0.3), (0.0, 1.25, 0.0), k), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = vf.COSMIC
        self.stars_and_cloud(shot, "cloud6")
        shot.add(put(kc.krishna(t, "flute"), (0, 0, 0.2), 0.0, 1.10), vc.halo(t, (0.0, 1.70, -0.55), 0.82))
        shot.add(cast.petals(u * 0.8))
        return shot


def score(film: Film, seconds: float) -> np.ndarray:
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    minor, dark, bright = ("Dm", "Bb", "F", "C"), ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p, theme, lift = trance.Part, trance.THEME, trance.LIFT
    parts = [
        p(0.0, cut("intro"), ("Dm",), pad=1.0, bright=(0.15, 0.6), arp=0.55, kick=0.75, beat="build"),
        p(cut("intro"), cut("abhimanyu"), bright, pad=1.1, bright=(0.45, 0.65), arp=0.45, step=2, tune=theme, lead=0.4),
        p(cut("abhimanyu"), cut("parikshit"), dark, pad=1.0, bright=(0.2, 0.7), arp=0.55, bass=0.6, kick=0.7, beat="half"),
        p(cut("parikshit"), cut("janamejaya"), bright, pad=1.1, bright=(0.35, 0.6), arp=0.5, bass=0.4, tune=lift, lead=0.3),
        p(cut("janamejaya"), cut("shatanika"), dark, pad=1.0, bright=(0.2, 0.8), arp=0.65, bass=0.6, kick=0.85, beat="build"),
        p(cut("shatanika"), cut("three"), bright, pad=1.1, bright=(0.3, 0.55), tune=theme, lead=0.4, arp=0.3, step=2),
        p(cut("three"), cut("nemi"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.7, kick=0.75, hats=0.5),
        p(cut("nemi"), cut("list1"), minor, pad=1.1, bright=(0.14, 0.4), arp=0.35, bass=0.5),
        p(cut("list1"), cut("devapi"), bright, pad=0.7, bright=(0.45, 0.75), arp=0.8, bass=0.7, kick=0.75, hats=0.5),
        p(cut("devapi"), cut("total"), ("Gm", "Dm"), pad=1.2, bright=(0.3, 0.7), arp=0.45, step=2, tune=lift, lead=0.4),
        p(cut("total"), seconds, ("D",), pad=1.3, bright=(0.7, 1.0), arp=0.7, bass=0.7, kick=0.55, beat="half"),
    ]
    hits = [("impact", 0.02, 0.6), ("swell", cut("intro"), 1.4), ("impact", cut("abhimanyu"), 0.6), ("crash", cut("janamejaya"), 0.5),
            ("swell", cut("nemi"), 1.6), ("swell", cut("list1"), 1.4), ("swell", cut("list2"), 1.4), ("impact", cut("devapi"), 0.6),
            ("swell", cut("total"), 1.6), ("crash", cut("total"), 0.7)]
    return trance.render(seconds, parts, hits)


af.Film, af.score = Film, score

if __name__ == "__main__":
    raise SystemExit(af.main())
