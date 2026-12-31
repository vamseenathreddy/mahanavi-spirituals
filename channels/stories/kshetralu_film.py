"""12 రాశుల పుణ్యక్షేత్రాలు 2027 (owner, 31 Dec 2026): the wheel and list, each temple hidden until spoken.

  python3 -m channels.stories.kshetralu_film --dir out/kshetra --end yt --out out/kshetra/youtube.mp4
"""
from __future__ import annotations

import json
import math
from pathlib import Path

from PIL import Image, ImageDraw

from channels.stories import swabhavam_film as sf

g = sf.g
STORY = json.loads((Path(__file__).parent / "kshetralu_2027.json").read_text(encoding="utf-8"))
sf.STORY = g.STORY = STORY
TOP, ROW, BG = sf.TOP, sf.ROW, sf.BG


class Film(sf.Film):
    def board(self, t: float, lit: int | None, shown: int) -> Image.Image:
        image = Image.new("RGB", (g.W, g.H), BG)
        image.paste(self.head(int(t * 12) % len(self.wheel)), (0, 0))
        d = ImageDraw.Draw(image, "RGBA")
        d.rounded_rectangle([60, 382, 950, 570], radius=45, fill=(14, 2, 24, 240), outline=g.GOLD, width=8)
        for text, y, size, ink in (("మీ రాశి పుణ్యక్షేత్రం", 436, 82, g.YELLOW), ("2027", 522, 76, g.WHITE)):
            d.text((505, y), text, font=g.fit(text, size, 830), fill=ink, anchor="mm", stroke_width=6, stroke_fill=g.INK)
        for i, (name, word, _, _) in enumerate(STORY["rasis"]):
            y, on = TOP + i * ROW, i == lit
            d.rounded_rectangle([60, y - 31, 950, y + 31], radius=22,
                                fill=g.YELLOW if on else (255, 255, 255, 26 if i % 2 else 12))
            d.ellipse([70, y - 27, 124, y + 27], fill=(*g.COLOURS[i][0], 255))
            mark = self.medal(i).resize((60, 60), Image.LANCZOS)
            image.paste(mark, (67, y - 30), mark)
            d.text((142, y), name, font=g.fit(name, 44, 245), fill=g.INK if on else g.WHITE, anchor="lm")
            if i < shown:
                d.text((412, y), word, font=g.fit(word, 46, 515), fill=g.INK if on else g.GOLD, anchor="lm")
            else:
                d.text((412, y), "? ? ? ? ?", font=g.font(42), fill=(255, 255, 255, 130), anchor="lm")
        return image

    def frame(self, t: float) -> Image.Image:
        key, start, stop, times = next((s for s in self.scenes if s[1] <= t < s[2]), self.scenes[-1])
        rasi = int(key[1:]) if key[0] == "r" else None
        if rasi is not None:
            told = times[1][1] if len(times) > 1 else start
            image = self.board(t, rasi, rasi + (1 if t >= told - 0.05 else 0))
        else:
            image = self.board(t, None, 0 if key == "hook" else 12)
        d = ImageDraw.Draw(image, "RGBA")
        if key.startswith("end_"):
            beat = 1 + 0.05 * math.sin(t * 7)
            label, colour = ("SUBSCRIBE", (214, 24, 24)) if self.end == "yt" else ("FOLLOW  +", (0, 112, 230))
            d.rounded_rectangle([505 - 300 * beat, 290 - 62 * beat, 505 + 300 * beat, 290 + 62 * beat], radius=60,
                                fill=colour, outline=g.WHITE, width=8)
            d.text((505, 290), label, font=g.font(int(70 * beat)), fill=g.WHITE, anchor="mm")
        if key == "wish":
            self.party(d, t, True)
        self.foot(image, times, t)
        ImageDraw.Draw(image).text((505, 1592), "ప్రజల్లో ఉన్న విశ్వాసం ప్రకారం", font=g.font(26), fill=(190, 170, 200), anchor="mm")
        return image


def thumb(film: Film, out: Path) -> None:
    image = film.board(0.0, None, 0)  # the cover must not give the answers away
    d = ImageDraw.Draw(image, "RGBA")
    d.rounded_rectangle([70, 1412, 940, 1560], radius=70, fill=(214, 24, 24), outline=g.WHITE, width=7)
    d.text((505, 1485), "మీరు ఏ గుడికి వెళ్ళాలి?", font=g.fit("మీరు ఏ గుడికి వెళ్ళాలి?", 96, 800), fill=g.WHITE, anchor="mm")
    image.save(out, quality=93)


sf.Film, sf.thumb = Film, thumb

if __name__ == "__main__":
    raise SystemExit(sf.main())
