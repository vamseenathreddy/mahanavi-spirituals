"""Static card of the Sade Sati (ఏలినాటి శని) duration Short: the same layout and grid as the business card (rows of ratings in the same place, so the
animation's stars land in the right spots), with the twelve RASHIS as the rows. SAMPLE for the owner's review.

    python -m mahanavi.video.rashi_sadesati_card --still out/sadesati_card.png"""
from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image, ImageDraw

from mahanavi.content import rashi_sadesati as sh
from mahanavi.images.opinion_line import lines_for
from mahanavi.video import rashi_business_one as one
from mahanavi.video import rashi_business_short as base
from mahanavi.video.lakshmi_name_short import GOLD, WHITE
from mahanavi.video.rashi_month_short import tf
from mahanavi.video.rashi_year_short import CH, CW

SOFT = (255, 235, 170)


def draw_row(d, c: dict, i: int, stars: bool = True) -> None:
    """one rashi row, bigger and bolder than the business row (the owner asked for larger text on 2026-12-18): the rashi in Black 38, the dates in
    Bold shrunk to fit the 500 px next to the stars"""
    m = c["months"][i]
    yy = one.Y0 + i * one.ROWH
    if i % 2 == 0:
        d.rounded_rectangle([40, yy - 3, CW - 40, yy + one.ROWH - 8], radius=14, fill=(255, 255, 255, 14))
    d.text((62, yy + 1), m["month_te"], font=tf(38, "Black"), fill=WHITE)
    if stars:
        for s in range(5):
            one._star(d, 300 + s * 46, yy + 25, 18, s < m["stars"])           # noqa: SLF001
    d.text((540, yy + 6), m["phrase"], font=base._fit(d, m["phrase"], 31, "Bold", 500), fill=SOFT if m["stars"] >= 4 else WHITE)     # noqa: SLF001


def text_layer(rows: bool = True, theme: str = one.THEME, stars: bool = True) -> Image.Image:
    """every word and the Mesha emoji on a transparent 1080 x 1920 layer (no background), so a planet can sit between the background and the text;
    stars=False leaves the rating stars out (the animation draws them itself)"""
    c = sh.build()
    img = Image.new("RGBA", (CW, CH), (0, 0, 0, 0))
    d = ImageDraw.Draw(img, "RGBA")
    z = None                                                        # no rashi emoji: the card is about all twelve
    f1 = tf(62, "Black")
    w1 = d.textlength(sh.CARD_HEAD[0], font=f1) + (z.width + 18 if z else 0)
    x = int((CW - w1) / 2)
    if z:
        img.alpha_composite(z.convert("RGBA"), (x, 62))
        x += z.width + 18
    d.text((x, 60), sh.CARD_HEAD[0], font=f1, fill=GOLD)
    d.text(((CW - d.textlength(sh.CARD_HEAD[1], font=f1)) / 2, 148), sh.CARD_HEAD[1], font=f1, fill=WHITE)
    # the three dates
    d.text((60, 226), sh.FACTS_HEAD, font=tf(36, "Black"), fill=GOLD)
    fl = tf(34, "Bold")
    d.text((CW - 60 - d.textlength(sh.FACTS_NOTE, font=fl), 228), sh.FACTS_NOTE, font=fl, fill=SOFT)
    for k, t in enumerate(sh.facts()):
        d.text((84, 276 + k * 42), "•  " + t, font=base._fit(d, "•  " + t, 32, "Bold", CW - 140), fill=WHITE)
    # the twelve rashis
    d.text((60, one.Y0 - 50), sh.ROWS_HEAD, font=tf(36, "Black"), fill=GOLD)
    fn = tf(28, "Medium")
    d.text((CW - 60 - d.textlength(sh.ROWS_NOTE, font=fn), one.Y0 - 44), sh.ROWS_NOTE, font=fn, fill=SOFT)       # cream, not the muted teal: it can sit on the planet
    for i in range(12 if rows else 0):
        draw_row(d, c, i, stars=stars)
    # remedies and the mantra
    y = one.Y0 + 12 * one.ROWH + 14
    d.text((60, y), sh.REMEDY_HEAD, font=tf(36, "Black"), fill=one.AMBER)
    for t in sh.REMEDY:
        y += 44
        d.text((84, y), "•  " + t, font=base._fit(d, "•  " + t, 29, "Medium", CW - 140), fill=WHITE)
    y += 50
    d.text((60, y), sh.MANTRA_HEAD, font=tf(36, "Black"), fill=one.AMBER)
    d.text((84, y + 44), sh.MANTRA, font=base._fit(d, sh.MANTRA, 34, "Bold", CW - 140), fill=GOLD)
    d.text((84, y + 88), sh.MANTRA_NOTE, font=tf(29, "Medium"), fill=WHITE)
    # subscribe lines and the note, exactly as on the business Shorts
    l1, l2 = lines_for("rashi_business")
    size = 54
    while size > 30 and max(d.textlength(ln, font=tf(size, "Black")) for ln in (l1, l2)) > CW - 80:
        size -= 1
    fr = tf(size, "Black")
    for k, ln in enumerate((l1, l2)):
        d.text(((CW - d.textlength(ln, font=fr)) / 2, 1400 + k * int(size * 1.5)), ln, font=fr, fill=WHITE)
    fd = tf(24, "Medium")
    d.text(((CW - d.textlength(sh.DISCLAIMER, font=fd)) / 2, 1572), sh.DISCLAIMER, font=fd, fill=one.THEMES[theme]["note"])
    return img


def card(rows: bool = True, theme: str = one.THEME) -> Image.Image:
    """background plus text, resized to the frame (one.W / one.H, not copies: the thumbnail redraws at 1080 wide)"""
    img = one.background(theme).convert("RGBA")
    img.alpha_composite(text_layer(rows, theme))
    return img.convert("RGB").resize((one.W, one.H), Image.LANCZOS)


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", type=Path, default=Path("out/sadesati_card.png"))
    a = ap.parse_args(argv)
    a.still.parent.mkdir(parents=True, exist_ok=True)
    card().save(a.still)
    print(a.still)


if __name__ == "__main__":
    main()
