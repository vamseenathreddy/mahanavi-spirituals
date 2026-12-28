"""The cover of a daily video: a god picture with big Telugu words, so people want to tap it.

One 1080x1920 JPEG serves the YouTube thumbnail, the Instagram cover and the Facebook thumbnail. All words sit
inside the middle square (y 420 to 1500), which every profile grid, shelf and feed shows
(owner, 2026-12-27).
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
    base.paste(part, (0, 640), mask)
    return base


def _lowered(source: Image.Image, down: int = 400) -> Image.Image:
    """The god's picture moved down, so the face shows below the two big lines and not behind them."""
    full = _background(source)
    base = full.filter(ImageFilter.GaussianBlur(30))
    mask = Image.new("L", full.size, 255)
    d = ImageDraw.Draw(mask)
    for y in range(160):
        d.line([(0, y), (1080, y)], fill=round(255 * y / 160))
    base.paste(full, (0, down), mask)
    return base


def make(kind: str, day: dt.date, out: Path, frame: Path | None = None, top: list[str] | None = None,
         below: str = "") -> Path:
    """Draw the cover. frame: a still of the video to use as the picture (Gita and the prayer)."""
    lines, band = WORDS[kind]
    lines, band = top if top and len(top) == 2 else lines, below or band
    im = (_from_still(frame) if frame else _lowered(Image.open(picture(kind, day)), 560 if picture(kind, day).stem in ("hanuman_1", "murugan_1") else 400)).convert("RGBA")
    shade = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(shade)
    for y in range(820):  # dark at the top so the words stand out
        d.line([(0, y), (1080, y)], fill=(20, 4, 8, int(200 * min(1.0, (820 - y) / 140))))
    for y in range(1230, 1920):
        d.line([(0, y), (1080, y)], fill=(20, 4, 8, int(225 * min(1.0, (y - 1230) / 220))))
    im.alpha_composite(shade)
    d = ImageDraw.Draw(im)
    _line(d, 515, lines[0], 150, WHITE)
    _line(d, 680, lines[1], 150, GOLD)
    d.rounded_rectangle([50, 1240, 1030, 1380], 36, fill=MAROON, outline=GOLD, width=6)
    _line(d, 1308, band, 82, WHITE, 920)
    _line(d, 1447, f"{day.day} {MONTHS[day.month - 1]} · {DAYS[day.weekday()]}", 68, GOLD)
    im.convert("RGB").save(out, quality=92)
    return out


# The prayer covers must not look alike in the grid (owner, 2026-12-28): the picture and the words change every time.
JESUS = ROOT / "channels/jesus/assets/backgrounds"
# how far down each picture (by its number) the part worth showing is
JESUS_FOCUS = {"01": .42, "02": .33, "03": .46, "04": .50, "05": .38, "06": .52, "07": .62, "08": .48, "09": .62, "10": .55}
PRAYER_WORDS = {
    False: [("రోజు మొదలయ్యే ముందు", "ఇది వినండి"), ("యేసయ్య", "మీతో ఉన్నాడు"), ("ఉదయాన్నే", "దేవునితో మాట్లాడండి"),
            ("మీ పనులన్నీ", "ఆయనకు అప్పగించండి"), ("భయపడకండి", "ఆయన తోడున్నాడు"), ("కొత్త రోజు", "కొత్త కృప"),
            ("ఈరోజు ధైర్యం కోసం", "ఈ ప్రార్థన")],
    True: [("నిద్రపోయే ముందు", "ఇది వినండి"), ("మనసు భారంగా ఉందా?", "ఈ ప్రార్థన వినండి"), ("అలసిపోయారా?", "ఆయన దగ్గరికి రండి"),
           ("నిద్ర పట్టడం లేదా?", "ఇలా ప్రార్థించండి"), ("మీ చింతలన్నీ", "ఆయనకు అప్పగించండి"), ("ప్రశాంత నిద్ర కోసం", "ఈ ప్రార్థన"),
           ("ఈ రాత్రి", "ఆయనే మీకు కావలి")],
}


def prayer(day: dt.date, night: bool, out: Path) -> Path:
    """The Jesus prayer's cover: a hook above that day's picture, all inside the middle square."""
    pool = sorted(JESUS.glob("jesus_bg_*.webp"))
    path = pool[(day.toordinal() + (5 if night else 0)) % len(pool)]  # morning and night never share one
    shot = Image.open(path).convert("RGB")
    cut = round(shot.width * 0.05)  # the corner ornaments
    shot = shot.crop((cut, cut, shot.width - cut, shot.height - cut))
    im = _background(shot).filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.38))
    w, h = 880, 700
    part = round(shot.width * h / w)
    top = min(max(round(shot.height * JESUS_FOCUS.get(path.stem.split("_")[2], .45) - part / 2), 0), shot.height - part)
    pane = shot.crop((0, top, shot.width, top + part)).resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], 44, fill=255)
    im.paste(pane, (100, 778), mask)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([100, 778, 100 + w, 778 + h], 44, outline=GOLD, width=8)
    first, second = PRAYER_WORDS[night][day.toordinal() % 7]
    _line(d, 468, "రాత్రి ప్రార్థన" if night else "ఉదయ ప్రార్థన", 62, GOLD)
    _line(d, 573, first, 132, WHITE)
    _line(d, 700, second, 132, GOLD)
    im.save(out, quality=92)
    return out
