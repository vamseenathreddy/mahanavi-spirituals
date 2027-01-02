"""Cover of prodigal: all that matters sits inside y 430 to 1490; it asks, and does not tell the answer.

  python3 -m channels.stories.toon.prodigal_thumb --dir out/prodigal --out out/prodigal/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon import prodigal_film as z
from channels.stories.toon.engine import camera
from channels.stories.toon.film import Shot


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = z.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = film.land(1.2, 2.0, 4.0, vf.GOLDEN, a=(0.0, 1.8, 5.8), b=(0.0, 1.8, 5.8), aim=1.05)
    shot.add(z.put(z.son(1.2, "chest", "down", rich=False), (-0.65, 0, 0.9), 0.7, 1.0))
    shot.add(z.put(z.father(1.2, "out", "down"), (0.65, 0, 0.5), -0.6, 1.05))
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
    line("ఆస్తి పాడుచేసిన కొడుకు", 1345, 92, vf.WHITE)
    line("తండ్రి ఏం చేశాడు?", 1465, 104, vf.YELLOW)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
