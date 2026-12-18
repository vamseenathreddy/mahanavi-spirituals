"""The 2027 business Short with the rashi's ruling planet (rashi adhipati) turning slowly behind the text (owner 2026-12-18: "yes" to a planet
background for the business Shorts after the Shani sample).

Venus for Vrushabha and Tula, Mercury for Mithuna and Kanya, the Moon for Karkataka, the Sun for Simha, Mars for Vruschika, Jupiter for Dhanussu and
Meena, Saturn for Makara and Kumbha. The planet is picked from the same `LORD` list that prints "రాశి అధిపతి: ..." on the card, so the two always agree.
Mesha (rashi 0) went out on 18 Dec 2026 before the planets existed and is left as it was (PLANET_FROM = 1); `--planet` still renders it with Mars.

It is decoration: the planet is composited between the background and the text (the Telugu is never painted over), the whole thing is switched off by
PLANET_BACKGROUND = False or by the environment variable MAHANAVI_RASHI_PLANET=0, and if it ever fails to build the Short is rendered without it
(rashi_business_anim._make_scene), so a post is never lost to it.
"""
from __future__ import annotations

import contextlib
import os

import cv2
import numpy as np
from PIL import Image

from mahanavi.content import rashi_business as rb
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video.rashi_year_short import CH, CW

PLANET_BACKGROUND = True
PLANET_FROM = 1                    # first rashi index that gets a planet (Mesha was posted without one)
LORD_KIND = {"కుజుడు": "mars", "శుక్రుడు": "venus", "బుధుడు": "mercury", "చంద్రుడు": "moon", "సూర్యుడు": "sun", "గురుడు": "jupiter", "శని": "saturn"}
# where the planet sits and how strongly it shows, in card units (1080 x 1920): top right, behind the heading of the business list and the first months
LOOK = dict(cx=860.0, cy=440.0, radius=208.0, brightness=0.55, opacity=0.92, moons=False)      # the whole globe stays inside the frame (860 + 208 < 1080)
LOOK_BY_KIND: dict[str, dict] = {"saturn": dict(spin_deg_per_s=10.0), "sun": dict(brightness=0.72)}


def kind_for(rashi: int) -> str:
    """the planet of this rashi's lord, as printed on the card"""
    return LORD_KIND[rb.LORD[rashi]]


def enabled() -> bool:
    return PLANET_BACKGROUND and os.environ.get("MAHANAVI_RASHI_PLANET", "1") != "0"


def scene_class(rashi: int) -> type:
    return PlanetScene if enabled() and rashi >= PLANET_FROM else A.Scene


@contextlib.contextmanager
def _flat_background(v: int):
    """the unchanged card code, drawn on a flat black or white background: the difference of the two renders is the exact text alpha"""
    orig = one.background
    one.background = lambda theme=one.THEME: Image.new("RGB", (CW, CH), (v, v, v))
    try:
        yield
    finally:
        one.background = orig


class PlanetScene(A.Scene):
    LOOK_EXTRA: dict = {}             # extra planet settings of a card (spin speed, texture markings)
    KIND: str | None = None          # a card with its own planet (the love life card: Venus) sets this; the business cards use the rashi's lord

    def __init__(self, rashi: int, theme: str = one.THEME, reverse: bool = False):
        self.kind = self.KIND or kind_for(rashi)
        super().__init__(rashi, theme, reverse)
        look = dict(LOOK)
        look.update(LOOK_BY_KIND.get(self.kind, {}))
        look.update(self.LOOK_EXTRA)
        self.planet = pb.Planet(self.kind, scale=A.SC, frame_wh=(A.W, A.H), duration=self.seconds, **look)
        x0, y0, _x1, _y1 = self.planet.box
        a0 = self.planet.render(0.0)[..., 3]

        def free(x: float, y: float) -> bool:                       # no twinkling background star or dust in front of the planet
            xi, yi = int(x) - x0, int(y) - y0
            return not (0 <= yi < a0.shape[0] and 0 <= xi < a0.shape[1] and a0[yi, xi] > 0.10)
        self.twk = [s for s in self.twk if free(s[0], s[1])]
        self.dust = [s for s in self.dust if free(s[0], s[1])]
        for t in (0.0, self.seconds * 0.5, self.seconds):          # the planet is only decoration: find out now, not half way through the video, if it cannot be drawn
            layer = self.planet.render(t)
            if not np.isfinite(layer).all():
                raise ValueError(f"planet {self.kind} rendered non-finite values at t={t}")
            self._backdrop(self.static.copy(), t)                  # the same call every frame makes

    def _static(self, rashi: int, theme: str = one.THEME) -> np.ndarray:
        """the card exactly as before, plus the pieces the planet needs: the background alone and the text alpha"""
        full = super()._static(rashi, theme)
        with _flat_background(0):
            dark = super()._static(rashi, theme)
        with _flat_background(255):
            light = super()._static(rashi, theme)
        ta = 1.0 - (light.astype(np.int16) - dark.astype(np.int16)).mean(-1) / 255.0
        self.ta = np.clip(ta, 0.0, 1.0).astype(np.float32)
        self.bg = np.asarray(one.background(theme).resize((A.W, A.H), Image.LANCZOS).convert("RGB")).copy()
        self.shield = np.clip(cv2.GaussianBlur(self.ta, (0, 0), 5.0 * A.SC / 0.667) * 2.2, 0.0, 1.0)      # the planet fades a little right behind the letters
        return full

    def _backdrop(self, arr: np.ndarray, t: float) -> None:
        """the planet between the background and the text: frame = static + (background with planet - background) * (1 - text alpha)"""
        layer = self.planet.render(t)
        x0, y0, x1, y1 = self.planet.box
        bgr = self.bg[y0:y1, x0:x1].astype(np.float32)
        layer = layer * (1.0 - 0.70 * self.shield[y0:y1, x0:x1, None])             # keeps the Telugu crisp where it crosses the planet
        behind = bgr * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi + (behind - bgr) * (1.0 - self.ta[y0:y1, x0:x1, None]), 0, 255).astype(np.uint8)
