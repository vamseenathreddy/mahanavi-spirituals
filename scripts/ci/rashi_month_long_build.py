"""Monthly Rashi Phalalu LONG video: Telugu text only, scrolling slowly upward over a night sky with soft music (no voice), 1280x720.

Order (suspense): intro hook, this month's grahas, the rashis with a middling month, the rashis that must be careful, then the
lucky rashis as the finale, then a recap. The lucky and careful lists are only named at the end. Also writes thumbnail,
description with chapter timestamps, and the on-screen text for proofreading.
    python scripts/ci/rashi_month_long_build.py --year 2026 --month 12 --start-day 7 [--speed 44]   -> build/rashi_long/<YYYY-MM>/
Nothing is uploaded.
"""
from __future__ import annotations

import argparse
import calendar
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))
from channels.jesus_long import audio as A  # noqa: E402
from mahanavi.content import rashi_monthly as rm  # noqa: E402
from mahanavi.video import rashi_month_short as rms  # noqa: E402

W, H = 1280, 720
VOICES = ("te-IN-ShrutiNeural", "te-IN-MohanNeural")
GOLD, STAR, WHITE = (255, 214, 120), (255, 200, 60), (255, 255, 255)
GREEN, RED, DIM = (150, 235, 170), (255, 150, 135), (190, 190, 225)
ORD = ["", "మొదటి", "రెండవ", "మూడవ", "నాలుగవ", "ఐదవ", "ఆరవ", "ఏడవ", "ఎనిమిదవ", "తొమ్మిదవ", "పదవ", "పదకొండవ", "పన్నెండవ"]
YEAR_WORDS = {2026: "రెండు వేల ఇరవై ఆరు", 2027: "రెండు వేల ఇరవై ఏడు", 2028: "రెండు వేల ఇరవై ఎనిమిది"}
TEASE = ["ఈ నెల అదృష్టం ఎవరికో ఇప్పుడే చెప్పను. చివరి వరకు వీడియో ఆపకండి.",
         "అసలైన అదృష్ట రాశులు ఇంకా రాలేదు. కొంచెం ఓపిక పట్టండి, చివర్లో చెబుతాను.",
         "మీ రాశి ఇంకా రాకపోతే నిరాశపడకండి. అసలు విషయం చివరలో ఉంది.",
         "ఇప్పటివరకు చెప్పినవి ఒక ఎత్తు. అదృష్టం పట్టే రాశులు చివర్లో, చూస్తూ ఉండండి."]


def tf(size, w="Bold"):
    return rms.tf(size, w)


def ctext(d, cx, y, text, font, fill, **kw):
    d.text((cx - d.textlength(text, font=font) / 2, y), text, font=font, fill=fill, **kw)


def wrap(d, text, f, maxw):
    return rms._wrap(d, text, f, maxw)


# ---------- script ----------
def _plain(eff: str) -> str:
    """'ఆటంకాలు ఎదురవుతాయి (అష్టమ శని)' -> 'అష్టమ శని ప్రభావంతో ఆటంకాలు ఎదురవుతాయి' for the voice."""
    m = re.match(r"^(.*?)\s*\((.*?)\)$", eff)
    return f"{m.group(2)} ప్రభావంతో {m.group(1)}" if m else eff


def planets_line(signs: dict, r: int, voice: bool) -> list[str]:
    out = []
    for k in ("sat", "jup", "rahu"):
        h = rm.house(signs, k, r)
        eff = rm.EFFECT[k][h][0]
        if voice:
            out.append(f"{rm.NAME_TE[k]} మీ రాశి నుంచి {ORD[h]} ఇంట ఉండటం వల్ల {_plain(eff)}")
        else:
            out.append(f"{rm.NAME_TE[k]} {h}వ ఇంట: {eff}")
    return out


def rashi_chunks(c: dict, data: dict, lucky: bool = False) -> list[dict]:
    r = c["index"]
    signs = data["signs"]
    adv = rm.advice(signs, r, c["level"])
    heads = {"career": "ఉద్యోగం విషయానికి వస్తే", "money": "డబ్బు విషయంలో", "health": "ఆరోగ్యం గురించి చెప్పాలంటే", "family": "ఇంట్లో విషయానికొస్తే"}
    keys = [a for a, _l, _i in rm.AREAS]
    pl_v = planets_line(signs, r, True)
    pl_s = planets_line(signs, r, False)
    pick = [p for p in ("sat", "jup", "rahu")]
    # the two planets that matter most for this rashi (same choice as the cards)
    why = adv["why"].split(" | ")
    names = [w.split(" ")[0] for w in why]
    sel = [i for i, k in enumerate(pick) if rm.NAME_TE[k] in names][:2] or [0, 1]
    opener = f"{c['name']}! ఈ నెల మీదే. " if lucky else ""
    if adv.get("balanced"):
        sel = [i for i, k in enumerate(pick) if rm.NAME_TE[k] == names[0]][:1] + [i for i, k in enumerate(pick) if rm.NAME_TE[k] == names[1]][:1]
        body = f"ఒకవైపు {pl_v[sel[0]]}. మరోవైపు {pl_v[sel[1]]}."
    else:
        body = ". ".join(pl_v[i] for i in sel) + "."
    chunks = [{"voice": f"{opener}{c['name']} రాశి వారికి {data['month_te']} నెల ఎలా ఉంటుందో చూద్దాం. " + body,
               "show": [("why", pl_s[i]) for i in sel]}]
    for key, (lab, line) in zip(keys, [(lab, row[2]) for lab, _ico, row in [(a[1], a[2], b) for a, b in zip(rm.AREAS, c["rows"])]]):
        chunks.append({"voice": f"{heads[key]}, {line}.", "show": [("area", f"{lab}|{line}")]})
    chunks.append({"voice": f"ఈ నెల మీరు చేయాల్సింది ఏమిటంటే, {adv['do']}. అలాగే, {adv['avoid']}.", "show": [("do", adv["do"]), ("avoid", adv["avoid"])]})
    return chunks


def sign_loc(i: int) -> str:
    return rm.RASHIS[i % 12][0] + "లో"


def build_script(data: dict) -> list[dict]:
    """[{kind, title, rashi, lucky, chunks:[{voice, show}]}]"""
    m, y = data["month_te"], data["year"]
    cards = data["cards"]
    lucky, careful = data["best5"], data["worst3"]
    mixed = [r for r in range(12) if r not in lucky and r not in careful]
    s = data["signs"]
    nl, nc = len(lucky), len(careful)
    secs = [{"kind": "intro", "title": "పరిచయం", "chunks": [
        {"voice": f"నమస్కారం. {m} నెల రాశి ఫలాలు ఇవి. ఈ నెల కొన్ని రాశుల వారికి నిజంగా అదృష్టం తలుపు తడుతోంది. ఇంకొన్ని రాశుల వారు మాత్రం కొంచెం జాగ్రత్తగా ఉండాలి. ఏ రాశులో ఇప్పుడే చెప్పను. చివరి వరకు చూడండి, చివర్లో అసలు విషయం చెబుతాను.",
         "show": [("big", f"{m} {y}"), ("sub", "రాశి ఫలాలు"), ("hint", "అదృష్టం ఎవరికి? చివరి వరకు చూడండి")]}]},
        {"kind": "grahas", "title": "ఈ నెల గ్రహాల స్థితి", "chunks": [
            {"voice": f"ముందుగా ఈ నెల గ్రహాలు ఎక్కడ ఉన్నాయో చూద్దాం. శని {sign_loc(s['sat'])}, గురుడు {sign_loc(s['jup'])} ఉన్నారు. రాహువు {sign_loc(s['rahu'])}, కేతువు {sign_loc((s['rahu'] + 6) % 12)} సంచరిస్తున్నారు.",
             "show": [("big", "గ్రహ సంచారం"), ("line", f"శని: {rm.RASHIS[s['sat']][0]}"), ("line", f"గురుడు: {rm.RASHIS[s['jup']][0]}"), ("line", f"రాహువు: {rm.RASHIS[s['rahu']][0]}"), ("line", f"కేతువు: {rm.RASHIS[(s['rahu'] + 6) % 12][0]}")]},
            {"voice": "ఈ గ్రహాలు మీ రాశి నుంచి ఏ ఇంట ఉన్నాయో చూసి, ఒక్కో రాశికి ఫలితం చెబుతున్నాను. ఇవి సాధారణ ఫలితాలు మాత్రమే, మీ వ్యక్తిగత జాతకం కాదని గుర్తుంచుకోండి.",
             "show": [("big", "మీ రాశి నుంచి గ్రహాలు"), ("hint", "సాధారణ ఫలితాలు మాత్రమే, వ్యక్తిగత జాతకం కాదు")]}]}]
    t = 0
    for r in mixed:
        secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": False, "chunks": rashi_chunks(cards[r], data)})
        t += 1
        if t % 2 == 0 and t < len(mixed) + len(careful):
            secs.append({"kind": "tease", "title": "చివరి వరకు చూడండి", "chunks": [{"voice": TEASE[(t // 2 - 1) % len(TEASE)], "show": [("big", "అదృష్టం ఎవరికి?"), ("hint", "చివరి వరకు చూడండి")]}]})
    if careful:
        secs.append({"kind": "tease", "title": "జాగ్రత్త రాశులు", "chunks": [{"voice": f"ఇప్పుడు కొంచెం జాగ్రత్తగా ఉండాల్సిన రాశుల గురించి చెబుతాను. భయపడకండి, ఏం చేయాలో కూడా చెబుతాను.", "show": [("big", "జాగ్రత్త అవసరం"), ("hint", "ఏం చేయాలో కూడా చెబుతాను")]}]})
    for r in careful:
        secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": False, "chunks": rashi_chunks(cards[r], data)})
    if lucky:
        secs.append({"kind": "tease", "title": "అదృష్ట రాశులు", "chunks": [{"voice": f"ఇప్పుడు మీరు ఎదురు చూస్తున్న క్షణం వచ్చింది. {m} నెలలో అదృష్టం పట్టే రాశులు.",
                                                                   "show": [("big", "అదృష్టం పట్టే రాశులు"), ("hint", f"{m} {y}")]}]})
        for r in lucky:
            secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": True, "chunks": rashi_chunks(cards[r], data, True)})
    ln = " మరియు ".join(cards[r]["name"] for r in lucky)
    cn = ", ".join(cards[r]["name"] for r in careful)
    recap = f"మొత్తంగా చెప్పాలంటే, {m} నెలలో అదృష్టం పట్టే రాశులు {ln}. " if lucky else ""
    recap += f"జాగ్రత్తగా ఉండాల్సిన రాశులు {cn}. " if careful else ""
    recap += "మిగిలిన రాశుల వారు ఓపికతో, క్రమంగా ముందుకు సాగండి."
    secs.append({"kind": "recap", "title": "సారాంశం", "chunks": [
        {"voice": recap, "show": [("big", "సారాంశం")] + ([("good", "అదృష్టం: " + ", ".join(cards[r]["name"] for r in lucky))] if lucky else []) + ([("bad", "జాగ్రత్త: " + cn)] if careful else [])},
        {"voice": "జాగ్రత్తగా ఉండాల్సిన రాశుల వారు శనివారం శని మంత్రం, గురువారం గురు మంత్రం జపించండి. మీ రాశి ఫలితం మీకు నచ్చితే ఈ వీడియోకు లైక్ చేయండి, ఛానల్‌ను సబ్‌స్క్రైబ్ చేయండి. మీ రాశి పేరు కింద కామెంట్‌లో రాయండి. ధన్యవాదాలు.",
         "show": [("big", "పరిహారం"), ("line", "శనివారం: శని మంత్రం"), ("line", "గురువారం: గురు మంత్రం"), ("hint", "మీ రాశి కామెంట్‌లో రాయండి")]}]})
    return secs


# ---------- background ----------
_SKY = None


def sky() -> Image.Image:
    global _SKY
    if _SKY is None:
        y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
        a, b = np.array((8, 10, 40), np.float32), np.array((46, 20, 80), np.float32)
        g = np.broadcast_to(a * (1 - y) + b * y, (H, W, 3)).copy()
        rng = np.random.default_rng(5)
        for _ in range(230):
            x, yy, r = int(rng.integers(0, W)), int(rng.integers(0, H)), float(rng.choice([1, 1, 1.5, 2]))
            ys, xs = slice(max(0, yy - 5), min(H, yy + 6)), slice(max(0, x - 5), min(W, x + 6))
            yo, xo = np.ogrid[ys, xs]
            m = np.exp(-(((xo - x) ** 2 + (yo - yy) ** 2) / (2 * r * r)))[..., None]
            g[ys, xs] = np.minimum(g[ys, xs] + m * float(rng.integers(90, 200)), 255)
        _SKY = Image.fromarray(g.astype(np.uint8))
    return _SKY.copy()


# ---------- scrolling page ----------
X0, COLW = 170, 940          # text column
HOLD_START, HOLD_END = 2.5, 4.0   # seconds the page rests when a new rashi/section reaches the top and at the very end
FPS = 30


def draw_page(d, secs, data, draw: bool, im=None) -> tuple[int, list[int]]:
    """Lay out every section down one tall page. Returns (total height, top y of each section)."""
    y, tops = 60, []
    for s in secs:
        tops.append(y)
        kind = s["kind"]
        items = [it for ch in s["chunks"] for it in ch["show"]]
        if kind == "rashi":
            c = data["cards"][s["rashi"]]
            if draw:
                z = rms.emoji(rms.ZOD[c["index"]], 120)
                if z:
                    im.paste(z, (X0, y), z)
                d.text((X0 + 150, y + 6), c["name"], font=tf(88, "Black"), fill=GOLD)
                d.text((X0 + 152, y + 104), "రాశి", font=tf(34, "Bold"), fill=WHITE)
                if s["lucky"]:
                    d.rounded_rectangle([X0 + 420, y + 24, X0 + 700, y + 72], 24, fill=(255, 200, 60, 70), outline=STAR, width=3)
                    d.text((X0 + 440, y + 28), "అదృష్ట రాశి", font=tf(32, "Black"), fill=(255, 235, 150))
            y += 170
            for k, txt in items:
                if k == "why":
                    for ln in wrap(d, txt, tf(30, "Medium"), COLW):
                        if draw:
                            d.text((X0, y), ln, font=tf(30, "Medium"), fill=(170, 170, 210))
                        y += 42
                    y += 10
                elif k == "area":
                    lab, line = txt.split("|")
                    if draw:
                        d.text((X0, y), lab, font=tf(32, "Black"), fill=STAR)
                    y += 44
                    for ln in wrap(d, line, tf(38, "Bold"), COLW):
                        if draw:
                            d.text((X0, y), ln, font=tf(38, "Bold"), fill=WHITE)
                        y += 50
                    y += 16
                else:
                    colr = GREEN if k == "do" else RED
                    for ln in wrap(d, "• " + txt, tf(36, "Bold"), COLW):
                        if draw:
                            d.text((X0, y), ln, font=tf(36, "Bold"), fill=colr)
                        y += 48
                    y += 8
            y += 230
        else:
            y += 60
            for k, txt in items:
                if k == "big":
                    if y > tops[-1] + 160:
                        y += 50
                    for ln in wrap(d, txt, tf(72, "Black"), W - 200):
                        if draw:
                            ctext(d, W // 2, y, ln, tf(72, "Black"), GOLD)
                        y += 96
                    y += 12
                elif k == "sub":
                    if draw:
                        ctext(d, W // 2, y, txt, tf(58, "Bold"), WHITE)
                    y += 84
                elif k == "line":
                    if draw:
                        ctext(d, W // 2, y, txt, tf(46, "Bold"), WHITE)
                    y += 66
                elif k in ("good", "bad"):
                    if draw:
                        ctext(d, W // 2, y, txt, tf(44, "Black"), GREEN if k == "good" else RED)
                    y += 66
                elif k == "hint":
                    y += 24
                    for ln in wrap(d, txt, tf(36, "Medium"), W - 240):
                        if draw:
                            ctext(d, W // 2, y, ln, tf(36, "Medium"), (255, 235, 150))
                        y += 50
            y += 260
    return y + 400, tops


def thumbnail(data: dict, out: Path) -> None:
    im = sky()
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(12):                       # six zodiac signs down each side, the centre stays free for the words
        z = rms.emoji(rms.ZOD[i], 92)
        if z:
            x = 40 if i < 6 else W - 40 - z.width
            im.paste(z, (x, 40 + (i % 6) * 112), z)
    m, y = data["month_te"], data["year"]
    ctext(d, W // 2, 60, f"{m} {y}", tf(104, "Black"), GOLD, stroke_width=4, stroke_fill=(30, 10, 60))
    ctext(d, W // 2, 205, "రాశి ఫలాలు", tf(120, "Black"), WHITE, stroke_width=4, stroke_fill=(30, 10, 60))
    nl, nc = len(data["best5"]), len(data["worst3"])
    if nl:
        d.rounded_rectangle([190, 400, 620, 500], 24, fill=(20, 120, 60, 240), outline=(150, 240, 180), width=4)
        ctext(d, 405, 420, f"{nl} రాశులకు అదృష్టం", tf(44, "Black"), WHITE)
    if nc:
        d.rounded_rectangle([650, 400, 1090, 500], 24, fill=(170, 30, 40, 240), outline=(255, 160, 150), width=4)
        ctext(d, 870, 420, f"{nc} రాశులు జాగ్రత్త", tf(44, "Black"), WHITE)
    ctext(d, W // 2, 560, "ఏ రాశులో? చివరిదాకా చూడండి", tf(46, "Bold"), (255, 235, 150))
    im.convert("RGB").save(out, quality=92)


def fmt(t: float) -> str:
    return f"{int(t // 60)}:{int(t % 60):02d}"


def music(work: Path) -> Path:
    from mahanavi.config import get_settings
    m = get_settings().alert_short_music_path
    return Path(m) if m and Path(m).exists() else A.pad_loop(work / "pad.wav")


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--month", type=int, required=True)
    ap.add_argument("--start-day", type=int, default=1)
    ap.add_argument("--speed", type=float, default=44.0, help="scroll speed, pixels per second")
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args(argv)
    data = rm.build(a.year, a.month, a.start_day)
    secs = build_script(data)
    work = a.out or ROOT / "build" / "rashi_long" / f"{a.year}-{a.month:02d}"
    work.mkdir(parents=True, exist_ok=True)
    (work / "onscreen.txt").write_text("\n\n".join(f"## {s['title']}\n" + "\n".join(t.replace("|", ": ") for ch in s["chunks"] for _k, t in ch["show"]) for s in secs), encoding="utf-8")
    thumbnail(data, work / "thumb.jpg")
    scratch = ImageDraw.Draw(Image.new("RGBA", (W, 10)))
    total_h, tops = draw_page(scratch, secs, data, False)
    page = Image.new("RGBA", (W, total_h), (0, 0, 0, 0))
    draw_page(ImageDraw.Draw(page), secs, data, True, page)
    arr = np.asarray(page, dtype=np.uint16)
    bg = np.asarray(sky().convert("RGB"), dtype=np.uint16)
    hdr = Image.fromarray(bg.astype(np.uint8))
    ImageDraw.Draw(hdr).text((40, 22), f"{data['month_te']} {data['year']} రాశి ఫలాలు", font=tf(28, "Bold"), fill=(255, 230, 160))
    bg = np.asarray(hdr, dtype=np.uint16)
    fade = np.ones((H, 1, 1), np.float32)
    fade[:90, 0, 0] = np.linspace(0, 1, 90)
    fade[H - 90:, 0, 0] = np.linspace(1, 0, 90)
    fade[:70, 0, 0] = 0
    # timeline: the section top rests at screen y=150 for HOLD_START seconds when it arrives
    step = a.speed / FPS
    y_off, t, frames_hold = -float(H) * 0.45, 0.0, []
    stops = {int(top - 150): i for i, top in enumerate(tops)}
    chapters, plan, held = [], [], set()
    end_y = total_h - 400 - H + 380
    while y_off < end_y:
        for sy, i in stops.items():
            if sy not in held and y_off >= sy:
                held.add(sy)
                chapters.append((t, secs[i]))
                plan += [y_off] * int(HOLD_START * FPS)
                t += HOLD_START
        plan.append(y_off)
        y_off += step
        t += 1 / FPS
    plan += [y_off] * int(HOLD_END * FPS)
    music_path = music(work)
    total = len(plan) / FPS
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(music_path), "-filter_complex", f"[1:a]afade=t=in:st=0:d=2,afade=t=out:st={total - 3:.1f}:d=3,volume=0.9[a]",
           "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(work / "video.mp4")]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    pad_top = np.zeros((H, W, 4), np.uint16)
    for yo in plan:
        yi = int(round(yo))
        view = np.zeros((H, W, 4), np.uint16)
        lo, hi = max(0, yi), min(total_h, yi + H)
        if hi > lo:
            view[lo - yi:hi - yi] = arr[lo:hi]
        al = view[..., 3:4].astype(np.float32) / 255.0 * fade
        frame = (bg.astype(np.float32) * (1 - al) + view[..., :3].astype(np.float32) * al).astype(np.uint8)
        pr.stdin.write(frame.tobytes())
    pr.stdin.close()
    if pr.wait() != 0:
        raise SystemExit("ffmpeg failed")
    en = calendar.month_name[a.month]
    lucky = ", ".join(data["cards"][r]["name"] for r in data["best5"])
    careful = ", ".join(data["cards"][r]["name"] for r in data["worst3"])
    chap = "\n".join(f"{fmt(ts)} {'పరిచయం' if sc['kind'] == 'intro' else sc['title']}" for ts, sc in chapters if sc["kind"] in ("intro", "rashi", "recap"))
    desc = (f"{data['month_te']} {a.year} నెల రాశి ఫలాలు: 12 రాశులకు గ్రహ సంచారం ఆధారంగా ఉద్యోగం, ధనం, ఆరోగ్యం, కుటుంబం ఫలితాలు, ఏం చేయాలి, ఏం చేయకూడదు. "
            f"ఈ నెల అదృష్టం పట్టే రాశులు ఎవరో వీడియో చివర్లో చెబుతాం.\n\n{chap}\n\n"
            "ఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు.\n\n"
            f"{en} {a.year} rasi phalalu in Telugu for all 12 rasis (Mesha to Meena), based on the real transits of Saturn, Jupiter and Rahu. General guidance by Moon sign.\n\n"
            f"Search words: {data['month_te']} రాశి ఫలాలు {a.year}, {en} {a.year} rasi phalalu telugu, monthly horoscope telugu, నెలవారీ రాశి ఫలాలు, అదృష్ట రాశులు, గ్రహ సంచారం\n\n"
            "#రాశిఫలాలు #MonthlyHoroscope #TeluguAstrology #MahanaviSpirituals")
    (work / "description.txt").write_text(desc, encoding="utf-8")
    (work / "title.txt").write_text(f"{data['month_te']} {a.year} రాశి ఫలాలు: ఏ రాశులకు అదృష్టం? | {en} {a.year} Rasi Phalalu Telugu", encoding="utf-8")
    print(f"{total / 60:.1f} min, lucky [{lucky}] careful [{careful}] -> {work}")


if __name__ == "__main__":
    main()
