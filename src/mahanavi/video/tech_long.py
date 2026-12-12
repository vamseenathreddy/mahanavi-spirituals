"""Long troubleshooting video for the Reddy Linux channel: 1280x720, 30 fps, up to 8 minutes, no voice, low background music.

Screen: a terminal on the left types one real command and prints what it shows, a live looping diagram on the right shows what happens, and a
band at the bottom says what it means. One step = one command. Chapters, a progress bar and a Subscribe button stay on screen the whole time.
Content comes from content/tech_guides.py."""
from __future__ import annotations

import bisect
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mahanavi.content import tech_guides
from mahanavi.video import tech_diagram as D
from mahanavi.video import tech_music
from mahanavi.video.tech_diagram import E, N, make_scene
from mahanavi.video.tech_specs import L, M, R

W, H, FPS = 1280, 720, 30
ROOT = Path(__file__).resolve().parents[3]
BOLD = str(ROOT / "ramana/assets/fonts/Poppins-Bold.ttf")
MED = str(ROOT / "ramana/assets/fonts/Poppins-Medium.ttf")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
WHITE, SOFT, GREY = (255, 255, 255), (196, 206, 224), (120, 132, 160)
RED, AMBER, GREEN, CODE_BG = (255, 100, 110), (255, 200, 80), (90, 230, 150), (11, 15, 22)
INTRO_S, OUTRO_S, TYPE_CPS, MAX_S = 14.0, 22.0, 22.0, 8 * 60 - 10
PX, PY, PW, PH = 40, 150, 620, 410          # terminal panel
DX, DY, DS = 690, 150, 0.6                  # diagram: 900x740 scaled by 0.6 = 540x444
SAY_Y = 585

LONG_SCENES = {
    "LONG: start here": make_scene(dict(
        nodes=[N("k", "kubectl", L, 800),
               N("p", "Pod", M, 800, st={0: ("R", "CrashLoopBackOff", "x"), 1: ("R", "exit code 1", "x"), 2: ("R", "restarting", "x")}),
               N("e", "Events", R, 800, st={0: ("B", "what happened?"), 1: ("A", "reason + code"), 2: ("A", "BackOff")})],
        edges=[E("k", "p", {0: "B", 1: "B", 2: "B"}), E("p", "e", {0: "B", 1: "A", 2: "A"})],
        cmd=["kubectl get pods", "kubectl describe pod", "kubectl get events"], note=[None] * 3)),
}

_F: dict = {}


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    k = (path, size)
    if k not in _F:
        _F[k] = ImageFont.truetype(path, size)
    return _F[k]


def wrap(d, text: str, f, width: int) -> list[str]:
    out, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    if cur:
        out.append(cur)
    return out


def scene_for(key: str):
    return LONG_SCENES.get(key) or D.SCENES[key]


def timeline(g: dict) -> list[dict]:
    """Segments with start and end seconds: intro, every step, outro. A step lasts long enough to read its explanation."""
    segs, t = [dict(kind="intro", t0=0.0, t1=INTRO_S)], INTRO_S
    for ci, ch in enumerate(g["chapters"]):
        for si, st in enumerate(ch["steps"]):
            n = len(st["cmd"]) / TYPE_CPS + 0.4 * len(st["out"]) + 1.2
            dur = max(14.0, round(n + 4.0 + len(st["say"]) / 13.0, 1))
            segs.append(dict(kind="step", t0=t, t1=t + dur, ci=ci, si=si, type_s=len(st["cmd"]) / TYPE_CPS))
            t += dur
    segs.append(dict(kind="outro", t0=t, t1=t + OUTRO_S))
    return segs


def total_seconds(g: dict) -> float:
    return timeline(g)[-1]["t1"]


def chapter_starts(g: dict) -> list[tuple[float, str]]:
    segs = timeline(g)
    out = [(0.0, "Intro")]
    seen = set()
    for s in segs:
        if s["kind"] == "step" and s["ci"] not in seen:
            seen.add(s["ci"])
            out.append((s["t0"], g["chapters"][s["ci"]]["name"]))
    out.append((segs[-1]["t0"], "Quick recap and what to do next"))
    return out


def stamp(sec: float) -> str:
    sec = int(sec)
    return f"{sec // 60}:{sec % 60:02d}"


def _base(acc) -> np.ndarray:
    y = np.linspace(0, 1, H)[:, None, None]
    top, bot = np.array((9, 14, 30), np.float32), np.array((4, 6, 14), np.float32)
    a = top * (1 - y) + bot * y
    arr = np.repeat(a, W, axis=1)
    gx = np.linspace(0, 1, W)[None, :, None]
    glow = np.exp(-((gx - 0.8) ** 2) / 0.05) * np.exp(-((y - 0.15) ** 2) / 0.08)
    arr = arr + glow * np.array(acc, np.float32) * 0.16
    arr[::40] += 3
    arr[:, ::40] += 3
    return np.clip(arr, 0, 255).astype(np.uint8)


def _pill(d, x, y, text, fill, fg=WHITE, size=20, pad=18):
    f = font(BOLD, size)
    w = int(d.textlength(text, font=f)) + pad * 2
    d.rounded_rectangle([x, y, x + w, y + size + 20], radius=(size + 20) // 2, fill=fill)
    d.text((x + pad, y + 8), text, font=f, fill=fg)
    return w


def _subscribe(d, x, y, size=20):
    f = font(BOLD, size)
    w = int(d.textlength("Subscribe", font=f)) + 70
    d.rounded_rectangle([x, y, x + w, y + size + 20], radius=(size + 20) // 2, fill=(235, 0, 0))
    h = size + 20
    d.polygon([(x + 18, y + h * 0.3), (x + 18, y + h * 0.7), (x + 36, y + h * 0.5)], fill=WHITE)
    d.text((x + 46, y + 8), "Subscribe", font=f, fill=WHITE)
    return w


def _chrome(d, g, acc):
    for i, c in enumerate(((255, 95, 86), (255, 189, 46), (39, 201, 63))):
        d.ellipse([22 + i * 26, 18, 38 + i * 26, 34], fill=c)
    d.text((120, 14), g["shell"], font=font(MONO, 20), fill=GREY)
    _subscribe(d, W - 200, 8, 18)
    d.line([0, 52, W, 52], fill=acc + (255,) if False else acc, width=2)


def render(key: str, out: Path, still: Path | None = None, still_t: float = 30.0, music: Path | None = None) -> Path:
    g = tech_guides.GUIDES[key]
    acc = tuple(g["accent"])
    segs = timeline(g)
    starts = [s["t0"] for s in segs]
    total = segs[-1]["t1"]
    if total > MAX_S and not still:
        raise SystemExit(f"video would be {total:.0f}s, limit {MAX_S}s")
    base = _base(acc)
    n_ch = len(g["chapters"])
    from mahanavi.video import subscribe_cta as CTA

    mid_cta = min((s["t0"] for s in segs if s["kind"] == "step"), key=lambda a: abs(a - total * 0.45)) + 7.0
    end_cta = segs[-1]["t0"] + 6.5
    ch_total = [sum(s["t1"] - s["t0"] for s in segs if s["kind"] == "step" and s["ci"] == i) for i in range(n_ch)]
    cache: dict = {"key": None, "frames": {}}

    def diagram(sk: str, t: float) -> np.ndarray:
        loop = D.PHASES * D.PHASE_S
        fi = int((t % loop) * FPS)
        if cache["key"] != sk:
            cache["key"], cache["frames"] = sk, {}
        fr = cache["frames"].get(fi)
        if fr is None:
            cv = D.Cv()
            scene_for(sk)(cv, fi / FPS)
            im = cv.im.resize((int(D.RW * DS), int(D.RH * DS)), Image.LANCZOS)
            fr = np.asarray(im, dtype=np.float32)
            cache["frames"][fi] = fr
        return fr

    def frame_at(t: float) -> np.ndarray:
        t = min(t, total - 0.001)
        i = bisect.bisect_right(starts, t) - 1
        seg = segs[i]
        u = t - seg["t0"]
        img = Image.fromarray(base).convert("RGBA")
        d = ImageDraw.Draw(img, "RGBA")
        _chrome(d, g, acc)
        if seg["kind"] == "intro":
            _intro(d, g, acc, u)
        elif seg["kind"] == "outro":
            _outro(d, g, acc, u)
        else:
            _step(img, d, g, acc, seg, u, diagram, t, segs, ch_total)
        from mahanavi.video import subscribe_cta as CTA   # imported here: subscribe_cta uses this module's fonts

        CTA.draw(img, 730, 470, t - mid_cta)
        CTA.draw(img, 74, 570, t - end_cta, hold=True)
        return np.asarray(img.convert("RGB"))

    if still:
        Image.fromarray(frame_at(still_t)).save(still)
        return still
    out.parent.mkdir(parents=True, exist_ok=True)
    secs = int(np.ceil(total))
    with tempfile.TemporaryDirectory() as td:
        wav = music or tech_music.make(Path(td) / "tech.wav", secs + 1)
        sfx = CTA.sounds(Path(td) / "sfx.wav", total, [mid_cta, end_cta])
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-i", str(sfx),
               "-filter_complex", "[1:a]volume=0.25,afade=t=in:st=0:d=1.5[m];[m][2:a]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            p.stdin.write(frame_at(f / FPS).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg failed")
    return out


def _fade(u: float, start: float, dur: float = 0.5) -> float:
    return max(0.0, min(1.0, (u - start) / dur))


def _text_a(img, xy, text, f, fill, a):
    if a <= 0:
        return
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text(xy, text, font=f, fill=fill + (int(255 * a),))
    img.alpha_composite(lay)


def _intro(d, g, acc, u):
    img = d._image
    for i, line in enumerate(g["headline"]):
        _text_a(img, (70, 130 + i * 96), line, font(BOLD, 84), WHITE, _fade(u, 0.2 + i * 0.4))
    _text_a(img, (74, 340), g["sub"], font(MED, 34), SOFT, _fade(u, 1.4))
    for i, ch in enumerate(g["chapters"]):
        a = _fade(u, 2.4 + i * 0.5)
        if a > 0:
            lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay)
            _pill(ld, 74 + (i % 3) * 400, 420 + (i // 3) * 64, f"{i + 1}  {ch['short']}", acc + (int(200 * a),), size=24)
            img.alpha_composite(lay)
    a = _fade(u, 6.0)
    if a > 0:
        lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
        _subscribe(ImageDraw.Draw(lay), 74, 580, 30)
        lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        img.alpha_composite(lay)
    _text_a(img, (74, 662), "Subscribe now. The next fix will be here when you need it.", font(MED, 24), SOFT, _fade(u, 6.6))


def _outro(d, g, acc, u):
    img = d._image
    _text_a(img, (70, 90), "Quick recap", font(BOLD, 56), WHITE, _fade(u, 0.1))
    for i, (a_, b_) in enumerate(g["recap"]):
        a = _fade(u, 0.8 + i * 0.5)
        _text_a(img, (74, 190 + i * 58), a_, font(BOLD, 30), acc, a)
        _text_a(img, (420, 192 + i * 58), b_, font(MED, 28), SOFT, a)
    _text_a(img, (74, 500), g["ask"], font(MED, 28), WHITE, _fade(u, 4.5))
    _text_a(img, (74, 684), "Turn on the bell and like the video if it saved you time.", font(MED, 24), SOFT, _fade(u, 7.2))


def _color_line(s: str):
    if s[:1] == "!":
        return s[1:], RED
    if s[:1] == "~":
        return s[1:], AMBER
    if s[:1] == "+":
        return s[1:], GREEN
    return s, SOFT


def _inline(line: str):
    """Split a line into (text, colour) pieces so a marker can sit in the middle of it: 'Reason:  !OOMKilled'."""
    parts, cur, col = [], "", SOFT
    toks = line.split(" ")
    for tk in toks:
        mk = tk[:1] if tk[:1] in "!~+" and len(tk) > 1 else ""
        if mk:
            if cur:
                parts.append((cur, col))
            cur, col = "", {"!": RED, "~": AMBER, "+": GREEN}[mk]
            cur = tk[1:] + " "
        else:
            cur += tk + " "
    if cur:
        parts.append((cur.rstrip(" ") if not parts else cur, col))
    return parts


def _step(img, d, g, acc, seg, u, diagram, t, segs, ch_total):
    ci, si = seg["ci"], seg["si"]
    ch = g["chapters"][ci]
    st = ch["steps"][si]
    # header
    _pill(d, 40, 66, f"{ci + 1}/{len(g['chapters'])}", acc + (255,), size=22)
    d.text((140, 66), ch["name"], font=font(BOLD, 34), fill=WHITE)
    d.text((W - 40 - d.textlength(f"Step {si + 1} of {len(ch['steps'])}", font=font(MED, 22)), 74), f"Step {si + 1} of {len(ch['steps'])}", font=font(MED, 22), fill=SOFT)
    # terminal
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], radius=18, fill=CODE_BG + (255,), outline=acc + (255,), width=2)
    fm = font(MONO, 20)
    fb = font(MONOB, 20)
    x0, y0, lh = PX + 22, PY + 24, 29
    cmd = st["cmd"]
    n_typed = min(len(cmd), int(u * TYPE_CPS)) if u > 0.3 else 0
    prompt_w = d.textlength("$ ", font=fb)
    d.text((x0, y0), "$ ", font=fb, fill=GREEN)
    shown = cmd[:n_typed]
    lines = []
    cur = ""
    for w in shown.split(" "):
        t_ = (cur + " " + w) if cur else w
        if d.textlength(t_, font=fb) <= PW - 44 - prompt_w:
            cur = t_
        else:
            lines.append(cur)
            cur = w
    lines.append(cur + ("_" if (int(u * 2) % 2 == 0 or n_typed < len(cmd)) else ""))
    for k, ln in enumerate(lines):
        d.text((x0 + prompt_w + (0 if k == 0 else 0), y0 + k * lh), ln, font=fb, fill=WHITE)
    y = y0 + len(lines) * lh + 14
    t_out = seg["type_s"] + 0.5
    for k, raw in enumerate(st["out"]):
        if u >= t_out + 0.4 * k:
            x = x0
            for text, col in _inline(raw):
                d.text((x, y), text, font=fm, fill=col)
                x += d.textlength(text, font=fm)
            y += lh
    # diagram
    fr = diagram(ch["scene"], t)
    lay = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8), "RGBA")
    img.alpha_composite(lay, (DX, DY))
    # what it means
    a = _fade(u, seg["type_s"] + 1.2, 0.6)
    d.rounded_rectangle([40, SAY_Y, W - 40, SAY_Y + 96], radius=18, fill=(20, 30, 56, 255), outline=acc + (255,), width=2)
    if a > 0:
        fs = 27
        while True:
            f = font(MED, fs)
            ls = wrap(d, st["say"], f, W - 120)
            if len(ls) <= 2 or fs <= 21:
                break
            fs -= 1
        lay2 = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay2)
        for k, ln in enumerate(ls[:3]):
            ld.text((64, SAY_Y + 10 + k * (fs + 10)), ln, font=f, fill=WHITE + (int(255 * a),))
        img.alpha_composite(lay2)
    # progress by chapter
    x = 40
    total_steps_t = sum(ch_total)
    for i in range(len(ch_total)):
        w = int((W - 80) * ch_total[i] / total_steps_t) - 6
        d.rounded_rectangle([x, 698, x + w, 706], radius=4, fill=(48, 58, 84, 255))
        if i < ci:
            fill_w = w
        elif i == ci:
            done = sum(s["t1"] - s["t0"] for s in segs if s["kind"] == "step" and s["ci"] == ci and s["si"] < si) + u
            fill_w = int(w * min(1.0, done / ch_total[ci]))
        else:
            fill_w = 0
        if fill_w > 0:
            d.rounded_rectangle([x, 698, x + fill_w, 706], radius=4, fill=acc + (255,))
        x += w + 6
