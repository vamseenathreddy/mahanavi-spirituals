"""2027 business Short (Telugu): ONE card for all 12 rashis: suitable businesses, good months, months to take care, a friendly tip.

    python -m mahanavi.video.rashi_business_short --out out/b.mp4 [--still out/b.png]"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from mahanavi.config import get_settings
from mahanavi.content import rashi_business as rb
from mahanavi.images.opinion_line import lines_for
from mahanavi.video.lakshmi_name_short import FPS, GOLD, H, W, WHITE
from mahanavi.video.rashi_month_short import STAR_GOLD, ZOD, emoji, sky, tf

SECONDS = 14.0
CW, CH = 1080, 1920
ROW0, ROWH = 268, 100
GREEN, AMBER = (150, 235, 170), (255, 205, 130)
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def _fit(d, text, size, weight, maxw):
    while size > 20 and d.textlength(text, font=tf(size, weight)) > maxw:
        size -= 1
    return tf(size, weight)


def card() -> Image.Image:
    img = sky().resize((CW, CH), Image.LANCZOS)
    d = ImageDraw.Draw(img, "RGBA")
    t1, t2 = "2027 లో మీ వ్యాపారం", "ఎలా ఉంటుంది?"
    f1 = tf(58, "Black")
    d.text(((CW - d.textlength(t1, font=f1)) / 2, 62), t1, font=f1, fill=GOLD)
    d.text(((CW - d.textlength(t2, font=f1)) / 2, 136), t2, font=f1, fill=WHITE)
    sub = "మీ రాశికి ఏ వ్యాపారం, ఏ నెలలు బాగున్నాయో చూడండి"
    f3 = tf(29, "Medium")
    d.text(((CW - d.textlength(sub, font=f3)) / 2, 214), sub, font=f3, fill=(205, 205, 235))
    for i in range(12):
        r = rb.build(i)
        y = ROW0 + i * ROWH
        if i % 2 == 0:
            d.rounded_rectangle([34, y - 4, CW - 34, y + ROWH - 10], radius=16, fill=(255, 255, 255, 14))
        z = emoji(ZOD[i], 40)
        if z:
            img.paste(z, (50, y + 4), z)
        d.text((100, y), r["disp"], font=tf(36, "Black"), fill=GOLD)
        d.text((296, y + 4), r["business"], font=_fit(d, r["business"], 31, "Bold", 740), fill=WHITE)
        l2 = f"మంచి నెలలు: {r['good']}"
        d.text((100, y + 40), l2, font=_fit(d, l2, 28, "Medium", 900), fill=GREEN)
        l3 = f"జాగ్రత్త: {r['care']}  ·  {r['tip']}"
        d.text((100, y + 70), l3, font=_fit(d, l3, 26, "Medium", 920), fill=AMBER)
    l1, l2 = lines_for("rashi_year")
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1495 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(24, "Medium")
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, 1668), DISCLAIMER, font=fd, fill=(160, 160, 200))
    return img.resize((W, H), Image.LANCZOS)


def render(out: Path, still: Path | None = None, music: Path | None = None) -> Path:
    img = card()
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
    ap.add_argument("--out", type=Path, default=Path("out/rashi_business.mp4"))
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.out, a.still))


if __name__ == "__main__":
    main()
