"""Covers of the three nakshatra parts: everything that matters sits inside y 430 to 1490, so the 1:1, 4:5 and 3:4
crops of the three platforms all keep it.

  NAK_PART=1 python3 -m channels.stories.toon.nakshatra_thumb --dir out/star/p1 --out out/star/p1/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import nakshatra_film as nf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera, v3
from channels.stories.toon.film import put

STARS = ("అశ్విని నుంచి ఆశ్లేష వరకు", "మఖ నుంచి జ్యేష్ఠ వరకు", "మూల నుంచి రేవతి వరకు")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = nf.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = film.sky(1.0, 1.0, a=(0.0, 1.55, 5.6), b=(0.0, 1.55, 5.6))
    shot.add(nf.moon(v3(0.0, 1.95, -1.0), 0.46))
    shot.glows.append(((0.0, 1.95, -0.8), 1.4, 0.55))
    shot.add(put(nf.chandra(1.0, "bless", "hold"), (0.0, 0, 0.35), 0.0, 0.92))
    for j, x in enumerate((-0.74, 0.74)):
        shot.add(put(nf.wife(1.0 + j, j + nf.PART), (x, 0, 0.1), -0.3 * x, 0.86))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    film.shine(frame, vp, shot)
    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)

    def line(text: str, y: int, size: int, fill) -> None:
        f, size = vf.fitted(text, size, 900)
        d.text((540, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(6, size // 9), stroke_fill=vf.INKED)

    d.rounded_rectangle([230, 450, 850, 600], radius=75, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 522), f"భాగం {nf.PART} / 3", font=vf.fitted("భాగం 1 / 3", 92, 540)[0], fill=vf.YELLOW, anchor="mm",
           stroke_width=4, stroke_fill=vf.INKED)
    line("చంద్రుడి 27 భార్యలు", 1180, 104, vf.WHITE)
    line("మీ నక్షత్రం ఏది?", 1320, 136, vf.YELLOW)
    line(STARS[nf.PART - 1], 1440, 72, nf.PINK)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
