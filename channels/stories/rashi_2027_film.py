"""The voiced 2027 rashi Shorts after Mesha: the same film, each rashi's words, months and pictures read from its
story file (Vrishabha first, 2026-12-25). Draws and times the film; nothing here posts.

    python3 -m channels.stories.rashi_2027_film timing --story S.json --raw voice_raw.wav --out DIR
    python3 -m channels.stories.rashi_2027_film film --story S.json --audio DIR/voice.wav --cues DIR/cues.json --out film.mp4
    ... film --ask subscribe --audio DIR/voice_yt.wav --cues DIR/cues_yt.json     (YouTube, with the spoken line)
    ... film --stills DIR --at 1,8,15                                              (frames to look at)

The raw clip holds every scene of the story file in order, the last one being the YouTube subscribe line.
"timing" writes voice.wav + cues.json (without that line) and voice_yt.wav + cues_yt.json (with it). Every
cue is the second a word in the scene's "marks" is spoken.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from mahanavi.video.rashi_business_anim import SR

GAP, LEAD, TAIL = 0.42, 0.2, 1.5


# ---------------------------------------------------------------- timing

def pauses(x: np.ndarray, rate: int) -> list[tuple[float, float]]:
    """short breaks between phrases, joined where only a click separates them"""
    out: list[list[float]] = []
    for a, b in narration.quiet_runs(x, rate, -36, 0.11):
        if out and a - out[-1][1] < 0.06:
            out[-1][1] = b
        else:
            out.append([a, b])
    return [(a, b) for a, b in out]


def weight(part: str) -> int:
    """the letters that take time to say"""
    return sum(1 for c in part if c.isalnum() or "ఀ" <= c <= "౿")


def phrases(say: str) -> list[tuple[int, str]]:
    """(where it starts, words) of each part of the line between commas and stops: where the voice may pause"""
    text = narration.words_only(say)
    return [(m.start(), m.group()) for m in re.finditer(r"[^,.!?:–\s][^,.!?:–]*", text)]


def mark_times(x: np.ndarray, rate: int, say: str, marks: list[str]) -> list[float]:
    """seconds into the scene's clip at which each mark starts. The line's phrases are matched to the pauses in
    the sound: the voice does not stop at every comma, so phrases may run together. The match chosen gives each
    stretch of speech a time closest to its share of the letters, long pauses preferred. A mark inside a stretch is
    placed by its share of the stretch, moved onto a small breath if one is close."""
    text, parts = narration.words_only(say), phrases(say)
    total = len(x) / rate
    gaps = pauses(x, rate)
    first = gaps[0][1] if gaps and gaps[0][0] < 0.05 else 0.0
    end = gaps[-1][0] if gaps and gaps[-1][1] > total - 0.05 else total
    inner = [(a, b) for a, b in gaps if a >= first and b <= end]
    speaking = (end - first) - sum(b - a for a, b in inner)

    def spoken(a: float, b: float) -> float:
        return (b - a) - sum(max(0.0, min(b, q) - max(a, p)) for p, q in inner)

    def forward(t: float, left: float) -> float:
        for a, b in inner:
            if b <= t:
                continue
            if a - t >= left:
                return t + left
            left -= max(0.0, a - t)
            t = b
        return min(end, t + left)

    share = [weight(p) / sum(weight(q) for _, q in parts) * speaking for _, p in parts]
    n = len(parts)

    def cost(p: int, q: int, a: float, b: float) -> float:
        """phrases p..q said between seconds a and b"""
        want = sum(share[p: q + 1])
        return (spoken(a, b) - want) ** 2 / (want + 0.25) + 0.12 * (q - p)

    def pause_worth(k: int, i: int) -> float:
        stop = text[: parts[k + 1][0]].rstrip()[-1] in ".!?"
        return (0.9 if stop else 0.5) * (inner[i][1] - inner[i][0])

    # best[(k, i)] = (cost, chosen boundaries) where the break after phrase k is heard at pause i
    best: dict[tuple[int, int], tuple[float, list[tuple[int, int]]]] = {}
    for k in range(n - 1):
        for i in range(len(inner)):
            options = [(cost(0, k, first, inner[i][0]), [])]
            options += [(c + cost(j_k + 1, k, inner[j_i][1], inner[i][0]), path)
                        for (j_k, j_i), (c, path) in best.items() if j_k < k and j_i < i]
            c, path = min(options, key=lambda v: v[0])
            best[(k, i)] = (c - pause_worth(k, i), path + [(k, i)])
    finals = [(cost(0, n - 1, first, end), [])]
    finals += [(c + cost(k + 1, n - 1, inner[i][1], end), path) for (k, i), (c, path) in best.items()]
    path = min(finals, key=lambda v: v[0])[1]
    groups = []  # (first letter of the stretch, its end letter, from second, to second)
    start_phrase, begin = 0, first
    for k, i in path:
        groups.append((parts[start_phrase][0], parts[k + 1][0], begin, inner[i][0]))
        start_phrase, begin = k + 1, inner[i][1]
    groups.append((parts[start_phrase][0], len(text), begin, end))

    times = []
    for mark in marks:
        at = text.index(mark)
        lo, hi, a, b = next(g for g in groups if g[0] <= at < g[1])
        inside = weight(text[lo:at]) / max(1, weight(text[lo:hi]))
        t = a
        if inside:
            t = forward(a, inside * spoken(a, b))
            near = [q for p, q in inner if q - p >= 0.12 and a < q < b and abs(q - t) < 0.6]
            if near:  # a word inside a stretch often has a small breath before it
                t = min(near, key=lambda q: abs(q - t))
        times.append(round(float(t), 2))
    return times


def slowed(x: np.ndarray, rate: int, tempo: float) -> np.ndarray:
    """the same words and pitch, said more slowly (tempo below 1)"""
    run = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(rate), "-ac", "1", "-i", "-", "-af", f"atempo={tempo:.3f}",
                          "-f", "f32le", "-"], input=x.astype("<f4").tobytes(), capture_output=True, check=True)
    return np.frombuffer(run.stdout, "<f4").astype(np.float32)


def unhurried(x: np.ndarray, rate: int, says: list[str], spans: list[tuple[float, float]]) -> tuple[np.ndarray, list[tuple[float, float]]]:
    """the voice tends to rush the closing subscribe line: slow that one (never below 0.86x, nothing is sped up)"""
    pace = [len(narration.words_only(s)) / (b - a) for s, (a, b) in zip(says, spans, strict=True)]
    usual = float(np.median(pace[:-1]))
    if pace[-1] <= usual * 1.15:
        return x, spans
    tempo = max(0.86, usual * 1.15 / pace[-1])
    a, b = spans[-1]
    lo, hi = max(0, int((a - 0.06) * rate)), min(len(x), int((b + 0.12) * rate))
    print(f"last line slowed to {tempo:.2f}x (it was {pace[-1]:.1f} letters a second, the rest {usual:.1f})")
    return np.concatenate([x[:lo], slowed(x[lo:hi], rate, tempo), x[hi:]]), [*spans[:-1], (a, a + (b - a) / tempo)]


def timing(story: Path, raw: Path, out: Path) -> None:
    scenes = json.loads(story.read_text(encoding="utf-8"))["scenes"]
    x, rate = narration.read(str(raw))
    says = [s["say"] for s in scenes]
    x, spans = unhurried(x, rate, says, narration.scene_spans(x, rate, says))
    out.mkdir(parents=True, exist_ok=True)
    for name, count in (("", len(scenes) - 1), ("_yt", len(scenes))):
        voice, starts = narration.assemble(x, rate, spans[:count], gap=GAP, lead=LEAD, tail=TAIL)
        total = len(voice) / rate
        cues: dict = {"total": round(total, 2), "starts": [round(s, 2) for s in starts[:len(scenes) - 1]]}
        ends = [s - GAP for s in starts[1:]] + [total - TAIL]
        for scene, a, b in zip(scenes, starts, ends, strict=False):
            piece = voice[int(a * rate): int(b * rate)]
            cues[scene["key"]] = [round(a + t, 2) for t in mark_times(piece, rate, scene["say"], scene["marks"])]
        narration.write(str(out / f"voice{name}.wav"), voice, rate)
        (out / f"cues{name}.json").write_text(json.dumps(cues, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{name or 'follow'}: {total:.2f} s")
        for k, v in cues.items():
            print(f"  {k}: {v}")


# ---------------------------------------------------------------- icons the Mesha film did not need

def icon(kind: str) -> mf.Sprite:
    if kind not in ("home", "news", "loan"):
        return mf.icon(kind)
    s, c = mf.canvas(160, 140)
    c.set_line_cap(mf.cairo.LINE_CAP_ROUND)
    c.set_line_join(mf.cairo.LINE_JOIN_ROUND)
    gold, cream, dark, red = (1.0, 0.79, 0.27), (1.0, 0.95, 0.83), (0.24, 0.07, 0.04), (0.90, 0.22, 0.20)

    def fill_edge(colour, edge, width):
        c.set_source_rgb(*colour)
        c.fill_preserve()
        c.set_source_rgb(*edge)
        c.set_line_width(width)
        c.stroke()

    if kind == "home":
        mf.rounded(c, 34, 62, 92, 66, 8)
        fill_edge(cream, gold, 6)
        c.move_to(16, 70)
        c.line_to(80, 14)
        c.line_to(144, 70)
        c.close_path()
        fill_edge((0.72, 0.30, 0.10), gold, 8)
        mf.rounded(c, 66, 88, 28, 40, 8)
        fill_edge((0.55, 0.22, 0.08), gold, 4)
        c.move_to(80, 46)
        c.curve_to(66, 34, 64, 56, 80, 64)
        c.curve_to(96, 56, 94, 34, 80, 46)
        fill_edge(red, cream, 2)
    elif kind == "news":
        mf.rounded(c, 14, 34, 132, 90, 12)
        fill_edge(cream, gold, 7)
        c.move_to(18, 40)
        c.line_to(80, 88)
        c.line_to(142, 40)
        c.set_source_rgb(*gold)
        c.set_line_width(7)
        c.stroke()
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5
            r = 26 if k % 2 == 0 else 11
            (c.move_to if k == 0 else c.line_to)(118 + r * math.cos(a), 34 + r * math.sin(a))
        c.close_path()
        fill_edge((1.0, 0.62, 0.10), (1, 1, 1), 3)
    else:  # loan: a signed paper with a no-entry mark
        mf.rounded(c, 30, 12, 92, 118, 10)
        fill_edge(cream, gold, 7)
        for y, w in ((38, 62), (60, 62), (82, 40)):
            c.move_to(46, y)
            c.line_to(46 + w, y)
            c.set_source_rgb(*dark)
            c.set_line_width(6)
            c.stroke()
        c.arc(112, 100, 34, 0, 2 * math.pi)
        fill_edge(red, (1, 1, 1), 5)
        mf.rounded(c, 92, 93, 40, 14, 6)
        c.set_source_rgb(1, 1, 1)
        c.fill()
    return mf.Sprite.of(s)


# ---------------------------------------------------------------- the film

class Film(mf.Film):
    def __init__(self, story: dict, cues: dict, ask: str = "follow"):
        self.spec, self.name = story["screen"], story["title"]
        super().__init__(cues, ask)

    def build(self) -> None:
        d = self.spec
        self.title = mf.words(self.name, 146, mf.GOLD, 900)
        crop = tuple(d["hero_crop"])
        self.hero = mf.Picture(d["hero"], 1000, 556, crop)
        self.hero_small = mf.Picture(d["hero"], 880, 488, crop)
        self.good = [mf.words(t, 136, mf.GOLD, 820) for t in d["good"]]
        self.question = [mf.words("అదృష్టం ఎప్పుడు?", 122, mf.GOLD, 790), mf.words("జాగ్రత్త ఎక్కడ?", 122, mf.AMBER, 790)]
        self.h_who = mf.words("మీ జన్మ నక్షత్రం ఇదేనా?", 72, mf.CREAM, 860)
        self.chip = mf.panel(800, 178)
        self.stars_te = [mf.words(n, 100, mf.GOLD, 420) for n, _ in d["stars"]]
        self.padas = [mf.words(p, 54, mf.CREAM, 300) for _, p in d["stars"]]
        self.yours = mf.words(d["yours"], 118, mf.GOLD, 790)
        self.h_sky = mf.words(d["sky_head"], 80, mf.CREAM, 860)
        (first, first_line), (second, second_line) = d["planets"]
        self.shani = mf.Picture(first, 900, 398, (0, 4, 549, 249))
        self.guru = mf.Picture(second, 900, 398, (0, 4, 549, 249))
        self.ribbon = mf.panel(820, 92, (0.11, 0.02, 0.05, 0.93), 26, 4)
        self.shani_t = mf.words(first_line, 56, mf.GOLD, 760)
        self.guru_t = mf.words(second_line, 56, mf.GOLD, 760)
        self.balam = mf.words(d["balam"], 120, mf.GOLD, 620)
        self.h_lucky = mf.words(d["lucky_head"], 108, mf.GOLD, 860)
        self.range = mf.words(d["lucky_range"], 76, mf.CREAM, 850)
        self.tiles = {state: [self._tile(m, state) for m in mf.MONTHS] for state in ("off", "luck", "care")}
        self.card = mf.panel(398, 262)
        self.guru_peek = mf.Picture(d["lucky_peek"], 860, 446, (0, 4, 549, 288))
        self.cards = [(icon(k), mf.words(t, 58, mf.CREAM, 360)) for k, t in d["cards"]]
        self.h_care = mf.words(d["care_head"], 130, mf.AMBER, 700)
        self.sade = mf.words(d["care_sub"], 66, mf.CREAM, 860)
        self.row = mf.panel(818, 146, r=30)
        self.rows = [(icon(k), mf.words(a, 66, mf.AMBER, 580), mf.words(b, 54, mf.CREAM, 590)) for k, a, b in d["rows"]]
        self.patience = mf.words(d["patience"], 56, mf.AMBER, 820)
        self.h_rem = mf.words(d["remedy_head"], 84, mf.CREAM, 820)
        self.god = Portrait(d["remedy_picture"], 760, 610, tuple(d["remedy_crop"]), 1.09)
        self.day_lines = [mf.words(t, 58, mf.CREAM, 690) for t in d["remedy_lines"]]
        self.mantra_lines = [mf.words(t, 104, mf.GOLD, 780) for t in d["mantra"]]
        self.lamps = [mf.diya(k) for k in range(8)]
        self.shubham = mf.words(d["blessing"], 230, mf.GOLD, 800)
        self.brave = mf.words(d["brave"], 70, mf.CREAM, 820)
        self.follow = mf.words(mf.reels.ASK, 46, mf.CREAM, 790)
        self.plate = mf.panel(820, 96, (0.16, 0.04, 0.06, 0.92), 40, 3)
        self.more = mf.words("మరిన్ని రాశి ఫలితాల కోసం", 52, mf.CREAM, 790)
        self.button = mf.subscribe_button()
        self.press = mf.plain("సబ్\u200cస్క్రైబ్ చేయండి", 52, (255, 255, 255), 500)

    def lucky(self, f: mf.Frame, t: float, out: float) -> None:
        """each good month lights as it is named; then one card for each thing that goes well"""
        count = len(self.spec["lucky_months"])
        spoken, said = self.cue["lucky"][:count], self.cue["lucky"][count:]
        for k in range(1, count):  # months named together ("April to June") still light one after another
            spoken[k] = max(spoken[k], spoken[k - 1] + 0.15)
        begin = self.edges[3]
        s, o = mf.pop(t, begin + 0.12)
        f.put(self.h_lucky, 540, 470, s, o * out)
        s, o = mf.pop(t, spoken[0])
        f.put(self.range, 540, 588, s, o * out)
        self.months(f, 688, t, dict(zip(self.spec["lucky_months"], spoken, strict=True)), "luck", mf.ease((t - begin) / 0.35) * out)
        peek = mf.ease((t - begin - 0.3) / 0.4) * (1 - mf.ease((t - said[0] + 0.3) / 0.25))
        self.guru_peek.put(f, 540, 1166, (t - begin) / max(0.5, said[0] - begin), peek * out)
        places = ((332, 1052), (748, 1052), (332, 1336), (748, 1336))
        for (x, y), (pic, label), at in zip(places, self.cards, said, strict=True):
            s, o = mf.pop(t, at)
            if o <= 0:
                continue
            f.put(self.card, x, y, s, o * out)
            f.put(pic, x, y - 40 * s, s * (1 + 0.04 * math.sin(t * 4 + x)), o * out)
            f.put(label, x, y + 82 * s, s, o * out)

    def careful(self, f: mf.Frame, t: float, out: float) -> None:
        sade, *named, span = self.cue["careful"]
        begin = self.edges[4]
        s, o = mf.pop(t, begin + 0.1)
        f.put(self.h_care, 540, 470, s * (1 + 0.025 * math.sin(t * 5)), o * out)
        f.put(self.sade, 540, 588, 1.0, mf.ease((t - sade) / 0.3) * out)
        for k, ((pic, big, small), at) in enumerate(zip(self.rows, named, strict=True)):
            p = mf.ease((t - at + 0.1) / 0.42)
            if p <= 0:
                continue
            y, x = 726 + k * 164, (1 - p) * -520
            f.put(self.row, 540 + x, y, 1 + 0.04 * mf.bump(t, at + 0.35), p * out)
            f.put(pic, 226 + x, y, 0.82, p * out)
            f.left(big, 326 + x, y - 30, p * out)
            f.left(small, 326 + x, y + 36, p * out)
        f.put(self.patience, 540, 1183, 1 + 0.07 * mf.bump(t, span, 0.6), mf.ease((t - span + 0.2) / 0.3) * out)
        lit = {m: span + 0.28 * k for k, m in enumerate(self.spec["care_months"])}
        self.months(f, 1260, t, lit, "care", mf.ease((t - sade) / 0.35) * out)

    def remedy(self, f: mf.Frame, t: float, out: float) -> None:
        first, second, mantra = self.cue["remedy"]
        begin, end = self.edges[5], self.edges[6]
        seen = mf.ease((t - begin) / 0.4) * out
        self.god.put(f, 540, 748, (t - begin) / (end - begin), seen)
        for line, y, at in zip(self.day_lines, (1118, 1198), (first, second), strict=True):
            p = mf.ease((t - at + 0.1) / 0.4)
            f.put(line, 540, y + 26 * (1 - p), 1.0, p * out)
        k = int(t * 12)
        for x, shift in ((112, 0), (968, 3)):
            f.put(self.lamps[(k + shift) % 8], x, 1178, 0.66, seen)
        for n, line in enumerate(self.mantra_lines):
            s, o = mf.pop(t, mantra + 0.25 * n, 0.55)
            f.put(line, 540, 1310 + 118 * n, s * (1 + 0.025 * math.sin((t - mantra) * 4)), o * out)

    def close(self, f: mf.Frame, t: float, out: float) -> None:
        brave, shubham = self.cue["close"]
        begin = self.edges[6]
        seen = mf.ease((t - begin) / 0.35)
        self.hero_small.put(f, 540, 656, (t - begin) / (self.total - begin), seen)
        for x, speed, phase, turn, size in self.petals:
            y = -40 + ((phase * 900 + speed * (t - begin) * 2.1) % (mf.H + 60))
            if t - begin > 0.2:
                f.put(self.petal[int((turn + t * 2.2) * 3) % len(self.petal)], x + 26 * math.sin(t * 1.6 + turn), y, size, 0.92 * seen)
        high = self.ask == "subscribe"  # YouTube gets a line and a button, so the blessing sits a little higher
        s, o = mf.pop(t, shubham, 0.55)
        f.put(self.shubham, 540, 1052 if high else 1078, s if o else 1.0, o)
        p = mf.ease((t - brave + 0.1) / 0.4)
        f.put(self.brave, 540, 1228 if high else 1262, 1.0, p)
        if high:
            at = self.cue["subscribe"][0]
            p = mf.ease((t - at + 0.15) / 0.35)
            beat = 1 + 0.035 * math.sin((t - at) * 7) - 0.07 * mf.bump(t, at + 0.9, 0.3)  # the button is "pressed" once
            f.put(self.more, 540, 1330, 1.0, p)
            f.put(self.button, 540, 1436, beat, p)
            f.put(self.press, 588, 1438, beat, p)
        else:
            p = mf.ease((t - brave - 0.5) / 0.4)
            f.put(self.plate, 540, 1412, 1.0, p)
            f.put(self.follow, 540, 1412, 1.0, p)


class Portrait(mf.Picture):
    """a gold-framed picture from any asset folder (the Mesha one reads only assets/images/deities/*.jpg);
    a path that starts with "Images/" is read from the repository root"""

    def __init__(self, path: str, w: int, h: int, crop, zoom: float = 1.10, r: int = 30):
        base = mf.ROOT if path.startswith("Images/") else mf.ROOT / "assets" / "images"
        im = Image.open(base / path).convert("RGB").crop(crop)
        scale = max(w / im.width, h / im.height) * zoom
        big = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
        self.big = np.ascontiguousarray(np.asarray(big.filter(mf.ImageFilter.UnsharpMask(2, 55, 2))))
        self.w, self.h, self.zoom = w, h, zoom
        s, c = mf.canvas(w, h)
        mf.rounded(c, 0, 0, w, h, r)
        c.set_source_rgba(1, 1, 1, 1)
        c.fill()
        self.mask = mf.Sprite.of(s).a
        self.mask3 = mf.cv2.cvtColor(self.mask, mf.cv2.COLOR_GRAY2BGR)
        self.frame = mf.border(w, h, r)


def render(film: Film, audio: Path, cues: dict, out: str) -> None:
    n = round(film.total * mf.FPS)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        mix = work / "mix.wav"
        print(f"sound: {mf.soundtrack(audio, cues, mix, work):.1f} LUFS")
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{mf.W}x{mf.H}", "-r", str(mf.FPS),
               "-i", "-", "-i", str(mix), "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M",
               "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", out]
        enc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        hidden: dict[str, float] = {}
        for i in range(n):
            f = film.draw(i / mf.FPS)
            for line in mf.unsafe(f.boxes):
                hidden.setdefault(line, i / mf.FPS)
            enc.stdin.write(f.img.data)
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg failed")
    for line, t in list(hidden.items())[:8]:
        print(f"check t={t:.2f}: {line}")
    print(f"{out}: {n} frames, {film.total:.2f} s, {len(hidden)} word positions outside the safe area")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="what", required=True)
    tm = sub.add_parser("timing")
    tm.add_argument("--story", required=True)
    tm.add_argument("--raw", required=True)
    tm.add_argument("--out", required=True)
    fm = sub.add_parser("film")
    fm.add_argument("--story", required=True)
    fm.add_argument("--audio", required=True)
    fm.add_argument("--cues", required=True)
    fm.add_argument("--out")
    fm.add_argument("--stills")
    fm.add_argument("--ask", default="follow", choices=("follow", "subscribe"))
    fm.add_argument("--at", default="1,8,18,31,46,54,58")
    args = ap.parse_args(argv)
    if args.what == "timing":
        timing(Path(args.story), Path(args.raw), Path(args.out))
        return 0
    story = json.loads(Path(args.story).read_text(encoding="utf-8"))
    cues = json.loads(Path(args.cues).read_text(encoding="utf-8"))
    film = Film(story, cues, args.ask)
    if args.stills:
        d = Path(args.stills)
        d.mkdir(parents=True, exist_ok=True)
        for t in (float(x) for x in args.at.split(",")):
            f = film.draw(t)
            Image.fromarray(f.img).save(d / f"t{t:05.2f}.jpg", quality=90)
            for line in mf.unsafe(f.boxes):
                print(f"t={t}: {line}")
        return 0
    render(film, Path(args.audio), cues, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
