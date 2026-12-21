"""Children's 2027 rashi Short (parents' wording): space background, glowing rashi emblem and heading, five coloured rows that slide in one by one,
a soft shimmer over each row, twinkling sparkles, slow background zoom. Mahanavi music only. Text between x 90 and 930, ends above y 1650."""
from __future__ import annotations

import argparse
import random
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.config import get_settings
from mahanavi.content import rashi_kids as K
from mahanavi.content.rashi_weekly import RASHIS
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_symbols as SYM
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import space_background

W, H = 1080, 1920
SECONDS, FPS = 10.0, 30
GOLD, WHITE, SOFT, INK = (255, 214, 120), (255, 255, 255), (222, 214, 238), (10, 8, 24)
ACCENTS = [(255, 214, 120), (120, 210, 255), (255, 150, 185), (140, 235, 170), (200, 160, 255)]
T0, STEP = 0.9, 1.05                                                    # first row time, gap between rows
SPARKS = [(random.Random(i + 7).randint(40, 1040), random.Random(i).randint(60, 1700), random.Random(i + 50).randint(6, 15), random.Random(i + 90).random() * 6.28) for i in range(26)]


def _wrap(d: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur] if cur else lines


def layers(r: int) -> dict:
    bg = space_background(W, H).convert("RGBA")
    m = SYM.mask(r, 640)
    m = (m * 255).astype(np.uint8) if m.max() <= 1.0 else m.astype(np.uint8)
    wm = Image.new("RGBA", (640, 640), GOLD + (255,))
    wm.putalpha(Image.fromarray((m * 0.14).astype(np.uint8)))
    bg.alpha_composite(wm, (220, 1000))
    # head layer: glow, emblem ring with symbol, heading text
    head = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((240, 20, 840, 300), fill=GOLD + (120,))
    glow = glow.filter(ImageFilter.GaussianBlur(70))
    head.alpha_composite(glow)
    hd = ImageDraw.Draw(head)
    cx, cy = W // 2, 90
    hd.ellipse((cx - 64, cy - 64, cx + 64, cy + 64), fill=(24, 16, 60, 235), outline=GOLD + (255,), width=4)
    hd.ellipse((cx - 54, cy - 54, cx + 54, cy + 54), outline=GOLD + (140,), width=2)
    sm = SYM.mask(r, 90)
    sm = (sm * 255).astype(np.uint8) if sm.max() <= 1.0 else sm.astype(np.uint8)
    sym = Image.new("RGBA", (90, 90), GOLD + (255,))
    sym.putalpha(Image.fromarray(sm))
    head.alpha_composite(sym, (cx - 45, cy - 45))

    def ctext(d, txt, f, y, fill, sw=4):
        w = d.textlength(txt, font=f)
        d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=INK)

    ctext(hd, f"{RASHIS[r][0]} రాశి", tf(104), 150, GOLD, 6)
    ctext(hd, K.HEAD2, tf(50), 288, WHITE, 4)
    # rows: the biggest body size that still ends above the app area (y 1640); box x 40..935, text from x 72
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    TOP, LIMIT, FOOTN = 380, 1670, 3
    for S in range(70, 33, -1):
        lab, lh, gap = int(S * 0.9), int(S * 1.33), 10
        items = [(label, _wrap(probe, text, tf(S), 856)) for label, text in K.rows(r)]
        foot = [ _wrap(probe, K.FOOT_LINES[0], tf(int(S * 0.7)), 930), [K.FOOT_LINES[1]] ]
        h_rows = sum(lab + 24 + lh * len(ls) + 22 + gap for _, ls in items)
        h_foot = sum(int(S * 0.7 * 1.4) * len(x) for x in foot) + int(S * 0.62 * 1.5) + 24
        if TOP + h_rows + h_foot <= LIMIT:
            break
    y, rows = TOP, []
    for i, (label, lines) in enumerate(items):
        ac = ACCENTS[i % 5]
        hgt = lab + 24 + lh * len(lines) + 22
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        d.rounded_rectangle((40, y - 10, 935, y + hgt - 10), 28, fill=(30, 22, 70, 210), outline=ac + (190,), width=3)
        d.rounded_rectangle((40, y - 10, 54, y + hgt - 10), 7, fill=ac + (255,))
        d.ellipse((68, y + int(lab * 0.3), 68 + int(lab * 0.4), y + int(lab * 0.7)), fill=ac + (255,))
        d.text((72 + int(lab * 0.55), y), label, font=tf(lab), fill=ac, stroke_width=2, stroke_fill=INK)
        ty = y + lab + 24
        for ln in lines:
            d.text((72, ty), ln, font=tf(S), fill=WHITE, stroke_width=2, stroke_fill=INK)
            ty += lh
        B = Image.new("L", (W, H), 0)
        ImageDraw.Draw(B).rounded_rectangle((40, y - 10, 935, y + hgt - 10), 28, outline=255, width=6)
        rows.append({"img": np.asarray(L, np.uint8), "top": y - 20, "bot": y + hgt + 4, "ac": ac, "border": np.asarray(B, np.uint8)})
        y += hgt + gap
    foot_img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    fd = ImageDraw.Draw(foot_img)
    fy = y + 6
    for ln in foot[0]:
        ctext(fd, ln, tf(int(S * 0.7)), fy, GOLD, 3)
        fy += int(S * 0.7 * 1.4)
    ctext(fd, K.FOOT_LINES[1], tf(int(S * 0.7)), fy, WHITE, 3)
    fy += int(S * 0.7 * 1.4)
    ctext(fd, K.NOTE, tf(int(S * 0.62), "Regular"), fy + 6, SOFT, 2)
    foot = foot_img
    y = fy + int(S * 0.62 * 1.5)
    layers.size = S
    ry = np.zeros((760, 760, 3), np.float32)
    c = np.arange(760, dtype=np.float32) - 380
    ang = np.arctan2(c[:, None], c[None, :])
    rad = np.hypot(c[:, None], c[None, :])
    ray = (0.5 + 0.5 * np.cos(ang * 12)) ** 6 * np.clip(1 - rad / 380, 0, 1) ** 1.5
    ry[...] = ray[..., None] * np.array(GOLD, np.float32) * 0.34
    return {"rays": ry, "bg": np.asarray(bg.convert("RGB"), np.uint8), "head": np.asarray(head, np.uint8), "rows": rows, "foot": np.asarray(foot, np.uint8), "bottom": y}


def _over(out: np.ndarray, rgba: np.ndarray, mult: float = 1.0, dx: int = 0, y0: int = 0, y1: int = H) -> None:
    band = rgba[y0:y1].astype(np.float32)
    if dx:
        M = np.float32([[1, 0, dx], [0, 1, 0]])
        band = cv2.warpAffine(band, M, (W, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=0)
    a = band[..., 3:4] / 255.0 * mult
    out[y0:y1] = out[y0:y1] * (1 - a) + band[..., :3] * a


def _ease(p: float) -> float:
    p = min(1.0, max(0.0, p))
    return 1 - (1 - p) ** 3


def _sparkles(out: np.ndarray, t: float) -> None:
    sp = np.zeros((H, W, 3), np.float32)
    for (x, y, s, ph) in SPARKS:
        v = 0.5 + 0.5 * np.sin(t * 2.2 + ph)
        if v < 0.2:
            continue
        r = max(2, int(s * (0.6 + 0.6 * v)))
        pts = np.array([(x, y - r), (x + r * .22, y - r * .22), (x + r, y), (x + r * .22, y + r * .22), (x, y + r), (x - r * .22, y + r * .22), (x - r, y), (x - r * .22, y - r * .22)], np.int32)
        cv2.fillPoly(sp, [pts], tuple(float(c) * v for c in (255, 236, 170)))
    np.maximum(out, sp, out=out)


PARTS = [(random.Random(i + 300).randint(30, 1050), random.Random(i + 400).randint(0, 1900), random.Random(i + 500).uniform(18, 46), random.Random(i + 600).randint(2, 5), random.Random(i + 700).random() * 6.28) for i in range(34)]


def _dust(out: np.ndarray, t: float) -> None:
    """Gold dust drifting slowly upward."""
    lay = np.zeros((H, W, 3), np.float32)
    for (x, y, sp, r, ph) in PARTS:
        yy = (y - t * sp) % H
        xx = x + 14 * np.sin(t * 0.9 + ph)
        v = 0.55 + 0.45 * np.sin(t * 2.0 + ph)
        cv2.circle(lay, (int(xx), int(yy)), r, tuple(float(c) * v * 0.85 for c in (255, 220, 140)), -1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.4)
    np.maximum(out, lay * 1.3, out=out)


def _shooting(out: np.ndarray, t: float) -> None:
    """A shooting star crossing the upper part every 3.4 s."""
    ph = (t % 3.4) / 1.1
    if ph > 1:
        return
    x0, y0 = 1050 - 80 * int(t // 3.4 % 3), 70 + 90 * int(t // 3.4 % 3)
    x, y = x0 - ph * 620, y0 + ph * 330
    fade = np.sin(ph * np.pi)
    lay = np.zeros((H, W, 3), np.float32)
    for k in range(14):
        f = k / 14
        cv2.circle(lay, (int(x + f * 150), int(y - f * 80)), max(1, int(5 * (1 - f))), tuple(float(c) * (1 - f) * fade for c in (255, 240, 200)), -1, cv2.LINE_AA)
    np.maximum(out, cv2.GaussianBlur(lay, (0, 0), 1.2) * 1.4, out=out)


def frame(L: dict, t: float) -> np.ndarray:
    """All text is static from the first frame; only the background, rays, dust, border light and sparkles move."""
    z = 1.0 + 0.04 * (t / SECONDS)
    M = cv2.getRotationMatrix2D((W / 2, H * 0.3), 0, z)
    out = cv2.warpAffine(L["bg"], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    # slowly turning golden rays behind the emblem, breathing
    R = cv2.getRotationMatrix2D((380, 380), t * 7.0, 1.0 + 0.04 * np.sin(t * 1.6))
    ry = cv2.warpAffine(L["rays"], R, (760, 760), flags=cv2.INTER_LINEAR)
    breathe = 0.8 + 0.2 * np.sin(t * 2.0)
    y0r = 90 - 380
    sy0, dy0 = max(0, -y0r), max(0, y0r)
    h = min(760 - sy0, H - dy0)
    xr = W // 2 - 380
    out[dy0:dy0 + h, xr:xr + 760] += ry[sy0:sy0 + h] * breathe
    _dust(out, t)
    _shooting(out, t)
    _sparkles(out, t)
    _over(out, L["head"])
    ys = np.arange(H, dtype=np.float32)[:, None]
    xs = np.arange(W, dtype=np.float32)[None, :]
    for i, row in enumerate(L["rows"]):
        y0, y1 = max(0, row["top"] - 10), min(H, row["bot"] + 10)
        _over(out, row["img"], y0=y0, y1=y1)
        # a light travelling along the row's border (text untouched), rows take turns
        sw = ((t - i * 0.5) % 3.0) / 1.4
        if 0 <= sw <= 1:
            pos = -150 + sw * (W + 300)
            band = np.exp(-(((xs + ys[y0:y1] * 0.5) - pos) / 90.0) ** 2)[..., None] * (row["border"][y0:y1, :, None].astype(np.float32) / 255.0)
            out[y0:y1] += band * 255 * 0.9
    _over(out, L["foot"])
    return np.clip(out, 0, 255).astype(np.uint8)


def card(r: int, t: float = 1.2) -> Image.Image:
    L = layers(r)
    card.last_bottom = L["bottom"]
    return Image.fromarray(frame(L, t))


def render(r: int, out: Path, music: Path | None = None) -> Path:
    L = layers(r)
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


def thumbnail(r: int, out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card(r, 1.2).save(out, quality=93, subsampling=0)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=4)
    ap.add_argument("--video", type=Path, default=None)
    a = ap.parse_args()
    out = Path("out/kids"); out.mkdir(parents=True, exist_ok=True)
    card(a.rashi).save(out / "kids_simha.jpg", quality=92)
    print("last y", card.last_bottom)
    if a.video:
        print(render(a.rashi, a.video))
