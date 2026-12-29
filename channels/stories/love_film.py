"""How each rashi is in love, with a small tip for 2027 (owner, 2026-12-29). Words are our own, for fun.
Draws on freetime_film, with hearts and a rose line for the tip. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.love_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
import random
from pathlib import Path

from PIL import Image

from channels.stories import freetime_film as ff
from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

lf.STORY = json.loads((Path(__file__).parent / "rashi_love_2027.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]


def heart(w: int) -> mf.Sprite:
    s, c = mf.canvas(w + 8, w + 8)
    c.translate(4, 4)
    c.move_to(w / 2, w * 0.92)
    c.curve_to(-w * 0.25, w * 0.45, w * 0.12, -w * 0.08, w / 2, w * 0.28)
    c.curve_to(w * 0.88, -w * 0.08, w * 1.25, w * 0.45, w / 2, w * 0.92)
    c.set_source_rgba(1.0, 0.36, 0.52, 0.92)
    c.fill()
    return mf.Sprite.of(s)


class Film(ff.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.header = mf.words("2027 · ప్రేమలో మీ రాశి", 58, mf.GOLD, 860)
        self.acts = [[mf.words(a, 86, mf.GOLD, 880)] for _, a, _ in lf.TRAITS]
        self.tips = [mf.words(t, 60, lf.ROSE, 820) for _, _, t in lf.TRAITS]
        self.h1 = mf.words("2027లో ప్రేమ", 132, mf.CREAM, 880)
        self.h2 = mf.words("మీ రాశి ఎలా ఉంటుంది?", 100, mf.GOLD, 900)
        self.laugh = mf.words("మీ వాళ్ల రాశీ చూడండి!", 76, lf.ROSE, 840)
        self.ask = mf.words("మీకు సరిపోయిందా?", 100, mf.CREAM, 860)
        self.heart = heart(46)
        rng = random.Random(11)
        self.hearts = [(rng.randrange(60, 1020), rng.random() * 1900, 40 + rng.random() * 60, 0.5 + rng.random() * 0.7)
                       for _ in range(14)]

    def background(self, t):
        f = super().background(t)
        for x, y0, speed, size in self.hearts:
            y = 1500 - (y0 + speed * t) % 1300
            f.put(self.heart, x + 18 * math.sin(t + y0), y, size, 0.45)
        return f

    def rashi(self, f, i, key, t, begin, end, out):
        super().rashi(f, i, key, t, begin, end, out)
        s, o = mf.pop(t, self.c[key][2] - 0.1)
        f.put(self.tips[i], lf.CX, 1180, s, o * out)


ff.Film = Film


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(lf.cv2.addWeighted(film.night, 0.45, film.dawn, 0.55, 0))
    f.put(mf.words("2027లో ప్రేమ", 140, mf.CREAM, 900), 540, 500)
    f.put(mf.words("మీ రాశి", 150, mf.GOLD, 900), 540, 665)
    film.wheel(f, 0.0, 1015, 215, 1.0)
    f.put(heart(230), 540, 1020)
    f.put(mf.words("ఎలా ఉంటుంది?", 140, lf.WHITE, 900), 540, 1360)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


ff.cover = cover

if __name__ == "__main__":
    import sys

    if "timing" in sys.argv:
        ff.timing(Path(sys.argv[sys.argv.index("--dir") + 1]))
    else:
        ff.main()
