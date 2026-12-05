"""Monthly Rashi Phalalu LONG video (Telugu narration, 1280x720) with a suspense order, plus thumbnail, description and script.

Order: intro hook, this month's grahas, the rashis with a middling month, the rashis that must be careful, then the lucky
rashis as the finale, then a recap. The lucky and careful lists are only named at the end.
    python scripts/ci/rashi_month_long_build.py --year 2026 --month 12 --start-day 7 [--fake-tts]   -> build/rashi_long/<YYYY-MM>/
Nothing is uploaded. --fake-tts uses silence of a matching length (layout checks without the speech service).
"""
from __future__ import annotations

import argparse
import asyncio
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


# ---------- frames ----------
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


def panel(d, shown, cur, x0, wd, k, draw):
    """Text panel of one rashi. Items before `cur` are dimmed (already spoken). Returns the bottom y."""
    y = 96
    fz = lambda n, w="Medium": tf(int(n * k), w)  # noqa: E731
    for n, (kind, txt) in enumerate(shown):
        new = n >= cur
        col = WHITE if new else DIM
        if kind == "why":
            for ln in wrap(d, txt, fz(30), wd):
                if draw:
                    d.text((x0, y), ln, font=fz(30), fill=col if new else (160, 160, 195))
                y += int(40 * k)
            y += int(8 * k)
        elif kind == "area":
            lab, line = txt.split("|")
            if draw:
                d.text((x0, y), lab, font=fz(30, "Black"), fill=STAR if new else (170, 140, 70))
            y += int(40 * k)
            for ln in wrap(d, line, fz(34, "Bold"), wd):
                if draw:
                    d.text((x0, y), ln, font=fz(34, "Bold"), fill=col)
                y += int(44 * k)
            y += int(12 * k)
        else:
            colr = GREEN if kind == "do" else RED
            for ln in wrap(d, "• " + txt, fz(32, "Bold"), wd):
                if draw:
                    d.text((x0, y), ln, font=fz(32, "Bold"), fill=colr if new else tuple(int(v * 0.65) for v in colr))
                y += int(42 * k)
            y += int(6 * k)
    return y


def frame(sec: dict, ci: int, data: dict, out: Path) -> None:
    im = sky()
    d = ImageDraw.Draw(im, "RGBA")
    kind = sec["kind"]
    d.text((40, 24), f"{data['month_te']} {data['year']} రాశి ఫలాలు", font=tf(28, "Bold"), fill=(255, 230, 160))
    if kind == "rashi":
        c = data["cards"][sec["rashi"]]
        z = rms.emoji(rms.ZOD[c["index"]], 170)
        if z:
            im.paste(z, (80, 150), z)
        d.text((60, 350), c["name"], font=tf(92, "Black"), fill=GOLD)
        d.text((62, 470), "రాశి", font=tf(40, "Bold"), fill=WHITE)
        if sec["lucky"]:
            d.rounded_rectangle([60, 540, 420, 600], 30, fill=(255, 200, 60, 70), outline=STAR, width=3)
            d.text((82, 548), "అదృష్ట రాశి", font=tf(38, "Black"), fill=(255, 235, 150))
        shown = [it for ch in sec["chunks"][:ci + 1] for it in ch["show"]]
        cur = sum(len(ch["show"]) for ch in sec["chunks"][:ci])
        allitems = [it for ch in sec["chunks"] for it in ch["show"]]
        x0, wd = 520, 700
        d.rounded_rectangle([x0 - 24, 70, W - 30, H - 50], 26, fill=(10, 6, 30, 150), outline=(120, 110, 170, 160), width=2)
        for k in (1.0, 0.92, 0.85, 0.78, 0.72, 0.66):          # one scale for the whole section, chosen so the finished panel fits
            if panel(d, allitems, len(allitems), x0, wd, k, draw=False) <= H - 66:
                break
        panel(d, shown, cur, x0, wd, k, draw=True)
    else:
        items = sec["chunks"][ci]["show"]
        y = 150
        for k, txt in items:
            if k == "big":
                f = tf(76, "Black")
                for ln in wrap(d, txt, f, W - 160):
                    ctext(d, W // 2, y, ln, f, GOLD)
                    y += 98
                y += 10
            elif k == "sub":
                ctext(d, W // 2, y, txt, tf(60, "Bold"), WHITE)
                y += 90
            elif k == "line":
                ctext(d, W // 2, y, txt, tf(48, "Bold"), WHITE)
                y += 68
            elif k in ("good", "bad"):
                ctext(d, W // 2, y, txt, tf(46, "Black"), GREEN if k == "good" else RED)
                y += 70
            elif k == "hint":
                y = max(y, 560)
                ctext(d, W // 2, y, txt, tf(36, "Medium"), (255, 235, 150))
                y += 50
    _ft = "సాధారణ ఫలితాలు మాత్రమే, వ్యక్తిగత జాతకం కాదు"
    d.text((W - 40 - d.textlength(_ft, font=tf(20, "Medium")), H - 40), _ft, font=tf(20, "Medium"), fill=(150, 150, 190))
    im.convert("RGB").save(out, quality=90)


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


# ---------- audio ----------
async def _tts(text, voice, out):
    import edge_tts
    await edge_tts.Communicate(text, voice, rate="-4%").save(str(out))


def tts(text: str, out: Path, fake: bool) -> None:
    if fake:
        secs = max(2.0, len(text) / 11.0)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", f"{secs:.2f}", "-q:a", "9", str(out)], check=True)
        return
    for voice in VOICES:
        for _ in range(3):
            try:
                asyncio.run(_tts(text, voice, out))
                if out.exists() and out.stat().st_size > 800:
                    return
            except Exception as e:  # noqa: BLE001
                print("tts retry:", e)
    raise RuntimeError("tts failed: " + text[:40])


def fmt(t: float) -> str:
    return f"{int(t // 60)}:{int(t % 60):02d}"


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--month", type=int, required=True)
    ap.add_argument("--start-day", type=int, default=1)
    ap.add_argument("--fake-tts", action="store_true")
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args(argv)
    data = rm.build(a.year, a.month, a.start_day)
    secs = build_script(data)
    work = a.out or ROOT / "build" / "rashi_long" / f"{a.year}-{a.month:02d}"
    work.mkdir(parents=True, exist_ok=True)
    (work / "script.txt").write_text("\n\n".join(f"## {s['title']}\n" + "\n".join(c["voice"] for c in s["chunks"]) for s in secs), encoding="utf-8")
    thumbnail(data, work / "thumb.jpg")
    frames, aud, n, t, chapters = [], [], 0, 0.0, []
    for s in secs:
        if s["kind"] == "rashi" or s["kind"] in ("intro", "recap"):
            chapters.append((t, s["title"] if s["kind"] != "intro" else "పరిచయం"))
        for ci, ch in enumerate(s["chunks"]):
            n += 1
            mp3 = work / f"n{n:03d}.mp3"
            tts(ch["voice"], mp3, a.fake_tts)
            seg = A.duration(mp3) + 0.7
            wav = work / f"p{n:03d}.wav"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-af", f"apad=whole_dur={seg:.2f}", "-ar", "44100", "-ac", "1", str(wav)], check=True)
            jpg = work / f"f{n:03d}.jpg"
            frame(s, ci, data, jpg)
            aud.append(wav)
            frames.append(f"file '{jpg.name}'\nduration {seg:.2f}")
            t += seg
    frames.append(f"file 'f{n:03d}.jpg'")
    (work / "frames.txt").write_text("\n".join(frames))
    (work / "voice.txt").write_text("\n".join(f"file '{p.name}'" for p in aud))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "voice.txt"), "-c:a", "pcm_s16le", str(work / "voice.wav")], check=True)
    total = A.duration(work / "voice.wav")
    pad = A.pad_loop(work / "pad.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(work / "voice.wav"), "-stream_loop", "-1", "-i", str(pad),
                    "-filter_complex", "[1:a]volume=0.14[m];[0:a][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]",
                    "-map", "[a]", "-t", f"{total:.2f}", "-c:a", "aac", "-b:a", "160k", str(work / "mix.m4a")], check=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "frames.txt"), "-i", str(work / "mix.m4a"),
                    "-vf", "fps=10,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "24",
                    "-c:a", "copy", "-t", f"{total:.2f}", "-movflags", "+faststart", str(work / "video.mp4")], check=True)
    en = calendar.month_name[a.month]
    lucky = ", ".join(data["cards"][r]["name"] for r in data["best5"])
    careful = ", ".join(data["cards"][r]["name"] for r in data["worst3"])
    chap = "\n".join(f"{fmt(ts)} {title}" for ts, title in chapters)
    desc = (f"{data['month_te']} {a.year} నెల రాశి ఫలాలు: 12 రాశులకు గ్రహ సంచారం ఆధారంగా ఉద్యోగం, ధనం, ఆరోగ్యం, కుటుంబం ఫలితాలు, ఏం చేయాలి, ఏం చేయకూడదు. "
            f"ఈ నెల అదృష్టం పట్టే రాశులు ఎవరో వీడియో చివర్లో చెబుతాం.\n\n{chap}\n\n"
            "ఇవి గ్రహ సంచారం ఆధారంగా చెప్పే సాధారణ ఫలితాలు, మీ వ్యక్తిగత జాతకం కాదు.\n\n"
            f"{en} {a.year} rasi phalalu in Telugu for all 12 rasis (Mesha to Meena), based on the real transits of Saturn, Jupiter and Rahu. General guidance by Moon sign.\n\n"
            f"Search words: {data['month_te']} రాశి ఫలాలు {a.year}, {en} {a.year} rasi phalalu telugu, monthly horoscope telugu, నెలవారీ రాశి ఫలాలు, అదృష్ట రాశులు, గ్రహ సంచారం\n\n"
            "#రాశిఫలాలు #MonthlyHoroscope #TeluguAstrology #MahanaviSpirituals")
    (work / "description.txt").write_text(desc, encoding="utf-8")
    (work / "title.txt").write_text(f"{data['month_te']} {a.year} రాశి ఫలాలు: ఏ రాశులకు అదృష్టం? | {en} {a.year} Rasi Phalalu Telugu", encoding="utf-8")
    print(f"{total / 60:.1f} min, {n} frames, lucky [{lucky}] careful [{careful}] -> {work}")


if __name__ == "__main__":
    main()
