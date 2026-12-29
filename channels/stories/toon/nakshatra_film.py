"""The Moon's 27 wives and the strength each birth star gives (owner, 2026-12-29). Strength words are our own
general wording; the story of Daksha's daughters and the curse is from the Puranas. Posts nothing.

  python3 -m channels.stories.toon.nakshatra_film --timing --takes out/star --out out/star
  python3 -m channels.stories.toon.nakshatra_film --dir out/star --end yt --out out/star/youtube.mp4
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

import numpy as np
from scipy.signal import resample_poly

from channels.stories.toon import after_film as af
from channels.stories.toon import family, trance
from channels.stories.toon import harischandra_timing as timing
from channels.stories.toon import rukmini_film as rk
from channels.stories.toon import vamsha_cast as vc
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.cast import FLAT
from channels.stories.toon.engine import Soup, ball, bead, rgb, v3
from channels.stories.toon.film import Shot, ease, mix, put

STORY = Path(__file__).parents[1] / f"nakshatra_p{os.environ.get('NAK_PART', '1')}.json"
PART = int(os.environ.get("NAK_PART", "1"))
WHITE, YELLOW, PINK = vf.WHITE, vf.YELLOW, rk.PINK
SAREES = ((196, 40, 48), (40, 120, 90), (46, 76, 160), (232, 140, 30), (120, 46, 130), (200, 40, 110), (20, 130, 140),
          (236, 180, 30), (150, 30, 40))


def spoken() -> dict:
    return {s["key"]: s for s in json.loads(STORY.read_text(encoding="utf-8"))["scenes"]}


def moon(at, r: float) -> Soup:
    s = Soup()
    s.add(ball(tuple(at), (r, r, r * 0.4)), rgb(255, 250, 225), FLAT)
    for dx, dy, k in ((-0.3, 0.25, 0.18), (0.25, -0.1, 0.24), (-0.1, -0.4, 0.13)):
        s.add(ball(tuple(at + v3(dx * r, dy * r, r * 0.40)), (k * r, k * r, 0.01)), rgb(228, 220, 196), FLAT)
    return s


def chandra(t, left="down", right="down", **kw):
    return vc.person(t, left, right, dhoti=rgb(244, 240, 232), sash=rgb(120, 140, 220), crown_k=1.0, moustache=None,
                     garland=True, **kw)


def wife(t, i: int, **kw):
    return family.woman(t, "chest", "chest", outfit="married", colours=(rgb(*SAREES[i % 9]), rgb(*SAREES[(i + 4) % 9])),
                        smile=1.0, **kw)


def star_card(name: str, label: str, line: str, colour):
    """the star's name stays; under it the god, then the god's wish, then the strength"""
    def paint(d):
        f, fit = vf.fitted(name, 128, 800)
        d.text((540, 1235), name, font=f, fill=YELLOW, anchor="mm", stroke_width=max(5, fit // 10), stroke_fill=vf.INKED)
        words, lines = line.split(), [line]
        if vf.font(76, 800).getlength(line) > 820:
            cut = min(range(1, len(words)), key=lambda i: max(len(" ".join(words[:i])), len(" ".join(words[i:]))))
            lines = [" ".join(words[:cut]), " ".join(words[cut:])]
        for text, size, fill, y in ((label, 58, PINK, 1335), *((t, 76, colour, 1415 + 82 * i) for i, t in enumerate(lines))):
            f, fit = vf.fitted(text, size, 830)
            d.text((540, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(5, fit // 10), stroke_fill=vf.INKED)

    return vf.layer(paint)


class Film(rk.Film):
    frame = vf.Film.frame

    def texts(self) -> None:
        m, say, chain = self.mark, self.say, self.chain_of
        words = spoken()
        say("hook", 0.0, None, af.title(f"భాగం {PART} / 3", 0))
        first = ([(0.0, "చంద్రుడికి\n27 భార్యలు!", 124, YELLOW), (m("hook", 1) - 0.1, "మీరు పుట్టినప్పుడు\nఆయన ఎక్కడ?", 92, WHITE),
                  (m("hook", 2) - 0.1, "ఆమే\nమీ నక్షత్రం", 116, PINK), (m("hook", 3) - 0.1, "ఒక్కో నక్షత్రానికి\nఒక అధిదేవత!", 96, YELLOW)]
                 if PART == 1 else
                 [(0.0, f"చంద్రుడి భార్యలు\nభాగం {PART}", 104, YELLOW), (m("hook", 1) - 0.1, "మీ అధిదేవత\nఎవరు?", 116, WHITE),
                  (m("hook", 2) - 0.1, "ఎందుకు\nఅయ్యారు?", 120, PINK)])
        chain("hook", first)
        for i in range(27):
            key = f"n{i + 1:02d}"
            if key not in self.order:
                continue
            w = words[key]
            say(key, 0.0, None, af.title(f"{i + 1} / 27", 0))
            say(key, 0.0, m(key, 1) - 0.1, star_card(w["name"], "అధిదేవత", w["god"], WHITE))
            say(key, m(key, 1) - 0.1, m(key, 2) - 0.1, star_card(w["name"], w["god"], w["wish"], WHITE))
            say(key, m(key, 2) - 0.1, None, star_card(w["name"], "మీ బలం", w["strength"], YELLOW))
        if "twist" in self.order:
            say("twist", 0.0, None, af.title("ఇంకొక రహస్యం", 0))
            chain("twist", [(0.0, "చంద్రుడి\nరహస్యం!", 120, YELLOW), (m("twist", 1) - 0.1, "రోహిణి అంటేనే\nఎక్కువ ఇష్టం", 100, PINK),
                        (m("twist", 2) - 0.1, "దక్షుడి\nశాపం!", 130, WHITE), (m("twist", 3) - 0.1, "శివుడి\nఅనుగ్రహం", 116, YELLOW),
                        (m("twist", 4) - 0.1, "అందుకే చంద్రుడు\nతరుగుతాడు,\nపెరుగుతాడు!", 88, WHITE)])
        for end, youtube in (("end_yt", True), ("end_meta", False)):
            if end not in self.order:
                continue
            say(end, 0.0, None, af.title("మీ నక్షత్రం" if youtube else "మహానవి", 0))
            ask = ("మీ నక్షత్రం ఏది?\nకామెంట్ చేయండి" if youtube else "మరిన్ని\nవిశేషాల కోసం") if PART == 3 else f"మిగతా నక్షత్రాలు\nభాగం {PART + 1} లో"
            say(end, 0.0, m(end, 1) - 0.1, vf.caption(ask, 96, WHITE))
            say(end, m(end, 1) - 0.1, None, vf.caption("సబ్‌స్క్రైబ్\nచేయండి" if youtube else "ఫాలో\nఅవ్వండి", 120, YELLOW))

    # ------------------------------------------------ set
    def sky(self, t, k: float, look=None, a=(0.0, 1.8, 6.6), b=(0.0, 1.55, 5.6)) -> Shot:
        shot = Shot(mix(a, b, k), (0.0, 1.05, 0.0), 40, focus=(0, 0.9, 0.2), reach=4.5)
        shot.look = look or vf.NIGHT
        shot.add(self.kept("stars", lambda: vc.stars(2, 420, -9.0, 9.0, -3.0, 13.0)))
        shot.add(self.kept("cloud-n", lambda: vc.clouds_under(0.0, -0.02, 17, 24, -0.2, 2.2, colour=(206, 214, 244))))
        return shot

    def ring(self, shot, t, lit: int, glide: float = 1.0) -> None:
        """27 stars in a circle; the Moon moves to the one being told"""
        centre, r = v3(0.0, 1.20, -0.8), 0.86

        def place(i: float):
            a = math.pi / 2 - i * math.tau / 27
            return centre + v3(math.cos(a) * r, math.sin(a) * r, 0)

        s = Soup()
        for i in range(27):
            done = i <= lit
            s.add(bead(place(i), 0.040 if done else 0.026), rgb(255, 214, 90) if done else rgb(130, 140, 190), FLAT)
        shot.add(s)
        at = place(lit - 1 + glide) + v3(0, 0, 0.12)
        shot.add(moon(at, 0.14))
        shot.glows.append((tuple(at), 0.5, 0.6))

    def shot_star(self, i: int, t, u, d):
        shot = self.sky(t, ease(u / d), a=(0.0, 1.7, 6.2), b=(0.0, 1.55, 5.6))
        self.ring(shot, t, i, ease(min(1.0, u / 0.45)))
        rise = ease(min(1.0, u / 0.35))
        shot.add(put(wife(t, i), (0.0, 0.0, 0.45), 0.18 * math.sin(t * 1.3), 0.9 + 0.14 * rise))
        return shot

    # ------------------------------------------------ shots
    def shot_hook(self, t, u, d):
        you, she = self.mark("hook", 1), self.mark("hook", 2)
        shot = self.sky(t, ease(u / d), a=(0.0, 1.9, 7.6), b=(0.0, 1.55, 5.6))
        if u < you - 0.2:  # the Moon among his wives
            shot.add(moon(v3(0.0, 2.05, -1.0), 0.42))
            shot.glows.append(((0.0, 2.05, -0.8), 1.3, 0.55))
            shot.add(put(chandra(t, "bless", "hold"), (0.0, 0, 0.3)))
            for j, (x, z) in enumerate(((-0.72, 0.0), (0.72, 0.0), (-1.15, -0.7), (1.15, -0.7), (-0.5, -1.1), (0.5, -1.1))):
                shot.add(put(wife(t + j, j), (x, 0, z), -0.3 * x, 0.82))
        else:
            self.ring(shot, t, min(26, int((u - you) * 9)) if u < she else 26)
            if u >= she - 0.2:
                shot.add(put(wife(t, 3), (0.0, 0, 0.35), 0.0, 0.9))
        return shot

    def shot_twist(self, t, u, d):
        love, curse, shiva, so = (self.mark("twist", i) for i in (1, 2, 3, 4))
        shot = self.sky(t, ease(u / d), vf.BLOOD if curse - 0.2 <= u < shiva - 0.2 else vf.NIGHT)
        if u < curse - 0.2:
            size = 0.36
            shot.add(put(chandra(t, "hold", "bless"), (-0.5, 0, 0.2), 0.4, 0.95))
            shot.add(put(wife(t, 3), (0.52, 0, 0.3), -0.4, 0.95))
            if u >= love - 0.2:
                shot.add(vc.halo(t, (0.52, 1.4, -0.4), 0.6, colour=(255, 120, 160)))
        elif u < shiva - 0.2:
            size = mix(0.36, 0.08, ease((u - curse) / max(shiva - curse, 0.1)))
            shot.add(put(vc.rishi(t, "point", "hold", angry=True), (-0.66, 0, 0.3), 0.55, 0.98))
            shot.add(put(chandra(t, "fold", "fold", nod=0.3), (0.64, 0, 0.3), -0.55, 0.9))
        else:
            size = mix(0.08, 0.42, ease((u - shiva) / max(so - shiva, 0.1)))
            if u >= so:  # waning and waxing
                size = 0.25 + 0.17 * math.cos((u - so) * 2.6)
            shot.add(put(chandra(t, "raise", "raise"), (0.0, 0, 0.3)))
        at = v3(0.0, 2.05, -1.0)
        shot.add(moon(at, float(size)))
        shot.glows.append((tuple(at), float(size) * 3, 0.5))
        return shot

    def shot_end_yt(self, t, u, d):
        shot = self.sky(t, ease(u / d), a=(0.0, 1.7, 6.0), b=(0.0, 1.6, 6.6))
        self.ring(shot, t, 26)
        shot.add(put(chandra(t, "bless", "hold"), (0.0, 0, 0.35), 0.0, 0.9))
        for j, x in enumerate((-0.82, 0.82)):
            shot.add(put(wife(t + j, j + 1), (x, 0, 0.0), -0.3 * x, 0.8))
        return shot

    shot_end_meta = shot_end_yt


for _i in range(27):
    setattr(Film, f"shot_n{_i + 1:02d}", lambda self, t, u, d, i=_i: self.shot_star(i, t, u, d))


def soundtrack(film: Film) -> tuple[np.ndarray, int]:
    """our own music, soft under the voice; a bell as each star lights"""
    rate = trance.RATE
    voice = resample_poly(film.voice, rate, film.rate).astype(np.float32)
    n = len(voice)

    def cut(name: str) -> float:
        return film.cuts[film.order.index(name)]

    bright, dark = ("F", "C", "Dm", "Bb"), ("Dm", "Bb", "Gm", "Am")
    p = trance.Part
    first = cut(film.order[1])
    end = n / rate
    calm_to = cut("twist") + film.mark("twist", 2) if PART == 3 else end
    parts = [p(0.0, first, dark, pad=1.0, bright=(0.3, 0.7), arp=0.4, bass=0.6, beat="build"),
             p(first, calm_to, bright, pad=1.0, bright=(0.4, 0.7), arp=0.45, step=2)]
    hits = [("impact", 0.02, 0.6)]
    if PART == 3:
        shiva = cut("twist") + film.mark("twist", 3)
        parts += [p(calm_to, shiva, dark, pad=1.1, bright=(0.2, 0.5), arp=0.25, step=2),
                  p(shiva, end, bright, pad=1.1, bright=(0.45, 0.85), arp=0.6, bass=0.4)]
        hits += [("impact", calm_to, 0.6), ("swell", shiva - 0.8, 1.2)]
    music = trance.render(n / rate, parts, hits)[:n]
    music = np.pad(music, ((0, n - len(music)), (0, 0)))
    music = music * (10 ** (-21.0 / 20) / (float(np.sqrt(np.mean(music**2))) or 1.0))
    music = music * af.ducking(music, voice, rate, under=9.0)[:, None]
    both = voice + 0.10 * af.room(voice, rate, 41)
    track = music + np.stack([both, both], axis=1)
    edge = int(0.7 * rate)
    track[-edge:] *= (np.linspace(1, 0, edge, dtype=np.float32) ** 1.5)[:, None]
    return (0.92 * np.tanh(track / 0.92)).astype(np.float32), rate


if __name__ == "__main__":
    if "--timing" in sys.argv:
        sys.argv.remove("--timing")
        timing.STORY, timing.GAP = STORY, 0.2
        raise SystemExit(timing.main())
    af.Film, af.soundtrack = Film, soundtrack
    raise SystemExit(af.main())
