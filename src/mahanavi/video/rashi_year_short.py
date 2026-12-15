"""2027 year card Short (Telugu): one rashi, all 12 months, a star rating out of 5 beside each month. Static card over the starry sky, soft music.

    python -m mahanavi.video.rashi_year_short --rashi 0 --out out/y.mp4 [--still out/y.png]"""
from __future__ import annotations

import argparse
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_year as ry
from mahanavi.images.opinion_line import lines_for
from mahanavi.video.lakshmi_name_short import FPS, GOLD, H, W, WHITE
from mahanavi.video.rashi_month_short import STAR_GOLD, ZOD, emoji, sky, tf

SECONDS = 12.0
DIM = (92, 88, 130)
CW, CH = 1080, 1920                      # drawn on a 1080x1920 canvas, then scaled to the video size
ROW0, ROWH = 360, 80
DISCLAIMER = "సాధారణ ఫలితాలు మాత్రమే, వ్యక్తిగత జాతకం కాదు"


def _star(d, cx, cy, r, filled: bool):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    if filled:
        d.polygon(pts, fill=STAR_GOLD)
    else:
        d.polygon(pts, outline=DIM, fill=(255, 255, 255, 14))


def card(rashi: int) -> Image.Image:
    c = ry.build(rashi)
    img = sky().resize((CW, CH), Image.LANCZOS)
    d = ImageDraw.Draw(img, "RGBA")
    # heading: a friendly question to the reader
    z = emoji(ZOD[rashi], 88)
    name = f"{c['disp']} రాశి వారికి"
    f1 = tf(66, "Black")
    w1 = d.textlength(name, font=f1) + (z.width + 20 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.paste(z, (x, 120), z)
        x += z.width + 20
    d.text((x, 118), name, font=f1, fill=GOLD)
    t2 = f"{c['year']} లో ఎలా ఉంటుంది?"
    f2 = tf(60, "Black")
    d.text(((CW - d.textlength(t2, font=f2)) / 2, 214), t2, font=f2, fill=WHITE)
    sub = "మీ నెలవారీ ఫలితం, 5 లో ఎన్ని నక్షత్రాలో చూడండి"
    f3 = tf(28, "Medium")
    d.text(((CW - d.textlength(sub, font=f3)) / 2, 300), sub, font=f3, fill=(205, 205, 235))
    # table: month | stars | one friendly line
    fm, fp = tf(40, "Bold"), tf(29, "Medium")
    for i, m in enumerate(c["months"]):
        y = ROW0 + i * ROWH
        if i % 2 == 0:
            d.rounded_rectangle([46, y - 4, CW - 46, y + ROWH - 12], radius=18, fill=(255, 255, 255, 14))
        d.text((70, y + 6), m["month_te"], font=fm, fill=WHITE)
        for s in range(5):
            _star(d, 318 + s * 52, y + 32, 21, s < m["stars"])
        d.text((596, y + 14), m["phrase"], font=fp, fill=(255, 235, 170) if m["stars"] >= 4 else WHITE)
    y = ROW0 + 12 * ROWH + 4
    best = ", ".join(c["best_months"][:2])
    fb = tf(34, "Black")
    line = f"మీకు బాగా కలిసొచ్చే నెల: {best}"
    d.text(((CW - d.textlength(line, font=fb)) / 2, y), line, font=fb, fill=STAR_GOLD)
    fd = tf(22, "Medium")
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, y + 52), DISCLAIMER, font=fd, fill=(160, 160, 200))
    # reminder (same place and size as on the muhurta Shorts)
    l1, l2 = lines_for("rashi_year")
    # 2026-12-15 (owner): bigger subscribe text; the size shrinks only if a line would not fit the width
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1425 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    return img.resize((W, H), Image.LANCZOS)


def render(rashi: int, out: Path, still: Path | None = None, music: Path | None = None) -> Path:
    img = card(rashi)
    if still:
        img.save(still)
        return still
    frame = np.asarray(img.convert("RGB"), dtype=np.uint8)
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(music), "-filter_complex", "[1:a]afade=t=in:st=0:d=1[a]", "-map", "0:v", "-map", "[a]", "-t", str(SECONDS),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    b = frame.tobytes()
    for _ in range(int(SECONDS * FPS)):
        p.stdin.write(b)
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_year.mp4"))
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.rashi, a.out, a.still))


if __name__ == "__main__":
    main()
