"""Sets of Savitri and Satyavan (Mahabharata, Vana Parva)."""
from __future__ import annotations

import math

from channels.stories.toon import cast
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import rgb, rz, torus
from channels.stories.toon.film import Shot, put, ease
from channels.stories.toon.katha_film import Base
from channels.stories.toon.ravana_film import DARK, GOLD, woman
from channels.stories.toon.shore import DAY, DUSK


def savitri(t, **kw):
    return woman(t, (196, 40, 48), (40, 120, 90), **kw)


def satyavan(t, left="down", right="down", **kw):
    return vc.person(t, left, right, dhoti=rgb(214, 132, 44), sash=rgb(46, 110, 70), crown_k=0, **kw)


def yama(t, left="hold", right="raise"):
    s = vc.person(t, left, right, skin=rgb(74, 112, 96), dhoti=rgb(150, 26, 34), sash=GOLD, moustache=DARK, angry=True,
                  crown_k=1.15, garland=True)
    s.add(torus((0.36, 1.50, 0.10), 0.17, 0.022, rz(0.35 + 0.1 * math.sin(t * 2)), n=28, k=6), rgb(230, 190, 80))  # the noose
    return s


class Film(Base):
    trial = ("narada", "day", "follow")

    def wood(self, shot, t):
        shot.add(self.kept("forest", self.forest))

    def shot_hook(self, t, u, d):
        she = self.mark("hook", 2)
        shot = self.cam(t, u, d, DUSK if u < she - 0.2 else vf.GOLDEN, a=(0.0, 1.5, 6.6), b=(0.0, 1.55, 5.6))
        self.wood(shot, t)
        if u < she - 0.2:
            shot.add(put(yama(t), (0.55, 0, -0.1), -0.3, 1.05), put(savitri(t), (-0.55, 0, 0.45), 0.5, 1.02))
        else:
            shot.add(put(savitri(t), (0.0, 0, 0.45), 0.0, 1.15), vc.halo(t, (0.0, 1.7, -0.3), 0.6))
            shot.add(cast.petals(u * 0.8))
        return shot

    def shot_choose(self, t, u, d):
        wood, love = self.mark("choose", 1), self.mark("choose", 2)
        if u < wood - 0.2:
            shot = self.cam(t, u, d, vf.GOLDEN)
            self.court(shot, t)
            shot.add(put(savitri(t), (-0.5, 0, 0.45), 0.25, 1.08))
            shot.add(put(vc.person(t, "bless", "hold", dhoti=rgb(46, 76, 160), sash=GOLD, garland=True), (0.6, 0, 0.0), -0.3, 1.0))
            return shot
        shot = self.cam(t, u - wood, d - wood, DAY)
        self.wood(shot, t)
        near = ease((u - love + 0.4) / 1.2)
        shot.add(put(satyavan(t, "hold", "chest"), (0.62 - 0.22 * near, 0, 0.3), -0.45, 1.02))
        shot.add(put(savitri(t), (-0.66 + 0.24 * near, 0, 0.45), 0.45, 1.04))
        if u > love - 0.2:
            shot.add(cast.petals(u * 0.8))
        return shot

    def shot_narada(self, t, u, d):
        still = self.mark("narada", 2)
        shot = self.cam(t, u, d, DUSK if u < still - 0.2 else vf.GOLDEN)
        self.court(shot, t)
        shot.add(put(vc.rishi(t, "raise" if u < still else "bless", "hold", beard=None), (-0.6, 0, 0.2), 0.45, 1.02))
        shot.add(put(savitri(t, sad=0.6 if u < still - 0.2 else 0.0), (0.55, 0, 0.45), -0.4, 1.06))
        return shot

    def shot_day(self, t, u, d):
        fall, come = self.mark("day", 1), self.mark("day", 2)
        shot = self.cam(t, u, d, DAY if u < fall - 0.2 else (DUSK if u < come - 0.2 else vf.NIGHT))
        self.wood(shot, t)
        down = ease((u - fall - 0.5) / 1.6)
        sat = satyavan(t, "hold", "chest", closed=down > 0.6)
        lay = sat.moved(self.tip(down * 1.45))
        shot.add(put(lay, (0.40 + 0.40 * down, 0.06 * down, 0.35), -0.15 * (1 - down), 1.0 - 0.12 * down))
        shot.add(put(savitri(t, sad=1.0 if u > fall else 0.0), (-0.55 - 0.30 * down, 0, 0.40 - 0.55 * down), 0.45, 1.04))
        if u > come - 0.2:
            shot.add(put(yama(t), (0.25, 0, -1.0), -0.1, 1.15), vc.halo(t, (0.25, 2.0, -1.4), 0.6))
        return shot

    def tip(self, angle):
        from channels.stories.toon.cast import about
        return about((0.0, 0.1, 0.0), rz(angle))

    def shot_follow(self, t, u, d):
        walk, boons = self.mark("follow", 1), self.mark("follow", 2)
        shot = self.cam(t, u, d, vf.NIGHT if u < boons - 0.2 else DUSK, a=(0.6, 1.7, 7.0), b=(-0.4, 1.6, 6.2))
        self.wood(shot, t)
        go = max(0.0, min(u, boons) - walk) * 0.10
        turned = u > boons - 0.2
        shot.add(put(yama(t + 0.0, "hold", "bless" if turned else "raise"), (0.45 + 0.4 * min(go, 0.6), 0, -0.1),
                     -0.9 if turned else 1.2, 1.05))
        shot.add(put(savitri(t, sad=0.5, walk=0.0 if turned else t * 4 * (u > walk)), (-0.85 + min(go, 0.55), 0, 0.45), 0.9, 1.04))
        return shot

    def shot_boon(self, t, u, d):
        last, yes = self.mark("boon", 1), self.mark("boon", 2)
        shot = self.cam(t, u, d, DUSK if u < yes - 0.2 else vf.GOLDEN)
        self.wood(shot, t)
        shot.add(put(savitri(t), (-0.6, 0, 0.45), 0.55, 1.05))
        shot.add(put(yama(t, "hold", "bless" if u > yes - 0.2 else "out"), (0.65, 0, 0.05), -0.5, 1.05))
        if u > yes - 0.2:
            shot.add(vc.halo(t, (0.65, 1.9, -0.5), 0.6))
        return shot

    def shot_win(self, t, u, d):
        back = self.mark("win", 1)
        shot = self.cam(t, u, d, DUSK if u < back + 0.3 else vf.GOLDEN, a=(0.0, 1.7, 6.8), b=(0.0, 1.55, 5.6))
        self.wood(shot, t)
        if u < back + 0.3:
            shot.add(put(savitri(t), (-0.55, 0, 0.45), 0.45, 1.05), put(yama(t, "hold", "out"), (0.65, 0, 0.0), -0.4, 1.05))
        else:
            shot.add(put(savitri(t), (-0.42, 0, 0.45), 0.3, 1.08), put(satyavan(t, "chest", "bless", garland=True), (0.45, 0, 0.35), -0.3, 1.05))
            shot.add(cast.petals((u - back) * 0.9))
        return shot

    def shot_end_meta(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.0), b=(0.0, 1.7, 6.6))
        self.wood(shot, t)
        shot.add(put(savitri(t), (-0.42, 0, 0.45), 0.25, 1.08), put(satyavan(t, "chest", "bless", garland=True), (0.45, 0, 0.35), -0.25, 1.05))
        shot.add(vc.halo(t, (0.0, 1.75, -0.6), 0.9), cast.petals(u * 0.9))
        return shot

    def cover_shot(self):
        shot = Shot((0.0, 1.55, 5.2), (0.0, 1.05, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.wood(shot, 1.0)
        shot.add(put(yama(1.0), (0.35, 0.05, -0.8), -0.15, 1.2))
        shot.add(put(savitri(1.0), (-0.5, 0, 0.5), 0.3, 1.0), put(satyavan(1.0, "chest", "down", closed=True), (0.55, 0, 0.4), -0.3, 0.95))
        return shot
