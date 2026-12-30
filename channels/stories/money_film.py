"""Top five money rashis of 2027 (owner, 2026-12-30): the lucky countdown with a 3D pot of coins behind the hook and
the cover (frames from Blender in <dir>/coins/). Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.money_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import sys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import lucky_film as lk

ff, lf, mf = lk.ff, lk.lf, lk.mf
lf.STORY = json.loads((Path(__file__).parent / "rashi_money_2027.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]
lk.ORDER = (4, 5, 3, 6, 2)  # సింహం, కన్య, కర్కాటకం, తుల, మిథునం: fifth place first
COINS = Path(sys.argv[sys.argv.index("--dir") + 1]) / "coins" if "--dir" in sys.argv else Path("out/money/coins")


@lru_cache(maxsize=96)
def scene3d(folder: str, k: int) -> np.ndarray:
    """a Blender frame at full size, darkened where the words go"""
    im = Image.open(COINS.parent / folder / f"f{k:04d}.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
    a = np.array(im, np.float32)
    shade = np.ones((1920, 1, 1), np.float32)
    if folder == "coins":
        shade[:760, 0, 0] = np.linspace(0.45, 1.0, 760)
    else:
        rows, level = (0, 250, 420, 860, 950, 1450, 1560, 1920), (0.45, 0.55, 1.0, 1.0, 0.5, 0.5, 1.0, 1.0)
        shade[:, 0, 0] = np.interp(np.arange(1920), rows, level)
    return (a * shade).astype(np.uint8)


class Film(lk.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.ranked = [mf.words(f"{5 - i}. {n}", 112, mf.GOLD, 800) for i, (n, _, _) in enumerate(lf.TRAITS)]
        self.h1 = mf.words("2027 డబ్బు యోగం", 132, mf.CREAM, 880)
        self.h2 = mf.words("టాప్ 5 రాశులు", 124, mf.GOLD, 900)
        self.laugh = mf.words("మీ రాశి ఉందా?", 108, lf.WHITE, 840)

    def background(self, t):
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, k = self.keys[n], int((t - self.edges[n]) * 12) % 48
        return mf.Frame(scene3d(key if key.startswith("r") else "coins", k).copy())

    def rashi(self, f, i, key, t, begin, end, out):
        _, months_at, line_at = self.c[key]
        s, o = mf.pop(t, begin + 0.02)
        f.put(self.ranked[i], 540, 965, s, o * out)
        s, o = mf.pop(t, months_at - 0.1, 0.55)
        f.put(self.months[i], lf.CX, 1110, s, o * out)
        s, o = mf.pop(t, line_at - 0.1)
        f.put(self.lines[i], lf.CX, 1205, s, o * out)

    def end_yt(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        f.put(self.ask, lf.CX, 380, 1.0, mf.ease((t - begin) / 0.4))
        s, o = mf.pop(t, b)
        f.put(self.cmt, lf.CX, 560, s, o)
        s, o = mf.pop(t, c)
        f.put(self.button, lf.CX, 690, s, o)
        f.put(self.press, lf.CX + 48, 692, s, o)

    def end_meta(self, f, t, key, begin, end, out):
        _, b, c = self.c[key]
        f.put(self.ask, lf.CX, 380, 1.0, mf.ease((t - begin) / 0.4))
        s, o = mf.pop(t, c)
        f.put(self.fplate, lf.CX, 620, s, o)
        f.put(self.follow, lf.CX, 620, s, o)

    def hook(self, f, t, key, begin, end, out):
        _, pick, last = self.c[key]
        f.put(self.h1, 530, 385, 1.0, out)
        s, o = mf.pop(t, begin + 0.3)
        f.put(self.h2, 530, 525, s, o * out)
        s, o = mf.pop(t, pick)
        f.put(self.laugh, lf.CX, 660, s, o * out)


def cover(d: Path) -> None:
    f = mf.Frame(scene3d("coins", 0).copy())
    f.put(mf.words("2027", 230, mf.GOLD, 900), 540, 390)
    f.put(mf.words("డబ్బు కలిసొచ్చే", 128, mf.CREAM, 920), 540, 580)
    f.put(mf.words("టాప్ 5 రాశులు", 140, mf.GOLD, 940), 540, 750)
    f.put(mf.words("మీ రాశి ఉందా?", 124, lf.WHITE, 880), 540, 1470)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


ff.Film = Film
ff.cover = cover

if __name__ == "__main__":
    at = Path(sys.argv[sys.argv.index("--dir") + 1])
    if "timing" in sys.argv:
        ff.timing(at)
    elif "stills" in sys.argv:
        lk.stills(at)
    else:
        ff.main()
