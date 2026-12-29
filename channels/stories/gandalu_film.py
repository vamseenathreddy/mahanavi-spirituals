"""Careful months of 2027 for the twelve rashis, warm and never frightening (owner, 2026-12-29: "gandalu"). Months
are the two lowest of each rashi in content/rashi_year scores, the same as the careful-months card. Draws on
freetime_film. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.gandalu_film timing|stills|render|cover --dir DIR
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image

from channels.stories import freetime_film as ff
from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

lf.STORY = json.loads((Path(__file__).parent / "rashi_gandalu_2027.json").read_text(encoding="utf-8"))
lf.SC = {s["key"]: s for s in lf.STORY["scenes"]}
lf.TRAITS = lf.STORY["traits"]


class Film(ff.Film):
    def __init__(self, cues):
        super().__init__(cues)
        self.header = mf.words("2027 · జాగ్రత్త నెలలు", 58, mf.GOLD, 860)
        self.acts = [[mf.words(m, 80, mf.GOLD, 880)] for _, m, _ in lf.TRAITS]
        self.tips = [mf.words(t, 56, mf.CREAM, 840) for _, _, t in lf.TRAITS]
        self.h1 = mf.words("2027లో గండాలు", 124, mf.CREAM, 900)
        self.h2 = mf.words("ఏ రాశికి ఎలా?", 116, mf.GOLD, 900)
        self.laugh = mf.words("భయం వద్దు, జాగ్రత్త చాలు", 74, lf.ROSE, 860)
        self.ask = mf.words("మీ రాశి ఏది?", 108, mf.CREAM, 860)

    def rashi(self, f, i, key, t, begin, end, out):
        super().rashi(f, i, key, t, begin, end, out)
        s, o = mf.pop(t, self.c[key][2] - 0.1)
        f.put(self.tips[i], lf.CX, 1180, s, o * out)


ff.Film = Film


def cover(d: Path) -> None:
    film = Film({"total": 20.0, "keys": ["hook"], "starts": [0.0], "hook": [0, 1, 2]})
    f = mf.Frame(lf.cv2.addWeighted(film.night, 0.75, film.dawn, 0.25, 0))
    f.put(mf.words("2027", 210, mf.GOLD, 900), 540, 500)
    f.put(mf.words("ఏ రాశికి", 140, mf.CREAM, 900), 540, 690)
    film.wheel(f, 0.0, 1030, 215, 1.0)
    f.put(mf.words("?", 230, mf.CREAM, 300), 540, 1030)
    f.put(mf.words("ఏ గండం?", 180, lf.WHITE, 900), 540, 1370)
    Image.fromarray(f.img).save(d / "thumb.jpg", quality=93)


ff.cover = cover

if __name__ == "__main__":
    import sys

    at = Path(sys.argv[sys.argv.index("--dir") + 1])
    if "timing" in sys.argv:
        ff.timing(at)
    else:
        ff.main()
