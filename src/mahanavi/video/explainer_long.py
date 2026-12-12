"""Daily explainer video for Reddy Linux: 1280x720, 30 fps, no voice, low music, under 8 minutes.

One JSON file per date in content/tech_videos/ (format: its README). Each slide is a heading, up to four short lines and one visual:
a real website screenshot, an animated neural net, an animated flow of boxes, or a terminal."""
from __future__ import annotations

import json
import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageStat

from mahanavi.video import subscribe_cta as CTA
from mahanavi.video import tech_long as T
from mahanavi.video import tech_music

W, H, FPS = T.W, T.H, T.FPS
ROOT = T.ROOT
DIR = ROOT / "content/tech_videos"
INTRO_S, OUTRO_S, MAX_S = 11.0, 16.0, T.MAX_S
VX, VY, VW, VH = 530, 150, 710, 500          # visual panel
TYPES = ("shot", "net", "flow", "code")


def load(date: str) -> dict:
    g = json.loads((DIR / f"{date}.json").read_text(encoding="utf-8"))
    problems = check(g)
    if problems:
        raise ValueError("; ".join(problems))
    return g


def check(g: dict) -> list[str]:
    bad = []
    for k in ("title", "headline", "sub", "accent", "category", "ask", "tags", "slides", "recap"):
        if not g.get(k):
            bad.append(f"missing {k}")
    if bad:
        return bad
    if len(g["title"]) > 100:
        bad.append("title over 100 characters")
    if len(g["headline"]) > 3 or any(len(x) > 22 for x in g["headline"]):
        bad.append("headline: up to 3 lines of 22 characters")
    if len(g["recap"]) > 6 or any(len(x) > 60 for x in g["recap"]):
        bad.append("recap: up to 6 lines of 60 characters")
    for i, s in enumerate(g["slides"]):
        v = s.get("visual", {})
        if len(s.get("heading", "")) not in range(1, 45):
            bad.append(f"slide {i + 1}: heading 1 to 44 characters")
        if not 1 <= len(s.get("points", [])) <= 4 or any(len(p) > 90 for p in s["points"]):
            bad.append(f"slide {i + 1}: 1 to 4 points of 90 characters")
        if v.get("type") not in TYPES:
            bad.append(f"slide {i + 1}: visual type")
        elif v["type"] == "shot" and not v.get("url", "").startswith("https://"):
            bad.append(f"slide {i + 1}: screenshot needs an https url")
        elif v["type"] == "flow" and not 2 <= len(v.get("steps", [])) <= 5:
            bad.append(f"slide {i + 1}: flow needs 2 to 5 steps")
        elif v["type"] == "code" and (not v.get("lines") or len(v["lines"]) > 12 or any(len(x) > 52 for x in v["lines"])):
            bad.append(f"slide {i + 1}: code needs up to 12 lines of 52 characters")
    if total_seconds(g) > MAX_S:
        bad.append("video over the time limit")
    return bad


def slide_seconds(s: dict) -> float:
    words = len(" ".join([s["heading"], *s["points"]]).split())
    return float(max(15, round(words / 2.3 + 6)))


def total_seconds(g: dict) -> float:
    return INTRO_S + sum(slide_seconds(s) for s in g["slides"]) + OUTRO_S


def chapters(g: dict) -> list[tuple[float, str]]:
    out, t = [(0.0, "Intro")], INTRO_S
    for s in g["slides"]:
        if s.get("chapter"):
            out.append((t, s["chapter"]))
        t += slide_seconds(s)
    out.append((t, "Recap"))
    return out


def reminders(g: dict) -> list[float]:
    """When the animated subscribe reminder starts: at a slide near the middle, and on the recap."""
    t, starts = INTRO_S, []
    for s in g["slides"]:
        starts.append(t)
        t += slide_seconds(s)
    mid = min(starts, key=lambda a: abs(a - t * 0.45))
    return [mid + 7.0, t + 5.0]


def shot_path(shots: Path, i: int) -> Path:
    return shots / f"slide{i:02d}.png"


def usable(path: Path) -> bool:
    if not path.is_file():
        return False
    with Image.open(path) as im:
        return max(ImageStat.Stat(im.convert("L")).stddev) > 8      # a blank page is not worth showing


def _shot(img, d, v, path, acc, u, dur):
    d.rounded_rectangle([VX, VY, VX + VW, VY + VH], radius=16, fill=(232, 236, 244), outline=acc, width=3)
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse([VX + 14 + i * 22, VY + 13, VX + 28 + i * 22, VY + 27], fill=c)
    domain = v["url"].split("/")[2]
    d.text((VX + 100, VY + 9), domain, font=T.font(T.MED, 18), fill=(40, 48, 70))
    bw, bh = VW - 12, VH - 46
    with Image.open(path) as src:
        src = src.convert("RGB")
        k = min(1.0, u / dur)
        zoom = 1.0 + 0.12 * (0.5 - 0.5 * math.cos(math.pi * k))
        cw = src.width / zoom
        ch = cw * bh / bw
        if ch > src.height:
            ch = src.height
            cw = ch * bw / bh
        x = (src.width - cw) / 2
        y = (src.height - ch) * k * 0.6
        view = src.resize((bw, bh), Image.BILINEAR, box=(x, y, x + cw, y + ch))
    img.paste(view, (VX + 6, VY + 40))


def _net(d, v, acc, u):
    layers = v.get("layers", [4, 6, 6, 3])
    xs = [VX + 70 + i * (VW - 140) / (len(layers) - 1) for i in range(len(layers))]
    pts = [[(x, VY + VH / 2 + (j - (n - 1) / 2) * min(70, (VH - 100) / n)) for j in range(n)] for x, n in zip(xs, layers)]
    back = v.get("backward", False)
    phase = (u * 0.7) % len(layers)
    for li in range(len(layers) - 1):
        for a, p in enumerate(pts[li]):
            for b, q in enumerate(pts[li + 1]):
                d.line([p, q], fill=(52, 66, 100), width=1)
                span = (len(layers) - 1 - phase) if back else phase
                k = span - li
                if 0 <= k <= 1 and (a * 3 + b) % 4 == 0:
                    x, y = p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k
                    d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=T.AMBER if back else acc)
    for li, col in enumerate(pts):
        glow = max(0.0, 1 - abs(((len(layers) - 1 - phase) if back else phase) - li))
        for x, y in col:
            fill = tuple(int(20 + (c - 20) * glow) for c in (T.AMBER if back else acc))
            d.ellipse([x - 19, y - 19, x + 19, y + 19], fill=fill, outline=T.WHITE, width=2)
    for x, name in zip((xs[0], VX + VW / 2, xs[-1]), v.get("labels", ["input", "hidden layers", "output"])):
        f = T.font(T.MED, 22)
        d.text((x - d.textlength(name, font=f) / 2, VY + VH - 26), name, font=f, fill=T.SOFT)


def _flow(d, v, acc, u):
    steps = v["steps"]
    h = min(76, (VH - 20) // len(steps) - 22)
    gap = (VH - h * len(steps)) / max(1, len(steps) - 1)
    on = int(u / 2.2) % len(steps)
    f = T.font(T.BOLD, 28)
    for i, name in enumerate(steps):
        y = VY + i * (h + gap)
        d.rounded_rectangle([VX + 60, y, VX + VW - 60, y + h], radius=18, fill=acc if i == on else (20, 30, 56), outline=acc, width=3)
        d.text((VX + VW / 2 - d.textlength(name, font=f) / 2, y + h / 2 - 19), name, font=f, fill=T.WHITE)
        if i < len(steps) - 1:
            cx, ym = VX + VW / 2, y + h + gap / 2
            d.polygon([(cx - 12, ym - 7), (cx + 12, ym - 7), (cx, ym + 9)], fill=T.SOFT)


def _code(d, v, acc, u):
    d.rounded_rectangle([VX, VY, VX + VW, VY + VH], radius=18, fill=T.CODE_BG, outline=acc, width=2)
    left = int(u * 34)
    for i, line in enumerate(v["lines"]):
        shown = line[:max(0, left)]
        left -= len(line) + 6
        d.text((VX + 24, VY + 28 + i * 37), shown, font=T.font(T.MONO, 21), fill=T.GREEN if line.startswith("#") else T.SOFT)


def _bottom(d, acc, frac):
    d.rounded_rectangle([40, 690, W - 40, 698], radius=4, fill=(48, 58, 84))
    d.rounded_rectangle([40, 690, 40 + max(8, (W - 80) * frac), 698], radius=4, fill=acc)


def render(g: dict, shots: Path, out: Path, stills: Path | None = None) -> Path:
    acc = tuple(g["accent"])
    base = Image.fromarray(T._base(acc))
    slides = g["slides"]
    total = total_seconds(g)
    mid_cta, end_cta = reminders(g)
    spans, t = [], INTRO_S
    for s in slides:
        spans.append((t, t + slide_seconds(s)))
        t = spans[-1][1]

    def frame_at(t: float) -> Image.Image:
        img = base.copy()
        d = ImageDraw.Draw(img)
        T._chrome(d, {"shell": "reddy@linux: ~/explained"}, acc)
        if t < INTRO_S:
            for i, line in enumerate(g["headline"]):
                if t > 0.2 + i * 0.4:
                    d.text((70, 150 + i * 108), line, font=T.font(T.BOLD, 92), fill=T.WHITE if i == 0 else acc)
            for k, ln in enumerate(T.wrap(d, g["sub"], T.font(T.MED, 34), W - 150)):
                d.text((74, 510 + k * 46), ln, font=T.font(T.MED, 34), fill=T.SOFT)
        elif t >= spans[-1][1]:
            d.text((70, 90), "Quick recap", font=T.font(T.BOLD, 56), fill=T.WHITE)
            for i, line in enumerate(g["recap"]):
                d.text((74, 180 + i * 52), f"{i + 1}.  {line}", font=T.font(T.MED, 30), fill=T.SOFT)
            for k, ln in enumerate(T.wrap(d, g["ask"], T.font(T.BOLD, 28), W - 150)):
                d.text((74, 492 + k * 40), ln, font=T.font(T.BOLD, 28), fill=acc)
        else:
            i = next(n for n, (a, b) in enumerate(spans) if t < b)
            s, v, u = slides[i], slides[i]["visual"], t - spans[i][0]
            d.text((40, 78), s["heading"], font=T.font(T.BOLD, 44), fill=T.WHITE)
            has_visual = v["type"] != "shot" or usable(shot_path(shots, i))
            width = 440 if has_visual else 1140
            y = 170
            for k, point in enumerate(s["points"]):
                if u < 0.4 + k * 2.6:
                    break
                lines = T.wrap(d, point, T.font(T.MED, 27), width)
                d.ellipse([42, y + 13, 54, y + 25], fill=acc)
                for ln in lines:
                    d.text((70, y), ln, font=T.font(T.MED, 27), fill=T.WHITE)
                    y += 38
                y += 24
            if has_visual:
                if v["type"] == "shot":
                    _shot(img, d, v, shot_path(shots, i), acc, u, spans[i][1] - spans[i][0])
                else:
                    {"net": _net, "flow": _flow, "code": _code}[v["type"]](d, v, acc, u)
        _bottom(d, acc, t / total)
        img = img.convert("RGBA")
        CTA.draw(img, 40, 560, t - mid_cta)
        CTA.draw(img, 40, 580, t - end_cta, hold=True)
        return img.convert("RGB")

    if stills:
        stills.mkdir(parents=True, exist_ok=True)
        frame_at(INTRO_S - 1).save(stills / "00_intro.jpg")
        for i, (a, b) in enumerate(spans):
            frame_at(b - 1).save(stills / f"{i + 1:02d}.jpg", quality=80)
        frame_at(mid_cta + CTA.CLICK_BELL + 0.2).save(stills / "97_reminder.jpg")
        frame_at(total - 1).save(stills / "99_recap.jpg")
        return stills
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wav = tech_music.make(Path(td) / "tech.wav", int(np.ceil(total)) + 1)
        sfx = CTA.sounds(Path(td) / "sfx.wav", total, [mid_cta, end_cta])
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-i", str(sfx),
               "-filter_complex", "[1:a]volume=0.25,afade=t=in:st=0:d=1.5[m];[m][2:a]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
               "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg failed")
    return out
