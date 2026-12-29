"""Why tell the truth: Nandini the cow and the tiger (Skanda Purana, Nagara Khanda, chapters 50-51)."""
from __future__ import annotations

import math

import numpy as np

from channels.stories.toon import cast
from channels.stories.toon import upamanyu_cast as uc
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import about
from channels.stories.toon.engine import Soup, ball, capsule, rgb, rx, torus, tube, v3
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.katha_film import Base
from channels.stories.toon.ravana_film import GOLD
from channels.stories.toon.shore import DAY, DUSK


def tiger(t: float, bow: float = 0.0, roar: float = 0.0) -> Soup:
    """head towards +z, about as long as the cow"""
    s = Soup()
    orange, black, white, pink = rgb(232, 134, 34), rgb(38, 24, 18), rgb(248, 238, 220), rgb(232, 130, 128)
    body = s.add(ball((0, 0.52, -0.10), (0.24, 0.23, 0.50), detail=(30, 20)), orange)
    s.add(ball((0, 0.43, -0.06), (0.18, 0.15, 0.40)), white)
    for dz in (-0.34, -0.22, -0.10, 0.02, 0.14, 0.26):
        k = math.sqrt(1 - (dz / 0.50) ** 2)
        s.add(torus((0, 0.52, -0.10 + dz), 0.236 * k, 0.017, rx(math.pi / 2), n=30, k=6, arc=math.pi + 0.5, start=math.pi - 0.25),
              black)
    for z in (0.22, -0.42):
        for sx in (-1, 1):
            leg = s.add(capsule((sx * 0.16, 0.44, z), (sx * 0.17, 0.08, z + 0.03), 0.095, 0.062), orange)
            s.add(ball((sx * 0.17, 0.05, z + 0.07), (0.080, 0.050, 0.100)), white, oid=leg)
            for y in (0.20, 0.30):
                s.add(torus((sx * 0.168, y, z + 0.02), 0.072 + (y - 0.2) * 0.12, 0.011, n=24, k=5), black)
    h = Soup()
    h.add(capsule((0, 0.58, 0.26), (0, 0.72, 0.46), 0.17, 0.15, sides=18), orange)
    h.add(ball((0, 0.80, 0.54), (0.200, 0.180, 0.170)), orange)
    for sx in (-1, 1):
        h.add(ball((sx * 0.140, 0.955, 0.500), (0.062, 0.066, 0.030)), orange)
        h.add(ball((sx * 0.140, 0.952, 0.525), (0.034, 0.038, 0.014)), black)
        h.add(ball((sx * 0.130, 0.735, 0.640), (0.085, 0.066, 0.070)), white)
        h.add(ball((sx * 0.082, 0.845, 0.686), (0.042, 0.040, 0.022)), white)
        h.add(ball((sx * 0.082, 0.842, 0.710), (0.022, 0.026, 0.010)), black if bow > 0.5 else rgb(120, 90, 10))
        h.add(ball((sx * 0.078, 0.852, 0.720), (0.006, 0.006, 0.004)), white)
        h.add(tube([v3(sx * 0.040, 0.900, 0.690), v3(sx * 0.090, 0.915 - 0.02 * (1 - bow), 0.685), v3(sx * 0.140, 0.935, 0.655)],
                   0.010, sides=6), black)
        for k in range(3):
            h.add(tube([v3(sx * 0.175, 0.760 - k * 0.030, 0.660), v3(sx * 0.205, 0.770 - k * 0.040, 0.590),
                        v3(sx * 0.200, 0.780 - k * 0.050, 0.540)], 0.008, sides=5), black)
            h.add(capsule((sx * 0.14, 0.745 - k * 0.018, 0.695), (sx * 0.28, 0.750 - k * 0.035, 0.690), 0.0026, 0.0012, sides=5),
                  white)
        h.add(tube([v3(sx * 0.020, 0.975, 0.575), v3(sx * 0.052, 0.945, 0.640), v3(sx * 0.030, 0.915, 0.680)], 0.009, sides=5),
              black)
    h.add(ball((0, 0.772, 0.718), (0.040, 0.030, 0.024)), pink)
    open_ = 0.085 * roar * (0.8 + 0.2 * math.sin(t * 14))
    h.add(ball((0, 0.680 - open_, 0.645), (0.085, 0.040, 0.066)), white)
    if roar > 0.05:
        h.add(ball((0, 0.700 - open_ * 0.5, 0.655), (0.070, open_ * 0.65, 0.052)), rgb(110, 20, 24))
        for sx in (-1, 1):
            h.add(capsule((sx * 0.045, 0.722, 0.710), (sx * 0.045, 0.680, 0.712), 0.013, 0.003, sides=6), white)
    s.extend(h.moved(about((0, 0.62, 0.28), rx(0.55 * bow))))
    swish = 0.18 * math.sin(t * (4.0 - 2.5 * bow))
    path = [v3(0, 0.58, -0.56), v3(swish * 0.3, 0.50, -0.76), v3(swish * 0.7, 0.60, -0.90), v3(swish, 0.80, -0.92)]
    s.add(tube(path, [0.055, 0.045, 0.040, 0.035], sides=10), orange)
    s.add(ball(path[-1], (0.040, 0.050, 0.040)), black)
    del body
    return s


def calf(t):
    return uc.cow(t + 1.7, calf=True)


class Film(Base):
    trial = ("trap", "plea", "calf", "stop")

    def wood(self, shot, t):
        shot.add(self.kept("forest", self.forest))

    def pair(self, shot, t, *, gap=0.0, bow=0.0, roar=0.0):
        shot.add(put(uc.cow(t), (-0.66 - gap, 0, 0.1), 1.05, 0.90))
        shot.add(put(tiger(t, bow, roar), (0.66 + gap, 0, 0.2), -1.0, 1.0))

    def shot_hook(self, t, u, d):
        truth = self.mark("hook", 2)
        shot = self.cam(t, u, d, DUSK if u < truth - 0.2 else vf.GOLDEN, a=(0.0, 1.5, 6.4), b=(0.0, 1.4, 5.4))
        self.wood(shot, t)
        self.pair(shot, t, roar=1.0 if u < truth - 0.2 else 0.0, bow=1.0 if u > truth + 0.6 else 0.0)
        return shot

    def shot_trap(self, t, u, d):
        roar = self.mark("trap", 2)
        shot = self.cam(t, u, d, DAY if u < roar - 0.2 else DUSK)
        self.wood(shot, t)
        near = ease((u - self.mark("trap", 1) + 0.3) / 1.2)
        shot.add(put(uc.cow(t), (-0.66, 0, 0.1), 1.05, 0.90))
        shot.add(put(tiger(t, roar=1.0 if u > roar - 0.2 else 0.0), (2.6 - 1.95 * near, 0, 0.2), -1.0, 1.0))
        return shot

    def shot_plea(self, t, u, d):
        laugh = self.mark("plea", 2)
        shot = self.cam(t, u, d, DUSK, a=(-0.5, 1.5, 5.8), b=(0.4, 1.5, 5.4))
        self.wood(shot, t)
        self.pair(shot, t, roar=0.7 if u > laugh - 0.2 else 0.0)
        return shot

    def shot_calf(self, t, u, d):
        cry = self.mark("calf", 1)
        shot = self.cam(t, u, d, vf.GOLDEN if u < cry - 0.2 else DUSK, a=(0.0, 1.35, 4.9), b=(0.0, 1.2, 4.2))
        self.wood(shot, t)
        shot.add(put(uc.cow(t), (-0.45, 0, 0.0), 1.0, 0.95))
        shot.add(put(calf(t), (0.55, 0, 0.45), -0.9, 1.15))
        return shot

    def shot_stop(self, t, u, d):
        word, go = self.mark("stop", 1), self.mark("stop", 2)
        shot = self.cam(t, u, d, DUSK)
        self.wood(shot, t)
        walk = max(0.0, u - go + 0.2) * 0.45
        shot.add(put(uc.cow(t), (0.05 + walk, 0, 0.35), 1.35 if u > go - 0.2 else 0.2, 0.95))
        shot.add(put(uc.cow(t + 0.8), (-1.15, 0, -0.5), 0.7, 0.80), put(calf(t), (-0.62, 0, 0.55), 0.9, 1.0))
        del word
        return shot

    def shot_back(self, t, u, d):
        bow = self.mark("back", 2)
        shot = self.cam(t, u, d, DUSK if u < bow - 0.2 else vf.GOLDEN)
        self.wood(shot, t)
        self.pair(shot, t, bow=ease((u - bow + 0.3) / 0.8))
        return shot

    def shot_free(self, t, u, d):
        king = self.mark("free", 2)
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.4), b=(0.0, 1.55, 5.4))
        self.wood(shot, t)
        shot.add(put(uc.linga(), (0.0, 0, -0.55), 0.0, 1.5), vc.halo(t, (0.0, 0.75, -0.8), 0.55))
        shot.add(put(uc.cow(t), (-0.88, 0, 0.15), 1.05, 0.88))
        if u < king - 0.2:
            shot.add(put(tiger(t, bow=1.0), (0.82, 0, 0.25), -1.0, 0.95))
        else:
            shot.add(put(vc.person(t, "chest", "bless", dhoti=rgb(60, 70, 160), sash=GOLD, garland=True), (0.70, 0, 0.3), -0.4, 1.05))
            shot.add(vc.halo(t, (0.70, 1.75, -0.2), 0.45), cast.petals((u - king) * 0.9))
        return shot

    def shot_why(self, t, u, d):
        stand = self.mark("why", 2)
        shot = self.cam(t, u, d, DUSK if u < stand - 0.2 else vf.GOLDEN, a=(0.3, 1.4, 5.4), b=(-0.2, 1.45, 4.8))
        self.wood(shot, t)
        shot.add(put(uc.cow(t), (-0.30, 0, 0.1), 0.55, 1.0), put(calf(t), (0.55, 0, 0.55), -0.5, 1.1))
        shot.add(vc.halo(t, (-0.05, 1.05, -0.5), 0.75))
        if u > stand - 0.2:
            shot.add(cast.petals((u - stand) * 0.9))
        return shot

    def shot_end_meta(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.5, 5.4), b=(0.0, 1.6, 6.2))
        self.wood(shot, t)
        shot.add(put(uc.cow(t), (-0.45, 0, 0.1), 0.7, 0.95), put(calf(t), (0.50, 0, 0.5), -0.6, 1.1))
        shot.add(vc.halo(t, (0.0, 1.1, -0.6), 0.85), cast.petals(u * 0.9))
        return shot

    def cover_shot(self):
        shot = Shot((0.0, 1.45, 5.0), (0.0, 0.85, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = DUSK
        self.wood(shot, 1.0)
        self.pair(shot, 1.0, gap=-0.04, roar=1.0)
        return shot
