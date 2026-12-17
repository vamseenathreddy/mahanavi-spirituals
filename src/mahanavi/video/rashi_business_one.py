"""2027 business Short (Telugu) for ONE rashi: suitable businesses, 12 months with stars, friendly precautions.

    python -m mahanavi.video.rashi_business_one --rashi 0 --out out/b.mp4 [--still out/b.png]"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw

from mahanavi.content import rashi_business as rb
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_short as base
from mahanavi.video.lakshmi_name_short import GOLD, H, W, WHITE
from mahanavi.video.rashi_month_short import STAR_GOLD, ZOD, emoji, sky, tf
from mahanavi.video.rashi_year_short import CH, CW, _star

SECONDS = 14.0
GREEN, AMBER = (150, 235, 170), (255, 205, 130)
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def card(rashi: int) -> Image.Image:
    c = rb.one(rashi)
    img = sky().resize((CW, CH), Image.LANCZOS)
    d = ImageDraw.Draw(img, "RGBA")
    z = emoji(ZOD[rashi], 80)
    t1 = f"{c['disp']} రాశి వారి వ్యాపారం"
    f1 = tf(62, "Black")
    w1 = d.textlength(t1, font=f1) + (z.width + 18 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.paste(z, (x, 84), z)
        x += z.width + 18
    d.text((x, 82), t1, font=f1, fill=GOLD)
    t2 = "2027 లో ఎలా ఉంటుంది?"
    d.text(((CW - d.textlength(t2, font=f1)) / 2, 172), t2, font=f1, fill=WHITE)
    # businesses that suit
    d.text((60, 282), "మీకు సరిపోయే వ్యాపారాలు", font=tf(36, "Black"), fill=GOLD)
    fb = tf(32, "Bold")
    for k, b in enumerate(c["business"]):           # two columns, three rows
        d.text((84 + (k // 3) * 480, 338 + (k % 3) * 46), "•  " + b, font=base._fit(d, "•  " + b, 32, "Bold", 440), fill=WHITE)
    # months
    y0 = 548
    d.text((60, y0 - 52), "నెలవారీ వ్యాపార ఫలితం", font=tf(36, "Black"), fill=GOLD)
    rowh = 61
    fm, fp = tf(34, "Bold"), tf(27, "Medium")
    for i, m in enumerate(c["months"]):
        yy = y0 + i * rowh
        if i % 2 == 0:
            d.rounded_rectangle([40, yy - 3, CW - 40, yy + rowh - 8], radius=14, fill=(255, 255, 255, 14))
        d.text((62, yy + 3), m["month_te"], font=fm, fill=WHITE)
        for s in range(5):
            _star(d, 300 + s * 46, yy + 25, 18, s < m["stars"])
        d.text((540, yy + 10), m["phrase"], font=fp, fill=(255, 235, 170) if m["stars"] >= 4 else WHITE)
    # precautions
    y = y0 + 12 * rowh + 14
    d.text((60, y), "తీసుకోవాల్సిన జాగ్రత్తలు", font=tf(36, "Black"), fill=AMBER)
    for t in c["tips"]:
        y += 46
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 29, "Medium", CW - 140), fill=WHITE)
    l1, l2 = lines_for("rashi_year")
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1520 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(24, "Medium")
    d.text(((CW - d.textlength(DISCLAIMER, font=fd)) / 2, 1692), DISCLAIMER, font=fd, fill=(160, 160, 200))
    return img.resize((W, H), Image.LANCZOS)


def render(rashi: int, out: Path, still: Path | None = None, music: Path | None = None) -> Path:
    base.card = lambda: card(rashi)          # reuse the video encoder of the all-rashi card
    return base.render(out, still, music)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    ap.add_argument("--out", type=Path, default=Path("out/rashi_business_one.mp4"))
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.rashi, a.out, a.still))


if __name__ == "__main__":
    main()
