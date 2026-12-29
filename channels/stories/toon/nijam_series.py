"""Six short moral stories in the "nijam" style (owner, 2026-12-29): a puranic story, then today's examples."""
from __future__ import annotations

import math

from channels.stories.toon import cast, family, homes, office
from channels.stories.toon import krishna_vamsha_cast as kv
from channels.stories.toon import ramayana
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import Soup, ball, capsule, disc, rgb, torus, v3
from channels.stories.toon.film import Shot, ease, put
from channels.stories.toon.katha_nijam import Film as Nijam
from channels.stories.toon.katha_nijam import lady, man, notes
from channels.stories.toon.shore import DAY, DUSK

SNAKE = rgb(52, 74, 48)
CAPE = rgb(122, 40, 140)
TEAL = (rgb(30, 130, 120), rgb(240, 190, 70))
DARK = (rgb(70, 52, 90), rgb(150, 120, 60))


def king(t, left="down", right="down", **kw) -> Soup:
    kw.setdefault("cape", CAPE)
    return vc.person(t, left, right, garland=True, **kw)


def neck_snake(t: float, at, k: float = 1.0) -> Soup:
    """a dead snake hung round a sage's neck"""
    s = Soup()
    x, y, z = at
    pts = [(-0.20, -0.36, 0.20), (-0.17, -0.12, 0.17), (-0.13, 0.04, 0.09), (0.0, 0.05, 0.13), (0.13, 0.04, 0.09),
           (0.18, -0.14, 0.18), (0.14, -0.30, 0.22), (0.20, -0.42, 0.22)]
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        r = 0.040 - 0.002 * i
        s.add(capsule((x + a[0] * k, y + a[1] * k, z + a[2] * k), (x + b[0] * k, y + b[1] * k, z + b[2] * k), r * k, r * k),
              SNAKE)
    s.add(ball((x + 0.20 * k, y - 0.45 * k, z + 0.22 * k), (0.05 * k, 0.065 * k, 0.04 * k)), SNAKE)
    return s


def pool() -> Soup:
    """the floor of the Mayasabha that looks like water"""
    s = Soup()
    s.add(disc((0.0, 0.03, 0.9), 1.25, 0.55, n=50), rgb(90, 170, 210))
    return s


class Story(Nijam):
    trial: tuple = ()

    def view(self, t, u, d, look, a=(0.1, 1.5, 5.6), b=(-0.1, 1.42, 4.7)):
        return self.cam(t, u, d, look, a=a, b=b)

    def forest_set(self, shot):
        shot.add(self.kept("forest", self.forest))

    def pair(self, shot, t, left, right, *, ly=0.35, ry=-0.4):
        shot.add(put(left, (-0.52, 0, 0.48), ly, 1.0), put(right, (0.55, 0, 0.42), ry, 1.03))

    def shot_end_meta(self, t, u, d):
        return Nijam.shot_stay(self, t, u, d)

    def shot_stay(self, t, u, d):
        return Nijam.shot_stay(self, t, u, d)

    def shot_bless(self, t, u, d):
        shot = self.view(t, u, d, vf.GOLDEN, (0.0, 1.6, 6.2), (0.0, 1.5, 5.0))
        self.lawn(shot)
        shot.add(put(lady(t, "chest", "chest", outfit="married", smile=1.0), (-0.55, 0, 0.45), 0.25, 1.05))
        shot.add(put(man(t + 1, "chest", "chest", outfit="tee", smile=1.0), (0.55, 0, 0.45), -0.25, 1.05))
        shot.add(vc.halo(t, (0.0, 1.55, -0.3), 0.85), cast.petals(u * 0.9))
        return shot


class Cheppudu(Story):
    trial = ("purana2", "purana3", "atta2", "bharya2", "office2")

    def kaikeyi(self, t, left="down", right="down", **kw):
        return lady(t, left, right, outfit="married", colours=(rgb(120, 30, 130), rgb(240, 190, 60)), **kw)

    def manthara(self, t, left="down", right="down"):
        return lady(t, left, right, outfit="married", colours=DARK, smile=0.2)

    def shot_hook(self, t, u, d):
        who = self.mark("hook", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < who - 0.2 else DUSK)
        self.room(shot)
        cross = 0.8 if u > self.mark("hook", 1) - 0.2 else 0.0
        self.pair(shot, t, man(t, "chest", "down", outfit="tee", sad=cross, smile=1 - cross, mouth=0.4 if cross else 0.0),
                  lady(t + 1, "down", "chest", outfit="married", sad=cross, smile=1 - cross))
        if u > who - 0.2:
            shot.add(put(self.manthara(t + 2, "chest", "down"), (-0.68, 0, -0.15), 0.9, 0.9))
        return shot

    def shot_purana(self, t, u, d):
        gift = self.mark("purana", 2)
        shot = self.view(t, u, d, vf.GOLDEN, (0.2, 1.7, 6.4), (-0.1, 1.55, 5.2))
        self.court(shot, t)
        self.pair(shot, t, self.manthara(t + 1, "down", "give" if u > gift else "down"),
                  self.kaikeyi(t, "give" if u > gift else "raise", "down", smile=1.0))
        if u > gift - 0.2:
            shot.add(vc.halo(t, (0.0, 1.2, 0.4), 0.28), cast.petals((u - gift) * 0.8))
        return shot

    def shot_purana2(self, t, u, d):
        send = self.mark("purana2", 2)
        shot = self.view(t, u, d, DUSK if u < send - 0.2 else vf.NIGHT, (0.0, 1.55, 5.6), (0.0, 1.45, 4.5))
        self.court(shot, t)
        near = ease(u / max(1.0, send))
        self.pair(shot, t, self.manthara(t, "chest", "down"), self.kaikeyi(t + 1, "down", "down", smile=0.0, sad=0.4 + 0.5 * near))
        return shot

    def shot_purana3(self, t, u, d):
        lost, here = self.mark("purana3", 1), self.mark("purana3", 2)
        shot = self.view(t, u, d, DUSK)
        self.court(shot, t)
        shot.add(put(self.kaikeyi(t, "chest", "down", sad=1.0, smile=0.0, tears=0.8 if u > lost else 0.0), (0.0, 0, 0.55), 0.0, 1.1))
        if u > here - 0.2:
            shot.add(put(self.manthara(t + 2, "chest", "down"), (-0.7, 0, -0.2), 0.6, 0.95))
            shot.add(put(self.manthara(t + 4, "down", "chest"), (0.7, 0, -0.2), -0.6, 0.95))
        return shot

    def shot_atta(self, t, u, d):
        said = self.mark("atta", 2)
        shot = self.view(t, u, d, DAY if u < said else DUSK)
        self.lawn(shot)
        self.pair(shot, t, lady(t, "down", "down", outfit="married", smile=0.9 if u < said else 0.1, sad=0.0 if u < said else 0.6),
                  lady(t + 1, "chest", "down", outfit="married", colours=DARK, smile=0.3, mouth=0.4 if u > said - 1.5 else 0.0))
        return shot

    def shot_atta2(self, t, u, d):
        saw = self.mark("atta2", 2)
        shot = self.view(t, u, d, DUSK)
        self.room(shot)
        self.pair(shot, t, lady(t, "down", "chest", outfit="married", smile=0.0, sad=0.9),
                  lady(t + 1, "give", "down", smile=0.8 if u < saw else 0.4, colours=TEAL))
        return shot

    def shot_bharya(self, t, u, d):
        said = self.mark("bharya", 1)
        shot = self.view(t, u, d, DAY if u < said - 0.2 else DUSK)
        self.lawn(shot)
        self.pair(shot, t, lady(t, "down", "down", outfit="married", smile=0.8 if u < said else 0.0, sad=0.0 if u < said else 0.7),
                  lady(t + 1, "chest", "down", colours=DARK, smile=0.2, mouth=0.4 if u > said - 0.2 else 0.0))
        return shot

    def shot_bharya2(self, t, u, d):
        ask = self.mark("bharya2", 1)
        shot = self.view(t, u, d, vf.NIGHT if u < ask - 0.2 else DUSK)
        self.room(shot)
        self.pair(shot, t, man(t, "down", "phone", outfit="tee", smile=0.7),
                  lady(t + 1, "down", "chest", outfit="married", smile=0.0, sad=1.0), ly=0.0, ry=-0.6)
        return shot

    def shot_office(self, t, u, d):
        quit_ = self.mark("office", 2)
        shot = self.view(t, u, d, DAY if u < quit_ - 0.2 else DUSK)
        self.work(shot)
        self.pair(shot, t, man(t, "down", "down", smile=0.0, sad=0.3 if u < quit_ else 1.0, mouth=0.0),
                  man(t + 2, "chest", "down", outfit="tee", smile=0.4, mouth=0.4 if u < quit_ else 0.0))
        return shot

    def shot_office2(self, t, u, d):
        seat = self.mark("office2", 1)
        shot = self.view(t, u, d, DUSK)
        self.work(shot)
        self.pair(shot, t, man(t, "down", "chest", outfit="tee", smile=0.0, sad=1.0, nod=0.3),
                  man(t + 2, "raise" if False else "wave", "down", smile=1.0 if u > seat else 0.3))
        return shot

    def shot_turn(self, t, u, d):
        seen, fire, home = (self.mark("turn", i) for i in (1, 2, 3))
        shot = self.view(t, u, d, vf.GOLDEN if u < fire - 0.2 else DUSK)
        self.lawn(shot)
        shot.add(put(man(t, "chest", "down", smile=0.8 if u < fire else 0.0), (0.15, 0, 0.6), 0.0, 1.08))
        if u > fire - 0.2:
            shot.add(put(self.manthara(t + 2, "chest", "down"), (-0.7, 0, -0.2), 0.8, 0.9))
        if seen - 0.2 < u < fire - 0.2:
            shot.add(vc.halo(t, (0.15, 1.65, 0.1), 0.55))
        return shot

    def shot_stay(self, t, u, d):
        talk = self.mark("stay", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u > talk - 0.2 else DUSK)
        self.room(shot)
        close = ease((u - talk) / 1.5)
        shot.add(put(man(t, "down", "chest", outfit="tee", smile=close, sad=0.6 * (1 - close)), (-0.75 + 0.3 * close, 0, 0.45), 0.6, 1.0))
        shot.add(put(lady(t + 1, "chest", "down", outfit="married", smile=close, sad=0.6 * (1 - close)), (0.75 - 0.3 * close, 0, 0.45), -0.6, 1.03))
        return shot


class Kopam(Story):
    trial = ("purana2", "purana3", "nanna", "bharya", "road")

    def sage(self, t, **kw):
        return vc.rishi(t, "down", "down", closed=True, **kw)

    def shot_hook(self, t, u, d):
        word = self.mark("hook", 2)
        shot = self.view(t, u, d, DUSK)
        self.room(shot)
        shot.add(put(man(t, "chest", "down", outfit="tee", smile=0.0, sad=0.9 if u > word else 0.4, mouth=0.6 if word - 2 < u < word else 0.0),
                     (0.0, 0, 0.6), 0.0, 1.12))
        return shot

    def shot_purana(self, t, u, d):
        come = self.mark("purana", 1)
        shot = self.view(t, u, d, vf.GOLDEN, (0.3, 1.7, 6.4), (-0.1, 1.55, 5.4))
        self.forest_set(shot)
        walk = ease(u / d)
        shot.add(put(king(t, "down", "down"), (-1.1 + 0.55 * walk, 0, 0.4), 0.8, 1.0))
        if u > come - 0.2:
            shot.add(put(self.sage(t), (0.7, 0, 0.2), -0.5, 1.0))
        return shot

    def shot_purana2(self, t, u, d):
        anger, put_ = self.mark("purana2", 1), self.mark("purana2", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < anger - 0.2 else DUSK)
        self.forest_set(shot)
        shot.add(put(king(t, "down", "point" if u > anger else "down", angry=u > anger - 0.2), (-0.55, 0, 0.45), 0.6, 1.0))
        shot.add(put(self.sage(t + 1), (0.55, 0, 0.45), -0.35, 1.05))
        if u > put_ - 0.1:
            shot.add(neck_snake(t, (0.55, 1.10, 0.62), 0.95))
        return shot

    def shot_purana3(self, t, u, d):
        curse, life = self.mark("purana3", 1), self.mark("purana3", 2)
        shot = self.view(t, u, d, DUSK if u < curse - 0.2 else vf.NIGHT)
        self.forest_set(shot)
        boy = vc.person(t, "down", "raise", crown_k=0, angry=True, moustache=None, jata=True, tilak=True,
                        open_mouth=0.5 if u < life else 0.0)
        if u < life - 0.2:
            shot.add(put(boy, (0.5, 0, 0.45), -0.4, 0.92))
            shot.add(put(king(t + 1, "down", "down", nod=0.25), (-0.55, 0, 0.3), 0.6, 0.98))
            if u > curse:
                shot.add(put(self.serpent(t), (-1.0, 0, 0.6), 0.5, 1.0))
        else:
            shot.add(put(king(t, "fold", "fold", nod=0.35, closed=True), (0.0, 0, 0.5), 0.0, 1.1))
        return shot

    def serpent(self, t):
        from channels.stories.toon.garuda_film import naga
        return naga(t, (0.0, 0.0, 0.0), rgb(120, 40, 36), 0.0, 1.1)

    def shot_nanna(self, t, u, d):
        said, years = self.mark("nanna", 1), self.mark("nanna", 2)
        shot = self.view(t, u, d, DAY if u < said - 0.2 else DUSK)
        self.room(shot)
        if u < years - 0.2:
            self.pair(shot, t, man(t, "give" if u > said else "down", "down", outfit="tee", smile=0.0, mouth=0.7 if said - 0.2 < u < said + 2 else 0.0),
                      family.child(t + 1, "down", "down", smile=0.0 if u > said else 0.6, outfit="school"))
        else:
            shot.add(put(man(t, "chest", "down", smile=0.0, sad=1.0, nod=0.3), (0.0, 0, 0.6), 0.0, 1.1))
        return shot

    def shot_bharya(self, t, u, d):
        said, stay_ = self.mark("bharya", 1), self.mark("bharya", 3)
        shot = self.view(t, u, d, DAY if u < said - 0.2 else DUSK)
        self.room(shot)
        hurt = u > said
        away = ease((u - stay_) / 1.2)
        self.pair(shot, t, man(t, "give" if said - 0.2 < u < said + 2 else "chest", "down", outfit="tee", smile=0.0, sad=0.5 if hurt else 0.0),
                  lady(t + 1, "down", "chest" if hurt else "down", outfit="married", smile=0.0 if hurt else 0.7, sad=1.0 if hurt else 0.0,
                       tears=0.7 if hurt else 0.0), ry=-0.4 + 1.2 * away)
        return shot

    def shot_road(self, t, u, d):
        keep, court_ = self.mark("road", 1), self.mark("road", 2)
        shot = self.view(t, u, d, DAY if u < court_ - 0.2 else DUSK, (0.0, 1.6, 6.2), (0.0, 1.5, 5.4))
        shot.add(self.kept("road", homes.road_set))
        shot.add(put(office.scooter(t * 0.0), (-1.05, 0, -0.35), 1.2, 1.0), put(office.scooter(0.0, rgb(40, 90, 170)), (1.05, 0, -0.35), -1.2, 1.0))
        calm = keep - 0.2 < u < court_ - 0.2
        angry = 0.0 if calm else 0.8
        self.pair(shot, t, man(t, "chest" if calm else "give", "down", smile=1.0 if calm else 0.0, mouth=angry * 0.6, outfit="tee"),
                  man(t + 2, "chest" if calm else "down", "down" if calm else "give", smile=1.0 if calm else 0.0, mouth=angry * 0.6))
        return shot

    def shot_turn(self, t, u, d):
        shot = self.view(t, u, d, vf.GOLDEN)
        self.lawn(shot)
        shot.add(put(man(t, "chest", "down", smile=0.6), (0.0, 0, 0.6), 0.0, 1.12))
        shot.add(vc.halo(t, (0.0, 1.65, 0.1), 0.6))
        return shot

    def shot_calm(self, t, u, d):
        water, walk = self.mark("calm", 1), self.mark("calm", 2)
        shot = self.view(t, u, d, DAY)
        self.lawn(shot)
        go = ease((u - walk) / 2.0)
        pose = "chest" if u < water - 0.2 else "drink" if u < walk - 0.2 else "down"
        shot.add(put(man(t, "down", pose, smile=0.5 + 0.5 * go, closed=u < water - 0.2), (-0.55 * go, 0, 0.55), -0.9 * go, 1.1))
        return shot


class Asuya(Story):
    trial = ("purana2", "car", "marks", "phone")

    def duryodhana(self, t, left="down", right="down", **kw):
        return king(t, left, right, dhoti=rgb(150, 26, 40), **kw)

    def shot_hook(self, t, u, d):
        car_ = self.mark("hook", 1)
        shot = self.view(t, u, d, vf.GOLDEN if u < car_ - 0.2 else DUSK, (0.0, 1.6, 6.2), (0.0, 1.5, 5.2))
        self.lawn(shot)
        if u > car_ - 0.2:
            shot.add(put(office.car(rgb(190, 34, 40)), (0.52, 0, -0.3), -0.6, 0.55))
        shot.add(put(man(t, "down", "chest", outfit="tee", smile=0.8 if u < car_ else 0.0, sad=0.0 if u < car_ else 0.7),
                     (-0.6, 0, 0.6), 0.35, 1.08))
        return shot

    def shot_purana(self, t, u, d):
        saw = self.mark("purana", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < saw - 0.2 else DUSK, (0.3, 1.7, 6.6), (-0.1, 1.55, 5.2))
        self.court(shot, t)
        shot.add(put(self.duryodhana(t, "down", "chest", angry=u > saw), (0.0, 0, 0.55), 0.0, 1.1))
        if u > saw - 0.2:
            shot.add(pool())
        return shot

    def shot_purana2(self, t, u, d):
        dice, war, gone = (self.mark("purana2", i) for i in (1, 2, 3))
        shot = self.view(t, u, d, DUSK if u < war - 0.2 else vf.NIGHT)
        self.court(shot, t)
        lost = u > gone - 0.2
        shot.add(put(self.duryodhana(t, "down", "down" if lost else "point", angry=not lost, nod=0.45 if lost else 0.0,
                                     crown_k=0 if lost else 1.0), (0.0, 0, 0.55), 0.0, 1.1))
        if war - 0.2 < u < gone - 0.2:
            shot.add(put(king(t + 1, "raise", "down", angry=True), (-1.0, 0, -0.1), 0.8, 0.95))
            shot.add(put(king(t + 2, "down", "raise", angry=True, dhoti=rgb(40, 90, 160)), (1.0, 0, -0.1), -0.8, 0.95))
        return shot

    def shot_car(self, t, u, d):
        debt, sleep_ = self.mark("car", 1), self.mark("car", 2)
        shot = self.view(t, u, d, DAY if u < sleep_ - 0.2 else vf.NIGHT, (0.0, 1.6, 6.2), (0.0, 1.5, 5.3))
        self.lawn(shot)
        if u < debt - 0.2:
            shot.add(put(office.scooter(0.0), (0.85, 0, 0.1), -1.1, 1.0))
        else:
            shot.add(put(office.car(rgb(40, 90, 180)), (0.58, 0, -0.3), -0.6, 0.58))
        worry = u > sleep_ - 0.2
        shot.add(put(man(t, "down", "chest", outfit="tee", smile=0.0 if worry else 0.7, sad=1.0 if worry else 0.0), (-0.6, 0, 0.6), 0.35, 1.06))
        return shot

    def shot_marks(self, t, u, d):
        on, me = self.mark("marks", 1), self.mark("marks", 2)
        shot = self.view(t, u, d, DAY if u < on - 0.2 else DUSK)
        self.room(shot)
        low = u > me - 0.2
        self.pair(shot, t, man(t, "give" if u < on else "down", "down", outfit="tee", smile=0.0, mouth=0.7 if u < on else 0.0),
                  family.child(t + 1, "down", "down", smile=0.0, outfit="school"))
        if low:
            shot.add(vc.halo(t, (0.55, 1.1, 0.1), 0.35))
        return shot

    def shot_phone(self, t, u, d):
        hid, cmp_ = self.mark("phone", 1), self.mark("phone", 2)
        shot = self.view(t, u, d, vf.NIGHT if u < hid - 0.2 else DUSK)
        self.room(shot)
        shot.add(put(lady(t, "down", "phone", smile=0.0, sad=0.8), (-0.45, 0, 0.55), 0.3, 1.1))
        if u > hid - 0.2:
            shot.add(put(lady(t + 2, "chest", "down", colours=TEAL, smile=0.0, sad=1.0, tears=0.8), (0.65, 0, 0.1), -0.5, 0.95))
        return shot

    def shot_turn(self, t, u, d):
        shot = self.view(t, u, d, vf.GOLDEN)
        self.work(shot)
        self.pair(shot, t, man(t, "chest", "down", outfit="tee", smile=1.0), man(t + 2, "down", "give", smile=1.0))
        return shot


class Ahamkaram(Story):
    trial = ("purana2", "purana3", "boss", "sorry", "advice")

    def nahusha(self, t, left="down", right="down", **kw):
        return king(t, left, right, dhoti=rgb(240, 170, 30), **kw)

    def shot_hook(self, t, u, d):
        rose, old = self.mark("hook", 1), self.mark("hook", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < old - 0.2 else DUSK)
        self.work(shot)
        shot.add(put(man(t, "chest", "down", smile=0.4), (-0.4, 0, 0.6), 0.25, 1.1))
        if u > old - 0.2:
            shot.add(put(man(t + 2, "down", "give", outfit="tee", smile=0.0, sad=0.7), (0.75, 0, 0.1), -0.6, 0.98))
        return shot

    def shot_purana(self, t, u, d):
        seat, lost = self.mark("purana", 1), self.mark("purana", 2)
        shot = self.view(t, u, d, vf.GOLDEN, (0.3, 1.7, 6.6), (-0.1, 1.6, 5.4))
        self.court(shot, t)
        if u > seat - 0.2:
            shot.add(put(kv.throne(1.0), (0.0, 0, 0.0), 0.0, 1.0))
        shot.add(put(self.nahusha(t, "down", "chest" if u < lost else "raise", angry=u > lost), (0.0, 0, 0.45), 0.0, 1.12))
        return shot

    def shot_purana2(self, t, u, d):
        kick = self.mark("purana2", 1)
        shot = self.view(t, u, d, DAY if u < kick - 0.2 else DUSK, (1.6, 1.9, 6.6), (1.0, 1.75, 5.6))
        self.forest_set(shot)
        bob = 0.03 * math.sin(t * 5)
        shot.add(put(kv.palanquin(t), (0.0, bob, 0.2), 0.0, 1.0))
        shot.add(put(self.nahusha(t, "down", "point" if u > kick else "down", angry=u > kick - 0.2), (0.0, 0.72 + bob, 0.2), 0.3, 0.82))
        for i, (x, z) in enumerate(((-0.34, 1.05), (0.34, 1.05), (-0.34, -0.75), (0.34, -0.75))):
            shot.add(put(vc.rishi(t + i, "raise", "down", closed=False), (x * 1.5, 0, z), 0.0, 0.82))
        return shot

    def shot_purana3(self, t, u, d):
        fall, pride = self.mark("purana3", 1), self.mark("purana3", 2)
        shot = self.view(t, u, d, vf.NIGHT)
        self.forest_set(shot)
        shot.add(put(vc.rishi(t, "raise", "down", open_mouth=0.5 if u < fall else 0.0), (-0.5, 0, 0.3), 0.6, 1.02))
        if u < fall - 0.2:
            shot.add(put(self.nahusha(t, "raise", "raise"), (0.45, max(0.0, 0.9 - u * 0.5), 0.3), -0.4, 0.95))
        else:
            from channels.stories.toon.garuda_film import naga
            shot.add(naga(t, (0.42, 0.0, 0.55), rgb(70, 110, 60), 0.0, 1.25))
        return shot

    def shot_boss(self, t, u, d):
        sir, alone = self.mark("boss", 1), self.mark("boss", 2)
        shot = self.view(t, u, d, DAY if u < alone - 0.2 else DUSK)
        self.work(shot)
        if u < alone - 0.2:
            self.pair(shot, t, man(t, "give" if u > sir else "chest", "down", smile=0.2 if u > sir else 1.0),
                      man(t + 2, "down", "down", outfit="tee", smile=0.0 if u > sir else 0.8, sad=0.6 if u > sir else 0.0))
        else:
            shot.add(put(man(t, "down", "chest", smile=0.0, sad=1.0, nod=0.3), (0.0, 0, 0.6), 0.0, 1.08))
        return shot

    def shot_sorry(self, t, u, d):
        years = self.mark("sorry", 2)
        shot = self.view(t, u, d, DUSK if u < years - 0.2 else vf.NIGHT)
        self.lawn(shot)
        self.pair(shot, t, man(t, "down", "chest", outfit="tee", smile=0.0, sad=0.8),
                  lady(t + 1, "chest", "down", smile=0.0, sad=0.8), ly=-1.0, ry=1.0)
        return shot

    def shot_advice(self, t, u, d):
        loss, help_ = self.mark("advice", 1), self.mark("advice", 2)
        shot = self.view(t, u, d, DAY if u < loss - 0.2 else DUSK if u < help_ - 0.2 else vf.GOLDEN)
        self.room(shot)
        good = u > help_ - 0.2
        self.pair(shot, t, man(t, "give" if u < loss else "chest", "down", outfit="tee", smile=1.0 if good else 0.0,
                               sad=0.0 if good or u < loss else 1.0),
                  man(t + 2, "give" if good else "down", "down", old=True, smile=1.0 if good else 0.1))
        return shot

    def shot_turn(self, t, u, d):
        shot = self.view(t, u, d, vf.GOLDEN)
        self.forest_set(shot)
        shot.add(put(man(t, "chest", "chest", smile=1.0, nod=0.2), (0.0, 0, 0.6), 0.0, 1.12))
        return shot

    def shot_stay(self, t, u, d):
        shot = self.view(t, u, d, vf.GOLDEN)
        self.work(shot)
        self.pair(shot, t, man(t, "chest", "down", smile=1.0), man(t + 2, "down", "give", outfit="tee", smile=1.0))
        return shot


class Repu(Story):
    trial = ("purana", "amma", "health", "save")

    def shot_hook(self, t, u, d):
        came = self.mark("hook", 2)
        shot = self.view(t, u, d, DAY if u < came - 0.2 else DUSK)
        self.room(shot)
        shot.add(office.bed((0.75, 0, -0.55)))
        shot.add(put(man(t, "down", "phone" if u < came else "chest", outfit="tee", smile=0.8 if u < came else 0.0,
                         sad=0.0 if u < came else 0.6), (-0.3, 0, 0.6), 0.1, 1.1))
        return shot

    def ravana_down(self, t, mouth=0.0):
        return put(vc.ravana(t, open_mouth=mouth, left="down", right="down"), (0.55, -0.30, 0.1), -0.4, 0.82, roll=-0.28)

    def shot_purana(self, t, u, d):
        go = self.mark("purana", 2)
        shot = self.view(t, u, d, DUSK, (0.0, 1.8, 7.0), (0.0, 1.6, 5.9))
        self.forest_set(shot)
        shot.add(self.ravana_down(t))
        if u > go - 0.2:
            shot.add(put(king(t, "fold", "fold", crown_k=0.7, cape=None, dhoti=rgb(230, 140, 40)), (-1.1 + 0.35 * ease((u - go) / 1.5), 0, 0.5), 0.8, 0.95))
        return shot

    def shot_purana2(self, t, u, d):
        good, bad, me = (self.mark("purana2", i) for i in (1, 2, 3))
        shot = self.view(t, u, d, DUSK if u < me - 0.2 else vf.NIGHT, (0.2, 1.7, 6.4), (0.0, 1.55, 5.4))
        self.forest_set(shot)
        shot.add(self.ravana_down(t, 0.4 if u < me else 0.2))
        shot.add(put(king(t, "fold", "fold", crown_k=0.7, cape=None, dhoti=rgb(230, 140, 40), nod=0.2), (-0.75, 0, 0.5), 0.8, 0.95))
        if good - 0.2 < u < bad - 0.2:
            shot.add(vc.halo(t, (-0.75, 1.5, 0.1), 0.45))
        return shot

    def shot_amma(self, t, u, d):
        later, silent = self.mark("amma", 1), self.mark("amma", 2)
        shot = self.view(t, u, d, DAY if u < later - 0.2 else DUSK if u < silent - 0.2 else vf.NIGHT)
        self.room(shot)
        gone = u > silent - 0.2
        shot.add(put(man(t, "down", "phone", outfit="tee", smile=0.0 if gone else 0.6, sad=1.0 if gone else 0.0,
                         tears=0.8 if gone else 0.0), (-0.5, 0, 0.55), 0.3, 1.08))
        if not gone:
            shot.add(put(lady(t + 1, "down", "phone", outfit="married", smile=0.7 if u < later else 0.1, sad=0.0 if u < later else 0.8),
                         (0.65, 0, 0.2), -0.45, 0.96))
        return shot

    def shot_health(self, t, u, d):
        years, report = self.mark("health", 1), self.mark("health", 2)
        walking = u > report + 0.8
        shot = self.view(t, u, d, DAY if walking or u < years - 0.2 else DUSK)
        if u < report - 0.2:
            self.room(shot)
            shot.add(put(man(t, "down", "chest", outfit="tee", smile=0.9 if u < years else 0.2), (0.0, 0, 0.55), 0.0, 1.12))
        else:
            self.lawn(shot)
            go = ease((u - report) / max(1.0, d - report))
            shot.add(put(family.nanna(t, "down", "down", outfit="tee", legs="step", walk=t * 6, smile=0.2, sad=0.4),
                         (-0.9 + 1.5 * go, 0, 0.6), 1.2, 1.08))
        return shot

    def shot_save(self, t, u, d):
        spend, none = self.mark("save", 1), self.mark("save", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < none - 0.2 else DUSK)
        self.work(shot)
        empty = u > none - 0.2
        shot.add(put(man(t, "give" if empty else "chest", "down", smile=0.0 if empty else 0.9, sad=1.0 if empty else 0.0), (-0.3, 0, 0.6), 0.2, 1.1))
        if not empty:
            shot.add(notes((0.45, 0.95, 0.8), 1.2 if u < spend else 0.75))
        return shot

    def shot_turn(self, t, u, d):
        one = self.mark("turn", 2)
        shot = self.view(t, u, d, vf.GOLDEN)
        self.lawn(shot)
        shot.add(put(man(t, "down", "phone" if u > one - 0.2 else "chest", smile=1.0, outfit="tee"), (0.0, 0, 0.6), 0.0, 1.12))
        shot.add(vc.halo(t, (0.0, 1.65, 0.1), 0.6))
        return shot


class Ammananna(Story):
    trial = ("food", "nanna", "money")

    def shot_hook(self, t, u, d):
        home, days = self.mark("hook", 1), self.mark("hook", 2)
        shot = self.view(t, u, d, DAY if u < home - 0.2 else vf.GOLDEN if u < days - 0.2 else DUSK)
        if u < home - 0.2:
            self.work(shot)
            shot.add(put(man(t, "down", "phone", bag=True, smile=0.6), (-0.6 + 1.0 * ease(u / home), 0, 0.55), 1.0, 1.08))
        else:
            self.room(shot)
            self.pair(shot, t, man(t, "down", "down", old=True, smile=0.3, sad=0.5),
                      lady(t + 1, "chest", "down", outfit="married", smile=0.3, sad=0.5))
        return shot

    def parents(self, shot, t):
        shot.add(put(cast.shiva(t, closed=False, pose="bless"), (-0.55, 0.0, -0.45), 0.2, 0.92))
        shot.add(put(cast.parvati(t, closed=False), (0.60, 0.0, -0.40), -0.2, 0.92))

    def shot_purana(self, t, u, d):
        ride = self.mark("purana", 2)
        shot = self.view(t, u, d, vf.GOLDEN, (0.0, 1.9, 7.4), (0.0, 1.7, 6.2))
        shot.add(vc.stars())
        self.lawn(shot)
        self.parents(shot, t)
        fly = ease((u - ride) / 2.5)
        x, y = 0.95 + 1.3 * fly, 0.0 + 1.6 * fly
        shot.add(put(cast.peacock(t, flying=u > ride, flap=t * 9 if u > ride else 0.0), (x, y, 0.75), 0.9, 0.72))
        shot.add(put(cast.kumara(t, seated=u > ride, smile=0.6), (x, y + (0.12 if u > ride else 0.0), 0.55 if u > ride else 1.0), 0.4, 0.55))
        shot.add(put(cast.ganesha(t), (-0.75, 0, 0.8), 0.3, 0.72))
        return shot

    def shot_purana2(self, t, u, d):
        said, win = self.mark("purana2", 1), self.mark("purana2", 2)
        shot = self.view(t, u, d, vf.GOLDEN, (0.0, 1.9, 6.8), (0.0, 1.65, 5.6))
        self.lawn(shot)
        self.parents(shot, t)
        a = math.pi / 2 + 2 * math.pi * min(1.0, u / max(1.0, said - 0.2))
        walking = u < said - 0.2
        pos = (1.15 * math.cos(a), 0, -0.35 + 1.15 * math.sin(a))
        shot.add(put(cast.ganesha(t, walk=t * 7 if walking else 0.0), pos, math.atan2(-math.sin(a), math.cos(a)) if walking else 0.0, 0.72))
        if u > win - 0.2:
            shot.add(vc.halo(t, (0.0, 1.1, 0.5), 0.6), cast.petals((u - win) * 0.9))
        return shot

    def shot_food(self, t, u, d):
        eyes, lost = self.mark("food", 1), self.mark("food", 2)
        shot = self.view(t, u, d, vf.GOLDEN if u < lost - 0.2 else DUSK)
        self.room(shot)
        self.pair(shot, t, lady(t, "give", "down", outfit="married", smile=0.9 if u < eyes else 0.1, sad=0.0 if u < eyes else 0.8),
                  man(t + 1, "down", "phone", outfit="tee", smile=0.6, nod=0.35))
        return shot

    def shot_nanna(self, t, u, d):
        again, snap = self.mark("nanna", 1), self.mark("nanna", 2)
        shot = self.view(t, u, d, DAY if u < snap - 0.2 else DUSK)
        self.room(shot)
        hurt = u > snap - 0.2
        self.pair(shot, t, man(t, "down", "give" if not hurt else "down", old=True, smile=0.0 if hurt else 0.7, sad=1.0 if hurt else 0.0),
                  man(t + 1, "give" if hurt else "down", "phone", outfit="tee", smile=0.0, mouth=0.7 if hurt else 0.0))
        return shot

    def shot_child(self, t, u, d):
        smiled = self.mark("child", 1)
        shot = self.view(t, u, d, vf.GOLDEN)
        self.lawn(shot)
        self.pair(shot, t, man(t, "chest", "down", smile=1.0, mouth=0.4 if u > smiled else 0.0, outfit="village"),
                  family.child(t + 1, "up", "down", smile=1.0))
        return shot

    def shot_money(self, t, u, d):
        wait, voice = self.mark("money", 1), self.mark("money", 2)
        shot = self.view(t, u, d, DUSK)
        self.lawn(shot)
        shot.add(put(man(t, "down", "down", old=True, smile=0.0, sad=0.9), (-0.45, 0, 0.45), 0.2, 1.02))
        shot.add(put(lady(t + 1, "chest", "down", outfit="married", smile=0.0, sad=0.9), (0.55, 0, 0.45), -0.2, 1.02))
        if u < wait - 0.2:
            shot.add(notes((0.05, 0.9, 0.95), 1.1))
        return shot

    def shot_turn(self, t, u, d):
        ask = self.mark("turn", 1)
        shot = self.view(t, u, d, vf.GOLDEN)
        self.room(shot)
        self.pair(shot, t, man(t, "give" if u > ask else "down", "down", outfit="tee", smile=1.0),
                  lady(t + 1, "chest", "down", outfit="married", smile=1.0 if u > ask else 0.3))
        return shot

    def shot_stay(self, t, u, d):
        sit, call = self.mark("stay", 1), self.mark("stay", 2)
        shot = self.view(t, u, d, DUSK if u < sit - 0.2 else vf.GOLDEN)
        self.lawn(shot)
        shot.add(put(man(t, "down", "down", old=True, smile=1.0 if u > sit else 0.2), (-0.75, 0, 0.35), 0.35, 1.0))
        shot.add(put(lady(t + 1, "chest", "down", outfit="married", smile=1.0 if u > sit else 0.2), (0.75, 0, 0.35), -0.35, 1.0))
        if u > sit - 0.2:
            shot.add(put(man(t + 2, "down", "phone" if u > call - 0.2 else "chest", outfit="tee", smile=1.0), (0.0, 0, 0.8), 0.0, 0.98))
        return shot
