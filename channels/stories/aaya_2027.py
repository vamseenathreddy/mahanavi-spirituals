"""The still card "income and expense for every rasi until Ugadi 2027" (owner, 2026-12-29), in our own design.
Numbers are the Parabhava panchangam's table, checked against three published copies on 29 Dec 2026.

  python3 -m channels.stories.aaya_2027 --dir out/aaya
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from channels.stories.toon.vamsha_film import fitted, font

ROWS = [("మేషం", 11, 5), ("వృషభం", 5, 14), ("మిథునం", 8, 11), ("కర్కాటకం", 2, 11), ("సింహం", 5, 5), ("కన్య", 8, 11),
        ("తుల", 5, 14), ("వృశ్చికం", 11, 5), ("ధనుస్సు", 14, 11), ("మకరం", 2, 8), ("కుంభం", 2, 8), ("మీనం", 14, 11)]
SIGNS = "♈♉♊♋♌♍♎♏♐♑♒♓"
GOLD, BRIGHT, CREAM = (236, 186, 74), (255, 218, 84), (255, 244, 220)
MAROON, DEEP, INK = (112, 18, 34), (52, 6, 18), (48, 14, 16)
GREEN, RED = (16, 108, 68), (178, 32, 40)


def card() -> Image.Image:
    y = np.linspace(0, 1, 1920)[:, None, None]
    top, low = np.array((128, 22, 40)), np.array((40, 4, 16))
    image = Image.fromarray(np.repeat((top * (1 - y) + low * y), 1080, axis=1).astype(np.uint8), "RGB")
    d = ImageDraw.Draw(image)
    for r, w in ((520, 3), (470, 2), (420, 2)):  # a temple arch of light behind the heading
        d.arc([540 - r, 120, 540 + r, 120 + 2 * r], 180, 360, fill=(150, 62, 44), width=w)
    d.rounded_rectangle([26, 26, 1054, 1894], radius=40, outline=GOLD, width=5)
    d.rounded_rectangle([42, 42, 1038, 1878], radius=30, outline=(150, 96, 40), width=2)
    for x in (110, 970):
        for k, yy in enumerate((70, 118, 160, 196)):
            r = 20 - 3 * k
            d.ellipse([x - r, yy, x + r, yy + 2 * r], fill=(232, 120, 26) if k % 2 else (250, 180, 40))

    def line(text: str, at: int, size: int, fill, wide: int = 940) -> None:
        f, size = fitted(text, size, wide)
        d.text((540, at), text, font=f, fill=fill, anchor="mm", stroke_width=max(2, size // 18), stroke_fill=DEEP)

    line("శ్రీ పరాభవ నామ సంవత్సరం", 262, 50, CREAM, 720)
    line("ఆదాయం ఎంత? ఖర్చు ఎంత?", 350, 92, BRIGHT)
    d.rounded_rectangle([250, 410, 830, 482], radius=36, fill=CREAM)
    f, _ = fitted("1 జనవరి - 6 ఏప్రిల్ 2027", 46, 540)
    d.text((540, 453), "1 జనవరి - 6 ఏప్రిల్ 2027", font=f, fill=MAROON, anchor="mm")

    left, right, head, step = 60, 1020, 508, 78
    end = head + 80 + step * 12 + 12
    d.rounded_rectangle([left, head, right, end], radius=32, fill=(255, 249, 236), outline=GOLD, width=6)
    d.rounded_rectangle([left + 6, head + 6, right - 6, head + 78], radius=26, fill=GOLD)
    for text, x in (("మీ రాశి", 250), ("ఆదాయం", 640), ("ఖర్చు", 880)):
        d.text((x, head + 42), text, font=font(46, 800), fill=INK, anchor="mm")
    symbols = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 38)
    for i, ((name, income, expense), sign) in enumerate(zip(ROWS, SIGNS, strict=True)):
        a = head + 82 + step * i
        mid = a + step // 2
        if income > expense:
            d.rounded_rectangle([left + 12, a + 4, right - 12, a + step - 4], radius=20, fill=(255, 228, 150))
        elif i % 2:
            d.rounded_rectangle([left + 12, a + 4, right - 12, a + step - 4], radius=20, fill=(250, 238, 214))
        d.ellipse([104, mid - 30, 164, mid + 30], fill=MAROON, outline=GOLD, width=3)
        d.text((134, mid + 1), sign, font=symbols, fill=BRIGHT, anchor="mm")
        d.text((196, mid + 8), name, font=font(50, 800), fill=INK, anchor="lm")
        d.text((640, mid), str(income), font=font(56, 900), fill=GREEN, anchor="mm")
        d.text((880, mid), str(expense), font=font(56, 900), fill=RED, anchor="mm")
    line("బంగారు రంగు: ఖర్చు కంటే ఆదాయం ఎక్కువ", end + 46, 40, BRIGHT, 800)
    line("మీ జన్మ రాశి చూసుకోండి", end + 112, 50, CREAM, 720)
    return image


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    args = ap.parse_args()
    from channels.text_posts import still_video

    args.dir.mkdir(parents=True, exist_ok=True)
    picture = args.dir / "thumb.jpg"
    card().save(picture, quality=94, subsampling=0)
    still_video(picture, args.dir / "youtube.mp4")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
