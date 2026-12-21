"""Narrated tech explainer Short (about one minute, 1080x1920) from a JSON spec in content/tech_shorts/.

Each scene is one narrated sentence group plus one animation (title, stack, bars, grid, cta). The voice is read first (edge-tts, one clip per scene,
loudness levelled), every scene then lasts as long as its clip, and karaoke captions highlight the word being spoken. The last scene is the Reddy Linux
subscribe reminder (mouse click on Subscribe, then the bell) with its click and ding sounds. No music bed: the voice carries the video.

    PYTHONPATH=src python -m mahanavi.video.tech_voice_short content/tech_shorts/container-vs-vm.json out.mp4 [--fake] [--still SECONDS out.jpg]

--fake uses silent stand-in clips (layout tests and offline previews: the voice needs the network, so the real voice is made in GitHub Actions).
Safe area: x 70..940 for everything, captions end above y 1650."""
from __future__ import annotations

import argparse
import asyncio
import json
import math
import subprocess
import functools
import http.server
import os
import socketserver
import tempfile
import threading
import time
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mahanavi.video import subscribe_cta as CTA

W, H, FPS = 1080, 1920, 30
SS = 2                                          # scene canvas is drawn at 2x and shrunk (smooth edges)
RX, RY, RW, RH = 60, 380, 880, 1040             # scene region
ROOT = Path(__file__).resolve().parents[3]
BOLD = str(ROOT / "ramana/assets/fonts/Poppins-Bold.ttf")
MED = str(ROOT / "ramana/assets/fonts/Poppins-Medium.ttf")
WHITE, SOFT, PANEL, INK = (255, 255, 255), (170, 184, 214), (16, 24, 44), (6, 10, 22)
GAP, TAIL = 0.28, 0.25
FALLBACK_VOICES = ('en-US-GuyNeural', 'en-US-AriaNeural', 'en-GB-RyanNeural', 'en-IN-PrabhatNeural')
RATE = 24000
_FONTS: dict = {}


def F(path: str, size: int) -> ImageFont.FreeTypeFont:
    return _FONTS.setdefault((path, size), ImageFont.truetype(path, size))


def ease(u: float) -> float:
    u = max(0.0, min(1.0, u))
    return 0.5 - 0.5 * math.cos(math.pi * u)


def back(u: float) -> float:
    """overshoot ease for pop-in"""
    u = max(0.0, min(1.0, u))
    c = 1.7
    return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2


# ---------------------------------------------------------------- voice
def _to_wav(src: Path, dst: Path) -> None:
    mid = dst.with_suffix(".trim.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-af", "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05",
                    "-ar", str(RATE), "-ac", "1", str(mid)], check=True, timeout=120)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mid), "-af", "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", str(RATE), "-ac", "1", "-sample_fmt", "s16", str(dst)],
                   check=True, timeout=120)
    mid.unlink(missing_ok=True)


def speak(text: str, voice: str, dst: Path, fake: bool) -> float:
    if fake:
        secs = max(2.0, len(text.split()) * 0.36)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", f"anullsrc=r={RATE}:cl=mono", "-t", f"{secs:.2f}", str(dst)], check=True)
        return secs
    raw = dst.with_suffix(".mp3")
    errors = []
    voices = [voice] + [v for v in FALLBACK_VOICES if v != voice]
    ok = False
    for v in voices:                                       # the service sometimes closes the connection for one voice or one moment: retry, then try another voice
        for attempt in range(3):
            try:
                import edge_tts

                async def go():
                    await edge_tts.Communicate(text, v, rate="+3%").save(str(raw))
                asyncio.run(go())
                if raw.exists() and raw.stat().st_size > 2000:
                    ok = True
                    break
            except Exception as exc:  # noqa: BLE001
                errors.append(f"{v}: {type(exc).__name__}")
                time.sleep(3 * (attempt + 1))
        if ok:
            break
    if not ok:
        if os.environ.get("MAHANAVI_SARVAM_API_KEY"):
            import base64

            from sarvamai import SarvamAI

            client = SarvamAI(api_subscription_key=os.environ["MAHANAVI_SARVAM_API_KEY"])
            r = client.text_to_speech.convert(text=text, target_language_code="en-IN", model="bulbul:v3", speaker="shubh", pace=1.0, output_audio_codec="wav")
            raw = dst.with_suffix(".sarvam.wav")
            raw.write_bytes(base64.b64decode(r.audios[0]))
        else:
            raise SystemExit("No voice available: " + "; ".join(errors[-4:]))
    _to_wav(raw, dst)
    with wave.open(str(dst)) as w:
        return w.getnframes() / w.getframerate()


# ---------------------------------------------------------------- scene canvas
class Cv:
    def __init__(self) -> None:
        self.im = Image.new("RGBA", (RW * SS, RH * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def q(self, x, y):
        return ((x - RX) * SS, (y - RY) * SS)

    def box(self, x, y, w, h, fill, outline=None, width=3, r=20, alpha=255):
        self.d.rounded_rectangle([self.q(x, y), self.q(x + w, y + h)], radius=r * SS, fill=fill + (alpha,), outline=(outline + (alpha,)) if outline else None, width=width * SS)

    def text(self, x, y, s, font, fill=WHITE, alpha=255, anchor="mm"):
        self.d.text(self.q(x, y), s, font=font, fill=fill + (alpha,), anchor=anchor)

    def done(self) -> Image.Image:
        return self.im.resize((RW, RH), Image.LANCZOS)


def F2(path: str, size: int) -> ImageFont.FreeTypeFont:
    return F(path, size * SS)


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c)


def scene_title(cv: Cv, u: float, sc: dict, acc) -> None:
    cx = RX + RW / 2
    for i, (key, col) in enumerate((("left", (255, 140, 90)), ("right", (70, 220, 150)))):
        k = back(u * 1.6 - i * 0.35)
        if k <= 0:
            continue
        w, h = 400, 640
        x = cx - 30 - w + i * (w + 60)
        y = RY + 150 + (1 - k) * 90
        cv.box(x, y, w, h, PANEL, col, 4, 26, int(255 * min(1, k)))
        if i == 0:                                           # heavy stack: 3 fat OS blocks
            for j in range(3):
                cv.box(x + 34, y + 60 + j * 170, w - 68, 140, shade(col, 0.5), col, 3, 14)
            cv.text(x + w / 2, y + h - 64, sc[key], F2(BOLD, 44), col)
        else:                                                # light: many thin blocks
            for j in range(3):
                for m in range(3):
                    cv.box(x + 34 + m * 110, y + 60 + j * 92, 96, 70, shade(col, 0.55), col, 3, 12)
            cv.text(x + w / 2, y + h - 64, sc[key], F2(BOLD, 44), col)
    p = back(u * 1.5 - 0.5)
    if p > 0:
        r = 54 * min(1.0, p) * (1 + 0.04 * math.sin(u * 8))
        cv.d.ellipse([cv.q(cx - r, RY + 470 - r), cv.q(cx + r, RY + 470 + r)], fill=acc + (255,))
        cv.text(cx, RY + 472, "VS", F2(BOLD, 54), INK)


def scene_stack(cv: Cv, u: float, sc: dict, acc) -> None:
    layers = sc["layers"]
    x0, wtot = RX + 20, RW - 40
    base_y = RY + RH - 70
    K = 1.55                                                     # layer heights are specified small; scale to fill the screen
    tag = sc.get("caption_tag", "")
    cv.text(RX + RW / 2, RY + 56, tag, F2(BOLD, 54), tuple(sc["color"]))
    y = base_y
    t_each = 0.85
    for i, L in enumerate(layers):
        k = back((u - 0.3 - i * t_each * 0.8) / t_each)
        LH, SH = int(L["h"] * K), int(L.get("sub_h", 0) * K)
        h = LH + (SH + 18 if "cells" in L else 0)
        y -= h + 16
        if k <= 0:
            continue
        drop = (1 - min(1.0, k)) * -120
        a = int(255 * min(1.0, k * 1.4))
        col = tuple(L["color"])
        hl = sc.get("highlight") == i
        pulse = 0.5 + 0.5 * math.sin(u * 7) if hl else 0.0
        if "cells" in L:
            n = L["cells"]
            gap = 22
            cw = (wtot - gap * (n - 1)) / n
            for c in range(n):
                cxx = x0 + c * (cw + gap)
                cv.box(cxx, y + drop + SH + 18, cw, LH, shade(col, 0.42), col, 3, 14, a)
                cv.text(cxx + cw / 2, y + drop + SH + 18 + LH / 2, L["label"], F2(BOLD, 36 if LH > 150 else 30), WHITE, a)
                cv.box(cxx + 14, y + drop, cw - 28, SH, col, None, 0, 14, a)
                cv.text(cxx + cw / 2, y + drop + SH / 2, L["sub"], F2(BOLD, 34), INK, a)
        else:
            cv.box(x0, y + drop, wtot, h, shade(col, 0.5 if not hl else 0.75 + 0.2 * pulse), col, 4 if not hl else 6, 16, a)
            cv.text(x0 + wtot / 2, y + drop + h / 2, L["label"], F2(BOLD, 42), WHITE, a)
    if sc.get("highlight") is not None and u > 2.2:
        k = ease((u - 2.2) / 0.6)
        cv.box(RX + 60, RY + 130, RW - 120, 110, (60, 16, 30), (235, 70, 90), 4, 28, int(255 * k))
        cv.text(RX + RW / 2, RY + 185, "VM = stronger isolation", F2(BOLD, 44), WHITE, int(255 * k))


def scene_bars(cv: Cv, u: float, sc: dict, acc) -> None:
    vm_c, ct_c = (255, 140, 90), (70, 220, 150)
    cv.text(RX + RW / 2, RY + 60, "VM" if sc["show"] == ["vm"] else "VM vs Container", F2(BOLD, 54), WHITE)
    y = RY + 160
    for i, r in enumerate(sc["rows"]):
        k = ease((u - 0.3 - i * 0.45) / 0.9)
        cv.text(RX + 20, y + 16, r["label"], F2(BOLD, 44), WHITE, anchor="lm")
        bw = RW - 40
        cv.box(RX + 20, y + 54, bw, 78, (24, 34, 60), None, 0, 20)
        cv.box(RX + 20, y + 54, max(30, bw * r["vm"] * k), 78, vm_c, None, 0, 20)
        cv.text(RX + 40, y + 93, r["vm_text"] if k > 0.15 else "", F2(BOLD, 38), INK, anchor="lm")
        if "ct" in sc["show"]:
            k2 = ease((u - 0.9 - i * 0.45) / 0.9)
            cv.box(RX + 20, y + 148, bw, 78, (24, 34, 60), None, 0, 20)
            cv.box(RX + 20, y + 148, max(30, bw * r["ct"] * k2), 78, ct_c, None, 0, 20)
            if k2 > 0.15:
                cv.text(RX + 20 + max(30, bw * r["ct"] * k2) + 16, y + 187, r["ct_text"], F2(BOLD, 38), ct_c, anchor="lm")
        y += 260 if "ct" in sc["show"] else 230
    cv.text(RX + RW / 2, RY + RH - 24, sc.get("note", ""), F2(MED, 26), SOFT)
    if "ct" in sc["show"]:
        cv.box(RX + 20, RY + RH - 80, 36, 22, vm_c, None, 0, 6)
        cv.text(RX + 70, RY + RH - 69, "Virtual machine", F2(MED, 26), SOFT, anchor="lm")
        cv.box(RX + 330, RY + RH - 80, 36, 22, ct_c, None, 0, 6)
        cv.text(RX + 380, RY + RH - 69, "Container", F2(MED, 26), SOFT, anchor="lm")


def scene_grid(cv: Cv, u: float, sc: dict, acc) -> None:
    pw, ph = 400, 700
    for i, key in enumerate(("left", "right")):
        s = sc[key]
        col = tuple(s["color"])
        x = RX + 20 + i * (pw + 40)
        y = RY + 150
        cv.text(x + pw / 2, RY + 70, s["label"], F2(BOLD, 42), col)
        cv.box(x, y, pw, ph, PANEL, col, 4, 24)
        n = s["n"]
        cols = 3 if n <= 3 else 5
        rows = math.ceil(n / cols)
        pad = 26
        cw = (pw - pad * (cols + 1)) / cols
        ch = cw * (1.6 if n <= 3 else 0.9)
        for j in range(n):
            k = back((u - 0.3 - j * (0.35 if n <= 3 else 0.06)) / 0.4)
            if k <= 0:
                continue
            r_, c_ = divmod(j, cols)
            bx = x + pad + c_ * (cw + pad)
            by = y + pad + r_ * (ch + pad)
            m = min(1.0, k)
            cv.box(bx + cw * (1 - m) / 2, by + ch * (1 - m) / 2, cw * m, ch * m, shade(col, 0.55), col, 3, 10)
    k = ease((u - 2.6) / 0.6)
    if k > 0:
        cv.box(RX + 120, RY + 900, RW - 240, 110, (14, 40, 70), acc, 4, 30, int(255 * k))
        cv.text(RX + RW / 2, RY + 955, "10x more per server", F2(BOLD, 48), WHITE, int(255 * k))


def scene_list(cv: Cv, u: float, sc: dict, acc) -> None:
    """two columns of check-marked points, one point at a time"""
    cv.text(RX + RW / 2, RY + 56, sc.get("heading", ""), F2(BOLD, 54), WHITE)
    for i, key in enumerate(("left", "right")):
        s_ = sc[key]
        col = tuple(s_["color"])
        y0 = RY + 150 + i * 440
        k = ease((u - i * 2.4) / 0.5)
        cv.box(RX + 20, y0, RW - 40, 400, PANEL, col, 4, 28, int(255 * k))
        cv.text(RX + 60, y0 + 56, s_["label"], F2(BOLD, 46), col, int(255 * k), anchor="lm")
        for j, pt in enumerate(s_["points"]):
            kk = back((u - i * 2.4 - 0.4 - j * 0.45) / 0.5)
            if kk <= 0:
                continue
            yy = y0 + 150 + j * 78
            m = min(1.0, kk)
            cv.d.ellipse([cv.q(RX + 60, yy - 22 * m), cv.q(RX + 60 + 44 * m, yy + 22 * m)], fill=col + (255,))
            cv.text(RX + 82, yy, "+", F2(BOLD, 36), INK, int(255 * m))
            cv.text(RX + 130, yy, pt, F2(BOLD, 40), WHITE, int(255 * m), anchor="lm")


SCENES = {"list": scene_list, "title": scene_title, "stack": scene_stack, "bars": scene_bars, "grid": scene_grid}


# ---------------------------------------------------------------- 3D layer (Three.js in headless Chrome, software GL: no GPU needed)
TOOLS = ROOT / "tools/tech3d"


class Three:
    """renders the 3D layer of one scene at one moment as an RGBA image of the scene region (RW x RH)"""

    def __init__(self, spec: dict) -> None:
        from playwright.sync_api import sync_playwright

        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(TOOLS))
        handler.log_message = lambda *a, **k: None  # type: ignore[method-assign]
        self.srv = socketserver.TCPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        self.pw = sync_playwright().start()
        kw = {"executable_path": os.environ["CHROME_BIN"]} if os.environ.get("CHROME_BIN") else {}
        self.browser = self.pw.chromium.launch(headless=True, args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--no-sandbox"], **kw)
        self.page = self.browser.new_page(viewport={"width": RW, "height": RH})
        self.page.goto(f"http://127.0.0.1:{self.srv.server_address[1]}/scene.html")
        self.page.wait_for_function("window.initScenes!==undefined", timeout=30000)
        self.page.evaluate("s=>window.initScenes(s)", spec)
        self.page.wait_for_function("window.ready===true", timeout=30000)

    def frame(self, i: int, u: float, dur: float = 5.0) -> Image.Image:
        import io

        self.page.evaluate("a=>window.setState(a[0],a[1],a[2])", [i, u, dur])
        return Image.open(io.BytesIO(self.page.screenshot(type="png", omit_background=True))).convert("RGBA")

    def close(self) -> None:
        self.browser.close()
        self.pw.stop()
        self.srv.shutdown()


def overlay(im: Image.Image, sc: dict, u: float, acc) -> None:
    """2D text on top of the 3D layer: scene tag, headings, legends, callouts"""
    d = ImageDraw.Draw(im)

    def mid(y, s, size, fill, a=255):
        d.text((440, y), s, font=F(BOLD, size), fill=tuple(fill) + (a,), anchor="mm", stroke_width=3, stroke_fill=INK + (a,))

    k = sc["kind"]
    if k == "stack":
        mid(56, sc.get("caption_tag", ""), 54, sc["color"])
        if sc.get("highlight") is not None and u > 2.2:
            a = int(255 * ease((u - 2.2) / 0.6))
            d.rounded_rectangle([60, 120, RW - 60, 230], radius=28, fill=(60, 16, 30, a), outline=(235, 70, 90, a), width=4)
            mid(175, "VM = stronger isolation", 44, WHITE, a)
    elif k == "bars":
        mid(56, "VM" if sc["show"] == ["vm"] else "VM vs Container", 54, WHITE)
        if "ct" in sc["show"]:
            d.rounded_rectangle([60, RH - 84, 96, RH - 62], radius=6, fill=(255, 140, 90, 255))
            d.text((110, RH - 73), "Virtual machine", font=F(MED, 28), fill=SOFT + (255,), anchor="lm")
            d.rounded_rectangle([400, RH - 84, 436, RH - 62], radius=6, fill=(70, 220, 150, 255))
            d.text((450, RH - 73), "Container", font=F(MED, 28), fill=SOFT + (255,), anchor="lm")
        d.text((440, RH - 30), sc.get("note", ""), font=F(MED, 26), fill=SOFT + (255,), anchor="mm")
    elif k == "grid":
        if u > 2.6:
            a = int(255 * ease((u - 2.6) / 0.6))
            d.rounded_rectangle([120, RH - 150, RW - 120, RH - 40], radius=30, fill=(14, 40, 70, a), outline=tuple(acc) + (a,), width=4)
            mid(RH - 95, "10x more per server", 48, WHITE, a)
    elif k == "list":
        mid(56, sc.get("heading", ""), 54, WHITE)


# ---------------------------------------------------------------- frame pieces
def background() -> np.ndarray:
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top, bot = np.array((12, 20, 42), np.float32), np.array((4, 7, 16), np.float32)
    bg = top * (1 - y) + bot * y
    bg = np.repeat(bg, W, axis=1)
    bg[::96, :, :] += 7
    bg[:, ::96, :] += 7
    return bg


def head_layer(spec: dict, acc) -> Image.Image:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([70, 130, 70 + 14, 330], radius=7, fill=acc + (255,))
    d.text((106, 126), spec["kicker"], font=F(BOLD, 34), fill=acc + (255,))
    words, lines, cur = spec["title"].split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=F(BOLD, 74)) <= 820 or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    for i, ln in enumerate(lines[:2]):
        d.text((106, 176 + i * 92), ln, font=F(BOLD, 74), fill=WHITE + (255,), stroke_width=2, stroke_fill=INK + (255,))
    d.text((940, 136), "Reddy Linux", font=F(MED, 28), fill=SOFT + (255,), anchor="ra")
    return im


def caption_layer(text: str, idx: int, acc) -> Image.Image:
    """caption with the idx-th word highlighted (current chunk of up to 7 words, 2 lines)"""
    words = text.split()
    start = (idx // 7) * 7
    chunk = words[start:start + 7]
    im = Image.new("RGBA", (W, 230), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = F(BOLD, 56)
    lines, cur = [], []
    for w in chunk:
        if d.textlength(" ".join(cur + [w]), font=f) <= 840 or not cur:
            cur.append(w)
        else:
            lines.append(cur)
            cur = [w]
    lines.append(cur)
    k = 0
    d.rounded_rectangle([40, 8, 960, 28 + 76 * len(lines) + 12], radius=30, fill=(4, 8, 18, 200))
    for li, ln in enumerate(lines):
        total = d.textlength(" ".join(ln), font=f)
        x = 500 - total / 2
        for w in ln:
            hit = start + k == idx
            d.text((x, 20 + li * 76), w, font=f, fill=(acc if hit else WHITE) + (255,), stroke_width=3, stroke_fill=INK + (255,))
            x += d.textlength(w + " ", font=f)
            k += 1
    return im


# ---------------------------------------------------------------- build
def plan(spec: dict, td: Path, fake: bool) -> list[dict]:
    t = 0.4
    out = []
    for i, sc in enumerate(spec["scenes"]):
        wav = td / f"s{i}.wav"
        dur = speak(sc["say"], spec.get("voice", "en-US-AndrewNeural"), wav, fake)
        length = max(dur + TAIL, sc.get("min_len", 0.0))
        out.append({**sc, "wav": wav, "dur": dur, "start": t, "len": length})
        t += length + GAP
    return out


def audio(scenes: list[dict], total: float, out: Path, td: Path, cta_start: float) -> Path:
    mix = np.zeros(int(total * RATE) + RATE, np.float32)
    for s in scenes:
        with wave.open(str(s["wav"])) as w:
            a = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
        i = int(s["start"] * RATE)
        mix[i:i + len(a)] += a
    snd = CTA.sounds(td / "cta.wav", total, [cta_start])
    with wave.open(str(snd)) as w:
        c = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    c = np.interp(np.arange(0, len(c) * RATE / CTA.SR) / (RATE / CTA.SR), np.arange(len(c)), c)
    n = min(len(c), len(mix))
    mix[:n] += c[:n]
    with wave.open(str(out), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(mix[:int(total * RATE)], -1, 1) * 32767).astype("<i2").tobytes())
    return out


def build(spec_path: Path, out: Path, fake: bool = False, still: tuple[float, Path] | None = None, flat: bool = False) -> Path:
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    acc = tuple(spec["accent"])
    with tempfile.TemporaryDirectory() as tds:
        td = Path(tds)
        scenes = plan(spec, td, fake)
        total = scenes[-1]["start"] + scenes[-1]["len"] + 0.6
        bg, head = background(), head_layer(spec, acc)
        three = Three(spec) if flat is False else None
        caps: dict = {}

        def frame(t: float) -> np.ndarray:
            fr = bg.copy()
            fr[int(t * 40) % H: int(t * 40) % H + 3] += 6                    # slow scanline
            fr = np.clip(fr, 0, 255)
            im = Image.fromarray(fr.astype(np.uint8)).convert("RGBA")
            im.alpha_composite(head)
            s = next((x for x in scenes if x["start"] <= t < x["start"] + x["len"] + GAP), scenes[-1] if t >= scenes[-1]["start"] else None)
            if s is None:
                return np.asarray(im.convert("RGB"))
            u = t - s["start"]
            if s["kind"] == "cta":
                if three is not None:
                    im.alpha_composite(three.frame(scenes.index(s), u, s["len"]), (RX, RY))
                tmp = Image.new("RGBA", (CTA.BW + 40, CTA.BH + 70), (0, 0, 0, 0))
                CTA.draw(tmp, 0, 0, u, hold=True)
                tmp = tmp.resize((int(tmp.width * 1.8), int(tmp.height * 1.8)), Image.LANCZOS)
                im.alpha_composite(tmp, (500 - tmp.width // 2 + 30, 700 + int(10 * math.sin(u * 2.0))))
                d = ImageDraw.Draw(im)
                d.text((500, 600), "One tech idea every day", font=F(BOLD, 60), fill=WHITE + (255,), anchor="mm")
            elif three is not None:
                lay = three.frame(scenes.index(s), u, s["len"])
                overlay(lay, s, u, acc)
                im.alpha_composite(lay, (RX, RY))
            else:
                cv = Cv()
                SCENES[s["kind"]](cv, u, s, acc)
                im.alpha_composite(cv.done(), (RX, RY))
            if u < s["dur"] + TAIL:
                n = len(s["say"].split())
                idx = min(n - 1, int(n * min(1.0, u / max(0.1, s["dur"]))))
                key = (id(s), idx)
                if key not in caps:
                    caps[key] = caption_layer(s["say"], idx, acc)
                im.alpha_composite(caps[key], (0, 1420))
            return np.asarray(im.convert("RGB"))

        if still:
            Image.fromarray(frame(still[0])).save(still[1], quality=92)
            if three:
                three.close()
            return still[1]
        wav = audio(scenes, total, td / "mix.wav", td, scenes[-1]["start"])
        out.parent.mkdir(parents=True, exist_ok=True)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a",
               "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(int(total * FPS)):
            p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close()
        if three:
            three.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg failed")
        print(f"{out}: {total:.1f} s, {len(scenes)} scenes")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--flat", action="store_true", help="2D drawing instead of the 3D scenes")
    ap.add_argument("--still", nargs=2, metavar=("SECONDS", "FILE"), default=None)
    a = ap.parse_args(argv)
    build(a.spec, a.out, a.fake, (float(a.still[0]), Path(a.still[1])) if a.still else None, a.flat)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
