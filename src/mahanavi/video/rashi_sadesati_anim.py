"""Animated Sade Sati (ఏలినాటి శని) duration Short for ALL twelve rashis. SAMPLE for the owner's review: nothing here posts or schedules anything.

Same engine and look as the 2027 business Short (rashi_business_anim): the glowing Saturn sign made of stars breaks up and the stars fly to the
twelve rashi rows, the weakest first, the best rashi last with the finale; once a star is placed it stays; Mahanavi music only; no fade-out.
Differences: the content (content/rashi_shani.py), the card (rashi_shani_card.py), the opening sign (Saturn) and, behind all the text, a real
slowly turning Saturn (planet_bg.py), added on the owner's request ("show that planet, how it rotates slowly").

    python -m mahanavi.video.rashi_sadesati_anim --out out/sadesati.mp4 --thumb out/sadesati.jpg --review out/sadesati_review.txt
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from mahanavi.content import rashi_sadesati as sh
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_sadesati_card as card
from mahanavi.video import zodiac_glyphs as zg
from mahanavi.video.rashi_year_short import CH, CW

THEME = "blue"          # owner 2026-12-19: rich blue; the Shani transit sample keeps the emerald
SEED = 21        # the shared engine takes a rashi number; here it only seeds the random scatter of dust, sparks and star paths
# the planet, in card units (1080 x 1920): where its centre is, the size of the globe, and how strongly it shows
PLANET = dict(cx=880.0, cy=450.0, radius=225.0, brightness=0.55, opacity=0.92, spin_deg_per_s=10.0, moons=False)   # no moons: they would cross the star grid like specks


class SadeSatiScene(A.Scene):
    SIGN = zg.SATURN

    def __init__(self, rashi: int, theme: str = THEME, reverse: bool = False):
        super().__init__(rashi, theme, reverse)
        self.planet = pb.Saturn(scale=A.SC, frame_wh=(A.W, A.H), duration=self.seconds, **PLANET)
        x0, y0, _x1, _y1 = self.planet.box
        a0 = self.planet.render(0.0)[..., 3]

        def free(x: float, y: float) -> bool:                       # no twinkling background star or dust in front of the planet
            xi, yi = int(x) - x0, int(y) - y0
            return not (0 <= yi < a0.shape[0] and 0 <= xi < a0.shape[1] and a0[yi, xi] > 0.10)
        self.twk = [s for s in self.twk if free(s[0], s[1])]
        self.dust = [s for s in self.dust if free(s[0], s[1])]
        self._after_init()

    def _content(self, rashi: int) -> dict:
        return sh.build()

    # owner 2026-12-19 00:02: "stars no need to assemble, make them static and rotating": every rating star is in its place from the first frame and only turns
    # there (same as the love Short); no star sign, no flight, no landing rings, no finale
    def _after_init(self) -> None:
        self.turn = A.STEP * max(1, round(0.9 * self.seconds / A.STEP)) / self.seconds        # about 0.9 rad/s, a whole number of 72 degree steps per loop
        self.rings, self.bursts = [], []
        self.t_final = math.inf
        self.row_land = {i: -10.0 for i in range(12)}            # the empty star slots are there from the start too

    def _home(self, st, t: float) -> float:
        return 0.0

    def _lines(self, D, t: float) -> None:
        return

    def _state(self, st, t: float):
        """upright at the start and at the end (a whole number of 72 degree steps), so the thumbnail is the first frame"""
        return st["p1"][0], st["p1"][1], 21.0, 1.0, self.turn * t, "land"

    def _base_card(self, rashi: int, theme: str):
        return card.card(rows=False, theme=theme)

    def _static(self, rashi: int, theme: str = THEME) -> np.ndarray:
        """card with all text, fully visible from the first frame; the background and the text alpha are kept apart so the planet can sit between them"""
        size = (A.W, A.H)
        txt = card.text_layer(rows=True, theme=theme, stars=False).convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")    # premultiplied resize: no dark fringes
        bg = one.background(theme).resize(size, Image.LANCZOS).convert("RGBA")
        self.bg = np.asarray(bg.convert("RGB")).copy()
        self.ta = np.asarray(txt)[..., 3].astype(np.float32) / 255.0
        self.shield = np.clip(cv2.GaussianBlur(self.ta, (0, 0), 5.0 * A.SC / 0.667) * 2.2, 0.0, 1.0)      # the planet fades a little right behind the letters
        out = bg.copy()
        out.alpha_composite(txt)
        return np.asarray(out.convert("RGB")).copy()

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        """Saturn between the background and the text: frame = static + (background with planet - background) * (1 - text alpha)"""
        layer = self.planet.render(t)
        x0, y0, x1, y1 = self.planet.box
        bgr = self.bg[y0:y1, x0:x1].astype(np.float32)
        layer = layer * (1.0 - 0.70 * self.shield[y0:y1, x0:x1, None])             # keeps the Telugu crisp where it crosses the planet
        behind = bgr * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi + (behind - bgr) * (1.0 - self.ta[y0:y1, x0:x1, None]), 0, 255).astype(np.uint8)


def render(out: Path, theme: str = THEME, **kw) -> Path:
    return A.render(SEED, out, theme=theme, cls=SadeSatiScene, **kw)


def thumbnail(out: Path, theme: str = THEME, width: int = 1080) -> Path:
    """cover image: the finished card with every star placed"""
    return A.thumbnail(SEED, out, theme, width, cls=SadeSatiScene)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path("out/rashi_sadesati.mp4"))
    ap.add_argument("--frame", type=float, default=None, help="render one still at this time (s) instead of the video")
    ap.add_argument("--still", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None, help="write the 1080x1920 thumbnail instead of the video")
    ap.add_argument("--review", type=Path, default=None, help="write the Telugu proofreading sheet")
    ap.add_argument("--theme", choices=sorted(one.THEMES), default=THEME)
    a = ap.parse_args(argv)
    if a.review:
        a.review.parent.mkdir(parents=True, exist_ok=True)
        a.review.write_text(sh.review_sheet() + "\n", encoding="utf-8")
        print(a.review)
    if a.thumb:
        print(thumbnail(a.thumb, a.theme))
        return
    if a.review and not a.still and a.frame is None and a.out == Path("out/rashi_sadesati.mp4"):
        return
    print(render(a.out, a.theme, still_t=a.frame, still=a.still))


if __name__ == "__main__":
    main()
