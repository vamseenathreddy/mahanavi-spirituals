"""Cover of Zacchaeus: all that matters sits inside y 430 to 1490; it asks, and does not tell the answer.

  python3 -m channels.stories.toon.zacchaeus_thumb --dir out/zacchaeus --out out/zacchaeus/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon import zacchaeus_film as z
from channels.stories.toon.engine import camera
from channels.stories.toon.film import Shot


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = z.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = Shot((0.2, 1.9, 6.0), (0.1, 1.55, 0.0), 40, focus=(0.3, 1.6, 0.3), reach=4.5)
    shot.look = vf.GOLDEN
    film.road(shot)
    film.perch(shot, 1.0)
    shot.add(z.put(z.zac(1.0, "chest", "out"), (0.65, 1.42, 0.3), -0.3, z.SMALL))
    shot.add(z.put(z.jesus(1.0, "out", "raise"), (-0.55, 0.0, 0.6), 0.4, 1.0), z.vc.halo(1.0, (-0.55, 1.3, -0.3), 0.55))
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
    line("చెట్టెక్కిన మనిషి", 1215, 118, vf.WHITE)
    line("యేసు ఏమన్నాడు?", 1360, 138, vf.YELLOW)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
