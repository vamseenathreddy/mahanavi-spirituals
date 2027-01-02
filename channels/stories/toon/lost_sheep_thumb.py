"""Cover of the lost sheep: all that matters sits inside y 430 to 1490; it asks, and does not tell the answer.

  python3 -m channels.stories.toon.lost_sheep_thumb --dir out/lost_sheep --out out/lost_sheep/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon import lost_sheep_film as z
from channels.stories.toon.engine import camera
from channels.stories.toon.film import Shot


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = z.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = Shot((0.5, 1.5, 6.4), (0.1, 0.75, 0.0), 40, focus=(0.0, 0.8, 0.4), reach=4.5)
    shot.look = vf.NIGHT
    film.hills(shot, (74, 98, 88), (60, 80, 76))
    shot.add(z.lamb(1.2, 1, 0.5, 0.7, 1.5, -0.4))
    shot.add(z.bush(1.1, 0.5, 1.2))
    shot.add(z.put(z.shepherd(1.2, "out", "chest"), (-0.75, 0, 0.2), 0.6, 0.95))
    vp = camera(shot.eye, shot.target, shot.fov)
    frame = film.renderer.render([s.arrays() for s in shot.soups if s.items], vp, shot.eye, shot.focus, shot.reach, shot.look)
    film.shine(frame, vp, shot)
    image = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)).convert("RGBA")
    d = ImageDraw.Draw(image)

    def line(text: str, y: int, size: int, fill) -> None:
        f, size = vf.fitted(text, size, 920)
        d.text((540, y), text, font=f, fill=fill, anchor="mm", stroke_width=max(6, size // 9), stroke_fill=vf.INKED)

    d.rounded_rectangle([230, 440, 850, 600], radius=75, fill=vf.MAROON_T, outline=vf.GOLD_T, width=10)
    d.text((540, 520), "బైబిల్ కథ", font=vf.fitted("బైబిల్ కథ", 100, 540)[0], fill=vf.YELLOW, anchor="mm",
           stroke_width=4, stroke_fill=vf.INKED)
    line("ఒక్క గొర్రె కోసం", 1345, 92, vf.WHITE)
    line("99 ని వదిలేస్తాడా?", 1462, 104, vf.YELLOW)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
