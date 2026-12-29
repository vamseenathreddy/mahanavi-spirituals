"""Why tell the truth: Brahma's one lie (Shiva Purana) and the small lies of today."""
from __future__ import annotations

import math

from channels.stories.toon import cast, family, homes, office
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, box, capsule, rgb, rz, v3
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.katha_film import Base
from channels.stories.toon.shore import DAY, DUSK

FLAT = cast.FLAT


def notes(at, k: float = 1.0) -> Soup:
    """a bundle of rupee notes"""
    s = Soup()
    x, y, z = at
    for i in range(5):
        s.add(box((x, y + i * 0.026 * k, z), (0.34 * k, 0.022 * k, 0.17 * k)), rgb(150, 190, 130) * (1.0 if i % 2 else 0.88))
    s.add(box((x, y + 0.052 * k, z), (0.07 * k, 0.140 * k, 0.176 * k)), rgb(240, 196, 70))
    return s


def pillar(t: float, at=(0.0, 0, -1.6)) -> Soup:
    """the column of fire with no beginning and no end"""
    s = Soup()
    x, _, z = at
    for r, colour in ((0.20, rgb(255, 120, 30)), (0.13, rgb(255, 190, 60)), (0.06, rgb(255, 244, 200))):
        s.add(capsule((x, -0.5, z + 0.25 - r), (x, 6.5, z + 0.25 - r), r, r, sides=20), colour, FLAT)
    for i in range(46):
        h = (i * 0.173 + t * 0.9) % 5.0
        a = i * 2.4 + t * 1.7
        s.add(ball((x + 0.30 * math.cos(a), h, z + 0.30 * math.sin(a)), (0.028, 0.075, 0.028)), rgb(255, 170, 50), FLAT)
    return s


def man(t, left="down", right="down", *, outfit="office", **kw):
    kw.setdefault("slippers", "formal")
    return family.nanna(t, left, right, outfit=outfit, **kw)


def lady(t, left="down", right="down", **kw):
    return family.woman(t, left, right, **kw)


class Film(Base):
    trial = ("brahma2", "ravi", "priya", "suresh", "kiran")

    def room(self, shot):
        shot.add(self.kept("room", lambda: homes.room_set(night=False)))

    def work(self, shot):
        shot.add(self.kept("office", office.office_set))

    def lawn(self, shot):
        shot.add(self.kept("home", homes.home_set))

    def shot_hook(self, t, u, d):
        no, lie = self.mark("hook", 1), self.mark("hook", 2)
        shot = self.cam(t, u, d, vf.GOLDEN if u < no - 0.2 else DUSK, a=(0.2, 1.5, 5.6), b=(-0.2, 1.4, 4.7))
        self.work(shot)
        sad = 0.0 if u < no - 0.2 else 0.9
        shot.add(put(man(t, "give" if u < no - 0.2 else "down", "chest" if u < lie else "down", smile=1 - sad, sad=sad,
                         nod=0.3 * sad), (-0.45, 0, 0.55), 0.35, 1.0))
        shot.add(put(man(t + 1, "down", "give", outfit="tee", smile=0.3), (0.65, 0, 0.40), -0.5, 1.0))
        if u < no - 0.2:
            shot.add(notes((0.20, 0.95 + 0.03 * math.sin(t * 3), 0.80), 1.1))
        return shot

    def shot_brahma(self, t, u, d):
        saw = self.mark("brahma", 2)
        shot = self.cam(t, u, d, vf.NIGHT, a=(0.0, 1.7, 7.4), b=(0.4, 1.7, 6.2))
        shot.add(pillar(t), vc.stars())
        shot.add(put(vc.brahma(t), (-0.68 + 0.10 * ease((u - saw) / 0.6), 0.55 + 0.05 * math.sin(t * 2), 0.2), 0.35, 1.0))
        return shot

    def shot_brahma2(self, t, u, d):
        lost = self.mark("brahma2", 1)
        shot = self.cam(t, u, d, vf.NIGHT if u < lost - 0.2 else DUSK, a=(0.0, 1.7, 7.2), b=(0.0, 1.5, 6.0))
        shot.add(pillar(t, (0.0, 0, -2.4)), vc.stars())
        shot.add(put(cast.shiva(t, closed=False, pose="bless", open_mouth=0.4 if u < lost else 0.0), (0.55, 0.2, -0.5), -0.25, 1.05))
        shot.add(put(vc.brahma(t), (-0.62, 0.15, 0.45), 0.5, 0.76))
        shot.add(vc.halo(t, (0.55, 1.6, -1.1), 0.9))
        return shot

    def shot_ravi(self, t, u, d):
        call, after = self.mark("ravi", 2), self.mark("ravi", 3)
        if u < after - 0.2:
            shot = self.cam(t, u, d, vf.GOLDEN, a=(0.2, 1.5, 5.0), b=(-0.1, 1.4, 4.2))
            self.room(shot)
            shot.add(office.bed((0.72, 0, -0.55)))
            shot.add(put(man(t, "down", "phone", outfit="tee", slippers=None, smile=0.9 if u < call - 0.2 else 0.0,
                             sad=0.0 if u < call - 0.2 else 1.0, mouth=0.4 if u < call - 0.2 else 0.9), (0.0, 0, 0.5), -0.15, 1.05))
            return shot
        shot = self.cam(t, u - after, d - after, DAY)
        self.work(shot)
        shot.add(put(man(t, "down", "down", sad=1.0, smile=0.0, nod=0.35), (-0.5, 0, 0.5), 0.45, 1.0))
        shot.add(put(man(t + 2, "chest", "chest", smile=0.0, old=True), (0.6, 0, 0.35), -0.5, 1.04))
        return shot

    def shot_priya(self, t, u, d):
        out, gone = self.mark("priya", 1), self.mark("priya", 2)
        shot = self.cam(t, u, d, DAY if u < out - 0.2 else DUSK, a=(0.0, 1.5, 5.4), b=(0.0, 1.4, 4.6))
        self.lawn(shot)
        apart = ease((u - gone + 0.3) / 1.4)
        first = u < out - 0.2
        shot.add(put(lady(t, "down", "phone", smile=0.9 if first else 0.0, sad=0.0 if first else 0.8, mouth=0.4 if first else 0.0),
                     (-0.5 - 0.10 * apart, 0, 0.5), 0.35 - 1.1 * apart, 1.05))
        if not first:
            shot.add(put(lady(t + 1, "phone", "down", smile=0.0, sad=1.0, colours=(rgb(30, 130, 120), rgb(240, 190, 70))),
                         (0.55 + 0.08 * apart, 0, 0.4), -0.35 + 1.1 * apart, 1.05))
        return shot

    def shot_suresh(self, t, u, d):
        ring, hurt = self.mark("suresh", 1), self.mark("suresh", 2)
        shot = self.cam(t, u, d, vf.GOLDEN if u < ring - 0.2 else DUSK, a=(-0.2, 1.5, 5.4), b=(0.2, 1.4, 4.4))
        self.room(shot)
        first = u < ring - 0.2
        shot.add(put(man(t, "down", "chest" if first else "down", outfit="tee", slippers=None, smile=0.9 if first else 0.0,
                         sad=0.0 if first else 0.9, nod=0.0 if u < hurt else 0.4), (-0.55, 0, 0.45), 0.4, 1.0))
        shot.add(put(lady(t, "down", "down" if first else "phone", outfit="married", smile=0.8 if first else 0.0,
                          sad=0.0 if first else 1.0, tears=0.0 if u < hurt else 0.8), (0.55, 0, 0.45), -0.4, 1.05))
        return shot

    def shot_chinnu(self, t, u, d):
        learnt, later = self.mark("chinnu", 1), self.mark("chinnu", 2)
        shot = self.cam(t, u, d, vf.GOLDEN if u < later - 0.2 else DUSK, a=(0.0, 1.35, 5.0), b=(0.0, 1.3, 4.3))
        self.room(shot)
        first = u < later - 0.2
        shot.add(put(man(t, "down", "phone" if u < learnt else "down", outfit="tee", slippers=None, smile=0.7 if first else 0.0,
                         sad=0.0 if first else 0.9, old=not first), (-0.5, 0, 0.35), 0.45, 1.0))
        if first:
            shot.add(put(family.child(t, "down", "down", smile=0.4, outfit="school"), (0.5, 0, 0.6), -0.55, 1.1))
        else:
            shot.add(put(man(t + 1, "down", "chest", outfit="tee", smile=0.5), (0.55, 0, 0.45), -0.45, 0.98))
        return shot

    def shot_kiran(self, t, u, d):
        got, caught = self.mark("kiran", 1), self.mark("kiran", 2)
        shot = self.cam(t, u, d, DAY if u < caught - 0.2 else DUSK, a=(0.2, 1.5, 5.6), b=(-0.2, 1.4, 4.6))
        self.work(shot)
        fear = u > got + 1.0
        lost = u > caught - 0.2
        shot.add(put(man(t, "down" if lost else "chest", "down", smile=0.0 if fear else 1.0, sad=1.0 if fear else 0.0,
                         nod=0.45 if lost else 0.0, bag=False), (-0.45 - 0.2 * ease((u - caught) / 1.2), 0, 0.55), 0.4, 1.02))
        shot.add(put(man(t + 2, "down", "give" if lost else "chest", old=True, smile=0.0), (0.65, 0, 0.30), -0.5, 1.04))
        return shot

    def shot_turn(self, t, u, d):
        wow = self.mark("turn", 1)
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.3, 1.5, 5.6), b=(-0.2, 1.45, 4.8))
        self.work(shot)
        shot.add(put(man(t, "down", "chest", smile=1.0), (-0.45, 0, 0.55), 0.35, 1.02))
        shot.add(put(man(t + 2, "down", "give" if u > wow - 0.2 else "down", old=True, smile=1.0 if u > wow else 0.2),
                     (0.6, 0, 0.35), -0.45, 1.04))
        if u > wow - 0.2:
            shot.add(vc.halo(t, (-0.45, 1.45, 0.1), 0.5))
        return shot

    def shot_first(self, t, u, d):
        name, life = self.mark("first", 1), self.mark("first", 2)
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.5, 5.8), b=(0.0, 1.45, 4.6))
        self.lawn(shot)
        shot.add(put(man(t, "down", "chest", smile=1.0), (0.0, 0, 0.6), 0.0, 1.12))
        if u > name - 0.2:
            shot.add(notes((0.0, 0.98, 0.98), 0.95), vc.halo(t, (0.0, 1.65, 0.1), 0.65))
        if u > life - 0.2:
            shot.add(cast.petals((u - life) * 0.9))
        return shot

    def shot_stay(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 5.6), b=(0.0, 1.7, 6.4))
        self.lawn(shot)
        shot.add(put(man(t, "chest", "chest", smile=1.0), (0.0, 0, 0.5), 0.0, 1.1))
        shot.add(put(lady(t + 1, "chest", "chest", outfit="married", smile=1.0), (-0.95, 0, 0.2), 0.3, 1.0))
        shot.add(put(family.child(t + 2, "namaste", "namaste", smile=1.0), (0.85, 0, 0.45), -0.35, 1.05))
        shot.add(vc.halo(t, (0.0, 1.6, -0.2), 0.8), cast.petals(u * 0.9))
        return shot

    shot_end_meta = shot_stay

    def cover_shot(self):
        shot = Shot((0.0, 1.5, 5.0), (0.0, 1.0, 0.0), 40, focus=(0, 0.8, 0), reach=4.5)
        shot.look = DUSK
        self.work(shot)
        shot.add(put(man(1.0, "down", "chest", sad=0.9, smile=0.0, nod=0.2), (-0.55, 0, 0.5), 0.35, 1.0))
        shot.add(put(man(2.0, "down", "give", old=True, smile=0.0), (0.65, 0, 0.35), -0.45, 1.04))
        return shot
