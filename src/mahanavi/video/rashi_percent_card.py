"""One Short per rashi: 2027 love, money and health as a percentage out of 100 (a viewer's request, 19 Dec 2026). Three bars fill up one after another while the
numbers count up, the ruling planet of the rashi turns in the corner. Rich blue theme, no stars, Mahanavi music only, nothing near the Shorts buttons.
SAMPLE for the owner's review; nothing here posts.

    python -m mahanavi.video.rashi_percent_card --rashi 0 --out out/pct_mesha.mp4 --thumb out/pct_mesha.jpg
    python -m mahanavi.video.rashi_percent_card --all-thumbs out/pct       (twelve cover images)
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content import rashi_percent as RP
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import planet_bg as pb
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_wheel_card import WheelScene, _ease, _premul_resize
from mahanavi.video.rashi_year_short import CH, CW

THEME = "blue"
SECONDS = 11.0
GOLD, WHITE, SOFT = (255, 214, 92), (255, 255, 255), (196, 220, 255)
COLORS = {"love": (255, 112, 164), "money": (255, 206, 70), "health": (98, 226, 148)}
BLOCK_Y = (330, 640, 950)            # top of the love, money and health blocks (card units, 1080 x 1920)
BAR_X0, BAR_X1, BAR_H = 70, 940, 56  # the bar stays left of the Shorts buttons
TEXT_W = 2 * (BAR_X1 - CW // 2)       # widest centred line: its right end stays at x 940, clear of the buttons (right side, below y 1000)
T_FIRST, T_STAGGER, T_FILL = 0.5, 0.6, 1.4
T_LATE = 3.2                         # best months and the foot line fade in
THUMB_T = 4.2


def static_layer(d: dict) -> tuple[Image.Image, Image.Image]:
    """(always visible, fades in late), card units"""
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    g = ImageDraw.Draw(img, "RGBA")
    for k, (line, col, mx) in enumerate(((f"{d['disp']} రాశి {d['year']}", GOLD, 84), (RP.CARD_HEAD, WHITE, 58), ("100కి ఎంత శాతం?", GOLD, 46))):
        size = mx
        while size > 36 and g.textlength(line, font=tf(size, "Black")) > CW - 90:
            size -= 1
        g.text(((CW - g.textlength(line, font=tf(size, "Black"))) / 2, (56, 152, 236)[k]), line, font=tf(size, "Black"), fill=col)
    for row, y in zip(d["rows"], BLOCK_Y):
        col = COLORS[row["area"]]
        g.text((BAR_X0, y), row["te"], font=tf(76, "Black"), fill=WHITE)
        g.rounded_rectangle([BAR_X0, y + 150, BAR_X1, y + 150 + BAR_H], radius=BAR_H // 2, fill=(255, 255, 255, 50))
        lv = row["level"]
        g.text((BAR_X0 + 6, y + 218), lv, font=base._fit(g, lv, 44, "Bold", 640), fill=col)           # noqa: SLF001
    l1, l2 = lines_for("rashi_business")
    size = 52
    while size > 30 and max(g.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        g.text(((CW - g.textlength(ln, font=fr)) / 2, 1462 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(26, "Medium")
    g.text(((CW - g.textlength(RP.DISCLAIMER_CARD, font=fd)) / 2, 1612), RP.DISCLAIMER_CARD, font=fd, fill=one.THEMES[THEME]["note"])
    late = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    h = ImageDraw.Draw(late, "RGBA")
    m = f"మంచి నెలలు: {d['months_te']}"
    h.text(((CW - h.textlength(m, font=base._fit(h, m, 58, "Black", TEXT_W))) / 2, 1278), m, font=base._fit(h, m, 58, "Black", TEXT_W), fill=GOLD)       # noqa: SLF001
    f = d["foot"]
    ff = base._fit(h, f, 40, "Bold", TEXT_W)                                                                                                       # noqa: SLF001
    h.text(((CW - h.textlength(f, font=ff)) / 2, 1366), f, font=ff, fill=WHITE)
    return img, late


class PercentScene:
    """one rashi card; same constructor as the other card scenes so the render helpers of the card engine drive it"""
    sfx: list = []

    def __init__(self, rashi: int = 0, theme: str | None = None, reverse: bool = False):
        self.theme = THEME
        self.d = RP.build(rashi)
        self.seconds = SECONDS
        sc = A.SC
        self.sc = sc
        size = (A.W, A.H)
        bg = one.background(THEME).resize(size, Image.LANCZOS).convert("RGBA")
        main, late = static_layer(self.d)
        out = bg.copy()
        out.alpha_composite(_premul_resize(main, size))
        self.static = np.asarray(out.convert("RGB")).copy()
        self.late = np.asarray(_premul_resize(late, size))
        cx, cy, rad = (910.0, 1805.0, 112.0) if self.d["ruler"] == "saturn" else (905.0, 1775.0, 150.0)       # Saturn's ring is wide: smaller and lower, clear of the notes
        self.planet = pb.Planet(self.d["ruler"], scale=sc, frame_wh=size, duration=self.seconds, cx=cx, cy=cy, radius=rad, brightness=0.95, opacity=1.0, moons=False)
        self.fnt = tf(max(8, round(132 * sc)), "Black")
        self.fnt_pc = tf(max(8, round(70 * sc)), "Black")
        self.masks = []                                                  # the rounded bar of each area at full width, for the moving sheen
        for row, y in zip(self.d["rows"], BLOCK_Y):
            x0, x1 = round(BAR_X0 * sc), round((BAR_X0 + (BAR_X1 - BAR_X0) * row["pct"] / 100) * sc)
            y0, h = round((y + 150) * sc), max(2, round(BAR_H * sc))
            m = np.zeros((h, max(1, x1 - x0)), np.float32)
            cv2.rectangle(m, (h // 2, 0), (max(h // 2, m.shape[1] - h // 2), h - 1), 1.0, -1)
            cv2.circle(m, (h // 2, h // 2), h // 2, 1.0, -1, cv2.LINE_AA)
            cv2.circle(m, (m.shape[1] - h // 2 - 1, h // 2), h // 2, 1.0, -1, cv2.LINE_AA)
            self.masks.append((x0, y0, m))

    def progress(self, i: int, t: float) -> float:
        return _ease((t - (T_FIRST + i * T_STAGGER)) / T_FILL)

    def frame_arr(self, t: float) -> np.ndarray:
        sc = self.sc
        arr = self.static.copy()
        layer = self.planet.render(t)
        x0, y0, x1, y1 = self.planet.box
        roi = arr[y0:y1, x0:x1].astype(np.float32)
        arr[y0:y1, x0:x1] = np.clip(roi * (1.0 - layer[..., 3:4]) + layer[..., :3] * 255.0, 0, 255).astype(np.uint8)
        nums = []
        for i, (row, (bx, by, m)) in enumerate(zip(self.d["rows"], self.masks)):
            p = self.progress(i, t)
            col = COLORS[row["area"]]
            full_w = m.shape[1]
            w = round(full_w * p)
            if w >= 2:
                h = m.shape[0]
                fill = np.zeros((h, full_w, 3), np.float32)
                fill[:] = col
                vis = m.copy()
                vis[:, w:] = 0.0                                          # the bar grows from the left; its round end follows the mask of the full bar scaled below
                if w < full_w:
                    part = np.zeros((h, w), np.float32)
                    cv2.rectangle(part, (h // 2, 0), (max(h // 2, w - h // 2), h - 1), 1.0, -1)
                    cv2.circle(part, (h // 2, h // 2), h // 2, 1.0, -1, cv2.LINE_AA)
                    cv2.circle(part, (w - h // 2 - 1, h // 2), h // 2, 1.0, -1, cv2.LINE_AA)
                    vis = np.zeros_like(m)
                    vis[:, :w] = part
                sheen = 0.0
                if p >= 1.0:                                              # a soft light sweeps along the finished bar every 2.6 s
                    c = ((t - (T_FIRST + i * T_STAGGER + T_FILL)) % 2.6) / 2.6 * (full_w + 160 * sc) - 80 * sc
                    xs = np.arange(full_w, dtype=np.float32)
                    sheen = (0.42 * np.exp(-(((xs - c) / (46 * sc)) ** 2)))[None, :, None]
                reg = arr[by:by + h, bx:bx + full_w].astype(np.float32)
                col_img = fill + 255.0 * sheen
                arr[by:by + h, bx:bx + full_w] = np.clip(reg * (1 - vis[..., None]) + np.clip(col_img, 0, 255) * vis[..., None], 0, 255).astype(np.uint8)
            nums.append((round(row["pct"] * p), col, by))
        if t >= T_LATE:
            WheelScene._blit(arr, self.late, 0, 0, _ease((t - T_LATE) / 0.5))
        img = Image.fromarray(arr)
        d = ImageDraw.Draw(img)
        for (val, col, by), y in zip(nums, BLOCK_Y):
            txt = f"{val}"
            wn = d.textlength(txt, font=self.fnt)
            wp = d.textlength("%", font=self.fnt_pc)
            right = round(BAR_X1 * sc)
            d.text((right - wp - wn - 4, round((y - 18) * sc)), txt, font=self.fnt, fill=col)
            d.text((right - wp, round((y + 62) * sc)), "%", font=self.fnt_pc, fill=col)
        return np.asarray(img)

    def frame(self, t: float) -> Image.Image:
        return Image.fromarray(self.frame_arr(t))


def render(rashi: int, out: Path, **kw) -> Path:
    return A.render(rashi, out, cls=PercentScene, theme=THEME, **kw)


def thumbnail(rashi: int, out: Path, width: int = 1080) -> Path:
    with A._at_width(width):                                            # noqa: SLF001
        img = PercentScene(rashi).frame(THUMB_T).convert("RGB")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, quality=93, subsampling=0, optimize=True)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0, help="0 = Mesha .. 11 = Meena")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    ap.add_argument("--all-thumbs", type=Path, default=None, help="directory for the twelve cover images")
    ap.add_argument("--review", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.all_thumbs:
        for r in range(12):
            print(thumbnail(r, a.all_thumbs / f"pct_{r + 1:02d}_{RP.TRANSLIT[r].lower()}.jpg"))
    if a.thumb:
        print(thumbnail(a.rashi, a.thumb))
    if a.out:
        print(render(a.rashi, a.out))
    if a.review:
        a.review.write_text(RP.review_sheet(), encoding="utf-8")
        print(a.review)


if __name__ == "__main__":
    main()
