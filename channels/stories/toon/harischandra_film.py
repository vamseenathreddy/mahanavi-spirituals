"""Sathya Harishchandra (Markandeya Purana; lineage as the Puranas give it) as a toon cartoon for Mahanavi
(owner, 2026-12-29). A preview only: nothing here posts anything.

  python3 -m channels.stories.toon.harischandra_film --dir out/hari --end meta --out out/hari/Harischandra.mp4
"""
from __future__ import annotations

import math

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, family, homes, trance
from channels.stories.toon import garuda_film as gf
from channels.stories.toon import krishna_vamsha_cast as kc
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import FLAT
from channels.stories.toon.engine import Soup, ball, bead, capsule, frustum, rgb, v3
from channels.stories.toon.film import Shot, ease, mix, put
from channels.stories.toon.shore import DAY

WHITE, YELLOW, PINK = vf.WHITE, vf.YELLOW, rk.PINK
WOOD, ASH, BLANKET = rgb(120, 76, 44), rgb(150, 140, 140), rgb(58, 46, 50)
ROYAL, PURPLE, POOR, BROWN = rgb(200, 40, 50), rgb(92, 40, 130), rgb(170, 140, 110), rgb(110, 80, 60)
BEARD = rgb(52, 36, 30)


def king(t, left="down", right="down", **kw) -> Soup:
    kw.setdefault("cape", PURPLE)
    return vc.person(t, left, right, dhoti=rgb(250, 196, 40), sash=ROYAL, crown_k=1.0, garland=True, **kw)


def poor(t, left="down", right="down", *, keeper=False, **kw) -> Soup:
    """the king with nothing: no crown; at the cremation ground, a dark blanket and a staff"""
    s = vc.person(t, left, right, dhoti=POOR, sash=BROWN, crown_k=0, beard=BEARD, beard_len=0.04,
                  cape=BLANKET if keeper else None, tilak=True, **kw)
    if keeper:
        s.add(capsule((0.40, 0.0, 0.22), (0.40, 1.60, 0.22), 0.024, 0.024, sides=8), WOOD)
    return s


def boy(t, left="down", right="down", *, crown_k=0.6, **kw) -> Soup:
    return vc.person(t, left, right, dhoti=rgb(236, 130, 40), sash=rgb(40, 120, 90), crown_k=crown_k, moustache=None, **kw)


def queen(t, *, royal=True, left="down", right="down", **kw) -> Soup:
    if royal:
        return family.woman(t, left, right, outfit="married", colours=(rgb(190, 30, 70), rgb(40, 110, 80)), **kw)
    return family.woman(t, left, right, outfit="plain", **kw)


def pyre(t, at, k: float = 1.0) -> Soup:
    s = Soup()
    x, y, z = at
    for i, dz in enumerate((-0.16, 0.0, 0.16)):
        s.add(capsule((x - 0.36 * k, y + 0.07, z + dz * k), (x + 0.36 * k, y + 0.07, z + dz * k), 0.07 * k, 0.07 * k, sides=8), WOOD)
    for i in range(7):
        a = i * 0.9
        high = (0.34 + 0.16 * math.sin(t * 9 + i * 1.7)) * k
        fx, fz = x + math.sin(a * 2.1) * 0.24 * k, z + math.cos(a * 1.7) * 0.11 * k
        s.add(frustum((fx, y + 0.1, fz), (fx + 0.04 * math.sin(t * 7 + i), y + 0.1 + high, fz), 0.085 * k, 0.004, sides=7),
              rgb(255, 130 + 18 * (i % 4), 20), FLAT)
    return s


def tree(at, k: float = 1.0) -> Soup:
    s = Soup()
    x, y, z = at
    s.add(capsule((x, y, z), (x + 0.1 * k, y + 1.5 * k, z), 0.14 * k, 0.07 * k), rgb(76, 54, 48))
    for dx, dy in ((-0.5, 1.55), (0.45, 1.75), (0.0, 2.0)):
        s.add(capsule((x + 0.07 * k, y + 1.1 * k, z), (x + dx * k, y + dy * k, z), 0.045 * k, 0.012 * k, sides=6), rgb(76, 54, 48))
    return s


class Film(rk.Film):
    frame = vf.Film.frame

    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def plate(name, head, pieces):
            say(name, 0.0, None, title(head, 0))
            chain(name, [(0.0 if i is None else m(name, i) - 0.1, text, size, colour) for i, text, size, colour in pieces])

        plate("hook", "హరిశ్చంద్రుడు", [(None, "సత్యం కోసం\nఅన్నీ వదిలాడు!", 104, WHITE), (1, "భార్య... బిడ్డ...\nతనను కూడా!", 100, PINK),
                                      (2, "ఆ రాజు\nఎవరు?", 130, YELLOW)])
        plate("vamsha", "ఎక్కడి నుంచి?", [(None, "ఆయనే\nహరిశ్చంద్రుడు", 104, YELLOW), (1, "సూర్యవంశం\nఇక్ష్వాకు రాజు", 104, WHITE),
                                        (2, "త్రిశంకుడి\nకుమారుడు", 108, WHITE), (3, "శ్రీరాముడికి\nపూర్వీకుడు!", 112, YELLOW)])
        plate("why", "మీ సందేహం", [(None, "వంశవృక్షంలో\nపేరు లేదేం?", 104, PINK), (1, "అది వాల్మీకి\nరామాయణం జాబితా", 88, WHITE),
                                   (2, "పురాణాల్లో\nఉన్నాడు!", 116, YELLOW), (3, "గ్రంథాన్ని బట్టి\nపేర్లలో తేడా", 92, WHITE)])
        plate("family", "అయోధ్య", [(None, "భార్య\nచంద్రమతి", 108, WHITE), (1, "ప్రాణమైన కొడుకు\nరోహితుడు", 92, WHITE),
                                   (2, "సంతోషమైన\nరాజ్యం", 108, YELLOW)])
        plate("reason", "ఎందుకు అడిగాడు?", [(None, "విశ్వామిత్రుడు\nఎందుకు అడిగాడు?", 88, PINK), (1, "తపస్సుకు\nభంగం!", 120, WHITE),
                                          (2, "\"ఏది అడిగినా\nఇస్తాను\"", 104, YELLOW), (3, "ఇది ఒక పరీక్ష\n(దేవీ భాగవతం)", 84, WHITE)])
        plate("daanam", "మాట", [(None, "రాజ్యాన్నే\nఅడిగాడు!", 116, WHITE), (1, "ఇచ్చిన మాట!", 124, YELLOW),
                               (2, "రాజ్యమంతా\nఇచ్చేశాడు", 108, WHITE)])
        plate("kashi", "కాశీ", [(None, "దక్షిణ\nఇంకా బాకీ", 112, PINK), (1, "గడువు\nఒక్క నెల", 120, YELLOW),
                               (2, "కట్టుబట్టలతో\nనడక...", 104, WHITE)])
        plate("sold", "కష్టం", [(None, "భార్యా బిడ్డలు\nదూరమయ్యారు", 96, PINK), (1, "కంటతడితో\nవీడ్కోలు", 104, WHITE),
                               (2, "రాజు...\nకాటికాపరి!", 120, YELLOW)])
        plate("son", "విధి", [(None, "ఒక చీకటి\nరాత్రి...", 112, WHITE), (1, "అమ్మా... అని\nపిలిచే గొంతు\nమూగబోయింది", 92, PINK),
                             (2, "తల్లి గుండె\nపగిలింది", 112, PINK)])
        plate("test", "ధర్మం", [(None, "కన్నీళ్ళు\nఆగడం లేదు", 108, WHITE), (1, "ఎదురుగా\nకన్నకొడుకు...", 104, PINK),
                               (2, "గుండె పగిలినా\nధర్మం వీడలేదు!", 96, YELLOW)])
        plate("gods", "పరీక్ష", [(None, "దేవతలు\nదిగివచ్చారు!", 108, YELLOW), (1, "ఇదంతా\nఒక పరీక్ష", 112, WHITE),
                               (2, "బిడ్డ\nలేచాడు!", 140, YELLOW)])
        plate("heaven", "సత్య హరిశ్చంద్రుడు", [(None, "స్వర్గం\nపిలిచింది", 112, WHITE), (1, "\"నా ప్రజలు\nలేకుండా రాను\"", 100, YELLOW),
                                             (2, "సత్యమే\nఆయన పేరు", 116, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("పురాణ కథలు"), 0.2)
            say(end, 0.0, m(end, 1) - 0.1, vf.caption("మరిన్ని\nపురాణ కథల కోసం", 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    # ------------------------------------------------ sets
    def stage(self, k: float, look, a=(0.0, 1.9, 7.4), b=(0.0, 1.6, 6.2), aim=1.1) -> Shot:
        shot = Shot(mix(a, b, k), (0.0, aim, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.5)
        shot.look = look
        return shot

    def palace(self, shot, t):
        shot.add(self.ground("court", (224, 180, 124), (196, 150, 104)))
        shot.add(self.kept("city", lambda: put(vc.city(3), (0, 0, -4.5))))
        shot.add(vc.toran(t))

    def river(self, shot, t):
        shot.add(self.ground("ghat", (196, 164, 128), (170, 140, 108)))
        shot.add(self.kept("kashi", lambda: put(vc.city(7), (0, 0, -7.0))))
        shot.add(put(vc.flood(t), (0.0, -0.02, -3.2), 0.0, 0.55))

    def night(self, shot, t, fires=True):
        shot.add(self.ground("ghost", (98, 78, 92), (74, 58, 76)))
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("trees", self.woods))
        if fires:
            for i, (x, z, k) in enumerate(((-1.5, -2.2, 1.0), (1.6, -3.0, 0.9), (0.3, -4.6, 0.8))):
                shot.add(pyre(t + i * 2.3, (x, 0, z), k))
                shot.glows.append(((x, 0.45, z), 0.8, 0.45))

    def woods(self):
        s = Soup()
        for x, z, k in ((-2.6, -4.0, 1.3), (2.4, -5.0, 1.5), (-1.0, -7.0, 1.4), (3.4, -3.0, 1.0)):
            s.extend(tree((x, 0, z), k))
        return s

    def body(self, at=(0.0, 0.16, 0.9), k: float = 0.62) -> Soup:
        """the child lying still, covered to the chest with a white cloth"""
        x, y, z = at
        s = put(boy(0.0, crown_k=0, closed=True), (x + 0.85 * k, y, z), 0.0, k, roll=math.pi / 2)
        s.add(ball((x + 0.34 * k, y + 0.06, z + 0.02), (0.56 * k, 0.17 * k, 0.27 * k)), rgb(244, 240, 232))
        return s

    def bier(self, at=(0.0, 0.0, 0.6), high: float = 0.46) -> Soup:
        """the logs the child is laid on"""
        s = Soup()
        x, y, z = at
        for row in range(4):
            for dz in (-0.16, 0.0, 0.16):
                s.add(capsule((x - 0.56, y + 0.06 + row * high / 4, z + dz), (x + 0.56, y + 0.06 + row * high / 4, z + dz),
                              0.062, 0.062, sides=8), rgb(120 + 14 * (row % 2), 76, 44))
        return s

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        shot = self.stage(ease(u / d), vf.BLOOD, (-0.2, 1.0, 7.4), (0.0, 1.4, 5.8), 1.15)
        self.night(shot, t)
        shot.add(put(poor(t, "chest", "hold", keeper=True, nod=0.2), (0.0, 0, 0.4), 0.0, 1.0))
        return shot

    def shot_vamsha(self, t, u, d):
        sun_line, father, rama = self.mark("vamsha", 1), self.mark("vamsha", 2), self.mark("vamsha", 3)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.7, 6.6), (0.0, 1.5, 5.6), 1.1)
        shot.add(self.kept("cloud-v", lambda: vc.clouds_under(0.0, -0.02, 17, 24, -0.2, 2.2)))
        shot.add(vc.sun_disc(t, (0.0, 1.55, -0.9), 0.75))
        if u < father - 0.2:
            shot.add(put(king(t, "raise", "hold"), (0.0, 0, 0.3)))
        elif u < rama - 0.2:
            shot.add(put(king(t, "bless", "hold", beard=rgb(190, 186, 180), hair=rgb(190, 186, 180), moustache=rgb(190, 186, 180)),
                         (-0.6, 0, 0.1), 0.35, 0.95), put(king(t, "fold", "fold", cape=ROYAL), (0.6, 0, 0.4), -0.35, 0.92))
        else:
            ram = vc.person(t, "hold", "bless", skin=kc.BLUE_SKIN, dhoti=rgb(250, 196, 40), sash=ROYAL, crown_k=1.0, moustache=None,
                            garland=True)
            ram.extend(vc.bow(t))
            shot.add(vc.halo(t, (0.55, 1.45, -0.5), 0.7), put(ram, (0.55, 0, 0.2), -0.25, 1.0),
                     put(king(t, "fold", "fold"), (-0.65, 0, 0.4), 0.4, 0.9))
        return shot

    def shot_why(self, t, u, d):
        book, purana = self.mark("why", 1), self.mark("why", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.7, 6.6), (0.0, 1.5, 5.4), 1.05)
        shot.add(self.kept("cloud-v", lambda: vc.clouds_under(0.0, -0.02, 17, 24, -0.2, 2.2)))
        if u >= book - 0.2:
            shot.add(put(vc.rishi(t, "bless", "hold"), (-0.65, 0, 0.3), 0.4, 0.95))
        x = 0.0 if u < book - 0.2 else 0.62
        shot.add(put(king(t, "fold", "fold"), (x, 0, 0.3), -0.6 * x, 0.95))
        if u >= purana - 0.2:
            shot.add(vc.halo(t, (x, 1.5, -0.4), 0.75))
        return shot

    def shot_family(self, t, u, d):
        son, land = self.mark("family", 1), self.mark("family", 2)
        shot = self.stage(ease(u / d), DAY if u < land - 0.2 else vf.GOLDEN, (0.0, 1.8, 6.8), (0.0, 1.4, 5.0), 0.95)
        self.palace(shot, t)
        shot.add(put(king(t, "down", "bless"), (-0.65, 0, 0.1), 0.25, 0.95))
        shot.add(put(queen(t, smile=1.0), (0.68, 0, 0.15), -0.25, 1.0))
        if u >= son - 0.3:
            k = ease((u - son + 0.3) / 0.6)
            shot.add(put(boy(t, "raise", "raise", open_mouth=0.3), (0.0, 0.03 * abs(math.sin(t * 6)), 0.75), 0.0, 0.3 + 0.28 * k))
        if u >= land - 0.2:
            shot.add(cast.petals(u - land))
        return shot

    def shot_reason(self, t, u, d):
        hunt, sorry, devi = self.mark("reason", 1), self.mark("reason", 2), self.mark("reason", 3)
        if u < hunt - 0.2:  # the question
            shot = self.stage(ease(u / d), vf.BLOOD, (0.0, 1.6, 6.0), (0.0, 1.5, 5.0), 1.05)
            self.palace(shot, t)
            shot.add(put(vc.rishi(t, "point", "hold", angry=True), (0.0, 0, 0.4), 0.0, 1.05))
        elif u < sorry - 0.2:  # the hunt: a woman's cry, and the king runs into the sage's penance
            k = ease((u - hunt + 0.2) / max(sorry - hunt, 0.1))
            shot = self.stage(k, vf.BLOOD, (0.0, 1.8, 7.0), (0.0, 1.5, 5.8), 1.05)
            self.night(shot, t, fires=False)
            ram = king(t, "hold", "raise", open_mouth=0.2)
            ram.extend(vc.bow(t))
            shot.add(put(ram, (-1.0 + 0.55 * k, 0.04 * abs(math.sin(t * 7)), 0.4), 0.5, 0.92))
            shot.add(put(vc.rishi(t, "fold", "fold", closed=True), (0.75, 0, 0.0), -0.4, 0.92), vc.halo(t, (0.75, 1.35, -0.4), 0.6))
        elif u < devi - 0.2:  # the apology and the promise
            shot = self.stage(ease(u / d), vf.BLOOD, (0.1, 1.7, 6.4), (0.0, 1.4, 5.2), 1.0)
            self.night(shot, t, fires=False)
            shot.add(put(vc.rishi(t, "raise", "hold", angry=True), (-0.68, 0, 0.3), 0.55, 0.98))
            shot.add(put(king(t, "fold", "fold", nod=0.3), (0.66, 0, 0.35), -0.55, 0.92))
        else:  # the two sages in heaven
            shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.7, 6.6), (0.0, 1.5, 5.4), 1.05)
            shot.add(self.kept("cloud-v", lambda: vc.clouds_under(0.0, -0.02, 17, 24, -0.2, 2.2)))
            shot.add(put(vc.rishi(t, "bless", "hold", dhoti=rgb(244, 240, 232), open_mouth=0.3 * abs(math.sin(t * 8))), (-0.65, 0, 0.3), 0.45, 0.95))
            shot.add(put(vc.rishi(t, "point", "hold", angry=True), (0.65, 0, 0.3), -0.45, 0.95))
        return shot

    def shot_daanam(self, t, u, d):
        word, gave = self.mark("daanam", 1), self.mark("daanam", 2)
        shot = self.stage(ease(u / d), vf.BLOOD if u < word - 0.2 else vf.GOLDEN, (0.2, 1.7, 6.6), (-0.1, 1.5, 5.4), 1.05)
        self.palace(shot, t)
        shot.add(put(vc.rishi(t, "point" if u < word else "raise", "hold", angry=u < word, open_mouth=0.3 * abs(math.sin(t * 8)) if u < word else 0.0),
                     (-0.68, 0, 0.35), 0.6, 0.98))
        if u < gave - 0.2:
            shot.add(put(king(t, "chest", "fold"), (0.66, 0, 0.3), -0.55, 0.95))
        else:
            k = ease((u - gave + 0.2) / 0.8)
            shot.add(put(vc.person(t, "hold", "hold", dhoti=rgb(250, 196, 40), sash=ROYAL, crown_k=0, nod=0.25), (0.66, 0, 0.3), -0.55, 0.95))
            crown = Soup()
            at = v3(0.45 - 0.75 * k, 1.05 + 0.25 * math.sin(math.pi * k), 0.75)
            crown.add(frustum(tuple(at), tuple(at + v3(0, 0.16, 0)), 0.14, 0.10, sides=12), rgb(250, 200, 50))
            for i in range(6):
                a = i * math.tau / 6
                crown.add(bead(at + v3(math.cos(a) * 0.10, 0.20, math.sin(a) * 0.10), 0.028), rgb(255, 224, 90))
            crown.add(frustum(tuple(at + v3(0, 0.16, 0)), tuple(at + v3(0, 0.34, 0)), 0.07, 0.004, sides=10), rgb(250, 200, 50))
            crown.add(bead(at + v3(0, 0.08, 0.13), 0.04), rgb(220, 30, 50))
            shot.add(crown)
            shot.glows.append((tuple(at + v3(0, 0.1, 0)), 0.3, 0.7))
        return shot

    def shot_kashi(self, t, u, d):
        walk = self.mark("kashi", 2)
        shot = self.stage(ease(u / d), vf.BLOOD if u < walk - 0.2 else vf.GOLDEN, (0.0, 1.9, 7.2), (0.0, 1.5, 5.8), 0.95)
        self.river(shot, t)
        if u < walk - 0.2:
            shot.add(put(vc.rishi(t, "point", "hold", angry=True), (-0.75, 0, 0.2), 0.55, 1.0))
            shot.add(put(poor(t, "fold", "fold", nod=0.25), (0.62, 0, 0.35), -0.5, 0.95))
        else:
            go = ease((u - walk + 0.2) / max(1.0, d - walk))
            step = t * 6
            shot.add(put(poor(t, "down", "down", step=step), (-0.85 + 0.8 * go, 0, 0.35), 0.45, 0.92))
            shot.add(put(queen(t, royal=False, sad=0.7, smile=0.1, walk=step, legs="stand"), (0.05 + 0.7 * go, 0, 0.3), 0.35, 0.95))
            shot.add(put(boy(t, "hold", "down", crown_k=0, step=step + 1.5), (-0.35 + 0.75 * go, 0, 0.85), 0.4, 0.55))
        return shot

    def shot_sold(self, t, u, d):
        bye, keeper = self.mark("sold", 1), self.mark("sold", 2)
        if u < keeper - 0.2:
            shot = self.stage(ease(u / d), vf.BLOOD, (0.0, 1.8, 6.8), (0.0, 1.5, 5.6), 0.95)
            self.river(shot, t)
            apart = ease((u - bye + 0.2) / 1.6)
            shot.add(put(poor(t, "out", "raise" if u >= bye else "down", nod=0.15), (-0.5 - 0.28 * apart, 0, 0.35), 0.55, 0.95))
            shot.add(put(queen(t, royal=False, sad=0.9, smile=0.0, tears=0.9, left="chest", turn=-0.35), (0.28 + 0.34 * apart, 0, 0.25), -0.2, 0.97))
            shot.add(put(boy(t, "raise", "down", crown_k=0), (0.5 + 0.26 * apart, 0, 0.8), -0.9, 0.55))
        else:
            shot = self.stage(ease(u / d), vf.COSMIC, (0.0, 1.4, 6.6), (0.0, 1.3, 4.8), 1.05)
            self.night(shot, t)
            shot.add(put(poor(t, "down", "hold", keeper=True), (0.0, 0, 0.45), 0.0, 1.0))
        return shot

    def shot_son(self, t, u, d):
        death, mother = self.mark("son", 1), self.mark("son", 2)
        if u < mother - 0.3:
            shot = self.stage(ease(u / d), vf.COSMIC, (0.1, 2.0, 6.4), (-0.1, 1.5, 4.8), 0.05)
            self.night(shot, t, fires=False)
            shot.add(put(tree((0, 0, 0), 1.25), (-1.1, 0, -0.5)))
            if u < death:
                shot.add(put(boy(t, "hold", "out", crown_k=0), (0.1, 0, 0.5), -0.2, 0.62))
            else:
                shot.add(self.body())
            slide = u * 0.22
            shot.add(put(gf.naga(t, (0.0, 0.0, 0.0), gf.NAGA[1], 0.4, 0.8), (0.95 + slide, 0.0, 0.55), -0.5, 0.7))
        else:
            shot = self.stage(ease((u - mother) / 3.0), vf.BLOOD, (0.3, 1.7, 6.4), (0.0, 1.3, 5.0), 0.8)
            self.night(shot, t)
            walk = ease((u - mother + 0.3) / 2.0)
            x = 1.2 - 1.15 * walk
            shot.add(put(queen(t, royal=False, sad=1.0, smile=0.0, tears=1.0, nod=0.25, left="hold", right="hold",
                               walk=0.0 if walk > 0.98 else t * 5), (x, 0, 0.25), -0.35 * (1 - walk), 1.0))
            shot.add(self.body((x - 0.18, 0.78, 0.66), 0.50))
        return shot

    def shot_test(self, t, u, d):
        front, firm = self.mark("test", 1), self.mark("test", 2)
        shot = self.stage(ease(u / d), vf.BLOOD if u < firm - 0.2 else vf.COSMIC, (0.0, 1.9, 6.8), (0.0, 1.6, 5.6), 0.55)
        self.night(shot, t)
        shot.add(self.bier((-0.02, 0.0, 0.7)), self.body((-0.02, 0.60, 0.7)))
        shot.add(put(queen(t, royal=False, sad=1.0, smile=0.0, tears=1.0, legs="kneel", nod=0.2, left="hold" if u < front else "chest",
                           right="chest"), (0.7, 0, 0.35), -0.55, 1.0))
        shot.add(put(poor(t, "chest", "hold" if u < firm - 0.2 else "out", keeper=True, nod=0.3 if u < firm - 0.2 else 0.0,
                          turn=0.0), (-0.75, 0, 0.25), 0.5, 1.0))
        return shot

    def shot_gods(self, t, u, d):
        test, alive = self.mark("gods", 1), self.mark("gods", 2)
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.9, 7.6), (0.0, 1.7, 6.4), 1.15)
        self.night(shot, t, fires=False)
        down = ease(u / 1.6)
        for i, (x, cloth) in enumerate(((-1.05, (60, 90, 190)), (0.0, (236, 236, 230)), (1.05, (60, 150, 100)))):
            y = 1.15 + 1.6 * (1 - down) + 0.05 * math.sin(t * 2 + i)
            god = vc.person(t, "bless", "bless" if i == 1 else "hold", dhoti=rgb(*cloth), sash=rgb(250, 210, 70), crown_k=1.0, garland=True)
            shot.add(vc.halo(t, (x, y + 0.85, -1.4), 0.5), put(god, (x, y, -1.2), -0.15 * x, 0.68))
        shot.add(put(poor(t, "fold", "fold", keeper=True), (-0.78, 0, 0.55), 0.45, 0.88))
        shot.add(put(queen(t, royal=False, smile=1.0 if u >= alive else 0.2, sad=0.0 if u >= alive else 0.6, tears=0.7, left="chest"),
                     (0.8, 0, 0.5), -0.45, 0.9))
        if u < alive - 0.2:
            shot.add(self.body((0.0, 0.14, 1.05), 0.55))
        else:
            k = ease((u - alive + 0.2) / 0.7)
            shot.add(put(boy(t, "raise", "raise", open_mouth=0.3), (0.0, 0, 0.95), 0.0, 0.58))
            shot.glows.append(((0.0, 0.7, 0.9), 1.2, 0.9 * (1 - k) + 0.2))
            shot.add(cast.petals((u - alive) * 1.2))
        return shot

    def shot_heaven(self, t, u, d):
        mine, name = self.mark("heaven", 1), self.mark("heaven", 2)
        shot = self.stage(ease(u / d), vf.COSMIC if u < name - 0.2 else vf.GOLDEN, (0.0, 1.9, 7.2), (0.0, 1.6, 5.8), 1.15)
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-h", lambda: vc.clouds_under(0.0, -0.05, 14, 24, -0.2, 2.2)))
        shot.add(vc.halo(t, (0.0, 1.7, -0.9), 1.05))
        shot.add(put(king(t, "chest", "out" if u < name - 0.2 else "bless"), (0.0, 0, 0.45), 0.0, 1.0))
        if mine - 0.3 <= u:
            k = ease((u - mine + 0.3) / 0.8)
            for i, (x, z, colour) in enumerate(((-1.05, -0.2, (40, 110, 160)), (1.05, -0.2, (170, 70, 40)), (-0.75, -0.9, (90, 130, 60)),
                                                (0.75, -0.9, (130, 60, 130)))):
                folk = vc.person(t + i, "fold", "fold", dhoti=rgb(*colour), sash=rgb(240, 220, 180), crown_k=0)
                shot.add(put(folk, (x, -0.9 * (1 - k), z), -0.3 * np.sign(x), 0.78))
        if u >= name - 0.2:
            shot.add(cast.petals((u - name) * 1.2))
        return shot

    def ending(self, t, u, d) -> Shot:
        shot = self.stage(ease(u / d), vf.GOLDEN, (0.0, 1.9, 7.0), (0.0, 1.5, 5.6), 1.05)
        self.palace(shot, t)
        shot.add(put(king(t, "fold", "fold"), (-0.55, 0, 0.3), 0.2, 0.95))
        shot.add(put(queen(t, smile=1.0, right="raise"), (0.6, 0, 0.25), -0.25, 1.0))
        shot.add(put(boy(t, "fold", "fold"), (0.05, 0, 0.8), 0.0, 0.58))
        shot.add(cast.petals(u * 0.9))
        return shot

    shot_end_yt = shot_end_meta = ending

    def over_end_meta(self, image, t, u, d):
        rk.rising_hearts(image, t, 14)

    over_end_yt = over_end_meta


def score(film: Film, seconds: float) -> np.ndarray:
    """our own music under the tense scenes"""
    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    dark, bright = ("Dm", "Bb", "Gm", "Am"), ("F", "C", "Dm", "Bb")
    p = trance.Part
    parts = [
        p(0.0, cut("vamsha"), dark, pad=1.0, bright=(0.3, 0.7), arp=0.4, bass=0.6, beat="build"),
        p(cut("vamsha"), cut("daanam"), bright, pad=1.0, bright=(0.4, 0.7), arp=0.4, step=2),
        p(cut("daanam"), cut("sold"), dark, pad=1.0, bright=(0.25, 0.6), arp=0.35, step=2),
        p(cut("sold"), cut("gods"), dark, pad=1.2, bright=(0.15, 0.4), arp=0.2, step=2),
        p(cut("gods"), seconds, bright, pad=1.1, bright=(0.45, 0.85), arp=0.6, bass=0.4),
    ]
    hits = [("impact", 0.02, 0.6), ("impact", cut("son") + film.mark("son", 1), 0.6),
            ("swell", cut("gods") - 0.8, 1.2), ("crash", cut("gods") + film.mark("gods", 2), 0.4)]
    return trance.render(seconds, parts, hits)


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def level(x: np.ndarray) -> np.ndarray:
        return x * (10 ** (-20.0 / 20) / (float(np.sqrt(np.mean(x**2))) or 1.0))

    temple = level(gf.bed(rate, n))
    own = score(film, n / rate)[:n]
    own = level(np.pad(own, ((0, n - len(own)), (0, 0))))
    share = np.zeros(n, np.float32)  # 1 where the Mahanavi music plays
    for name in ("vamsha", "family", "sold", "son", "test", "gods", "heaven", film.order[-1]):
        a = int(film.cut(name) * rate)
        share[a: a + int(film.span(name) * rate) + 1] = 1.0
    k = int(0.6 * rate)
    run = np.concatenate([[0.0], np.cumsum(share, dtype=np.float64)])
    share = ((run[np.minimum(n, np.arange(n) + k // 2)] - run[np.maximum(0, np.arange(n) - k // 2)]) / k).astype(np.float32)
    share = np.clip(share, 0, 1)[:, None]
    tune = temple * share + own * (1 - share)
    tune *= af.ducking(tune, voice, rate, under=9.0)[:, None]
    extra = np.zeros(n, np.float32)

    def lay(at: float, piece: np.ndarray, level: float) -> None:
        a = int(max(0.0, at) * rate)
        if a < n:
            extra[a: a + len(piece)] += piece[: n - a] * level

    def hearts(a: float, b: float, every: float, level: float) -> None:
        while a < b:
            lay(a, rk.thump(rate, 98), level)
            lay(a + 0.27, rk.thump(rate, 122), level * 0.75)
            a += every

    hearts(film.cut("hook"), film.cut("vamsha") - 0.3, 0.85, 0.40)
    hearts(film.cut("son") + 0.3, film.cut("son") + film.mark("son", 1), 0.60, 0.40)
    hearts(film.cut("test"), film.cut("gods") - 0.3, 0.95, 0.40)
    both = voice + extra
    track = tune + np.stack([both + 0.10 * af.room(voice, rate, 41), both + 0.10 * af.room(voice, rate, 42)], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    track = 0.92 * np.tanh(track / 0.92)
    return track.astype(np.float32), rate


af.Film, af.soundtrack = Film, soundtrack

if __name__ == "__main__":
    raise SystemExit(af.main())
