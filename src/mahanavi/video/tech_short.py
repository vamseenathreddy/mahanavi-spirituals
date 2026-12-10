"""Render one tech card as a 1080x1920 Short: a terminal-style card (window bar, prompt, code panel, points, takeaway) with ALL text
visible from the first frame and completely static. Only the background scanline and the cursor move. Original synthesized music
(tech_music.py), not the channel music of the other channels. Safe area: x 70..940, y 190..1290."""
from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mahanavi.content import tech_bank
from mahanavi.video import tech_diagram, tech_music

W, H, FPS, SECONDS = 1080, 1920, 30, 14
X0, X1, Y0, Y1 = 70, 940, 235, 1470
ROOT = Path(__file__).resolve().parents[3]
BOLD = str(ROOT / "ramana/assets/fonts/Poppins-Bold.ttf")
MED = str(ROOT / "ramana/assets/fonts/Poppins-Medium.ttf")
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
ACCENT = {"Kubernetes": (80, 140, 255), "Docker": (60, 190, 255), "Terraform": (170, 120, 255), "Git": (255, 130, 80), "CI/CD": (90, 220, 150),
          "DevSecOps": (255, 90, 110), "Linux": (255, 210, 70), "Azure": (60, 160, 255), "AWS": (255, 170, 40), "GCP": (90, 200, 120),
          "LLM": (255, 110, 200), "Vertex AI": (110, 190, 255), "MLOps": (200, 140, 255), "Observability": (80, 230, 210), "DevOps": (120, 220, 120)}
CODE_BG, CODE_FG, WHITE, SOFT = (13, 17, 23), (170, 255, 190), (255, 255, 255), (196, 206, 224)


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, int(size))


def wrap(d: ImageDraw.ImageDraw, text: str, f, width: int) -> list[str]:
    out, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out + [cur]


def background(accent: tuple[int, int, int]) -> np.ndarray:
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top, bot = np.array([10, 16, 34], np.float32), np.array([4, 6, 14], np.float32)
    bg = np.broadcast_to(top * (1 - y) + bot * y, (H, W, 3)).copy()
    for g in range(0, W, 90):
        bg[:, g:g + 1] += 7
    for g in range(0, H, 90):
        bg[g:g + 1, :] += 7
    glow = np.exp(-(((np.arange(W)[None, :] - 900) / 520.0) ** 2 + ((np.arange(H)[:, None] - 250) / 420.0) ** 2))[..., None]
    bg += glow * np.array(accent, np.float32) * 0.22
    bg[::4] *= 0.93   # faint scanlines
    return np.clip(bg, 0, 255)


def chrome(img: np.ndarray, acc: tuple[int, int, int]) -> np.ndarray:
    """Terminal window bar at the top and HUD corner brackets, drawn once into the static background."""
    im = Image.fromarray(img.astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 150], fill=(8, 12, 24))
    d.line([0, 150, W, 150], fill=acc, width=3)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([40 + i * 46, 62, 66 + i * 46, 88], fill=c)
    f = font(MONO, 34)
    d.text((W // 2 - d.textlength("reddy@linux: ~", font=f) / 2 + 30, 58), "reddy@linux: ~", font=f, fill=(150, 165, 195))
    for (x, y, dx, dy) in ((40, 185, 1, 1), (W - 40, 185, -1, 1), (40, H - 210, 1, -1), (W - 40, H - 210, -1, -1)):
        d.line([x, y, x + 60 * dx, y], fill=acc, width=5)
        d.line([x, y, x, y + 40 * dy], fill=acc, width=5)
    return np.asarray(im, dtype=np.float32)


class Layer:
    def __init__(self, img: Image.Image, t_on: float, y: int):
        self.img, self.t_on, self.y = img, t_on, y   # RGBA strip full width; y = top in frame


def build(day) -> tuple[list[Layer], tuple[int, int, int]]:
    """day: index into tech_bank.CARDS, or a full card tuple (used for the daily news card)."""
    cat, hook, code, points, take = tech_bank.CARDS[day] if isinstance(day, int) else day
    acc = ACCENT.get(cat, (120, 200, 255))
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for k in [1.65 - 0.05 * i for i in range(0, 24)]:
        els = _elements(probe, cat, hook, code, points, take, acc, k)
        total = sum(e[0].height for e in els) + 36 * (len(els) - 1)
        if total <= Y1 - Y0:
            break
    gap = min(80, 36 + (Y1 - Y0 - total) // max(1, len(els) - 1))
    layers, y, t = [], Y0, 0.0
    for img, dt_ in els:
        layers.append(Layer(img, t, y))
        y += img.height + gap
        t += dt_
    return layers, acc


def _strip(h: int) -> Image.Image:
    return Image.new("RGBA", (W, h), (0, 0, 0, 0))


def _elements(d, cat, hook, code, points, take, acc, k):
    els = []
    # category chip + channel label
    f = font(BOLD, 40 * k)
    chip = _strip(int(70 * k))
    cd = ImageDraw.Draw(chip)
    tw = cd.textlength(cat.upper(), font=f)
    cd.rounded_rectangle([X0, 0, X0 + tw + 50, int(64 * k)], radius=8, fill=acc + (255,))
    cd.text((X0 + 25, int(8 * k)), cat.upper(), font=f, fill=(10, 14, 28, 255))
    fl = font(MED, 36 * k)
    cd.text((X1 - cd.textlength("Reddy Linux", font=fl), int(12 * k)), "Reddy Linux", font=fl, fill=SOFT + (255,))
    els.append((chip, 0.0))
    # hook
    fh = font(MONOB, 70 * k)
    pw = int(d.textlength("$ ", font=fh))
    lines = wrap(d, hook, fh, X1 - X0 - pw)
    lh = int(fh.size * 1.25)
    hk = _strip(lh * len(lines))
    hd = ImageDraw.Draw(hk)
    for i, ln in enumerate(lines):
        if i == 0:
            hd.text((X0, 0), "$", font=fh, fill=acc + (255,))
        hd.text((X0 + pw, i * lh), ln, font=fh, fill=WHITE + (255,))
    els.append((hk, 0.6))
    # code panel
    if code:
        size = 40 * k
        fc = font(MONO, size)
        while max(d.textlength(c, font=fc) for c in code) > X1 - X0 - 70 and size > 18:
            size -= 1
            fc = font(MONO, size)
        lhc = int(size * 1.5)
        ph = lhc * len(code) + 110
        pan = _strip(ph)
        pd = ImageDraw.Draw(pan)
        pd.rounded_rectangle([X0, 0, X1, ph - 20], radius=26, fill=CODE_BG + (255,), outline=acc + (255,), width=3)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            pd.ellipse([X0 + 28 + i * 38, 24, X0 + 52 + i * 38, 48], fill=c + (255,))
        for i, c in enumerate(code):
            pd.text((X0 + 36, 76 + i * lhc), c, font=fc, fill=CODE_FG + (255,))
        els.append((pan, 1.2))
    # points
    fp = font(MED, 50 * k)
    for n, p in enumerate(points):
        ls = wrap(d, p, fp, X1 - X0 - 130)
        lhp = int(fp.size * 1.3)
        h = max(lhp * len(ls) + 30, 100)
        row = _strip(h)
        rd = ImageDraw.Draw(row)
        rd.rounded_rectangle([X0, 10, X0 + 78, 88], radius=10, fill=acc + (255,))
        fn = font(BOLD, 46 * k)
        rd.text((X0 + 39 - rd.textlength(str(n + 1), font=fn) / 2, 18), str(n + 1), font=fn, fill=(10, 14, 28, 255))
        for i, ln in enumerate(ls):
            rd.text((X0 + 110, 8 + i * lhp), ln, font=fp, fill=WHITE + (255,))
        els.append((row, 2.2 if n == 0 else 1.8))
    # takeaway (optional: list-style cards have none)
    if not take:
        return els
    ft = font(MONOB, 46 * k)
    ls = wrap(d, "// " + take, ft, X1 - X0 - 70)
    lht = int(ft.size * 1.28)
    th = lht * len(ls) + 60
    tk = _strip(th)
    td = ImageDraw.Draw(tk)
    td.rounded_rectangle([X0, 0, X1, th - 10], radius=24, fill=acc + (60,), outline=acc + (255,), width=4)
    for i, ln in enumerate(ls):
        td.text((X0 + 35, 24 + i * lht), ln, font=ft, fill=(255, 235, 150, 255))
    els.append((tk, 1.8))
    return els


def compose(day) -> tuple[np.ndarray, tuple[int, int, int]]:
    """The whole card as one static frame: every text layer visible, nothing animated."""
    layers, acc = build(day)
    frame = chrome(background(acc), acc)
    for L in layers:
        a = np.asarray(L.img, dtype=np.float32)
        h = a.shape[0]
        reg = frame[L.y:L.y + h]
        m = a[..., 3:4] / 255.0
        reg[:] = reg * (1 - m) + a[..., :3] * m
    return frame, acc


DIAGRAMS_APPROVED = True    # owner approved the animated concept-diagram style on 2026-12-09; cards without a scene stay text cards


def has_diagram(day) -> bool:
    card = tech_bank.CARDS[day] if isinstance(day, int) else day
    return DIAGRAMS_APPROVED and card[1] in tech_diagram.SCENES


def _caption(text: str, n: int, acc) -> Image.Image:
    """One numbered caption strip (the diagram phase it belongs to)."""
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for size in (44, 40, 37, 34):                       # a long caption shrinks to stay within two lines
        f = font(MED, size)
        ls = wrap(probe, text, f, X1 - X0 - 120)
        if len(ls) <= 2:
            break
    lh = int(f.size * 1.28)
    im = _strip(lh * len(ls) + 20)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([X0, 6, X0 + 66, 72], radius=10, fill=acc + (255,))
    fn = font(BOLD, 42)
    d.text((X0 + 33 - d.textlength(str(n), font=fn) / 2, 12), str(n), font=fn, fill=(10, 14, 28, 255))
    for i, ln in enumerate(ls):
        d.text((X0 + 92, 8 + i * lh), ln, font=f, fill=WHITE + (255,))
    return im


def compose_diagram(day):
    """Static layer of a diagram card: window bar, chip, hook (at most 2 lines), takeaway, plus the 3 phase captions."""
    cat, hook, code, points, take = tech_bank.CARDS[day] if isinstance(day, int) else day
    acc = ACCENT.get(cat, (120, 200, 255))
    probe = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    for k in (0.95, 0.88, 0.8, 0.72, 0.65):
        chip, hk = (e[0] for e in _elements(probe, cat, hook, [], [], "", acc, k))
        if hk.height <= 2 * int(70 * k * 1.25) + 4:
            break
    frame = chrome(background(acc), acc)

    def put(img, y):
        a = np.asarray(img, dtype=np.float32)
        reg = frame[y:y + a.shape[0]]
        m = a[..., 3:4] / 255.0
        reg[:] = reg * (1 - m) + a[..., :3] * m

    put(chip, Y0)
    put(hk, Y0 + chip.height + 16)
    if take:
        ft = font(MONOB, 32)
        ls = wrap(probe, "// " + take, ft, X1 - X0 - 60)
        lht, th = int(ft.size * 1.3), int(32 * 1.3) * len(ls) + 40
        tk = _strip(th)
        td = ImageDraw.Draw(tk)
        td.rounded_rectangle([X0, 0, X1, th - 6], radius=20, fill=acc + (60,), outline=acc + (255,), width=3)
        for i, ln in enumerate(ls):
            td.text((X0 + 28, 18 + i * lht), ln, font=ft, fill=(255, 235, 150, 255))
        put(tk, 1395)
    sub = _strip(70)                                             # on-screen subscribe ask, above the Shorts button area
    sd = ImageDraw.Draw(sub)
    fs = font(MONOB, 30)
    msg = "Subscribe for a daily DevOps tip"
    sw = int(sd.textlength(msg, font=fs)) + 90
    sx = (W - sw) // 2
    sd.rounded_rectangle([sx, 6, sx + sw, 62], radius=28, fill=(255, 0, 0, 235))
    sd.polygon([(sx + 26, 22), (sx + 26, 48), (sx + 48, 35)], fill=(255, 255, 255, 255))
    sd.text((sx + 62, 14), msg, font=fs, fill=(255, 255, 255, 255))
    put(sub, 1560)
    caps = [_caption(p, i + 1, acc) for i, p in enumerate(points[:tech_diagram.PHASES])]
    return frame, acc, caps


def render_diagram(day, out: Path, music: Path | None = None, still: Path | None = None, still_t: float = 2.0) -> Path:
    base, acc, caps = compose_diagram(day)
    hook = (tech_bank.CARDS[day] if isinstance(day, int) else day)[1]
    scene = tech_diagram.SCENES[hook]
    loop = tech_diagram.PHASES * tech_diagram.PHASE_S
    RX, RY, RW, RH = tech_diagram.RX, tech_diagram.RY, tech_diagram.RW, tech_diagram.RH

    PS = tech_diagram.PHASE_S
    XF = 0.45                                                    # cross-fade at every phase boundary, including the wrap, so the loop has no visible seam

    def region(t: float) -> np.ndarray:
        cv = tech_diagram.Cv()
        scene(cv, t)
        return np.asarray(cv.im.resize((RW, RH), Image.LANCZOS), dtype=np.float32)

    def put(reg, im, w=1.0):
        m = im[..., 3:4] / 255.0 * w
        reg[:] = reg * (1 - m) + im[..., :3] * m

    def frame_at(t: float) -> np.ndarray:
        t = t % loop
        ph = int(t // PS)
        u = t - ph * PS
        fr = base.copy()
        reg = fr[RY:RY + RH, RX:RX + RW]
        im = region(t)
        if u < XF:                                               # blend from the end of the previous phase (phase 3 -> phase 1 at the wrap)
            k = u / XF
            old_im = region((ph * PS - 0.02) % loop)
            im = old_im * (1 - k) + im * k
        put(reg, im)
        for p_, w_ in ((ph, min(1.0, u / XF)), ((ph - 1) % tech_diagram.PHASES, max(0.0, 1 - u / XF))):
            if w_ > 0:
                cap = np.asarray(caps[p_], dtype=np.float32)
                y = 1235
                put(fr[y:y + cap.shape[0]], cap, w_)
        for i in range(tech_diagram.PHASES):                     # phase dots
            x0 = X0 + i * 70
            col = np.array(acc if i == ph else (60, 70, 96), np.float32)
            fr[1362:1372, x0:x0 + (56 if i == ph else 28)] = col
        return fr

    if still:
        Image.fromarray(np.clip(frame_at(still_t), 0, 255).astype(np.uint8)).save(still)
        return still
    secs = int(loop)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wav = music or tech_music.make(Path(td) / "tech.wav", secs, seamless=True)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(wav), "-filter_complex", "[1:a]volume=0.3[a]", "-map", "0:v", "-map", "[a]",
               "-t", str(secs), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
               "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for f in range(secs * FPS):
            p.stdin.write(np.clip(frame_at(f / FPS), 0, 255).astype(np.uint8).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg failed")
    return out


def render(day, out: Path, music: Path | None = None, still: Path | None = None) -> Path:
    if has_diagram(day):
        return render_diagram(day, out, music, still)
    base, acc = compose(day)
    if still:
        Image.fromarray(np.clip(base, 0, 255).astype(np.uint8)).save(still)
        return still
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        wav = music or tech_music.make(Path(td) / "tech.wav", SECONDS + 1)
        cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
               "-i", str(wav), "-filter_complex", "[1:a]volume=0.8,afade=t=in:st=0:d=0.3[a]", "-map", "0:v", "-map", "[a]",
               "-t", str(SECONDS), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k",
               "-movflags", "+faststart", str(out)]
        p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        acc_a = np.array(acc, np.float32)
        for f in range(SECONDS * FPS):
            t = f / FPS
            frame = base.copy()
            sy = int((t / 4.0 % 1.0) * (H - 150)) + 150          # slow scanline sweep over the background only
            frame[sy:sy + 6] = frame[sy:sy + 6] * 0.85 + acc_a * 0.15
            if int(t * 2) % 2 == 0:                               # blinking cursor in the window bar
                frame[60:92, W - 90:W - 70] = (150, 165, 195)
            p.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit("ffmpeg failed")
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--day", type=int, default=0)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.day, a.out, still=a.still))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
