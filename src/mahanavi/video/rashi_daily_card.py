"""Daily "నేటి రాశి ఫలాలు" Short (owner 2026-12-22): one card with all twelve rashis, sunrise colours.

Layout (1080 x 1920 card units): title, date, weekday and the Moon line on top between a Surya medallion (left) and a turning rashi wheel (right); then a 2 x 6 grid of cream boxes,
each with a crimson name tab carrying the drawn rashi symbol. Text is static from the first frame (frame 0 is the cover). Motion lives in the background only: turning sun rays,
the wheel, drifting gold dust, sparkles, a shooting star, a light that travels along the box borders, slow zoom. Mahanavi music, 10 s. Text stays clear of the Shorts buttons
(boxes x 40..976, text ends at x 950) and ends above y 1650.

    python -m mahanavi.video.rashi_daily_card --date 2026-12-23 --out out/daily/daily.mp4 --thumb out/daily/daily.jpg
"""
from __future__ import annotations

import argparse
import datetime as dt
import functools
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.config import PROJECT_ROOT, get_settings
from mahanavi.content import rashi_daily as D
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_symbols as SYM
from mahanavi.video.rashi_kids_card import _dust, _over, _shooting, _sparkles, _wrap
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import space_background

W, H, FPS, SECONDS = 1080, 1920, 30, 10.0
GOLD, CREAM, INK, CRIMSON = (255, 214, 120), (255, 247, 226), (60, 18, 10), (150, 22, 34)
SURYA = PROJECT_ROOT / "assets" / "images" / "deities" / "graha_surya.jpg"
GX0, GCOL, GGAP, GTOP, GBOT = 40, 458, 20, 345, 1646                 # grid: left edge, box width, gap, top, bottom limit
TXT_W = GCOL - 44


def _alpha(m: np.ndarray, color, size: int) -> Image.Image:
    m = (m * 255).astype(np.uint8) if m.max() <= 1.0 else m.astype(np.uint8)
    im = Image.new("RGBA", m.shape[::-1], tuple(color) + (255,))
    im.putalpha(Image.fromarray(m))
    return im.resize((size, size), Image.LANCZOS) if im.size != (size, size) else im


def _medallion(size: int, ring: int = 8, src: Path = SURYA) -> Image.Image:
    im = Image.open(src).convert("RGB")
    s = min(im.size)
    im = im.crop(((im.width - s) // 2, (im.height - s) // 2, (im.width + s) // 2, (im.height + s) // 2)).resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size * 4, size * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, size * 4 - 1, size * 4 - 1), fill=255)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    out.paste(im, (0, 0), m.resize((size, size), Image.LANCZOS))
    d = ImageDraw.Draw(out)
    d.ellipse((1, 1, size - 2, size - 2), outline=GOLD + (255,), width=ring)
    d.ellipse((ring + 3, ring + 3, size - ring - 4, size - ring - 4), outline=(120, 50, 10, 200), width=2)
    return out


def _wheel(size: int) -> Image.Image:
    """Dark disc with a gold ring and the twelve rashi symbols around it."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = size / 2
    d.ellipse((2, 2, size - 3, size - 3), fill=(70, 14, 40, 235), outline=GOLD + (255,), width=7)
    d.ellipse((size * 0.27, size * 0.27, size * 0.73, size * 0.73), outline=GOLD + (170,), width=3)
    d.ellipse((size * 0.40, size * 0.40, size * 0.60, size * 0.60), fill=(255, 190, 70, 255))
    sym = int(size * 0.20)
    for r in range(12):
        a = np.deg2rad(r * 30 - 90)
        x, y = c + np.cos(a) * size * 0.385 - sym / 2, c + np.sin(a) * size * 0.385 - sym / 2
        im.alpha_composite(_alpha(SYM.mask(r, 120), GOLD, sym), (int(x), int(y)))
    return im


def _pill(d: ImageDraw.ImageDraw, box, fill=CRIMSON, outline=GOLD, width=5) -> None:
    d.rounded_rectangle(box, (box[3] - box[1]) // 2, fill=fill + (255,), outline=outline + (255,), width=width)


@functools.lru_cache(maxsize=4)
def layers(day: dt.date) -> dict:
    # sunrise background: maroon to violet with a warm glow behind the title and faint stars
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(yy / H, 0, 1)[..., None]
    top, mid, bot = np.array((120, 24, 36), np.float32), np.array((196, 78, 34), np.float32), np.array((46, 14, 70), np.float32)
    g = np.where(v < 0.22, top + (mid - top) * (v / 0.22), mid + (bot - mid) * np.clip((v - 0.22) / 0.5, 0, 1))
    g += np.exp(-(((xx - 540) / 560) ** 2 + ((yy - 120) / 330) ** 2))[..., None] * np.array((255, 190, 70), np.float32) * 0.6
    stars = np.asarray(space_background(W, H).convert("RGB"), np.float32)
    bg = np.clip(g * 0.92 + stars * 0.22, 0, 255).astype(np.uint8)

    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)

    def ctext(txt, f, y, fill, sw=4, cx=540, stroke=(40, 8, 8)):
        w = hd.textlength(txt, font=f)
        hd.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)

    _pill(hd, (215, 38, 865, 150))
    ctext(D.TITLE, tf(84), 44, GOLD, 4)
    ds, wd = D.date_line(day), D.weekday(day)
    dl = f"{ds}  •  {wd}"
    pw = int(hd.textlength(dl, font=tf(50))) + 80
    _pill(hd, (540 - pw // 2, 164, 540 + pw // 2, 238), (190, 40, 30))
    ctext(dl, tf(50), 166, (255, 255, 255), 3)
    ctext(D.moon_line(day), tf(32), 252, (255, 232, 190), 2)
    sur = _medallion(172)
    head.alpha_composite(sur, (24, 22))
    # grid of boxes
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    pitch = (GBOT - GTOP) / 6
    box_h = int(pitch - 30)
    items = D.rows(day)
    for S in range(34, 29, -1):                                  # biggest size that keeps every text to 3 lines; every wording in rashi_daily fits at 30 (tested)
        if all(len(_wrap(probe, t, tf(S), TXT_W)) <= 3 for _, _, t in items):
            break
    lh = int(S * 1.3)
    boxes = []
    for i, (r, name, txt) in enumerate(items):
        col, row = i % 2, i // 2
        x0 = GX0 + col * (GCOL + GGAP)
        y0 = int(GTOP + row * pitch + 26)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        d.rounded_rectangle((x0, y0, x0 + GCOL, y0 + box_h), 30, fill=CREAM + (244,), outline=GOLD + (255,), width=5)
        d.rounded_rectangle((x0 + 9, y0 + 9, x0 + GCOL - 9, y0 + box_h - 9), 24, outline=(205, 150, 60, 150), width=2)
        wm = _alpha(SYM.mask(r, 160), (200, 130, 50), 150)
        wm.putalpha(wm.getchannel("A").point(lambda a: int(a * 0.14)))
        L.alpha_composite(wm, (x0 + GCOL - 165, y0 + box_h - 160))
        # name tab straddling the top edge
        nf = tf(40)
        nw = int(d.textlength(name, font=nf))
        tw = 62 + nw + 40
        tx0 = x0 + (GCOL - tw) // 2
        _pill(d, (tx0, y0 - 28, tx0 + tw, y0 + 30), CRIMSON, GOLD, 4)
        L.alpha_composite(_alpha(SYM.mask(r, 90), GOLD, 38), (tx0 + 18, y0 - 18))
        d.text((tx0 + 62, y0 - 24), name, font=nf, fill=GOLD, stroke_width=2, stroke_fill=(60, 8, 12))
        ty = y0 + 40
        for ln in _wrap(probe, txt, tf(S), TXT_W):
            d.text((x0 + 22, ty), ln, font=tf(S), fill=INK)
            ty += lh
        B = Image.new("L", (W, H), 0)
        ImageDraw.Draw(B).rounded_rectangle((x0, y0, x0 + GCOL, y0 + box_h), 30, outline=255, width=7)
        boxes.append({"img": np.asarray(L, np.uint8), "top": y0 - 30, "bot": y0 + box_h + 6, "border": np.asarray(B, np.uint8)})
    foot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(foot)
    nf = tf(27, "Regular")
    w = fd.textlength(D.NOTE, font=nf)
    fd.text((540 - w / 2, 1664), D.NOTE, font=nf, fill=(255, 232, 200), stroke_width=2, stroke_fill=(40, 8, 8))
    layers_S = S
    ry = np.zeros((1000, 1000, 3), np.float32)
    c = np.arange(1000, dtype=np.float32) - 500
    ang = np.arctan2(c[:, None], c[None, :])
    rad = np.hypot(c[:, None], c[None, :])
    ray = (0.5 + 0.5 * np.cos(ang * 14)) ** 7 * np.clip(1 - rad / 500, 0, 1) ** 1.4
    ry[...] = ray[..., None] * np.array((255, 205, 110), np.float32) * 0.42
    return {"bg": bg, "rays": ry, "head": np.asarray(head, np.uint8), "boxes": boxes, "foot": np.asarray(foot, np.uint8), "wheel": np.asarray(_wheel(178), np.uint8), "S": layers_S}


def frame(L: dict, t: float) -> np.ndarray:
    z = 1.0 + 0.035 * (t / SECONDS)
    M = cv2.getRotationMatrix2D((W / 2, 200), 0, z)
    out = cv2.warpAffine(L["bg"], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    R = cv2.getRotationMatrix2D((500, 500), t * 6.0, 1.0 + 0.04 * np.sin(t * 1.5))
    ry = cv2.warpAffine(L["rays"], R, (1000, 1000), flags=cv2.INTER_LINEAR)
    y0r = 95 - 500
    sy0, dy0 = max(0, -y0r), max(0, y0r)
    h = min(1000 - sy0, H - dy0)
    out[dy0:dy0 + h, 40:1040] += ry[sy0:sy0 + h] * (0.8 + 0.2 * np.sin(t * 2.0))
    _dust(out, t)
    _shooting(out, t)
    _sparkles(out, t)
    _over(out, L["head"])
    # turning wheel, top right
    wh = L["wheel"]
    Rw = cv2.getRotationMatrix2D((wh.shape[1] / 2, wh.shape[0] / 2), -t * 18.0, 1.0)
    whr = cv2.warpAffine(wh, Rw, (wh.shape[1], wh.shape[0]), flags=cv2.INTER_LINEAR, borderValue=0).astype(np.float32)
    x0, y0 = 880, 20
    a = whr[..., 3:4] / 255.0
    out[y0:y0 + whr.shape[0], x0:x0 + whr.shape[1]] = out[y0:y0 + whr.shape[0], x0:x0 + whr.shape[1]] * (1 - a) + whr[..., :3] * a
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]
    for i, b in enumerate(L["boxes"]):
        ya, yb = max(0, b["top"] - 8), min(H, b["bot"] + 8)
        _over(out, b["img"], y0=ya, y1=yb)
        sw = ((t - i * 0.35) % 3.6) / 1.4
        if 0 <= sw <= 1:
            pos = -150 + sw * (W + 300)
            band = np.exp(-(((xs + ys[ya:yb] * 0.5) - pos) / 90.0) ** 2)[..., None] * (b["border"][ya:yb, :, None].astype(np.float32) / 255.0)
            out[ya:yb] += band * 255 * 0.9
    _over(out, L["foot"])
    return np.clip(out, 0, 255).astype(np.uint8)


def card(day: dt.date, t: float = 1.2) -> Image.Image:
    return Image.fromarray(frame(layers(day), t))


def render(day: dt.date, out: Path, music: Path | None = None) -> Path:
    L = layers(day)
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], music, SECONDS, False))                # noqa: SLF001  music bed only
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a",
           "-t", f"{SECONDS:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(SECONDS * FPS))):
        p.stdin.write(frame(L, i / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def thumbnail(day: dt.date, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card(day, 1.2).save(out, quality=93, subsampling=0)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="2026-12-23")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=Path("out/daily/daily.jpg"))
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.date)
    print(thumbnail(day, a.thumb), "font", layers(day)["S"])
    if a.out:
        print(render(day, a.out))
