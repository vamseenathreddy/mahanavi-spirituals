"""Sade Sati time-span table Short (owner 2026-12-22): "ఏలినాటి శని కాలవ్యవధి", all twelve rashis in the order their Sade Sati starts, each with its dates and a status
(ముగిసింది / నడుస్తోంది / రాబోతోంది), a crown tag where Sade Sati is traditionally mild or good, and a box that explains what రాజయోగం means.

Midnight-indigo sky, Shani medallion (left), a drawn ringed planet (right), gold-edged rows. Text is static from frame 0; motion is background only (turning rays behind the
planet, stars, gold dust, a light along the row borders, a soft glow behind the running rows). Text x 40..960, ends above y 1650. 10 s, 1080 x 1920.

    python -m mahanavi.video.rashi_sadesati_table_card --date 2026-12-22 --out out/sade/table.mp4 --thumb out/sade/table.jpg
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
from mahanavi.content import rashi_sadesati as S
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_symbols as SYM
from mahanavi.video.rashi_daily_card import _alpha, _medallion, _pill
from mahanavi.video.rashi_kids_card import _dust, _over, _shooting, _sparkles, _wrap
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import space_background

W, H, FPS, SECONDS = 1080, 1920, 30, 10.0
GOLD, WHITE, SOFT = (255, 214, 120), (255, 255, 255), (222, 214, 238)
SHANI = PROJECT_ROOT / "assets" / "images" / "deities" / "graha_shani.jpg"
STATUS_COL = {"ended": (150, 150, 170), "now": (230, 60, 50), "next": (60, 130, 230)}
RX0, RX1, ROW0, ROWP, ROWH = 40, 975, 262, 98, 88
EXP_TOP = ROW0 + 12 * ROWP + 14                                     # y of the explanation box


def _planet(size: int) -> Image.Image:
    """A ringed planet: banded sphere, the ring passes behind the top and in front of the bottom."""
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    c, r = size / 2, size * 0.24
    ring = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ring)
    for k, (a, col) in enumerate([(1.0, (210, 170, 110, 235)), (0.86, (140, 100, 60, 230)), (0.74, (230, 195, 130, 235))]):
        rd.ellipse((c - size * 0.47 * a, c - size * 0.12 * a, c + size * 0.47 * a, c + size * 0.12 * a), outline=col, width=int(size * (0.045 - k * 0.01)))
    ring = ring.rotate(18, resample=Image.BICUBIC)
    back = ring.copy()
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rectangle((0, 0, size, int(c)), fill=255)
    back.putalpha(Image.composite(back.getchannel("A"), Image.new("L", (size, size), 0), mask))
    front = ring.copy()
    front.putalpha(Image.composite(front.getchannel("A"), Image.new("L", (size, size), 0), mask.point(lambda v: 255 - v)))
    im.alpha_composite(back)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    d = np.hypot(xx - c, yy - c)
    shade = np.clip(1 - ((xx - c + r * 0.35) ** 2 + (yy - c + r * 0.35) ** 2) ** 0.5 / (r * 1.6), 0.15, 1)[..., None]
    band = (0.9 + 0.1 * np.sin((yy - c) / r * 9))[..., None]
    col = np.array((214, 170, 98), np.float32) * shade * band
    sph = np.dstack([np.clip(col, 0, 255), np.where(d <= r, 255, 0)[..., None].astype(np.float32)]).astype(np.uint8)
    im.alpha_composite(Image.fromarray(sph, "RGBA").filter(ImageFilter.GaussianBlur(0.8)))
    im.alpha_composite(front)
    return im


def _crown(d: ImageDraw.ImageDraw, x: int, y: int, s: int) -> None:
    pts = [(x, y + s), (x, y + s * 0.3), (x + s * 0.25, y + s * 0.62), (x + s * 0.5, y), (x + s * 0.75, y + s * 0.62), (x + s, y + s * 0.3), (x + s, y + s)]
    d.polygon(pts, fill=GOLD + (255,), outline=(150, 90, 10, 255))


@functools.lru_cache(maxsize=2)
def layers(today: dt.date) -> dict:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = np.clip(yy / H, 0, 1)[..., None]
    top, bot = np.array((18, 12, 52), np.float32), np.array((44, 16, 66), np.float32)
    g = top + (bot - top) * v
    g += np.exp(-(((xx - 880) / 380) ** 2 + ((yy - 150) / 260) ** 2))[..., None] * np.array((170, 110, 40), np.float32) * 0.55
    g += np.exp(-(((xx - 200) / 420) ** 2 + ((yy - 1500) / 520) ** 2))[..., None] * np.array((90, 40, 150), np.float32) * 0.35
    stars = np.asarray(space_background(W, H).convert("RGB"), np.float32)
    bg = np.clip(g * 0.95 + stars * 0.5, 0, 255).astype(np.uint8)

    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)

    def ctext(txt, f, y, fill, sw=4, cx=540, stroke=(20, 6, 30)):
        w = hd.textlength(txt, font=f)
        hd.text((cx - w / 2, y), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=stroke)

    head.alpha_composite(_medallion(170, 8, SHANI), (24, 22))
    head.alpha_composite(_planet(200), (860, 8))
    _pill(hd, (205, 40, 875, 142), (60, 20, 100))
    ctext(S.TABLE_HEAD[0], tf(58), 56, GOLD, 4)
    ctext(S.TABLE_HEAD[1], tf(42), 158, WHITE, 3)
    # rows
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    rows = []
    for i, row in enumerate(S.table_rows(today)):
        y0 = ROW0 + i * ROWP
        col = STATUS_COL[row["status"]]
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        edge = GOLD if row["raja"] else (150, 120, 200)
        d.rounded_rectangle((RX0, y0, RX1, y0 + ROWH), 24, fill=(26, 18, 66, 232), outline=edge + (255,), width=4 if row["raja"] else 3)
        d.ellipse((RX0 + 14, y0 + 15, RX0 + 72, y0 + 73), fill=(70, 28, 100, 255), outline=GOLD + (255,), width=3)
        L.alpha_composite(_alpha(SYM.mask(row["r"], 90), GOLD, 36), (RX0 + 25, y0 + 26))
        nf = tf(38)
        d.text((RX0 + 90, y0 + (6 if row["raja"] else 20)), row["name"], font=nf, fill=WHITE, stroke_width=2, stroke_fill=(20, 6, 30))
        if row["raja"]:
            _crown(d, RX0 + 92, y0 + 56, 20)
            d.text((RX0 + 120, y0 + 53), S.RAJA_TAG, font=tf(22), fill=GOLD)
        pf = tf(30)
        d.text((372, y0 + 8), f"{S._my(row['start'])} నుండి", font=pf, fill=SOFT)
        d.text((372, y0 + 47), f"{S._my(row['end'])} వరకు", font=pf, fill=WHITE, stroke_width=1, stroke_fill=(20, 6, 30))
        sf = tf(30)
        label = S.STATUS_TE[row["status"]]
        sw_ = int(d.textlength(label, font=sf)) + 36
        sx1 = RX1 - 14
        d.rounded_rectangle((sx1 - sw_, y0 + 20, sx1, y0 + 68), 24, fill=col + (255,), outline=(255, 255, 255, 150), width=2)
        d.text((sx1 - sw_ + 18, y0 + 23), label, font=sf, fill=(255, 255, 255), stroke_width=1, stroke_fill=(30, 10, 20))
        B = Image.new("L", (W, H), 0)
        ImageDraw.Draw(B).rounded_rectangle((RX0, y0, RX1, y0 + ROWH), 24, outline=255, width=6)
        rows.append({"img": np.asarray(L, np.uint8), "top": y0 - 6, "bot": y0 + ROWH + 6, "border": np.asarray(B, np.uint8), "now": row["status"] == "now", "box": (sx1 - sw_, y0 + 20, sx1, y0 + 68)})
    # the explanation box
    ex = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ed = ImageDraw.Draw(ex)
    top, bot = EXP_TOP, 1650
    ed.rounded_rectangle((RX0, top, RX1, bot), 28, fill=(255, 245, 220, 245), outline=GOLD + (255,), width=5)
    _crown(ed, RX0 + 26, top + 22, 34)
    ed.text((RX0 + 76, top + 12), S.RAJA_HEAD, font=tf(38), fill=(120, 20, 30))
    for Sz in range(32, 22, -1):
        lines = _wrap(probe, S.RAJA_BODY, tf(Sz), RX1 - RX0 - 52)
        if 66 + len(lines) * int(Sz * 1.32) <= bot - top - 10:
            break
    ty = top + 66
    for ln in lines:
        ed.text((RX0 + 26, ty), ln, font=tf(Sz), fill=(50, 18, 10))
        ty += int(Sz * 1.32)
    foot = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(foot)
    nf = tf(26, "Regular")
    note = S.DISCLAIMER
    fd.text((540 - fd.textlength(note, font=nf) / 2, 1664), note, font=nf, fill=(235, 225, 250), stroke_width=2, stroke_fill=(20, 6, 30))
    ry = np.zeros((900, 900, 3), np.float32)
    c = np.arange(900, dtype=np.float32) - 450
    ang = np.arctan2(c[:, None], c[None, :])
    rad = np.hypot(c[:, None], c[None, :])
    ray = (0.5 + 0.5 * np.cos(ang * 12)) ** 8 * np.clip(1 - rad / 450, 0, 1) ** 1.5
    ry[...] = ray[..., None] * np.array((255, 190, 100), np.float32) * 0.35
    return {"bg": bg, "rays": ry, "head": np.asarray(head, np.uint8), "rows": rows, "ex": np.asarray(ex, np.uint8), "foot": np.asarray(foot, np.uint8)}


def frame(L: dict, t: float) -> np.ndarray:
    z = 1.0 + 0.03 * (t / SECONDS)
    M = cv2.getRotationMatrix2D((W / 2, 200), 0, z)
    out = cv2.warpAffine(L["bg"], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    R = cv2.getRotationMatrix2D((450, 450), t * 5.0, 1.0 + 0.04 * np.sin(t * 1.5))
    ry = cv2.warpAffine(L["rays"], R, (900, 900), flags=cv2.INTER_LINEAR)
    x0, y0 = 960 - 450, 108 - 450
    sx0, dx0 = max(0, -x0), max(0, x0)
    sy0, dy0 = max(0, -y0), max(0, y0)
    w, h = min(900 - sx0, W - dx0), min(900 - sy0, H - dy0)
    out[dy0:dy0 + h, dx0:dx0 + w] += ry[sy0:sy0 + h, sx0:sx0 + w] * (0.8 + 0.2 * np.sin(t * 2.0))
    _dust(out, t)
    _shooting(out, t)
    _sparkles(out, t)
    _over(out, L["head"])
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]
    for i, b in enumerate(L["rows"]):
        ya, yb = max(0, b["top"] - 14), min(H, b["bot"] + 14)
        if b["now"]:                                                          # a soft red glow breathing behind the "running" pills (the text is drawn above it)
            gx0, gy0, gx1, gy1 = b["box"]
            gl = np.zeros((yb - ya, W, 3), np.float32)
            cv2.ellipse(gl, ((gx0 + gx1) // 2, (gy0 + gy1) // 2 - ya), ((gx1 - gx0) // 2 + 18, 34), 0, 0, 360, (255, 70, 50), -1, cv2.LINE_AA)
            gl = cv2.GaussianBlur(gl, (0, 0), 16) * (0.5 + 0.5 * np.sin(t * 3.0))
            out[ya:yb] += gl
        _over(out, b["img"], y0=ya, y1=yb)
        sw = ((t - i * 0.25) % 3.6) / 1.4
        if 0 <= sw <= 1:
            pos = -150 + sw * (W + 300)
            band = np.exp(-(((xs + ys[ya:yb] * 0.5) - pos) / 90.0) ** 2)[..., None] * (b["border"][ya:yb, :, None].astype(np.float32) / 255.0)
            out[ya:yb] += band * 255 * 0.9
    _over(out, L["ex"])
    _over(out, L["foot"])
    return np.clip(out, 0, 255).astype(np.uint8)


def card(today: dt.date, t: float = 1.2) -> Image.Image:
    return Image.fromarray(frame(layers(today), t))


def render(today: dt.date, out: Path, music: Path | None = None) -> Path:
    L = layers(today)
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


def thumbnail(today: dt.date, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card(today, 1.2).save(out, quality=93, subsampling=0)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--date", default="2026-12-22")
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=Path("out/sade/table.jpg"))
    a = ap.parse_args()
    day = dt.date.fromisoformat(a.date)
    print(thumbnail(day, a.thumb))
    if a.out:
        print(render(day, a.out))
