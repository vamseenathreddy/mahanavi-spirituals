"""One Short per rashi: 2027 love, money and health as a percentage out of 100 (a viewer's request, 19 Dec 2026). Three glass tubes fill with glossy liquid one after
another (a soft spring at the end, a glow at the leading edge) while the numbers count up; a light glint then sweeps along each finished bar. Rich blue theme, no stars,
no planet, Mahanavi music only, nothing near the Shorts buttons. SAMPLE for the owner's review; nothing here posts.

    python -m mahanavi.video.rashi_percent_card --rashi 0 --out out/pct_mesha.mp4 --thumb out/pct_mesha.jpg
    python -m mahanavi.video.rashi_percent_card --all-thumbs out/pct       (twelve cover images)
"""
from __future__ import annotations

import argparse
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from mahanavi.content import rashi_percent as RP
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_wheel_card import WheelScene, _ease, _premul_resize
from mahanavi.video.rashi_year_short import CH, CW

THEME = "blue"
SECONDS = 11.0
GOLD, WHITE = (255, 214, 92), (255, 255, 255)
COLORS = {"love": (255, 112, 164), "money": (255, 206, 70), "health": (98, 226, 148)}
BLOCK_Y = (330, 640, 950)            # top of the love, money and health blocks (card units, 1080 x 1920)
BAR_X0, BAR_X1, BAR_H = 70, 940, 74  # the tube stays left of the Shorts buttons
BAR_DY = 140                         # tube top below the block top
FILL_IN = 6                          # the liquid sits this far inside the glass
LEVEL_DY = 232
TEXT_W = 2 * (BAR_X1 - CW // 2)      # widest centred line: its right end stays at x 940, clear of the buttons (right side, below y 1000)
T_FIRST, T_STAGGER, T_FILL = 0.5, 0.6, 1.5
T_LATE = 3.2                         # best months and the foot line fade in
THUMB_T = 4.6
GLINT_EVERY = 3.4                    # a light glint crosses a finished bar this often


def bounce(x: float) -> float:
    """0..1 -> 0..1 with a small overshoot (about 3 %) on the way: the liquid springs a little past and settles"""
    x = min(1.0, max(0.0, x))
    c1 = 0.6
    return max(0.0, 1.0 + (c1 + 1.0) * (x - 1.0) ** 3 + c1 * (x - 1.0) ** 2)


def settle(x: float) -> float:
    """smooth ease-out for the counting numbers (never above 1)"""
    x = min(1.0, max(0.0, x))
    return 1.0 - (1.0 - x) ** 3


def _smooth(v):
    v = np.clip(v, 0.0, 1.0)
    return v * v * (3.0 - 2.0 * v)


def capsule(h: int, w: int, inset: float = 0.0) -> np.ndarray:
    """anti-aliased pill mask (h, w), 0..1; `inset` shrinks it evenly"""
    r = h / 2.0
    ys = (np.arange(h, dtype=np.float32) + 0.5)[:, None]
    xs = (np.arange(w, dtype=np.float32) + 0.5)[None, :]
    cx = np.clip(xs, r, max(r, w - r))
    d = np.sqrt((xs - cx) ** 2 + (ys - r) ** 2)
    return np.clip(r - inset - d + 0.5, 0.0, 1.0)


def glass_track(w: int, h: int) -> Image.Image:
    """the empty glass tube (card units): dark inner shadow on top, light at the bottom, a bright rim and a soft reflection line"""
    ss = 3
    W, H = w * ss, h * ss
    m = capsule(H, W)
    inner = capsule(H, W, inset=2.6 * ss)
    yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None, None]
    xs = (np.arange(W, dtype=np.float32) + 0.5)[None, :, None]
    top = np.array([4, 14, 70, 170], np.float32)
    bot = np.array([175, 205, 255, 70], np.float32)
    px = top[None, None, :] + (bot - top)[None, None, :] * yy ** 1.5                                # (H,1,4)
    px = np.repeat(px, W, axis=1)
    rim = (m - inner)[..., None]
    rim_a = (150.0 - 70.0 * yy)                                                                      # rim a bit stronger on top
    px[..., :3] = px[..., :3] * (1 - rim) + 255.0 * rim
    px[..., 3:] = px[..., 3:] * (1 - rim) + rim_a * rim
    r = H / 2.0
    fade = _smooth((xs - 0.9 * r) / (1.0 * r)) * _smooth(((W - 0.9 * r) - xs) / (1.0 * r))
    line = 0.42 * np.exp(-(((yy - 0.20) / 0.05) ** 2)) * fade                                       # reflection of the window on the glass
    px[..., :3] = px[..., :3] + (255.0 - px[..., :3]) * line
    px[..., 3:] = np.maximum(px[..., 3:], 255.0 * line * 0.9)
    px[..., 3] = px[..., 3] * m
    img = Image.fromarray(np.clip(px, 0, 255).astype(np.uint8), "RGBA").convert("RGBa").resize((w, h), Image.LANCZOS).convert("RGBA")
    return img


def static_layer(d: dict) -> tuple[Image.Image, Image.Image]:
    """(always visible, fades in late), card units"""
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    g = ImageDraw.Draw(img, "RGBA")
    for k, (line, col, mx) in enumerate(((f"{d['disp']} రాశి {d['year']}", GOLD, 84), (RP.CARD_HEAD, WHITE, 58), (RP.CARD_ASK, GOLD, 52))):
        size = mx
        while size > 36 and g.textlength(line, font=tf(size, "Black")) > CW - 90:
            size -= 1
        g.text(((CW - g.textlength(line, font=tf(size, "Black"))) / 2, (56, 152, 236)[k]), line, font=tf(size, "Black"), fill=col)
    track = glass_track(BAR_X1 - BAR_X0, BAR_H)
    for row, y in zip(d["rows"], BLOCK_Y):
        col = COLORS[row["area"]]
        g.text((BAR_X0, y), row["te"], font=tf(76, "Black"), fill=WHITE)
        img.alpha_composite(track, (BAR_X0, y + BAR_DY))
        lv = row["level"]
        g.text((BAR_X0 + 6, y + LEVEL_DY), lv, font=base._fit(g, lv, 44, "Bold", 640), fill=col)           # noqa: SLF001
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
    fm = base._fit(h, m, 58, "Black", TEXT_W)                                                       # noqa: SLF001
    h.text(((CW - h.textlength(m, font=fm)) / 2, 1278), m, font=fm, fill=GOLD)
    f = d["foot"]
    ff = base._fit(h, f, 76, "Black", TEXT_W)                                                       # noqa: SLF001
    h.text(((CW - h.textlength(f, font=ff)) / 2, 1352), f, font=ff, fill=WHITE)
    return img, late


def draw_bar(arr: np.ndarray, x0: int, y0: int, h: int, w: int, col, sc: float, head: float = 0.0, glint: float | None = None) -> None:
    """glossy liquid of width w and height h with its left end at (x0, y0), composited into arr (uint8 RGB) in place.
    head: strength (0..1) of the glow at the leading edge; glint: x position (px from the bar's left) of a light glint, or None"""
    if w < 6:
        return
    H, Wf = arr.shape[:2]
    c = np.array(col, np.float32)
    white = np.float32(255.0)
    R = 1.1 * h                                                                                       # radius of the head glow
    pad = int(round(max(30 * sc, 2.5 * R)))                                                           # wide enough that no glow is cut at the edge of the region
    gx0, gy0 = max(0, x0 - pad), max(0, y0 - pad)
    gx1, gy1 = min(Wf, x0 + w + pad), min(H, y0 + h + pad)
    reg = arr[gy0:gy1, gx0:gx1].astype(np.float32)
    ox, oy = x0 - gx0, y0 - gy0
    outer = capsule(h, w)
    inner = capsule(h, w, inset=max(1.2, 2.2 * sc))
    # coloured glow around the liquid
    m = np.zeros(reg.shape[:2], np.float32)
    m[oy:oy + h, ox:ox + w] = outer
    glow = cv2.GaussianBlur(m, (0, 0), 9.0 * sc)
    reg += c * (0.55 * glow)[..., None]
    # body: light on top, deeper below, a bright bounce of light at the very bottom, a little brighter toward the head
    yy = ((np.arange(h, dtype=np.float32) + 0.5) / h)[:, None, None]
    xs = (np.arange(w, dtype=np.float32) + 0.5)[None, :, None]
    top = c + (white - c) * 0.34
    bot = c * 0.76
    body = np.where(yy < 0.5, top + (c - top) * (yy / 0.5), c + (bot - c) * ((yy - 0.5) / 0.5))
    body = body + (white - body) * ((np.clip((yy - 0.80) / 0.20, 0, 1) ** 2) * 0.35)
    body = body * (0.90 + 0.10 * np.clip(xs / w, 0, 1))
    r = h / 2.0
    fade = _smooth((xs - 0.8 * r) / (0.9 * r)) * _smooth(((w - 0.8 * r) - xs) / (0.9 * r))
    img = body + (white - body) * (0.70 * np.exp(-(((yy - 0.25) / 0.09) ** 2)) * fade)              # the gloss strip
    if glint is not None:
        rows = (np.arange(h, dtype=np.float32) - h / 2)[:, None, None]
        dx = xs - glint - 0.9 * rows
        img = img + (white - img) * (0.42 * np.exp(-((dx / (24 * sc)) ** 2)))
    edge = c * 0.45
    rgb = edge * (outer - inner)[..., None] + img * inner[..., None]
    a = (outer * 0.96)[..., None]
    sub = reg[oy:oy + h, ox:ox + w]
    reg[oy:oy + h, ox:ox + w] = sub * (1.0 - a) + rgb * 0.96
    if head > 0.0:                                                                                    # bright glow at the leading edge while it moves
        yg, xg = np.mgrid[0:reg.shape[0], 0:reg.shape[1]].astype(np.float32)
        g = np.exp(-(((xg - (ox + w - r)) ** 2 + (yg - (oy + r)) ** 2) / (R * R)))
        reg += (c + (white - c) * 0.6) * (0.50 * head * g)[..., None]
    arr[gy0:gy1, gx0:gx1] = np.clip(reg, 0, 255).astype(np.uint8)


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
        self.fnt = tf(max(8, round(132 * sc)), "Black")
        self.fnt_pc = tf(max(8, round(70 * sc)), "Black")
        self.h = max(4, round((BAR_H - 2 * FILL_IN) * sc))
        self.x0 = round((BAR_X0 + FILL_IN) * sc)
        self.max_w = round((BAR_X1 - BAR_X0 - 2 * FILL_IN) * sc)             # the liquid never goes past the glass
        self.y0 = [round((y + BAR_DY + FILL_IN) * sc) for y in BLOCK_Y]

    def start(self, i: int) -> float:
        return T_FIRST + i * T_STAGGER

    def progress(self, i: int, t: float) -> float:
        return settle((t - self.start(i)) / T_FILL)

    def bar_w(self, i: int, t: float) -> int:
        x = (t - self.start(i)) / T_FILL
        return min(self.max_w, round(self.max_w * self.d["rows"][i]["pct"] / 100.0 * bounce(x)))

    def frame_arr(self, t: float) -> np.ndarray:
        sc = self.sc
        arr = self.static.copy()
        nums = []
        for i, row in enumerate(self.d["rows"]):
            col = COLORS[row["area"]]
            w = self.bar_w(i, t)
            since = t - (self.start(i) + T_FILL)
            head = 1.0 if since < 0 else float(np.exp(-since / 0.55))
            glint = None
            if since > 0.4:
                ph = ((since - 0.4) % GLINT_EVERY) / GLINT_EVERY
                if ph < 0.5:
                    glint = -40 * sc + (w + 80 * sc) * (ph / 0.5)
            draw_bar(arr, self.x0, self.y0[i], self.h, w, col, sc, head=head if t >= self.start(i) else 0.0, glint=glint)
            nums.append((round(row["pct"] * self.progress(i, t)), col))
        if t >= T_LATE:
            WheelScene._blit(arr, self.late, 0, 0, _ease((t - T_LATE) / 0.5))
        img = Image.fromarray(arr)
        d = ImageDraw.Draw(img)
        for (val, col), y in zip(nums, BLOCK_Y):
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
    ap.add_argument("--at", type=float, default=None, help="with --thumb: the moment of the animation to freeze (seconds)")
    a = ap.parse_args(argv)
    global THUMB_T
    if a.at is not None:
        THUMB_T = a.at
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
