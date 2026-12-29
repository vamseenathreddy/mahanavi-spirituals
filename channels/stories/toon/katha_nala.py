"""Sets of Nala and Damayanti (Mahabharata, Vana Parva)."""
from __future__ import annotations

import math

from channels.stories.toon import cast
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, capsule, rgb, tube, v3
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.katha_film import Base
from channels.stories.toon.ravana_film import GOLD, woman
from channels.stories.toon.shore import DAY, DUSK


def damayanti(t, **kw):
    return woman(t, (200, 40, 110), (60, 40, 130), **kw)


def nala(t, left="down", right="down", **kw):
    return vc.person(t, left, right, dhoti=rgb(232, 170, 40), sash=rgb(160, 30, 40), **kw)


def swan(t: float) -> Soup:
    """a golden swan about 0.6 long, head towards +x"""
    s = Soup()
    body, beak = rgb(255, 204, 70), rgb(226, 96, 30)
    s.add(ball((0, 0, 0), (0.26, 0.15, 0.15)), body)
    s.add(tube([v3(0.18, 0.04, 0), v3(0.30, 0.14, 0), v3(0.27, 0.28, 0), v3(0.33, 0.36, 0)], [0.07, 0.045, 0.040, 0.045], sides=12),
          body)
    s.add(ball((0.35, 0.37, 0), (0.065, 0.055, 0.055)), body)
    s.add(capsule((0.40, 0.36, 0), (0.50, 0.33, 0), 0.022, 0.008, sides=8), beak)
    for sz in (-1, 1):
        s.add(ball((0.385, 0.385, sz * 0.045), (0.011, 0.011, 0.011)), rgb(30, 20, 16))
        lift = 0.10 + 0.16 * math.sin(t * 7)
        s.add(tube([v3(0.06, 0.06, sz * 0.10), v3(-0.04, 0.06 + lift * 0.6, sz * 0.30), v3(-0.20, 0.03 + lift, sz * 0.46)],
                   [0.09, 0.07, 0.006], sides=10, flat_axis=(0, 1, 0), flat=0.25), rgb(255, 224, 130))
    s.add(tube([v3(-0.22, 0.02, 0), v3(-0.34, 0.09, 0), v3(-0.40, 0.17, 0)], [0.07, 0.035, 0.003], sides=8), body)
    return s


class Film(Base):
    trial = ("gods", "test")

    def garden(self, shot, t):
        shot.add(self.kept("forest", self.forest))

    def shot_hook(self, t, u, d):
        bird = self.mark("hook", 1)
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.55, 6.8), b=(0.0, 1.55, 5.8))
        self.garden(shot, t)
        shot.add(put(nala(t, "chest", "down"), (-0.75, 0, 0.1), 0.35, 1.0), put(damayanti(t), (0.75, 0, 0.45), -0.35, 1.08))
        if u > bird - 0.3:
            x = -0.7 + 1.0 * ease((u - bird + 0.3) / 1.8)
            shot.add(put(swan(t), (x, 1.95 + 0.08 * math.sin(t * 3), 0.3), 0.0, 1.0), vc.halo(t, (x, 1.95, -0.2), 0.45))
        return shot

    def shot_swan(self, t, u, d):
        free, go = self.mark("swan", 1), self.mark("swan", 2)
        shot = self.cam(t, u, d, DAY)
        self.garden(shot, t)
        shot.add(put(nala(t, "hold", "hold" if u < free else "raise"), (-0.55, 0, 0.3), 0.4, 1.05))
        fly = ease((u - free - 0.3) / 1.6)
        away = ease((u - go) / 1.8)
        at = (0.05 + 0.35 * fly + 1.3 * away, 0.95 + 0.95 * fly + 0.2 * away, 0.65)
        shot.add(put(swan(t), at, 0.0, 0.95))
        return shot

    def shot_message(self, t, u, d):
        tell, love = self.mark("message", 1), self.mark("message", 2)
        shot = self.cam(t, u, d, DUSK if u < love - 0.2 else vf.GOLDEN)
        self.court(shot, t)
        shot.add(put(damayanti(t), (-0.45, 0, 0.45), 0.35, 1.15))
        shot.add(put(swan(t), (0.55, 1.25 + 0.06 * math.sin(t * 3), 0.6), math.pi, 1.0))
        if u > love - 0.2:
            shot.add(cast.petals(u * 0.8), vc.halo(t, (-0.45, 1.8, -0.2), 0.55))
        return shot

    def five(self, shot, t, real_lit: bool, floating: bool, spread: float = 1.0):
        spots = ((-1.25, -0.55), (-0.66, -0.05), (0.0, 0.45), (0.66, -0.05), (1.25, -0.55))
        for i, (x, z) in enumerate(spots):
            god = i != 2
            high = 0.16 + 0.03 * math.sin(t * 2 + i) if god and floating else 0.0
            shot.add(put(nala(t, "chest", "down"), (x * spread, high, z), -x * 0.18, 0.80))
            if god and floating:
                shot.add(vc.halo(t, (x * spread, 1.55, z - 0.35), 0.34))
        if real_lit:
            shot.add(cast.petals(t * 0.7))

    def shot_gods(self, t, u, d):
        same = self.mark("gods", 1)
        shot = self.cam(t, u, d, vf.COSMIC if u < same - 0.2 else vf.GOLDEN, a=(0.0, 1.8, 8.0), b=(0.0, 1.7, 7.2))
        self.court(shot, t)
        if u < same - 0.2:
            shot.add(put(vc.person(t, "bless", "raise", dhoti=rgb(46, 76, 160), sash=GOLD, garland=True), (-0.75, 0.1, 0.0), 0.2, 0.9))
            shot.add(put(vc.person(t + 1, "hold", "bless", skin=rgb(232, 130, 70), dhoti=rgb(180, 40, 30), sash=GOLD), (0.0, 0.1, 0.3), 0.0, 0.9))
            shot.add(put(vc.person(t + 2, "bless", "hold", skin=rgb(130, 170, 210), dhoti=rgb(30, 130, 90), sash=GOLD), (0.75, 0.1, 0.0), -0.2, 0.9))
        else:
            self.five(shot, t, False, False)
        return shot

    def shot_test(self, t, u, d):
        look, shadow = self.mark("test", 1), self.mark("test", 2)
        shot = self.cam(t, u, d, vf.NIGHT if u < look - 0.2 else DUSK, a=(0.0, 1.8, 7.8), b=(0.0, 1.7, 6.8))
        self.court(shot, t)
        if u < look - 0.2:
            shot.add(put(damayanti(t, sad=0.4), (0.0, 0, 0.6), 0.0, 1.15), vc.halo(t, (0.0, 1.75, 0.0), 0.55))
        else:
            self.five(shot, t, u > shadow - 0.2, True)
        return shot

    def pair(self, shot, t, garland=True):
        shot.add(put(nala(t, "chest", "bless", garland=garland), (0.45, 0, 0.35), -0.3, 1.05))
        shot.add(put(damayanti(t), (-0.42, 0, 0.45), 0.35, 1.08))

    def shot_garland(self, t, u, d):
        bless, later = self.mark("garland", 1), self.mark("garland", 2)
        shot = self.cam(t, u, d, vf.GOLDEN if u < later - 0.2 else DUSK)
        if u < later - 0.2:
            self.court(shot, t)
        else:
            self.garden(shot, t)
        self.pair(shot, t, u > 0.9)
        if bless - 0.2 < u < later - 0.2:
            shot.add(vc.halo(t, (0.0, 1.8, -0.7), 0.95))
        shot.add(cast.petals(u * 0.8))
        return shot

    def shot_end_meta(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.0), b=(0.0, 1.7, 6.6))
        self.garden(shot, t)
        self.pair(shot, t)
        shot.add(vc.halo(t, (0.0, 1.75, -0.6), 0.9), cast.petals(u * 0.9))
        return shot

    def cover_shot(self):
        shot = Shot((0.0, 1.7, 7.0), (0.0, 1.0, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.court(shot, 1.0)
        self.five(shot, 1.0, False, True, 0.95)
        return shot
