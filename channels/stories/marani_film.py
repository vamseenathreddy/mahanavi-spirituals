"""The rashis that never change (owner, 2026-12-29): four groups of three on a deep teal and plum sky.

    PYTHONPATH=src:. python3 -m channels.stories.marani_film stills|render|cover --dir out/marani
"""
from __future__ import annotations

import json
import math
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf

NAMES = "మేషం వృషభం మిథునం కర్కాటకం సింహం కన్య తుల వృశ్చికం ధనుస్సు మకరం కుంభం మీనం".split()
GROUPS = [
    ((1, 4, 7), "తప్పని తెలిసినా\nవెనక్కి తగ్గరు", "మాట ఇస్తే నిలబడతారు", (255, 120, 110)),
    ((0, 8, 10), "ఎవరి సలహా వినరు\nనా దారి నాదే", "కొత్త దారి వేస్తారు", (255, 196, 84)),
    ((2, 5, 9), "అన్నీ వింటారు\nలెక్క మాత్రం తమదే", "లెక్క తప్పదు", (120, 224, 190)),
    ((3, 6, 11), "ఎన్నిసార్లు మోసపోయినా\nమళ్ళీ నమ్ముతారు", "మంచితనమే బలం", (188, 160, 255)),
]


def sky() -> np.ndarray:
    y = np.linspace(0, 1, mf.H)[:, None]
    top, mid, low = np.array((6, 34, 46)), np.array((34, 22, 66)), np.array((74, 18, 46))
    col = np.where(y < 0.5, top + (mid - top) * (y * 2), mid + (low - mid) * (y * 2 - 1))
    img = np.repeat(col[:, None, :], mf.W, axis=1)
    rng = np.random.default_rng(5)
    for _ in range(240):
        x, yy, r = int(rng.integers(mf.W)), int(rng.integers(mf.H)), int(rng.integers(1, 3))
        cv2.circle(img, (x, yy), r, tuple(float(v) for v in np.array((200, 200, 220)) * rng.uniform(0.35, 1)), -1)
    return img.astype(np.uint8)


def timing(d: Path) -> None:
    story = json.loads((Path(__file__).parent / "marani.json").read_text(encoding="utf-8"))
    scenes = story["scenes"]
    x, rate = lf.narration.read(str(d / "aoede_s.wav"))
    spans = lf.narration.scene_spans(x, rate, [c["say"] for c in scenes])
    voice, starts = lf.narration.assemble(x, rate, spans, gap=0.25, lead=0.15, tail=1.2)
    total = len(voice) / rate
    ends = [v - 0.25 for v in starts[1:]] + [total - 1.2]
    cues = {"total": round(total, 3), "keys": [c["key"] for c in scenes], "starts": [round(v, 3) for v in starts]}
    for c, a, b in zip(scenes, starts, ends, strict=True):
        cues[c["key"]] = [round(a + m, 2) for m in lf.mark_times(voice[int(a * rate):int(b * rate)], rate, c["say"], c["marks"])]
        print(c["key"], round(a, 2), round(b - a, 2))
    lf.narration.write(str(d / "voice_meta.wav"), voice, rate)
    (d / "cues_meta.json").write_text(json.dumps(cues), encoding="utf-8")


class Film:
    def __init__(self, d: Path):
        cues = json.loads((d / "cues_meta.json").read_text(encoding="utf-8"))
        self.cues, self.keys = cues, cues["order"] if "order" in cues else cues["keys"]
        self.starts = list(cues["starts"])
        import wave
        with wave.open(str(d / "voice_meta.wav")) as w:
            self.total = w.getnframes() / w.getframerate()
        self.edges = [0.0] + self.starts[1:] + [self.total]
        self.sky = sky()
        self.disc = lf.disc(150)
        self.signs = [lf.glyph(c, 150, (255, 228, 140)) for c in lf.SIGNS]
        self.names = [mf.words(n, 64, mf.CREAM, 290) for n in NAMES]
        self.head = mf.words("ఎంత దెబ్బ తిన్నా మారని రాశులు", 66, mf.GOLD, 900)
        self.lines = [[mf.words(x, 96, mf.CREAM, 900) for x in g[1].split("\n")] for g in GROUPS]
        self.strength = [mf.words(g[2], 76, mf.GOLD, 820) for g in GROUPS]
        self.h1 = mf.words("ఎంత దెబ్బ తిన్నా", 116, mf.CREAM, 920)
        self.h2 = mf.words("మారని రాశులు!", 150, mf.GOLD, 920)
        self.ask = mf.words("మీది ఏ గుంపు?", 112, lf.ROSE, 860)
        self.follow = [mf.words("ఫాలో అవ్వండి", 120, mf.GOLD, 860), mf.words("Mahanavi Spirituals", 66, mf.CREAM, 860)]

    def wheel(self, f, t, cx, cy, radius, scale, opacity, lit=()):
        for k in range(12):
            a = 2 * math.pi * k / 12 - math.pi / 2 + t * 0.12
            f.put(self.signs[k], cx + radius * math.cos(a), cy + radius * math.sin(a),
                  scale * (1.35 if k in lit else 1.0), opacity * (1.0 if not lit or k in lit else 0.45))

    def draw(self, t: float) -> mf.Frame:
        n = max(k for k in range(len(self.keys)) if t >= self.edges[k]) if t > 0 else 0
        key, begin, end = self.keys[n], self.edges[n], self.edges[n + 1]
        out = 1.0 if n == len(self.keys) - 1 else mf.clamp((end - t) / 0.18)
        marks = self.cues[key]
        f = mf.Frame(self.sky.copy())
        if key == "hook":
            self.wheel(f, t * 3, 540, 960, 330, 0.62, out)
            f.put(self.h1, 540, 390, 1.0, out)
            s, o = mf.pop(t, 0.25)
            f.put(self.h2, 540, 540, s, o * out)
            f.put(self.signs[int(t * 3) % 12], 540, 960, 1.4, out)
            s, o = mf.pop(t, marks[1] - 0.1)
            f.put(self.ask, 540, 1390, s * (1 + 0.04 * math.sin(t * 6)), o * out)
        elif key.startswith("g"):
            i = int(key[1])
            signs = GROUPS[i][0]
            f.put(self.head, 540, 320, 1.0, out)
            s, o = mf.pop(t, begin + 0.05)
            for j, line in enumerate(self.lines[i]):
                f.put(line, 540, 520 + 130 * j, s, o * out)
            for j, k in enumerate(signs):
                s, o = mf.pop(t, marks[1] - 0.15 + 0.45 * j)
                x, y = 230 + 310 * j, 970 + 8 * math.sin(t * 2.4 + j)
                f.put(self.disc, x, y, s * 0.74, o * out)
                f.put(self.signs[k], x, y, s * 0.78, o * out)
                f.put(self.names[k], x, 1160, s, o * out)
            s, o = mf.pop(t, marks[2] - 0.1)
            f.put(self.strength[i], 540, 1350, s, o * out)
        else:
            self.wheel(f, t * 3, 540, 780, 300, 0.6, 1.0)
            s, o = mf.pop(t, begin + 0.1)
            f.put(self.follow[0], 540, 1250, s * (1 + 0.03 * math.sin(t * 5)), o)
            f.put(self.follow[1], 540, 1390, s, o)
        return f


def cover(film: Film, out: Path) -> None:
    f = mf.Frame(film.sky.copy())
    f.put(film.h1, 540, 560)
    f.put(film.h2, 540, 730)
    film.wheel(f, 0.0, 540, 1090, 235, 0.55, 1.0)
    f.put(film.ask, 540, 1430)
    Image.fromarray(f.img).save(out, quality=93)


def main() -> None:
    what, d = sys.argv[1], Path(sys.argv[sys.argv.index("--dir") + 1])
    if what == "timing":
        return timing(d)
    film = Film(d)
    if what == "stills":
        shots = []
        for n in range(len(film.keys)):
            f = film.draw(film.edges[n] + 0.92 * (film.edges[n + 1] - film.edges[n]) - 0.2)
            for line in mf.unsafe(f.boxes):
                print(film.keys[n], line)
            shots.append(Image.fromarray(f.img).resize((360, 640)))
        sheet = Image.new("RGB", (1080, 1280))
        for k, s in enumerate(shots):
            sheet.paste(s, (360 * (k % 3), 640 * (k // 3)))
        sheet.save(d / "sheet.jpg", quality=90)
    elif what == "cover":
        cover(film, d / "thumb.jpg")
    else:
        silent = d / "silent.mp4"
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{mf.W}x{mf.H}",
                              "-r", "30", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
                              "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
        for k in range(int(film.total * 30)):
            p.stdin.write(film.draw(k / 30).img.tobytes())
        p.stdin.close()
        assert p.wait() == 0
        music = str(lf.BGM) if hasattr(lf, "BGM") else str(mf.BGM)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(d / "voice_meta.wav"), "-stream_loop", "-1",
                        "-i", music, "-filter_complex",
                        "[2:a]volume=0.12[m];[1:a][m]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-15:TP=-1.5[a]",
                        "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                        "-shortest", str(d / "meta.mp4")], check=True)
        (d / "youtube.mp4").write_bytes((d / "meta.mp4").read_bytes())


if __name__ == "__main__":
    main()
