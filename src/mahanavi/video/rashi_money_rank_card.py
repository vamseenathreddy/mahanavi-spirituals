"""The money ranking Short card: "2027లో డబ్బు ఎక్కువగా కలిసివచ్చే రాశులు" (owner 2026-12-21).

Lakshmi (assets/images/lakshmi108/lakshmi_04.png) glows behind a ranked list of the twelve rashis: first three in green, next three in gold, the rest in purple, each
row with the rashi's drawn symbol, its two best money months, a gradient bar and the percentage. Text lives between x 80 and 940 (card units 1080 x 1920), clear of the Shorts
buttons, and ends above y 1650. Motion is in the background only (slow zoom, twinkling sparkles, a shimmer over the green rows); the card is complete at frame 0, so frame 0 is the
cover. Mahanavi music only, 10 s, 720 x 1280, 30 fps.

    python -m mahanavi.video.rashi_money_rank_card --out out/rank/money.mp4 --thumb out/rank/money.jpg
"""
from __future__ import annotations

import argparse
import functools
import random
import subprocess
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from mahanavi.config import PROJECT_ROOT, get_settings
from mahanavi.content import rashi_money_rank as MR
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS
from mahanavi.video import rashi_business_anim as A
from mahanavi.video import rashi_symbols as SYM
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_percent_card import space_background

W, H, FPS, SECONDS = 720, 1280, 30, 10.0
UW, UH = 1080, 1920                                    # card units
GOLD, WHITE, SOFT = (255, 214, 120), (255, 255, 255), (222, 214, 238)
GREEN_T = (190, 255, 205)
INK = (10, 8, 24)
ROW0, ROWH = 470, 98
LAKSHMI = PROJECT_ROOT / "assets" / "images" / "lakshmi108" / "lakshmi_04.png"
SPARKS = [(random.Random(11).randint(60, 1020), random.Random(i).randint(110, 1700), random.Random(i + 50).randint(7, 16), i * 0.9) for i in range(26)]


def _star(d: ImageDraw.ImageDraw, x, y, s, fill) -> None:
    d.polygon([(x, y - s), (x + s * .22, y - s * .22), (x + s, y), (x + s * .22, y + s * .22), (x, y + s), (x - s * .22, y + s * .22), (x - s, y), (x - s * .22, y - s * .22)], fill=fill)


def _coin(d: ImageDraw.ImageDraw, cx, cy, r) -> None:
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(214, 150, 30, 255), outline=(255, 232, 150, 255), width=max(2, r // 9))
    d.ellipse((cx - r * .72, cy - r * .72, cx + r * .72, cy + r * .72), fill=(255, 205, 70, 255), outline=(176, 118, 20, 255), width=max(1, r // 14))
    d.text((cx, cy), "₹", font=tf(int(r * 1.15)), fill=(150, 90, 10, 255), anchor="mm")


@functools.lru_cache(maxsize=1)
def layers() -> dict:
    """{'bg': background RGB at card size, 'fg': the ranked list and headings (RGBA) at card size, 'shine': mask of the green rows}"""
    base = space_background(UW, UH).convert("RGB")
    g = np.zeros((UH, UW, 3), np.float32)
    yy, xx = np.mgrid[0:UH, 0:UW].astype(np.float32)
    g += np.exp(-(((xx - 540) / 520) ** 2 + ((yy - 300) / 260) ** 2))[..., None] * np.array((255, 170, 40), np.float32) * 0.55
    g += np.exp(-(((xx - 540) / 620) ** 2 + ((yy - 1150) / 700) ** 2))[..., None] * np.array((90, 50, 170), np.float32) * 0.35
    lak = Image.open(LAKSHMI).convert("RGB").resize((UW, UH), Image.LANCZOS)
    bgf = np.asarray(lak, np.float32) * 0.92 + np.asarray(base, np.float32) * 0.15
    yv = np.linspace(0, 1, UH, dtype=np.float32)[:, None, None]
    bgf *= 0.78 + 0.22 * np.clip(1 - np.abs(yv - 0.12) * 3, 0, 1)
    bg = Image.fromarray(np.clip(bgf + g * 0.45, 0, 255).astype(np.uint8))

    fg = Image.new("RGBA", (UW, UH), (0, 0, 0, 0))
    glow = Image.new("RGBA", (UW, UH), (0, 0, 0, 0))
    plates = Image.new("RGBA", (UW, UH), (0, 0, 0, 0))
    shine = Image.new("L", (UW, UH), 0)
    gd, pd, sd = ImageDraw.Draw(glow), ImageDraw.Draw(plates), ImageDraw.Draw(shine)
    for i in range(12):
        y = ROW0 + i * ROWH
        if i < 3:
            gd.rounded_rectangle((74, y - 4, 946, y + 90), 30, fill=(60, 230, 120, 120))
            pd.rounded_rectangle((80, y, 940, y + 86), 26, fill=(6, 60, 30, 168), outline=(120, 255, 170, 255), width=3)
            sd.rounded_rectangle((80, y, 940, y + 86), 26, fill=255)
        elif i < 6:
            gd.rounded_rectangle((74, y - 4, 946, y + 90), 30, fill=(255, 190, 60, 100))
            pd.rounded_rectangle((80, y, 940, y + 86), 26, fill=(70, 42, 6, 168), outline=(255, 205, 90, 255), width=3)
        else:
            pd.rounded_rectangle((80, y, 940, y + 86), 26, fill=(22, 16, 50, 150), outline=(150, 130, 220, 120), width=2)
    fg.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
    fg.alpha_composite(plates)
    d = ImageDraw.Draw(fg)

    def ctext(txt, f, y, fill, sw=4):
        w = d.textlength(txt, font=f)
        d.text(((UW - w) / 2, y), txt, font=f, fill=fill, stroke_width=sw, stroke_fill=INK)

    ctext("2027 లో డబ్బు", tf(92), 190, GOLD, 5)
    ctext("ఎక్కువగా కలిసివచ్చే రాశులు", tf(62), 315, WHITE)
    ctext(MR.NOTE_CARD, tf(28, "Regular"), 412, SOFT, 2)
    for cx, cy, r in ((120, 250, 46), (975, 235, 34), (80, 345, 26), (1010, 330, 24)):
        _coin(d, cx, cy, r)
    medal = [((255, 214, 90), (160, 110, 10)), ((225, 230, 240), (110, 118, 135)), ((236, 160, 100), (130, 70, 30))] + [((255, 205, 90), (140, 90, 10))] * 3
    for i, x in enumerate(MR.ranking()):
        r, y = x["r"], ROW0 + i * ROWH
        top, green = i < 6, i < 3
        by = y + 43
        if top:
            c1, c2 = medal[i]
            d.ellipse((128 - 31, by - 31, 128 + 31, by + 31), fill=c2)
            d.ellipse((128 - 28, by - 28, 128 + 28, by + 28), fill=c1)
            d.text((128, by), str(i + 1), font=tf(40), fill=(60, 36, 4), anchor="mm")
        else:
            d.ellipse((128 - 26, by - 26, 128 + 26, by + 26), fill=(95, 80, 170, 255))
            d.text((128, by), str(i + 1), font=tf(32), fill=WHITE, anchor="mm")
        m = SYM.mask(r, 80)
        m = (m * 255).astype(np.uint8) if m.max() <= 1.0 else m.astype(np.uint8)
        ic = Image.new("RGBA", (80, 80), (255, 214, 120, 255))
        ic.putalpha(Image.fromarray(m))
        fg.alpha_composite(ic, (186, by - 40))
        d = ImageDraw.Draw(fg)
        d.text((282, y - 2), RASHIS[r][0], font=tf(46), fill=WHITE, stroke_width=2, stroke_fill=INK)
        d.text((282, y + 58), "  ·  ".join(TE_MONTHS[m] for m in x["months"]), font=tf(26, "Regular"), fill=GREEN_T if green else (GOLD if top else SOFT))
        bx0, bw, bt, bh = 540, 250, y + 30, 24
        d.rounded_rectangle((bx0, bt, bx0 + bw, bt + bh), 12, fill=(20, 80, 44, 255) if green else ((110, 72, 20, 255) if top else (70, 56, 120, 255)))
        fw = max(8, int(bw * x["pct"] / 100))
        c0, c1 = ((30, 190, 90), (170, 255, 190)) if green else (((255, 170, 30), (255, 238, 150)) if top else ((120, 90, 230), (190, 160, 255)))
        ramp = np.linspace(0, 1, fw, dtype=np.float32)[None, :, None]
        bar = (np.array(c0, np.float32) + (np.array(c1, np.float32) - np.array(c0, np.float32)) * ramp).repeat(bh, 0)
        bi = Image.fromarray(bar.astype(np.uint8)).convert("RGBA")
        mk = Image.new("L", (fw, bh), 0)
        ImageDraw.Draw(mk).rounded_rectangle((0, 0, fw - 1, bh - 1), 12, fill=255)
        bi.putalpha(mk)
        fg.alpha_composite(bi, (bx0, bt))
        d = ImageDraw.Draw(fg)
        d.text((925, by), f"{x['pct']}%", font=tf(48 if top else 44), fill=GREEN_T if green else (GOLD if top else WHITE), anchor="rm", stroke_width=2, stroke_fill=INK)
    bg_s = np.asarray(bg.resize((W, H), Image.LANCZOS), np.uint8)
    fg_s = np.asarray(fg.resize((W, H), Image.LANCZOS), np.uint8)
    sh = np.asarray(shine.resize((W, H), Image.LANCZOS), np.float32) / 255.0
    return {"bg": bg_s, "fg": fg_s, "shine": sh, "bottom": ROW0 + 12 * ROWH}


def frame(L: dict, t: float) -> np.ndarray:
    z = 1.0 + 0.035 * (t / SECONDS)                                     # slow zoom of the background only
    M = cv2.getRotationMatrix2D((W / 2, H * 0.3), 0, z)
    bg = cv2.warpAffine(L["bg"], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    fg = L["fg"].astype(np.float32)
    a = fg[..., 3:4] / 255.0
    out = bg * (1 - a) + fg[..., :3] * a
    # a soft shimmer sweeping over the three green rows
    xs = np.arange(W, dtype=np.float32)[None, :]
    ys = np.arange(H, dtype=np.float32)[:, None]
    pos = -200 + (t % 4.0) / 4.0 * (W + H * 0.6 + 400)
    band = np.exp(-(((xs + ys * 0.6) - pos) / 46.0) ** 2) * L["shine"]
    out += band[..., None] * np.array((120, 255, 170), np.float32) * 0.22
    # twinkling sparkles
    sp = np.zeros((H, W, 3), np.float32)
    k = W / UW
    for (x, y, s, ph) in SPARKS:
        v = 0.5 + 0.5 * np.sin(t * 2.2 + ph)
        if v < 0.15:
            continue
        cx, cy, r = int(x * k), int(y * k), max(2, int(s * k * (0.6 + 0.6 * v)))
        pts = np.array([(cx, cy - r), (cx + r * .22, cy - r * .22), (cx + r, cy), (cx + r * .22, cy + r * .22), (cx, cy + r), (cx - r * .22, cy + r * .22), (cx - r, cy), (cx - r * .22, cy - r * .22)], np.int32)
        cv2.fillPoly(sp, [pts], tuple(float(c) * v for c in (255, 236, 170)))
    out = np.maximum(out, sp)
    return np.clip(out, 0, 255).astype(np.uint8)


def card() -> Image.Image:
    return Image.fromarray(frame(layers(), 0.0))


def render(out: Path, music: Path | None = None) -> Path:
    L = layers()
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], music, SECONDS, False))                # noqa: SLF001  music bed only
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a",
           "-t", f"{SECONDS:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(SECONDS * FPS))):
        p.stdin.write(frame(L, i / FPS).tobytes())
    p.stdin.close()
    ok = p.wait() == 0
    wav.unlink(missing_ok=True)
    if not ok:
        raise SystemExit("ffmpeg failed")
    return out


def thumbnail(out: Path) -> Path:
    out.parent.mkdir(parents=True, exist_ok=True)
    card().save(out, quality=93, subsampling=0)
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--thumb", type=Path, default=None)
    a = ap.parse_args(argv)
    if a.thumb:
        print(thumbnail(a.thumb))
    if a.out:
        print(render(a.out))


if __name__ == "__main__":
    main()
