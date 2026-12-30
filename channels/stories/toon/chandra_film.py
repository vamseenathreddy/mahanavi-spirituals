"""The Lunar dynasty, the Moon to the Pandavas, as a toon cartoon (owner, 2026-12-29: one family tree every six
hours), built on the Ravana film. Source: Mahabharata Adi Parva; Bhagavatam, ninth skandha. Posts nothing.

  python3 -m channels.stories.toon.chandra_film --timing --takes out/chandra --out out/chandra
  python3 -m channels.stories.toon.chandra_film --dir out/chandra --end yt --out out/chandra/youtube.mp4
"""
from __future__ import annotations

import sys
from pathlib import Path

from channels.stories.toon import after_film as af
from channels.stories.toon import cast, trance
from channels.stories.toon import harischandra_timing as timing
from channels.stories.toon import ravana_film as rf
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import rgb
from channels.stories.toon.film import put
from channels.stories.toon.shore import DAY

STORY = Path(__file__).parents[1] / "chandra_vamsha.json"
W, WHITE, YELLOW, GOLD_T, PINK = vf.W, vf.WHITE, vf.YELLOW, vf.GOLD_T, rf.PINK
GOLD = rf.GOLD
MOON = (226, 234, 255)

TREE = (("అత్రి → చంద్రుడు", 525, 54, YELLOW), ("బుధుడు → పురూరవుడు", 600, 50, WHITE),
        ("ఆయువు → నహుషుడు → యయాతి", 675, 50, WHITE), ("యదువు: శ్రీకృష్ణుడి వంశం", 765, 52, PINK),
        ("పూరుడు", 845, 58, YELLOW), ("దుష్యంతుడు → భరతుడు", 925, 52, WHITE), ("కురువు → శంతనుడు", 1000, 52, WHITE),
        ("భీష్ముడు · విచిత్రవీర్యుడు", 1080, 48, GOLD_T), ("ధృతరాష్ట్రుడు · పాండురాజు", 1165, 52, WHITE),
        ("కౌరవులు · పాండవులు", 1255, 60, YELLOW))


def king(t, left="down", right="down", dhoti=(46, 76, 160), **kw):
    return vc.person(t, left, right, dhoti=rgb(*dhoti), sash=GOLD, **kw)


class Film(rf.Film):
    def texts(self) -> None:
        m, say, chain, title = self.mark, self.say, self.chain_of, af.title

        def part(key, head, pieces):
            say(key, 0.0, None, title(head))
            chain(key, [(0.0 if i == 0 else m(key, i) - 0.1, text, size, colour) for i, (text, size, colour) in enumerate(pieces)])

        part("hook", "చంద్ర వంశం", [("కృష్ణుడు, పాండవులు\nఒకే వంశం!", 92, YELLOW), ("మొదలు\nచంద్రుడు!", 120, WHITE),
                                    ("చివరి వరకు\nచూడండి!", 112, YELLOW)])
        part("chandra", "చంద్రుడు ఎవరు?", [("బ్రహ్మ కుమారుడు\nఅత్రి మహర్షి", 92, WHITE), ("అత్రి + అనసూయ\n= చంద్రుడు", 100, YELLOW),
                                           ("అందుకే\nచంద్ర వంశం", 108, YELLOW)])
        part("budha", "బుధుడు", [("చంద్రుడు + తార\n= బుధుడు", 100, WHITE), ("బుధుడు + ఇళ", 112, PINK), ("పురూరవుడు!", 130, YELLOW)])
        part("urvashi", "ఊర్వశి ప్రేమ", [("పురూరవుడి\nపరాక్రమం", 108, WHITE), ("అప్సరస\nఊర్వశి", 120, PINK), ("కుమారుడు\nఆయువు", 120, YELLOW)])
        part("nahusha", "నహుషుడు", [("ఆయువు కుమారుడు\nనహుషుడు", 96, WHITE), ("ఇంద్ర పదవి!", 130, YELLOW),
                                    ("అహంకారం!", 130, WHITE), ("శాపం:\nసర్పం!", 130, YELLOW)])
        part("yayati", "యయాతి", [("నహుషుడి కుమారుడు\nయయాతి", 92, WHITE), ("దేవయాని\nశర్మిష్ఠ", 112, PINK),
                                 ("యదువు,\nతుర్వసుడు", 112, YELLOW), ("ద్రుహ్యుడు, అనువు,\nపూరుడు", 92, YELLOW)])
        part("puru", "పూరుడి త్యాగం", [("శుక్రుడి\nశాపం", 120, WHITE), ("తండ్రికి\nయవ్వనం!", 130, YELLOW), ("పూరుడు\nఒక్కడే!", 130, YELLOW)])
        part("yadu", "యాదవ వంశం", [("యదువు నుంచి\nయాదవులు", 100, WHITE), ("అదే వంశంలో", 112, WHITE), ("శ్రీకృష్ణుడు!", 130, YELLOW)])
        part("bharata", "భరతుడు", [("దుష్యంతుడు +\nశకుంతల", 100, PINK), ("కుమారుడు\nభరతుడు", 120, YELLOW), ("అందుకే\nభారతదేశం!", 120, YELLOW)])
        part("kuru", "కురు వంశం", [("కురు\nమహారాజు", 120, WHITE), ("శంతనుడు", 130, YELLOW), ("గంగ కుమారుడు\nభీష్ముడు", 96, WHITE)])
        part("pandava", "కౌరవ పాండవులు", [("సత్యవతి\nవంశం", 112, WHITE), ("ధృతరాష్ట్రుడు\nపాండురాజు", 100, WHITE),
                                          ("కౌరవులు\nపాండవులు!", 116, YELLOW)])
        say("tree", 0.0, None, title("చంద్ర వంశవృక్షం"))
        say("tree", 0.0, None, rf.card(TREE))
        chain("tree", [(0.0, "సేవ్ చేసుకోండి!", 80, WHITE), (m("tree", 1) - 0.1, "పదవి కాదు", 80, WHITE),
                       (m("tree", 2) - 0.1, "త్యాగమే నిలుస్తుంది", 72, YELLOW)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, title("ఆధారం: మహాభారతం"), 0.2)
            first = "సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి"
            last = "కామెంట్‌లో\nజై శ్రీకృష్ణ రాయండి" if youtube else "జై శ్రీకృష్ణ!"
            say(end, 0.0, m(end, 1) - 0.1, vf.caption(first, 112, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption(last, 96, YELLOW))

    # ------------------------------------------------ shots
    def moon(self, t, at=(0.0, 1.75, -0.7), r=0.6):
        return vc.halo(t, at, r, colour=MOON)

    def krishna(self, t):
        return king(t, "bless", "hold", (240, 190, 40), skin=rgb(96, 136, 196), garland=True, moustache=None)

    def couple(self, shot, t, man, lady, child=None, at=0.0):
        shot.add(put(man, (-0.6, 0, 0.2), 0.3, 1.0), put(lady, (0.6, 0, 0.35), -0.3, 1.02))
        if child is not None:
            shot.add(put(child, (0.0, 0, 0.95), 0.0, 0.66 * max(0.01, min(1.0, at))))

    def shot_hook(self, t, u, d):
        moon = self.mark("hook", 1)
        shot = self.cam(t, u, d, vf.GOLDEN if u < moon - 0.2 else vf.NIGHT, a=(0.0, 1.5, 7.4), b=(0.0, 1.6, 6.2))
        if u < moon - 0.2:
            self.court(shot, t)
            shot.add(put(self.krishna(t), (-0.6, 0, 0.3), 0.3, 1.02))
            shot.add(put(king(t, "hold", "raise", (170, 50, 40)), (0.6, 0, 0.3), -0.3, 1.02))
        else:
            self.stars_and_cloud(shot, "cloud-h")
            shot.look = vf.NIGHT
            shot.add(put(king(t, "bless", "hold", (210, 214, 240), moustache=None), (0, 0, 0.1), 0.0, 1.08), self.moon(t))
        return shot

    def shot_chandra(self, t, u, d):
        born = self.mark("chandra", 1)
        shot = self.cam(t, u, d, vf.COSMIC)
        self.stars_and_cloud(shot, "cloud-c")
        if u < born - 0.2:
            shot.add(put(vc.brahma(t), (0.0, 0, 0.0), 0.0, 1.02))
        else:
            self.couple(shot, t, vc.rishi(t, "bless", "hold"), rf.woman(t, (232, 140, 30), (40, 120, 90)),
                        king(t, "fold", "fold", (210, 214, 240), moustache=None), (u - born) * 2)
            shot.add(self.moon(t))
        return shot

    def shot_budha(self, t, u, d):
        ila, son = self.mark("budha", 1), self.mark("budha", 2)
        shot = self.cam(t, u, d, vf.NIGHT if u < ila - 0.2 else DAY)
        if u < ila - 0.2:
            self.stars_and_cloud(shot, "cloud-b")
            shot.look = vf.NIGHT
            self.couple(shot, t, king(t, "bless", "hold", (210, 214, 240), moustache=None), rf.woman(t, (70, 90, 170), (210, 214, 240)),
                        king(t, "fold", "fold", (60, 140, 90), moustache=None), u)
            shot.add(self.moon(t))
        else:
            shot.add(self.kept("forest", self.forest))
            self.couple(shot, t, king(t, "bless", "hold", (60, 140, 90)), rf.woman(t, (196, 40, 48), (232, 170, 40)),
                        king(t, "fold", "fold", moustache=None), u - son + 0.3 if u > son - 0.2 else 0.01)
        return shot

    def shot_urvashi(self, t, u, d):
        nymph, son = self.mark("urvashi", 1), self.mark("urvashi", 2)
        shot = self.cam(t, u, d, vf.GOLDEN)
        self.court(shot, t)
        if u < nymph - 0.2:
            shot.add(put(king(t, "out", "raise"), (0.0, 0, 0.3), 0.0, 1.12))
        else:
            self.couple(shot, t, king(t, "out", "hold"), rf.woman(t, (232, 90, 150), (250, 196, 60)),
                        king(t, "fold", "fold", (232, 140, 30), moustache=None), (u - son) * 2 + 0.3 if u > son - 0.2 else 0.01)
            shot.add(cast.petals(u * 0.7))
        return shot

    def shot_nahusha(self, t, u, d):
        indra, pride, curse = (self.mark("nahusha", i) for i in (1, 2, 3))
        shot = self.cam(t, u, d, vf.GOLDEN if u < pride - 0.2 else vf.BLOOD)
        self.court(shot, t)
        if u < pride - 0.2:
            shot.add(put(king(t, "bless", "hold", (150, 40, 90), garland=u > indra - 0.2), (0.0, 0, 0.3), 0.0, 1.14))
            if u > indra - 0.2:
                shot.add(vc.halo(t, (0.0, 1.8, -0.5), 0.75))
        else:
            fallen = u > curse - 0.2
            proud = king(t, "raise", "point", (150, 40, 90), angry=True)
            shot.add(put(proud, (-0.5, -1.2 * min(1.0, max(0.0, u - curse)) if fallen else 0.0, 0.2), 0.45, 1.05))
            shot.add(put(vc.rishi(t, "bless" if fallen else "fold", "hold", beard=rf.DARK), (0.65, 0, 0.45), -0.45, 0.9))
        return shot

    def shot_yayati(self, t, u, d):
        wives, first, second = (self.mark("yayati", i) for i in (1, 2, 3))
        shot = self.cam(t, u, d, DAY if u < first - 0.2 else vf.GOLDEN, a=(0.0, 1.8, 7.8), b=(0.0, 1.7, 7.0))
        self.court(shot, t)
        if u < first - 0.2:
            shot.add(put(king(t, "bless", "hold", (30, 130, 90)), (0.0, 0, 0.1), 0.0, 1.05))
            if u > wives - 0.2:
                shot.add(put(rf.woman(t, (232, 140, 30), (40, 120, 90)), (-0.85, 0, 0.5), 0.35, 0.95))
                shot.add(put(rf.woman(t, (70, 30, 130), (250, 196, 60)), (0.85, 0, 0.5), -0.35, 0.95))
            return shot
        later = u > second - 0.2
        mother = rf.woman(t, *(((70, 30, 130), (250, 196, 60)) if later else ((232, 140, 30), (40, 120, 90))))
        shot.add(put(mother, (0.0, 0, -0.2), 0.0, 1.05))
        for i, x in enumerate((-0.85, 0.0, 0.85) if later else (-0.65, 0.65)):
            son = king(t + i, "hold", "bless", ((150, 30, 50), (40, 120, 90), (46, 76, 160))[i], moustache=None)
            shot.add(put(son, (x, 0, 0.75), -x * 0.2, 0.66 * min(1.0, af.pop_safe(u - (second if later else first) - i * 0.12 + 0.2))))
        return shot

    def shot_puru(self, t, u, d):
        father, puru = self.mark("puru", 1), self.mark("puru", 2)
        shot = self.cam(t, u, d, vf.BLOOD if u < father - 0.2 else vf.GOLDEN)
        shot.add(self.kept("forest", self.forest))
        if u < father - 0.2:
            shot.add(put(vc.rishi(t, "point", "raise", beard=vc.WHITEHAIR), (-0.55, 0, 0.3), 0.4, 1.02))
            shot.add(put(king(t, "fold", "fold", (30, 130, 90)), (0.6, 0, 0.3), -0.4, 1.02))
        else:
            old = king(t, "bless", "hold", (30, 130, 90), moustache=vc.WHITEHAIR, beard=vc.WHITEHAIR)
            shot.add(put(old, (-0.55, 0, 0.2), 0.4, 1.02))
            shot.add(put(king(t, "fold", "fold", moustache=None), (0.55, 0, 0.45), -0.4, 0.92))
            if u > puru - 0.2:
                shot.add(vc.halo(t, (0.55, 1.6, -0.3), 0.55), cast.petals((u - puru) * 0.8))
        return shot

    def shot_yadu(self, t, u, d):
        krishna = self.mark("yadu", 2)
        shot = self.cam(t, u, d, DAY if u < krishna - 0.2 else vf.GOLDEN)
        self.court(shot, t)
        if u < krishna - 0.2:
            shot.add(put(king(t, "bless", "hold", (150, 30, 50)), (0.0, 0, 0.3), 0.0, 1.1))
        else:
            shot.add(put(self.krishna(t), (0.0, 0, 0.4), 0.0, 1.16), vc.halo(t, (0.0, 1.75, -0.4), 0.75))
            shot.add(cast.petals((u - krishna) * 0.9))
        return shot

    def shot_bharata(self, t, u, d):
        born, name = self.mark("bharata", 1), self.mark("bharata", 2)
        shot = self.cam(t, u, d, DAY if u < name - 0.2 else vf.GOLDEN)
        if u < name - 0.2:
            shot.add(self.kept("forest", self.forest))
            self.couple(shot, t, king(t, "bless", "hold", (170, 50, 40)), rf.woman(t, (60, 140, 90), (232, 170, 40)),
                        king(t, "raise", "out", (232, 140, 30), moustache=None), (u - born) * 2 + 0.3 if u > born - 0.2 else 0.01)
        else:
            self.court(shot, t)
            shot.add(put(king(t, "bless", "hold", (232, 140, 30), garland=True), (0.0, 0, 0.4), 0.0, 1.14),
                     vc.halo(t, (0.0, 1.72, -0.3), 0.7))
        return shot

    def shot_kuru(self, t, u, d):
        shan, bhishma = self.mark("kuru", 1), self.mark("kuru", 2)
        shot = self.cam(t, u, d, DAY if u < bhishma - 0.2 else vf.GOLDEN)
        self.court(shot, t)
        if u < shan - 0.2:
            shot.add(put(king(t, "bless", "hold", (120, 60, 30)), (0.0, 0, 0.3), 0.0, 1.12))
        else:
            self.couple(shot, t, king(t, "bless", "hold", (30, 130, 90)), rf.woman(t, (230, 236, 250), (60, 120, 190)),
                        king(t, "raise", "hold", (235, 232, 224), moustache=None),
                        (u - bhishma) * 2 + 0.3 if u > bhishma - 0.2 else 0.01)
        return shot

    def shot_pandava(self, t, u, d):
        two, sons = self.mark("pandava", 1), self.mark("pandava", 2)
        shot = self.cam(t, u, d, vf.GOLDEN if u < sons - 0.2 else vf.BLOOD, a=(0.0, 1.8, 7.8), b=(0.0, 1.7, 7.2))
        self.court(shot, t)
        if u < two - 0.2:
            shot.add(put(rf.woman(t, (40, 120, 110), (196, 40, 48)), (-0.5, 0, 0.3), 0.3, 1.04))
            shot.add(put(king(t, "bless", "hold"), (0.55, 0, 0.2), -0.3, 1.0))
        elif u < sons - 0.2:
            shot.add(put(king(t, "hold", "hold", (110, 40, 50)), (-0.55, 0, 0.2), 0.3, 1.04))
            shot.add(put(king(t, "bless", "hold", (235, 232, 224)), (0.55, 0, 0.2), -0.3, 1.04))
        else:
            for side, colour, pose in ((-1, (110, 30, 40), "raise"), (1, (46, 76, 160), "bless")):
                for i in range(3):
                    x = side * (0.35 + 0.42 * i)
                    shot.add(put(king(t + i, "hold", pose, colour), (x, 0, 0.5 - 0.35 * i), -side * 0.3, 0.78))
        return shot

    def shot_end_yt(self, t, u, d):
        shot = self.cam(t, u, d, vf.GOLDEN, a=(0.0, 1.6, 6.0), b=(0.0, 1.7, 6.8))
        self.court(shot, t)
        shot.add(put(self.krishna(t), (0.0, 0, 0.2), 0.0, 1.14), vc.halo(t, (0.0, 1.72, -0.55), 0.8))
        shot.add(cast.petals(u * 0.8))
        return shot

    shot_end_meta = shot_end_yt


def soundtrack(film: Film):
    def cut(name):
        return film.cuts[film.order.index(name)]

    # the Ravana score, with its section names mapped to this story's scenes
    names = {"pulastya": "chandra", "sumali": "nahusha", "tapas": "yayati", "sons": "yadu", "fall": "pandava",
             "children": "urvashi", "name": "puru", "tree": "tree"}
    alias = type("Alias", (), {"voice": film.voice, "rate": film.rate,
                               "cuts": [cut(v) for v in names.values()], "order": list(names)})()
    return rf.soundtrack(alias)


if __name__ == "__main__":
    if "--timing" in sys.argv:
        sys.argv.remove("--timing")
        timing.STORY, timing.GAP = STORY, 0.25
        raise SystemExit(timing.main())
    af.Film, af.soundtrack = Film, soundtrack
    raise SystemExit(af.main())
