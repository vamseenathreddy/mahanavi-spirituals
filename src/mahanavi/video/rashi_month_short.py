"""Monthly Rashi Phalalu Shorts (Telugu): ONE static card per video over a starry night sky, soft channel music. Nothing moves.

    python -m mahanavi.video.rashi_month_short --kind rashi --index 0 --year 2026 --month 12 --start-day 7 --out out/r.mp4 [--still out/r.png]
    kinds: rashi (one rashi, 0 = Mesha), lucky5, careful3, rahu
"""
from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from mahanavi.config import PROJECT_ROOT, get_settings
from mahanavi.content import rashi_monthly as rm
from mahanavi.images.fonts import FontManager
from mahanavi.video.lakshmi_name_short import FPS, GOLD, H, W, WHITE, _wrap

SECONDS = 12.0
EMOJI = Path("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
X0, X1, TOP, LIMIT = 100, 620, 150, 1000
SKY = [(8, 10, 40), (40, 18, 72)]
STAR_GOLD = (255, 200, 60)
ZOD = ["♈", "♉", "♊", "♋", "♌", "♍", "♎", "♏", "♐", "♑", "♒", "♓"]
DISCLAIMER = "సాధారణ ఫలితాలు మాత్రమే, వ్యక్తిగత జాతకం కాదు"
_fm = None


_NOTO = {}


def tf(size: int, weight: str = "Bold"):
    """Noto Sans Telugu (the channel's Ponnala font splits conjuncts such as మార్పులు into 'మార్పు లు')."""
    if (size, weight) not in _NOTO:
        f = ImageFont.truetype(str(PROJECT_ROOT / "assets" / "fonts" / "NotoSansTelugu-Variable.ttf"), size)
        try:
            f.set_variation_by_name(weight)
        except Exception:  # noqa: BLE001
            pass
        _NOTO[(size, weight)] = f
    return _NOTO[(size, weight)]


def emoji(ch: str, h: int) -> Image.Image | None:
    if not EMOJI.exists():
        return None
    im = Image.new("RGBA", (200, 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch + "️", font=ImageFont.truetype(str(EMOJI), 109), embedded_color=True)
    bb = im.getbbox()
    if not bb:
        return None
    im = im.crop(bb)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def sky() -> Image.Image:
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    a, b = np.array(SKY[0], np.float32), np.array(SKY[1], np.float32)
    g = np.broadcast_to(a * (1 - y) + b * y, (H, W, 3)).copy()
    rng = np.random.default_rng(11)
    for _ in range(170):
        x, yy, r = int(rng.integers(0, W)), int(rng.integers(0, H)), float(rng.choice([1, 1, 1.5, 2]))
        yo, xo = np.ogrid[:H, :W]
        m = np.exp(-(((xo - x) ** 2 + (yo - yy) ** 2) / (2 * r * r)))[..., None]
        g = np.minimum(g + m * float(rng.integers(90, 200)), 255)
    return Image.fromarray(g.astype(np.uint8))


def _chip(d, x, y, text, font, fill=STAR_GOLD, ink=(20, 10, 40)):
    w = d.textlength(text, font=font)
    d.rounded_rectangle([x, y, x + w + 36, y + font.size + 22], radius=22, fill=fill)
    d.text((x + 18, y + 8), text, font=font, fill=ink)
    return y + font.size + 22


def _rashi_at(c: dict, month_te: str, year: int, k: float) -> tuple[Image.Image, int]:
    img = sky()
    d = ImageDraw.Draw(img, "RGBA")
    y = _chip(d, X0, TOP, f"{month_te} {year}", tf(int(30 * k))) + 14
    z = emoji(ZOD[c["index"]], int(84 * k))
    if z:
        img.paste(z, (X0, y), z)
    tx = X0 + (z.width if z else 0) + 18
    d.text((tx, y - 2), f"{c['name']} రాశి", font=tf(int(58 * k), "Black"), fill=GOLD)
    d.text((tx, y + int(70 * k)), "నెలవారీ ఫలాలు", font=tf(int(26 * k), "Medium"), fill=(200, 200, 230))
    y += int(100 * k)
    d.text((X0, y), "★" * c["stars"] + "☆" * (5 - c["stars"]), font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", int(40 * k)), fill=STAR_GOLD)
    y += int(58 * k)
    fl, ft = tf(int(34 * k), "Bold"), tf(int(28 * k), "Black")
    for lab, ico, line in c["rows"]:
        e = emoji(ico, int(36 * k))
        if e:
            img.paste(e, (X0, y + 4), e)
        d.text((X0 + 52, y), lab, font=ft, fill=STAR_GOLD)
        ls = _wrap(d, line, fl, X1 - X0 - 52)
        for i, ln in enumerate(ls):
            d.text((X0 + 52, y + int(38 * k) + i * int(42 * k)), ln, font=fl, fill=WHITE)
        y += int(38 * k) + int(42 * k) * len(ls) + int(16 * k)
    d.line([X0, y, X1, y], fill=(120, 110, 170), width=2)
    y += 12
    fr = tf(int(24 * k), "Medium")
    rl = _wrap(d, c["reason"], fr, X1 - X0)
    for i, ln in enumerate(rl):
        d.text((X0, y + i * int(32 * k)), ln, font=fr, fill=(190, 190, 225))
    y += int(32 * k) * len(rl) + 12
    bh = int(92 * k)
    d.rounded_rectangle([X0, y, X1, y + bh], radius=20, fill=(255, 200, 60, 45), outline=STAR_GOLD, width=3)
    d.text((X0 + 18, y + 8), f"పరిహారం: {c['mantra']}", font=tf(int(29 * k), "Black"), fill=(255, 235, 150))
    d.text((X0 + 18, y + int(50 * k)), "108 సార్లు, శనివారం/గురువారం ఉత్తమం", font=tf(int(23 * k), "Medium"), fill=WHITE)
    y += bh + 12
    d.text((X0, y), DISCLAIMER, font=tf(int(21 * k), "Medium"), fill=(160, 160, 200))
    return img, y + int(30 * k)


def card_rashi(c: dict, month_te: str, year: int) -> Image.Image:
    for k in (1.0, 0.95, 0.9, 0.85, 0.8, 0.75):
        img, bottom = _rashi_at(c, month_te, year, k)
        if bottom <= LIMIT:
            return img
    return img


def card_list(title: str, sub: str, rows: list[tuple[str, str]], month_te: str, year: int, foot: str) -> Image.Image:
    img = sky()
    d = ImageDraw.Draw(img)
    y = _chip(d, X0, TOP, f"{month_te} {year}", tf(30)) + 22
    for i, ln in enumerate(_wrap(d, title, tf(54, "Black"), X1 - X0)):
        d.text((X0, y + i * 70), ln, font=tf(54, "Black"), fill=GOLD)
        y += 0
    y += 70 * len(_wrap(d, title, tf(54, "Black"), X1 - X0)) + 6
    d.text((X0, y), sub, font=tf(28, "Medium"), fill=(200, 200, 230))
    y += 60
    gap = min(110, (LIMIT - 120 - y) // max(len(rows), 1))
    for n, (name, why) in enumerate(rows, 1):
        d.rounded_rectangle([X0, y, X0 + 62, y + 62], radius=14, fill=STAR_GOLD)
        d.text((X0 + 31 - d.textlength(str(n), font=tf(34, "Black")) / 2, y + 7), str(n), font=tf(34, "Black"), fill=(20, 10, 40))
        d.text((X0 + 84, y - 4), name, font=tf(40, "Black"), fill=WHITE)
        d.text((X0 + 84, y + 44), why, font=tf(25, "Medium"), fill=(190, 190, 225))
        y += gap
    d.text((X0, min(y + 10, LIMIT - 70)), foot, font=tf(26, "Bold"), fill=(255, 235, 150))
    d.text((X0, min(y + 56, LIMIT - 30)), DISCLAIMER, font=tf(22, "Medium"), fill=(160, 160, 200))
    return img


def card_detail(title: str, rows: list[dict], month_te: str, year: int, foot: str, good: bool) -> Image.Image:
    """Summary card with, for every rashi: the planet and house behind it, what to do, what to avoid."""
    img = sky()
    d = ImageDraw.Draw(img)
    y = _chip(d, X0, TOP - 40, f"{month_te} {year}", tf(30)) + 18
    tl = _wrap(d, title, tf(50, "Black"), X1 - X0)
    for i, ln in enumerate(tl):
        d.text((X0, y + i * 64), ln, font=tf(50, "Black"), fill=GOLD)
    y += 64 * len(tl) + 14
    room = LIMIT - 70 - y
    accent = (255, 200, 60) if good else (255, 130, 110)
    for size in (26, 25, 24, 23, 22, 21, 20):
        f, fb = tf(size, "Medium"), tf(size + 14, "Black")
        wd = X1 - X0 - 22
        blocks = []
        for c in rows:
            lines = [("w", ln) for part in c["why"].split(" | ") for ln in _wrap(d, part, f, wd)]
            lines += [("d", ln) for ln in _wrap(d, "• " + c["do"], f, wd)]
            lines += [("a", ln) for ln in _wrap(d, "• " + c["avoid"], f, wd)]
            blocks.append(lines)
        lh = size + 9
        tot = sum((size + 22) + lh * len(b) + 16 for b in blocks)
        if tot <= room:
            break
    for c, lines in zip(rows, blocks):
        bh = (size + 22) + lh * len(lines)
        d.rounded_rectangle([X0, y + 4, X0 + 6, y + bh], radius=3, fill=accent)
        d.text((X0 + 22, y - 6), c["name"], font=fb, fill=WHITE)
        yy = y + size + 22
        for kind, ln in lines:
            col = {"w": (200, 200, 235), "d": (150, 235, 170), "a": (255, 165, 150)}[kind]
            d.text((X0 + 22, yy), ln, font=f, fill=col)
            yy += lh
        y += bh + 16
    d.text((X0, LIMIT - 62), foot, font=tf(24, "Bold"), fill=(255, 235, 150))
    d.text((X0, LIMIT - 26), DISCLAIMER, font=tf(20, "Medium"), fill=(160, 160, 200))
    return img


PER_PAGE = 2   # rashis per summary card, so the reasons stay readable


def pages(kind: str, data: dict) -> int:
    n = len(data["best5"] if kind == "lucky5" else data["worst3"] if kind == "careful3" else [0])
    return max(1, -(-n // PER_PAGE)) if kind in ("lucky5", "careful3") else 1


def short_reason(c: dict) -> str:
    return c["reason"].split(", ")[1] if ", " in c["reason"] else c["reason"]


def make_card(kind: str, data: dict, index: int = 0) -> Image.Image:
    m, y = data["month_te"], data["year"]
    if kind == "rashi":
        return card_rashi(data["cards"][index], m, y)
    if kind == "lucky5":
        allrows = [data["cards"][r] for r in data["best5"]]
        if not allrows:
            raise ValueError("no favourable rashi this month")
        rows = allrows[index * PER_PAGE:(index + 1) * PER_PAGE]
        title = f"ఈ {len(allrows)} రాశుల వారికి అదృష్టం పట్టబోతోంది" if len(allrows) > 1 else f"{rows[0]['name']} రాశి వారికి అదృష్టం పట్టబోతోంది"
        title += f" ({index + 1}/{pages(kind, data)})" if pages(kind, data) > 1 else ""
        return card_detail(title, rows, m, y, "శుభ సమయాన్ని సద్వినియోగం చేసుకోండి", True)
    if kind == "careful3":
        allrows = [data["cards"][r] for r in data["worst3"]]
        if not allrows:
            raise ValueError("no rashi needs a warning this month")
        rows = allrows[index * PER_PAGE:(index + 1) * PER_PAGE]
        title = f"ఈ {len(allrows)} రాశుల వారు జాగ్రత్తగా ఉండాలి" if len(allrows) > 1 else f"{rows[0]['name']} రాశి వారు జాగ్రత్తగా ఉండాలి"
        title += f" ({index + 1}/{pages(kind, data)})" if pages(kind, data) > 1 else ""
        return card_detail(title, rows, m, y, "పరిహారం: శనివారం శని, గురువారం గురు మంత్రం", False)
    if kind == "rahu":
        good = ", ".join(rm.RASHIS[r][0] for r in data["rahu_good"])
        bad = ", ".join(rm.RASHIS[r][0] for r in data["rahu_bad"])
        return card_list("రాహు కేతు సంచారం: మకరం, కర్కాటకం", "రాహువు మకరంలోకి, కేతువు కర్కాటకంలోకి", [("లాభం ఉండే రాశులు", good), ("జాగ్రత్త అవసరమైన రాశులు", bad)], m, y, "పరిహారం: ఓం రాహవే నమః, ఓం కేతవే నమః")
    raise ValueError(kind)


def render(kind: str, data: dict, index: int, out: Path, still: Path | None = None, music: Path | None = None) -> Path:
    img = make_card(kind, data, index)
    if still:
        img.save(still)
        return still
    frame = np.asarray(img.convert("RGB"), dtype=np.uint8)
    music = music or get_settings().alert_short_music_path
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(music), "-filter_complex", "[1:a]afade=t=in:st=0:d=1[a]", "-map", "0:v", "-map", "[a]", "-t", str(SECONDS),
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    b = frame.tobytes()
    for _ in range(int(SECONDS * FPS)):
        p.stdin.write(b)
    p.stdin.close()
    if p.wait() != 0:
        raise SystemExit("ffmpeg failed")
    return out


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--kind", default="rashi")
    ap.add_argument("--index", type=int, default=0)
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--month", type=int, required=True)
    ap.add_argument("--start-day", type=int, default=1)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--still", type=Path, default=None)
    a = ap.parse_args(argv)
    print(render(a.kind, rm.build(a.year, a.month, a.start_day), a.index, a.out, a.still))


if __name__ == "__main__":
    main()
