"""The cover of a daily video: a god picture with big Telugu words, so people want to tap it.

One 1080x1920 JPEG serves the YouTube thumbnail, the Instagram cover and the Facebook thumbnail. All words sit
between y 300 and 1600, which the profile grids and the feeds do not crop away.
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[3]
FONT = ROOT / "assets/fonts/NotoSansTelugu-Variable.ttf"
DEITIES, RAMA = ROOT / "assets/images/deities", ROOT / "assets/images/ramayana"
GOLD, WHITE, DARK, MAROON = (255, 214, 64), (255, 255, 255), (35, 8, 12), (132, 16, 30)
MONTHS = "జనవరి ఫిబ్రవరి మార్చి ఏప్రిల్ మే జూన్ జులై ఆగస్టు సెప్టెంబర్ అక్టోబర్ నవంబర్ డిసెంబర్".split()
DAYS = "సోమవారం మంగళవారం బుధవారం గురువారం శుక్రవారం శనివారం ఆదివారం".split()

# Tall pictures, taken in turn by date so two days in a row never share a cover.
GODS = [DEITIES / "venkateswara_n3.jpg", ROOT / "Images/Monday_Shiva/4.jpg", DEITIES / "venkateswara_n4.jpg",
        DEITIES / "narasimha_1.jpg", DEITIES / "venkateswara_n6.jpg", DEITIES / "hanuman_1.jpg",
        DEITIES / "venkateswara_n1.jpg", DEITIES / "murugan_1.jpg"]
# kind: the two big lines on top, the line on the band below
WORDS = {"rasi": (["మీ రాశికి", "ఈరోజు ఎలా ఉంది?"], "12 రాశుల ఫలాలు"),
         "muhurta": (["ఈరోజు మంచి", "సమయం ఎప్పుడు?"], "రాహుకాలం · దుర్ముహూర్తం"),
         "gita": (["కృష్ణుడు చెప్పిన", "అద్భుత గీతా శ్లోకం"], "భగవద్గీత"),
         "maata": (["ఇల్లు ప్రేమగా", "ఉండాలంటే?"], "మంచి మాట"),
         "jesus": (["ఈ మాట", "మీ కోసమే"], "కన్నీటి ప్రార్థన")}


def picture(kind: str, day: dt.date) -> Path:
    if kind == "maata":
        pool = sorted(RAMA.glob("day*.jpg"))
        return pool[day.toordinal() % len(pool)]
    return GODS[(day.toordinal() + (4 if kind == "muhurta" else 0)) % len(GODS)]


def _font(size: int) -> ImageFont.FreeTypeFont:
    font = ImageFont.truetype(str(FONT), size)
    font.set_variation_by_name("Black")
    return font


def _line(draw: ImageDraw.ImageDraw, y: int, words: str, size: int, colour: tuple, width: int = 990) -> None:
    font = _font(size)
    while font.getlength(words) > width:
        size -= 4
        font = _font(size)
    draw.text((540, y), words, font=font, fill=colour, anchor="mm", stroke_width=max(6, size // 14), stroke_fill=DARK)


def _background(source: Image.Image) -> Image.Image:
    """Fill 1080x1920 with the picture; a picture taken from a video or a tall painting is cut at the sides."""
    im = source.convert("RGB")
    scale = max(1080 / im.width, 1920 / im.height)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x, y = (im.width - 1080) // 2, (im.height - 1920) // 2
    return im.crop((x, y, x + 1080, y + 1920))


def _from_still(still: Path) -> Image.Image:
    """The people in a still of the video, enlarged, without the words that sit above and below them."""
    part = Image.open(still).convert("RGB").crop((90, 780, 990, 1460)).resize((1080, 816), Image.LANCZOS)
    base = _background(part).filter(ImageFilter.GaussianBlur(40))
    mask = Image.new("L", part.size, 255)
    d = ImageDraw.Draw(mask)
    for y in range(140):  # soft top and bottom edges
        d.line([(0, y), (1080, y)], fill=round(255 * y / 140))
        d.line([(0, 815 - y), (1080, 815 - y)], fill=round(255 * y / 140))
    base.paste(part, (0, 600), mask)
    return base


def make(kind: str, day: dt.date, out: Path, frame: Path | None = None, top: list[str] | None = None,
         below: str = "") -> Path:
    """Draw the cover. frame: a still of the video to use as the picture (Gita and the prayer)."""
    lines, band = WORDS[kind]
    lines, band = top if top and len(top) == 2 else lines, below or band
    im = (_from_still(frame) if frame else _background(Image.open(picture(kind, day)))).convert("RGBA")
    shade = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for y in range(760):  # dark at the top so the words stand out
        d.line([(0, y), (1080, y)], fill=(20, 4, 8, int(215 * min(1.0, (760 - y) / 330))))
    for y in range(1230, 1920):
        d.line([(0, y), (1080, y)], fill=(20, 4, 8, int(225 * min(1.0, (y - 1230) / 220))))
    im.alpha_composite(shade)
    d = ImageDraw.Draw(im)
    _line(d, 390, lines[0], 150, WHITE)
    _line(d, 570, lines[1], 150, GOLD)
    d.rounded_rectangle([50, 1330, 1030, 1480], 36, fill=MAROON, outline=GOLD, width=6)
    _line(d, 1403, band, 82, WHITE, 920)
    _line(d, 1556, f"{day.day} {MONTHS[day.month - 1]} · {DAYS[day.weekday()]}", 68, GOLD)
    im.convert("RGB").save(out, quality=92)
    return out
