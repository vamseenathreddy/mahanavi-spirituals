"""One card with the 2027 wedding dates, read aloud; each date lights as it is spoken (owner, 2026-12-28).

Dates are those of muhurta_2027_film (Prokerala, less Pushya and Ashadha). Draws only; nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.pelli_card_film --dir out/card [--stills 2,20]
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw

from channels.stories import narration
from channels.stories.toon.vamsha_film import font, stroked

STORY = json.loads((Path(__file__).parent / "pelli_card_2027.json").read_text(encoding="utf-8"))
W, H, FPS, LEAD, TAIL = 1080, 1920, 30, 0.25, 1.6
GOLD, CREAM, WHITE, DARK = (255, 204, 84, 255), (255, 236, 196, 255), (255, 255, 255, 255), (66, 8, 16, 255)
TOP, ROW, GAP_Y = 536, 122, 12
MONTHS = [s for s in STORY["scenes"] if s["month"]]


def rows() -> list[dict]:
    out, y = [], TOP
    for s in MONTHS:
        days = [d for d, _ in s["dates"]]
        per = 4 if len(days) <= 4 else 5 if len(days) == 5 else 4
        lines = [days[i:i + per] for i in range(0, len(days), per)]
        h = ROW if len(lines) == 1 else 194
        chips = []
        for j, line in enumerate(lines):
            cy = y + h / 2 + (j - (len(lines) - 1) / 2) * 90
            for i, day in enumerate(line):
                chips.append((day, 418 + i * 120 if per == 5 else 430 + i * 146, cy))
        out.append({"key": s["key"], "month": s["month"], "box": (70, y, 1010, y + h), "chips": chips})
        y += h + GAP_Y
    return out


def background() -> Image.Image:
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    d = np.clip(np.hypot((xx - W / 2) / 900, (yy - 700) / 1300), 0, 1)[..., None]
    rgb = np.array((150, 26, 40), np.float32) * (1 - d) + np.array((52, 4, 14), np.float32) * d
    im = Image.fromarray(rgb.astype(np.uint8)).convert("RGBA")
    g = ImageDraw.Draw(im)
    for m, width in ((22, 6), (40, 2)):
        g.rounded_rectangle((m, m, W - m, H - m), 40, outline=GOLD, width=width)
    for k in range(64):  # marigolds with mango leaves
        x = 20 + k * 16.6
        sag = 34 * abs(math.sin(k * math.pi / 16))
        if k % 4 == 2:
            g.polygon([(x - 13, 70 + sag), (x, 140 + sag), (x + 13, 70 + sag)], fill=(38, 122, 46, 255))
        col = (255, 140, 20, 255) if k % 2 else (255, 206, 40, 255)
        g.ellipse((x - 16, 52 + sag, x + 16, 84 + sag), fill=col, outline=(160, 70, 0, 255), width=2)
    for x in (130, 950):  # lamps
        g.pieslice((x - 52, 232, x + 52, 316), 0, 180, fill=(214, 140, 40, 255), outline=GOLD, width=3)
    return im


def static_card(layout: list[dict]) -> Image.Image:
    im = background()
    g = ImageDraw.Draw(im)
    stroked(g, (540, 262), "2027 లో", 92, WHITE, 600)
    stroked(g, (540, 374), "పెళ్లి ముహూర్తాలు", 112, GOLD, 940)
    for r in layout:
        x0, y0, x1, y1 = r["box"]
        g.rounded_rectangle(r["box"], 26, fill=(92, 10, 26, 255), outline=(214, 160, 60, 255), width=3)
        stroked(g, (210, (y0 + y1) / 2), r["month"], 66, GOLD, 260)
        g.line((352, y0 + 22, 352, y1 - 22), fill=(214, 160, 60, 255), width=3)
        for day, cx, cy in r["chips"]:
            stroked(g, (cx, cy), str(day), 68, WHITE, 116)
    return im


def lit(card: Image.Image, layout, row: str | None, on: set, now: tuple | None, pop: float) -> Image.Image:
    im = card.copy()
    g = ImageDraw.Draw(im)
    for r in layout:
        if r["key"] == row:
            g.rounded_rectangle(r["box"], 26, outline=(255, 244, 170, 255), width=9)
        for day, cx, cy in r["chips"]:
            if (r["key"], day) in on:
                k = 1.0 + (0.22 * pop if (r["key"], day) == now else 0.0)
                w, h = 55 * k, 43 * k
                g.rounded_rectangle((cx - w, cy - h, cx + w, cy + h), 22, fill=GOLD, outline=WHITE, width=3)
                g.text((cx, cy), str(day), font=font(int(68 * k), 800), fill=DARK, anchor="mm")
    return im


def footer(text: str, size: int, fill) -> Image.Image:
    im = Image.new("RGBA", (W, H))
    g = ImageDraw.Draw(im)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        stroked(g, (540, 478), line, size, fill, 930)
    return im


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--stills", default="")
    args = ap.parse_args()
    audio, rate = narration.read(str(args.dir / "aoede_1.wav"))
    words = json.loads((args.dir / "words.json").read_text(encoding="utf-8"))["1"]
    spans, first = {}, 0
    for s in STORY["scenes"]:
        n = len(s["say"].split())
        part = words[first:first + n]
        assert [w for w, _, _ in part] == s["say"].split(), s["key"]
        spans[s["key"]], first = part, first + n

    def between(a: str, b: str) -> int:  # the middle of the pause before scene b
        return int((spans[a][-1][2] + spans[b][0][1]) / 2 * rate)

    cuts = {"yt": audio[: between("end_yt", "end_meta")],
            "meta": np.concatenate([audio[: between("note", "end_yt")], audio[between("end_yt", "end_meta"):]])}
    layout = rows()
    card = static_card(layout)
    notes = footer("జనవరి, జూలై - అక్టోబర్: తేదీలు లేవు", 50, CREAM)
    hook = footer("శుభ తేదీలు ఇవే", 56, CREAM)
    ask = footer("జాతకం చూసి పురోహితుడు ఖరారు చేయాలి", 52, WHITE)
    ends = {"yt": footer("మరిన్ని శుభ సమయాల కోసం సబ్‌స్క్రైబ్ చేయండి", 54, GOLD),
            "meta": footer("మరిన్ని శుభ సమయాల కోసం ఫాలో అవ్వండి", 54, GOLD)}
    for end, voice in cuts.items():
        cta = "end_" + end
        said = {k: v for k, v in spans.items() if k not in ("end_yt", "end_meta")}
        said[cta] = spans[cta]
        if end == "meta":
            drop = (between("end_yt", "end_meta") - between("note", "end_yt")) / rate
            said[cta] = [[w, a - drop, b - drop] for w, a, b in spans[cta]]
        events = []  # (video time, month key, day)
        for s in MONTHS:
            events += [(LEAD + spans[s["key"]][i][1], s["key"], d) for d, i in s["dates"]]
        starts = {k: LEAD + v[0][1] for k, v in said.items()}
        total = LEAD + len(voice) / rate + TAIL

        def frame(t: float) -> Image.Image:
            row = next((s["key"] for s in reversed(MONTHS) if t >= starts[s["key"]] - 0.1), None)
            if t >= starts["note"] - 0.1:
                row = None
            on = {(k, d) for at, k, d in events if t >= at - 0.08}
            now, pop = None, 0.0
            for at, k, d in events:
                if at - 0.08 <= t < at + 0.45:
                    now, pop = (k, d), max(0.0, 1 - (t - at + 0.08) / 0.53)
            im = lit(card, layout, row, on, now, pop)
            low = ends[end] if t >= starts[cta] - 0.1 else ask if t >= starts["note"] - 0.1 else notes if t >= starts["feb"] - 0.1 else hook
            im.alpha_composite(low)
            g = ImageDraw.Draw(im)
            for i, x in enumerate((130, 950)):  # flames
                f = 1 + 0.12 * math.sin(t * 11 + i) + 0.06 * math.sin(t * 23)
                g.ellipse((x - 17, 232 - 62 * f, x + 17, 236), fill=(255, 150, 30, 255))
                g.ellipse((x - 8, 232 - 36 * f, x + 8, 232), fill=(255, 240, 150, 255))
            for k in range(28):  # running lights on the border
                if (k + int(t * 6)) % 3 == 0:
                    y = 180 + k * 62
                    for x in (31, W - 31):
                        g.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 250, 220, 255))
            return im.convert("RGB")

        if args.stills:
            for t in map(float, args.stills.split(",")):
                frame(t).save(args.dir / f"still_{end}_{int(t)}.jpg", quality=90)
            continue
        track = np.concatenate([np.zeros(int(LEAD * rate), np.float32), voice.astype(np.float32),
                                np.zeros(int(TAIL * rate), np.float32)])
        narration.write(str(args.dir / f"voice_{end}.wav"), track, rate)
        out = args.dir / ("youtube.mp4" if end == "yt" else "meta.mp4")
        mix = (f"[2:a]aloop=loop=-1:size=2e9,atrim=0:{total:.2f},volume=0.14,afade=t=out:st={total - 1:.2f}:d=1[m];"
               "[1:a]aresample=48000[v];[v][m]amix=inputs=2:duration=first:normalize=0,"
               "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false,aresample=48000[a]")
        proc = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
             "-i", "-", "-i", str(args.dir / f"voice_{end}.wav"), "-i", "assets/music/alert_bgm.mp3",
             "-filter_complex", mix, "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", f"{total:.2f}", str(out)],
            stdin=subprocess.PIPE)
        for n in range(int(total * FPS)):
            proc.stdin.write(frame(n / FPS).tobytes())
        proc.stdin.close()
        if proc.wait():
            raise SystemExit("ffmpeg failed")
        print(out, round(total, 1), "s")
    if not args.stills:
        thumb = lit(card, layout, None, set(), None, 0.0)
        thumb.alpha_composite(footer("తేదీలు సేవ్ చేసుకోండి", 62, GOLD))
        thumb.convert("RGB").save(args.dir / "thumb.jpg", quality=92)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
