"""Ugadi 2027 (Plavanga) income and expense of the twelve rashis, as coins going in and out (owner, 2 Jan 2027).

    PYTHONPATH=src:. python3 -m channels.stories.toon.ugadi_money --dir out/ugadi [--platform youtube|meta]

Figures: the aadayam and vyayam printed alike by telugusampada.com, telugucalendar.org and rasiphalalu.telugu.ws.
Reads lines.json and take.wav in --dir. Posts nothing.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon.engine import Renderer, Soup, ball, box, camera, lathe, rgb, torus, v3
from channels.stories.toon.scenic_film import MUSIC as BED
from channels.stories.toon.temple_cutaway import GOLD, INK, WHITE, ease
from mahanavi.video.rashi_2027_table import font

W, H, FPS = 1080, 1920, 30
GREEN, RED, MAROON = (14, 124, 66), (208, 42, 30), (74, 10, 22)
# line number -> (names, aadayam, vyayam); saved the richest for last
CARDS = {1: ("మిథునం · కన్య", 2, 11), 2: ("ధనుస్సు · మీనం", 8, 11), 3: ("మేషం · వృశ్చికం", 5, 5),
         4: ("కర్కాటకం", 11, 8), 5: ("వృషభం · తుల", 14, 11), 7: ("మకరం · కుంభం", 11, 5), 9: ("సింహం", 14, 2)}


def coin(s: Soup, x, y, z, r=0.62, colour=(255, 196, 40), tall=0.15):
    s.add(lathe([(0.02, 0), (r, 0.02), (r, tall - 0.02), (0.02, tall)], c=(x, y, z)), rgb(*colour))


def stacks(s: Soup, n: float, out: float):
    """n coins have landed in two stacks; out of them have been spent and fly off to the side"""
    gone = int(out)
    total = int(n)
    for k in range(total):
        x, y = (-0.75 if k % 2 == 0 else 0.75), 0.42 + (k // 2) * 0.36
        spent = k >= total - gone
        if not spent:
            coin(s, x, y, 0.4, tall=0.32)
    for k in range(gone):  # the spent ones, a red pile on the right
        coin(s, 2.0 + 0.12 * (k % 3), 0.02 + (k // 2) * 0.22, 2.1 - 0.7 * (k % 2), 0.34, (214, 60, 36))
    share = out - gone
    if share > 0 and total > gone:
        coin(s, 0.75 + 2.0 * share, 0.42 + (total - gone) // 2 * 0.36 + 1.4 * math.sin(math.pi * share), 0.6,
             0.5, (236, 110, 40))


def falling(s: Soup, t: float, many: int, seed: int = 5):
    rng = np.random.default_rng(seed)
    for _ in range(many):
        x, z, start, speed = rng.uniform(-3.4, 3.4), rng.uniform(-1.5, 0.6), rng.uniform(0, 9), rng.uniform(1.4, 2.4)
        y = 6.5 - ((start + t * speed) % 6.4)
        s.add(ball((x, y, z), (0.2, 0.2, 0.05), detail=(10, 8)), rgb(255, 200, 50))


def stage() -> Soup:
    """an Ugadi doorway: warm wall, mango-leaf toranam, marigold garlands, kalasham, pachadi pot and mangoes"""
    s = Soup()
    s.add(box((0, 5.0, -5.2), (26, 20, 0.2)), rgb(246, 170, 60))
    s.add(box((0, -5.2, -1.0), (26, 10, 8)), rgb(122, 40, 34))
    s.add(box((0, -0.1, -1.0), (26, 0.2, 8)), rgb(166, 62, 44))
    s.add(box((0, 0.17, 0.2), (3.6, 0.34, 2.0)), rgb(150, 30, 50))
    s.add(box((0, 0.35, 0.2), (3.7, 0.05, 2.1)), rgb(240, 190, 70))
    top = 7.25
    s.add(box((0, top + 0.18, -1.0), (10, 0.12, 0.12)), rgb(120, 70, 30))
    for k in range(-8, 9):  # the toranam
        x = k * 0.47
        s.add(ball((x, top - 0.38, -1.0), (0.17, 0.52, 0.06), detail=(10, 8)),
              rgb(30, 142, 60) if k % 2 else rgb(70, 170, 56))
        s.add(ball((x + 0.235, top + 0.14, -0.9), (0.17, 0.17, 0.12), detail=(10, 8)),
              rgb(255, 150, 20) if k % 2 else rgb(255, 214, 30))
    for side in (-1, 1):  # garlands down both sides
        for k in range(17):
            s.add(ball((side * 3.05, top - 0.1 - k * 0.36, -1.4), (0.2, 0.2, 0.15), detail=(10, 8)),
                  rgb(255, 140, 20) if k % 3 else rgb(255, 245, 225))
    # kalasham with mango leaves and a coconut
    s.add(lathe([(0.25, 0), (0.55, 0.3), (0.55, 0.62), (0.25, 0.92), (0.38, 1.05), (0.02, 1.04)], c=(-2.35, 0, 0.6)),
          rgb(214, 140, 50))
    for k in range(6):
        a = k * math.pi / 3
        s.add(ball((-2.35 + 0.4 * math.cos(a), 1.16, 0.6 + 0.3 * math.sin(a)), (0.24, 0.08, 0.1), detail=(10, 8)),
              rgb(40, 150, 60))
    s.add(ball((-2.35, 1.35, 0.6), (0.27, 0.34, 0.27), detail=(14, 10)), rgb(130, 82, 40))
    # Ugadi pachadi in a clay pot, with raw mangoes
    s.add(lathe([(0.3, 0), (0.62, 0.35), (0.5, 0.72), (0.58, 0.8), (0.02, 0.76)], c=(2.35, 0, 0.5)), rgb(160, 80, 44))
    s.add(ball((2.35, 0.79, 0.5), (0.46, 0.07, 0.46), detail=(14, 8)), rgb(232, 200, 120))
    for x, z, c in ((1.9, 1.5, (170, 200, 40)), (2.5, 1.65, (250, 190, 30)), (-1.9, 1.55, (170, 200, 40))):
        s.add(ball((x, 0.22, z), (0.34, 0.24, 0.24), detail=(14, 10)), rgb(*c))
    return s


def pot(s: Soup):
    """the money pot of Lakshmi, for the hook and the waits"""
    s.add(lathe([(0.8, 0), (1.55, 0.6), (1.65, 1.25), (1.2, 1.95), (0.75, 2.2), (1.05, 2.55), (0.02, 2.5)], c=(0, 0.38, 0.1)),
          rgb(226, 158, 44))
    s.add(torus((0, 1.55, 0.1), 1.6, 0.07), rgb(180, 40, 50))
    for k in range(14):
        a = k * 0.45
        coin(s, 0.75 * math.cos(a) * (1 - k / 22), 2.78 + k * 0.045, 0.1 + 0.6 * math.sin(a), 0.36)


TABLE = (("మేషం", 5, 5), ("వృషభం", 14, 11), ("మిథునం", 2, 11), ("కర్కాటకం", 11, 8), ("సింహం", 14, 2),
         ("కన్య", 2, 11), ("తుల", 14, 11), ("వృశ్చికం", 5, 5), ("ధనుస్సు", 8, 11), ("మకరం", 11, 5),
         ("కుంభం", 11, 5), ("మీనం", 8, 11))


def table(hidden: bool = False) -> Image.Image:
    """the whole year on one page; hidden=True is the thumbnail, with no figure showing (owner, 2 Jan 2027)"""
    image = Image.new("RGB", (W, H), (122, 24, 30))
    d = ImageDraw.Draw(image)
    for k in range(13):  # toranam
        x = 40 + k * 83
        d.ellipse([x - 24, 60, x + 24, 215], fill=(36, 140, 60) if k % 2 else (80, 172, 56))
        d.ellipse([x - 30, 40, x + 30, 100], fill=(255, 150, 20) if k % 2 else (255, 212, 30))
    def put(x, y, words, size, fill, width=900):
        while font(size, 800).getlength(words) > width:
            size -= 2
        d.text((x, y), words, font=font(size, 800), fill=fill, anchor="mm")
    put(540, 290, "2027 లో వచ్చే ఉగాది నుంచి", 68, WHITE)
    put(540, 380, "ఆదాయం · ఖర్చు", 96, GOLD)
    d.rounded_rectangle([60, 445, 1020, 1580], 34, fill=(255, 247, 226), outline=GOLD, width=8)
    for x, words, colour in ((265, "రాశి", MAROON), (620, "ఆదాయం", GREEN), (870, "ఖర్చు", RED)):
        d.rounded_rectangle([x - (180 if x == 265 else 115), 466, x + (180 if x == 265 else 115), 548], 20, fill=colour)
        put(x, 505, words, 48, WHITE, 340)
    for k, (name, income, cost) in enumerate(TABLE):
        y = 600 + k * 83
        if k % 2 == 0:
            d.rectangle([76, y - 40, 1004, y + 41], fill=(250, 228, 180))
        put(265, y, name, 56, MAROON, 350)
        put(620, y, "?" if hidden else str(income), 62, GREEN)
        put(870, y, "?" if hidden else str(cost), 62, RED)
    put(540, 1635, "మీ రాశికి ఎంత? video చూడండి" if hidden else "ప్లవంగ పంచాంగం · సాధారణ సూచన", 58 if hidden else 40, GOLD if hidden else WHITE)
    return image


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", required=True, type=Path)
    ap.add_argument("--platform", default="youtube", choices=("youtube", "meta"))
    ap.add_argument("--stills", default="")
    ap.add_argument("--thumb", action="store_true")
    a = ap.parse_args(argv)
    lines = json.loads((a.dir / "lines.json").read_text(encoding="utf-8"))
    x, rate = narration.read(str(a.dir / "take.wav"))
    spans = narration.scene_spans(x, rate, lines)
    use = [*range(len(lines) - 2), len(lines) - (2 if a.platform == "youtube" else 1)]
    sheet_from = 10  # from this line on the table is on screen
    lines, spans = [lines[k] for k in use], [spans[k] for k in use]
    voice, starts = narration.assemble(x, rate, spans, gap=0.3, lead=0.15, tail=1.4)
    total = len(voice) / rate
    ends = [*starts[1:], total]
    narration.write(str(a.dir / f"{a.platform}.wav"), voice, rate)
    groups = []
    for line, (s0, s1), at in zip(lines, spans, starts, strict=True):
        words = line.split()
        weight = np.cumsum([0] + [len(w) + 1 for w in words])
        when = [at + (s1 - s0) * k / weight[-1] for k in weight[:-1]]
        groups.append([list(zip(when[j:j + 3], words[j:j + 3])) for j in range(0, len(words), 3)])

    still = stage().arrays()
    renderer = Renderer(ss=2.0)
    look = {"top": rgb(252, 196, 90), "low": rgb(246, 150, 56), "fog": rgb(246, 170, 60), "fog_start": 60.0}
    eye, target = v3(0, 3.6, 15.0), v3(0, 1.25, 0)
    vp = camera(eye, target, 40)  # the camera never moves
    drawn: dict = {}

    def picture(s: Soup):
        batches = [s.arrays()] if s.items else []
        key = b"".join(np.asarray(part).tobytes() for batch in batches for part in batch)
        if drawn.get("key") != key:
            img = renderer.render(batches, vp, eye, focus=(0, 1.2, 0), reach=7.0, look=look, still=still)
            drawn.update(key=key, image=Image.fromarray(img[:, :, ::-1].copy()).convert("RGBA"))
        return drawn["image"].copy()

    def text(d, y, words, size, fill, width=860, x=505):
        while font(size, 800).getlength(words) > width:
            size -= 2
        d.text((x, y), words, font=font(size, 800), fill=fill, anchor="mm", stroke_width=max(5, size // 11),
               stroke_fill=INK)

    whole = table()

    def frame(t):
        if t >= starts[sheet_from] - 0.15:
            return whole.copy()
        i = max(k for k, s in enumerate(starts) if s - 0.15 <= t or k == 0)
        st = max(0.0, t - starts[i])
        u = st / (ends[i] - starts[i])
        soup = Soup()
        card = CARDS.get(i)
        if card:
            _, income, cost = card
            # the cost appears as the voice says it
            said_at = next((w for g in groups[i] for w, word in g if word.startswith("ఖర్చు")), starts[i] + 0.5 * (ends[i] - starts[i]))
            share = min(1.0, max(0.0, (t - said_at - 0.2) / 1.1))
            n = income * ease(min(1.0, st / max(0.4, said_at - starts[i])))
            out = min(cost, income) * share
            stacks(soup, n, out)
            if i == 9 and share >= 1:
                falling(soup, st, 40)
        else:
            pot(soup)
            falling(soup, t if i == 0 else 0.0, 26 if i in (0, 10, 11) else 8)
        image = picture(soup)
        veil = Image.new("RGBA", (W, H))
        d = ImageDraw.Draw(veil)
        d.rounded_rectangle([60, 228, 950, 440], 40, fill=(30, 10, 22, 225))
        d.rounded_rectangle([70, 1420, 940, 1545], 36, fill=(12, 6, 20, 215))
        if card:
            d.rounded_rectangle([150, 470, 860, 620], 30, fill=(255, 200, 32, 255), outline=WHITE, width=5)
            d.rounded_rectangle([80, 1190, 495, 1395], 34, fill=GREEN + (255,), outline=(255, 244, 190), width=6)
            d.rounded_rectangle([515, 1190, 930, 1395], 34, fill=RED + (255,), outline=(255, 244, 190), width=6)
        image = Image.alpha_composite(image, veil)
        d = ImageDraw.Draw(image)
        text(d, 290, "2027 లో వచ్చే ఉగాది నుంచి", 66, WHITE)
        text(d, 378, "ఏ రాశికి ఎంత ఆదాయం?", 82, GOLD)
        if card:
            names = card[0]
            size = 100
            while font(size, 800).getlength(names) > 660:
                size -= 4
            d.text((505, 545), names, font=font(size, 800), fill=MAROON, anchor="mm")
            spent = int(round(cost * share))
            n = int(n + 0.001)
            text(d, 1240, "ఆదాయం", 54, WHITE, 380, 287)
            text(d, 1325, str(n), 112, GOLD, 380, 287)
            text(d, 1240, "ఖర్చు", 54, WHITE, 380, 722)
            text(d, 1325, str(spent) if share > 0 else "?", 112, GOLD, 380, 722)
            if share >= 1:
                left = income - cost
                if left >= 5:
                    word = f"{left} మిగులుతుంది"
                elif left > 0:
                    word = "కొంచెం మిగులుతుంది"
                elif left == 0:
                    word = "వచ్చినంతా ఖర్చు"
                else:
                    word = "ఖర్చు కొంచెం ఎక్కువ" if left >= -3 else "ఖర్చు చాలా ఎక్కువ"
                d.rounded_rectangle([190, 645, 820, 745], 30, fill=(20, 8, 16))
                text(d, 693, word, 68, (120, 255, 140) if left > 0 else (GOLD if left == 0 else (255, 120, 100)))
        elif i in (6, 8):
            text(d, 640, "?", 230, GOLD)
        group = [g for g in groups[i] if g[0][0] <= t + 0.05]
        group = group[-1] if group else groups[i][0]
        size = 58
        while font(size, 800).getlength(" ".join(w for _, w in group)) > 820:
            size -= 2
        f = font(size, 800)
        left_x = 505 - f.getlength(" ".join(w for _, w in group)) / 2
        said = [w for when, w in group if when <= t + 0.05]
        for k, (_, word) in enumerate(group):
            d.text((left_x, 1482), word, font=f, fill=GOLD if k == len(said) - 1 else WHITE, anchor="lm",
                   stroke_width=5, stroke_fill=INK)
            left_x += f.getlength(word + " ")
        text(d, 1590, "ప్లవంగ పంచాంగ ఆదాయ వ్యయాలు · సాధారణ సూచన", 32, WHITE)
        return image.convert("RGB")

    if a.thumb:
        page = table(hidden=True)
        cover = Image.new("RGB", (W, H), page.getpixel((5, 5)))
        cover.paste(page, (0, 40))  # clear of the 3:4 crop on the Instagram grid
        cover.save(a.dir / "thumb.jpg", quality=94)
        return 0
    if a.stills:
        shots = [frame(float(t)).resize((360, 640)) for t in a.stills.split(",")]
        sheet = Image.new("RGB", (360 * 4, 640 * -(-len(shots) // 4)))
        for n, shot in enumerate(shots):
            sheet.paste(shot, (360 * (n % 4), 640 * (n // 4)))
        sheet.save(a.dir / "sheet.jpg", quality=90)
        print(" ".join(f"{s:.1f}" for s in starts), f"total {total:.1f}")
        return 0
    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-i", str(a.dir / f"{a.platform}.wav"), "-stream_loop", "-1", "-i", str(BED), "-filter_complex",
         "[2:a]volume=0.12[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]",
         "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-t", f"{total:.3f}", str(a.dir / f"{a.platform}.mp4")],
        stdin=subprocess.PIPE)
    for k in range(int(round(total * FPS))):
        p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close()
    if p.wait():
        raise SystemExit("ffmpeg failed")
    print(f"{total:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
