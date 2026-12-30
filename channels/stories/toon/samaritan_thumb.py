"""Cover of the Good Samaritan: all that matters sits inside y 430 to 1490, so every platform's crop keeps it.

  python3 -m channels.stories.toon.samaritan_thumb --dir out/samaritan --out out/samaritan/thumb.jpg
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon import samaritan_film as dn
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import Shot


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    voice, rate = narration.read(str(args.dir / "voice_meta.wav"))
    film = dn.Film(voice, rate, json.loads((args.dir / "cues_meta.json").read_text(encoding="utf-8")), 2.0)
    shot = Shot((0.0, 1.55, 5.0), (0.0, 1.0, 0.0), 40, focus=(0, 0.7, 0), reach=4.5)
    shot.look = vf.GOLDEN
    film.road(shot)
    shot.add(dn.lying(dn.traveller(1.0, "chest", "down"), (0.2, 0, 0.6)))
    shot.add(dn.put(dn.samaritan(1.0, "out", "out"), (-0.4, -0.3, 0.0), 0.35, 1.02), dn.vc.halo(1.0, (-0.4, 1.0, -0.5), 0.6))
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
    line("మంచి సమరయుడు", 1200, 124, vf.WHITE)
    line("ఎవరు ఆగారు?", 1335, 150, vf.YELLOW)
    line("ఇద్దరు చూసి వెళ్ళిపోయారు", 1455, 74, vf.WHITE)
    image.convert("RGB").save(args.out, quality=93)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
