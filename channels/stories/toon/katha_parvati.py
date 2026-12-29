"""Sets of Parvati's penance and marriage (Shiva Purana; Kumarasambhavam)."""
from __future__ import annotations

from channels.stories.toon import cast
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import rgb
from channels.stories.toon.film import Shot, put
from channels.stories.toon.katha_film import Base
from channels.stories.toon.ravana_film import woman
from channels.stories.toon.shore import DAY, DUSK


def uma(t, **kw):
    return woman(t, (232, 120, 30), (150, 40, 50), **kw)


def student(t, left="hold", right="raise"):
    return vc.person(t, left, right, dhoti=rgb(236, 226, 200), sash=rgb(232, 120, 30), crown_k=0, moustache=None, jata=True,
                     rudraksha=True)


class Film(Base):
    trial = ("penance", "test", "angry")

    def wood(self, shot, t):
        shot.add(self.kept("forest", self.forest))

    def peak(self, shot):
        shot.add(self.kept("kailasa", lambda: cast.kailasa()))

    def bride(self, shot, t):
        shot.add(put(cast.shiva(t, closed=False), (0.45, 0.1, 0.1), -0.2, 0.92))
        shot.add(put(woman(t, (196, 40, 48), (40, 120, 90)), (-0.55, 0, 0.55), 0.35, 1.08))

    def shot_hook(self, t, u, d):
        test = self.mark("hook", 1)
        shot = self.cam(t, u, d, DUSK if u < test - 0.2 else vf.GOLDEN, a=(0.0, 1.6, 6.8), b=(0.0, 1.55, 5.8))
        self.wood(shot, t)
        if u < test - 0.2:
            shot.add(put(uma(t, closed=True), (0.0, 0, 0.45), 0.0, 1.15))
        else:
            shot.add(put(uma(t), (-0.6, 0, 0.45), 0.4, 1.08), put(student(t), (0.6, 0, 0.2), -0.4, 1.02))
        return shot

    def shot_love(self, t, u, d):
        wish, deep = self.mark("love", 1), self.mark("love", 2)
        if u < deep - 0.2:
            shot = self.cam(t, u, d, vf.GOLDEN)
            self.peak(shot)
            shot.add(put(uma(t), (0.0, 0, 0.5), 0.0, 1.15))
            if u > wish - 0.2:
                shot.add(cast.petals(u * 0.8), vc.halo(t, (0.0, 1.8, -0.2), 0.55))
            return shot
        shot = self.cam(t, u - deep, d - deep, vf.NIGHT, a=(0.0, 1.8, 7.4), b=(0.0, 1.6, 6.0))
        self.peak(shot)
        shot.add(put(cast.shiva(t, closed=True), (0.0, 0.35, -0.2), 0.0, 1.05), vc.halo(t, (0.0, 1.75, -0.8), 0.75))
        return shot

    def shot_penance(self, t, u, d):
        leaves, name = self.mark("penance", 1), self.mark("penance", 2)
        look = DAY if u < leaves - 0.2 else (DUSK if u < name - 0.2 else vf.GOLDEN)
        shot = self.cam(t, u, d, look, a=(0.5, 1.6, 6.6), b=(-0.4, 1.55, 5.6))
        self.wood(shot, t)
        shot.add(put(uma(t, closed=u < name - 0.2), (0.0, 0, 0.45), 0.0, 1.15))
        shot.add(put(cast.diya(t, 0.4), (-0.8, 0, 0.8), 0.0, 1.2), put(cast.diya(t, 2.1), (0.8, 0, 0.8), 0.0, 1.2))
        if u > name - 0.2:
            shot.add(vc.halo(t, (0.0, 1.8, -0.2), 0.7))
        return shot

    def shot_test(self, t, u, d):
        ask = self.mark("test", 1)
        shot = self.cam(t, u, d, DUSK)
        self.wood(shot, t)
        come = min(1.0, u / 1.4)
        shot.add(put(uma(t, sad=0.5 if u > ask else 0.0), (-0.6, 0, 0.45), 0.45, 1.08))
        shot.add(put(student(t), (1.4 - 0.8 * come, 0, 0.2), -0.45, 1.02))
        return shot

    def shot_angry(self, t, u, d):
        rise = self.mark("angry", 1)
        if u < rise - 0.1:
            shot = self.cam(t, u, d, vf.BLOOD)
            self.wood(shot, t)
            go = max(0.0, u - 2.0) * 0.18
            shot.add(put(uma(t, sad=0.7), (-0.5 - min(go, 0.45), 0, 0.45), -0.6 if u > 2.0 else 0.4, 1.08))
            shot.add(put(student(t, "out", "raise"), (0.65, 0, 0.2), -0.45, 1.02))
            return shot
        shot = self.cam(t, u - rise, d - rise, vf.GOLDEN)
        self.wood(shot, t)
        shot.add(put(uma(t), (-0.65, 0, 0.5), 0.45, 1.08))
        shot.add(put(cast.shiva(t, closed=False), (0.55, 0.15, 0.0), -0.3, 0.95), vc.halo(t, (0.55, 1.75, -0.5), 0.8))
        shot.add(cast.petals((u - rise) * 0.9))
        return shot

    def shot_marry(self, t, u, d):
        gods = self.mark("marry", 1)
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.7, 6.4), b=(0.0, 1.8, 7.4))
        self.peak(shot)
        self.bride(shot, t)
        if u > gods - 0.2:
            shot.add(put(vc.brahma(t), (-1.35, 0.1, -0.7), 0.3, 0.85))
            shot.add(put(vc.rishi(t, "bless", "raise"), (1.45, 0, -0.6), -0.35, 0.85))
        shot.add(cast.petals(u * 0.9))
        return shot

    def shot_end_meta(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.0), b=(0.0, 1.7, 6.6))
        self.peak(shot)
        self.bride(shot, t)
        shot.add(vc.halo(t, (0.0, 1.8, -0.7), 0.95), cast.petals(u * 0.9))
        return shot

    def cover_shot(self):
        shot = Shot((0.0, 1.55, 5.6), (0.0, 1.05, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
        shot.look = vf.GOLDEN
        self.wood(shot, 1.0)
        shot.add(put(uma(1.0), (-0.62, 0, 0.45), 0.35, 1.08), put(student(1.0), (0.62, 0, 0.25), -0.35, 1.04))
        shot.add(vc.halo(1.0, (0.62, 1.7, -0.3), 0.65))
        return shot
