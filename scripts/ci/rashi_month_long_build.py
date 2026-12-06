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
from PIL import Image, ImageDraw, ImageFilter, ImageFont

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
TEASE = ["ఇప్పటి వరకు చెప్పిన రాశులకు మిశ్రమ ఫలితాలు. ఈ నెల నిజంగా బాగా కలిసొచ్చే రాశులు ఎవరో చివర్లో చెబుతాను. అంతవరకు కొంచెం ఓపిక పట్టండి.",
         "మీ రాశి ఇంకా రాలేదా? కంగారు పడకండి, అన్ని రాశుల గురించీ చెబుతాను.",
         "ఇంకొన్ని రాశులు మిగిలి ఉన్నాయి. వాటిలో మీ రాశి ఉందేమో చూడండి.",
         "శుభ రాశుల వంతు చివర్లో వస్తుంది. అంతవరకు మాతోనే ఉండండి."]


_FONTS: dict = {}


def tf(size, w="Bold"):
    """Noto Sans Telugu: the channel's Ponnala font splits conjuncts such as మార్పులు ('మార్పు లు'), so this video uses Noto."""
    key = (size, w)
    if key not in _FONTS:
        f = ImageFont.truetype(str(ROOT / "assets" / "fonts" / "NotoSansTelugu-Variable.ttf"), size)
        try:
            f.set_variation_by_name(w)
        except Exception:  # noqa: BLE001
            pass
        _FONTS[key] = f
    return _FONTS[key]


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
            mm = re.match(r"^(.*?)\s*\((.*?)\)$", eff)
            nm = rm.NAME_TE[k]
            out.append(f"{nm} మీ {ORD[h]} ఇంట ఉన్నాడు. ఇది {mm.group(2)} సమయం, కాబట్టి {mm.group(1)}." if mm else f"{nm} మీ {ORD[h]} ఇంట ఉన్నాడు, దాంతో {eff}.")
        else:
            out.append(f"{rm.NAME_TE[k]} మీ {ORD[h]} ఇంట ఉండటం వల్ల, {_plain(eff)}.")
    return out


def rashi_chunks(c: dict, data: dict, lucky: bool = False) -> list[dict]:
    r = c["index"]
    signs = data["signs"]
    adv = rm.advice(signs, r, c["level"])
    HEADS = [{"career": "ఉద్యోగం విషయంలో", "money": "డబ్బు విషయంలో", "health": "ఆరోగ్యం విషయానికి వస్తే", "family": "ఇంట్లో అయితే"},
             {"career": "పని దగ్గర", "money": "డబ్బుల విషయానికి వస్తే", "health": "ఆరోగ్యం విషయంలో", "family": "ఇంటి విషయాల్లో"},
             {"career": "ఉద్యోగంలో", "money": "ఆర్థికంగా చూస్తే", "health": "ఆరోగ్యం సంగతి", "family": "కుటుంబంలో"}]
    heads = HEADS[r % 3]
    keys = [a for a, _l, _i in rm.AREAS]
    pl_v = planets_line(signs, r, True)
    pl_s = planets_line(signs, r, False)
    pick = [p for p in ("sat", "jup", "rahu")]
    # the two planets that matter most for this rashi (same choice as the cards)
    why = adv["why"].split(" | ")
    names = [w.split(" ")[0] for w in why]
    sel = [i for i, k in enumerate(pick) if rm.NAME_TE[k] in names][:2] or [0, 1]
    n = c["name"]
    OPEN = {"good": [f"{n} రాశి వారూ, మీకు శుభవార్త! ఈ నెల గ్రహాలు మీకు బాగా సహకరిస్తున్నాయి.", f"{n} రాశి వారికి ఈ నెల చాలా బాగుంది. ఎందుకో చెబుతాను.", f"{n} రాశి వారూ, ఈ నెల మీదే. గ్రహాలు మీ వైపు ఉన్నాయి."],
            "careful": [f"{n} రాశి వారూ, ఈ నెల కొంచెం జాగ్రత్తగా ఉండండి. కానీ భయపడకండి.", f"{n} రాశి వారికి ఈ నెల కొంచెం పరీక్షా సమయం. ఎందుకో చెబుతాను.", f"{n} రాశి వారూ, గ్రహాలు ఈ నెల మిమ్మల్ని కొంచెం ఇబ్బంది పెడుతున్నాయి. కానీ దారి ఉంది."],
            "mixed": [f"{n} రాశి వారూ, ఈ నెల మీకు మంచీ ఉంది, జాగ్రత్తలూ ఉన్నాయి.", f"{n} రాశి వారికి ఈ నెల కలిసొచ్చే విషయాలూ ఉన్నాయి, కొంచెం చూసుకోవాల్సినవీ ఉన్నాయి.", f"{n} రాశి వారూ, ఈ నెల మిశ్రమంగా ఉంటుంది. వివరంగా చెబుతాను."]}[c["level"]][r % 3]
    if adv.get("balanced"):
        sel = [i for i, k in enumerate(pick) if rm.NAME_TE[k] == names[0]][:1] + [i for i, k in enumerate(pick) if rm.NAME_TE[k] == names[1]][:1]
        body = f"మంచి విషయం ఏమిటంటే, {pl_v[sel[0]]} కానీ {pl_v[sel[1]]}"
    else:
        body = " ".join(pl_v[i] for i in sel)
    hello = {"good": f"{c['name']} రాశి వారూ, ఈ నెల మీకు శుభ సమయం!", "careful": f"{c['name']} రాశి వారూ, ఈ నెల కొంచెం జాగ్రత్తగా ఉంటే చాలు.",
             "mixed": f"{c['name']} రాశి వారూ, ఈ నెల మీ ఫలితాలు ఇవి."}[c["level"]]
    shows = [("why", pl_s[i]) for i in sel]
    if adv.get("balanced"):
        shows = [("why", "ఒకవైపు, " + pl_s[sel[0]]), ("why", "మరోవైపు, " + pl_s[sel[1]])]
    chunks = [{"voice": f"{OPEN} {body}",
               "show": [("hello", hello)] + shows}]
    for key, (lab, line) in zip(keys, [(lab, row[2]) for lab, _ico, row in [(a[1], a[2], b) for a, b in zip(rm.AREAS, c["rows"])]]):
        chunks.append({"voice": f"{heads[key]}, {line}.", "show": [("area", f"{lab}|{line}")]})
    bless = {"good": "ఈ మంచి సమయాన్ని బాగా వాడుకోండి, శుభం కలుగుతుంది.", "careful": "భయపడకండి, ఓపికతో ఉంటే అంతా సర్దుకుంటుంది.",
             "mixed": "నమ్మకంతో ముందుకు సాగండి, మంచే జరుగుతుంది."}[c["level"]]
    DOAV = [f"ఈ నెల నా సలహా ఇదే: {adv['do']}. ఇక, {adv['avoid']}.", f"ఏం చేస్తే మంచిదంటే, {adv['do']}. వీటికి మాత్రం దూరంగా ఉండండి: {adv['avoid']}.", f"నేను చెప్పేది ఒక్కటే, {adv['do']}. మరొక్క మాట, {adv['avoid']}."][r % 3]
    chunks.append({"voice": f"{DOAV} {bless}", "show": [("do", adv["do"]), ("avoid", adv["avoid"]), ("bless", bless)]})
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
        {"voice": f"నమస్కారం అండి. {m} నెల రాశి ఫలాలు చెప్పబోతున్నాను. ఈ నెల కొన్ని రాశులకు గ్రహాలు చాలా బాగా సహకరిస్తున్నాయి. మరికొన్ని రాశులు కొంచెం జాగ్రత్తగా ఉండాలి. మీ రాశి ఏ జాబితాలో ఉందో తెలుసుకోవాలంటే చివరి వరకు ఉండండి.",
         "show": [("big", f"{m} {y}"), ("sub", "రాశి ఫలాలు"), ("hint", "మీ రాశి ఏమంటుందో చూద్దాం రండి")]}]},
        {"kind": "grahas", "title": "ఈ నెల గ్రహాల స్థితి", "chunks": [
            {"voice": f"ముందుగా ఈ నెల గ్రహాలు ఎక్కడ ఉన్నాయో చెబుతాను. శని {sign_loc(s['sat'])}, గురుడు {sign_loc(s['jup'])} ఉన్నారు. రాహువు {sign_loc(s['rahu'])}, కేతువు {sign_loc((s['rahu'] + 6) % 12)} ఉన్నారు.",
             "show": [("big", "గ్రహ సంచారం"), ("gcards", [("shani", f"శని: {rm.RASHIS[s['sat']][0]}"), ("guru", f"గురుడు: {rm.RASHIS[s['jup']][0]}"),
                                                                  ("rahu", f"రాహువు: {rm.RASHIS[s['rahu']][0]}"), ("ketu", f"కేతువు: {rm.RASHIS[(s['rahu'] + 6) % 12][0]}")])]},
            {"voice": "ఈ గ్రహాలు మీ రాశి నుంచి ఏ ఇంట ఉన్నాయో చూసి, ఒక్కో రాశికి ఫలితం చెబుతాను. ఇవి సాధారణ ఫలితాలు మాత్రమే. మీ జాతకాన్ని బట్టి కొంచెం తేడా ఉండొచ్చని గుర్తుంచుకోండి.",
             "show": [("big", "మీ రాశి నుంచి గ్రహాలు"), ("hint", "సాధారణ ఫలితాలు మాత్రమే, వ్యక్తిగత జాతకం కాదు")]}]}]
    t = 0
    for r in mixed:
        secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": False, "chunks": rashi_chunks(cards[r], data)})
        t += 1
        if t % 2 == 0 and t < len(mixed) + len(careful):
            secs.append({"kind": "tease", "title": "ఇంకొంచెం ఓపిక", "chunks": [{"voice": TEASE[(t // 2 - 1) % len(TEASE)], "show": [("big", "ఇంకొంచెం ఓపిక పట్టండి"), ("hint", "మీ రాశి కోసం చూస్తూ ఉండండి")]}]})
    if careful:
        secs.append({"kind": "tease", "title": "జాగ్రత్త రాశులు", "chunks": [{"voice": "ఇప్పుడు కొంచెం జాగ్రత్తగా ఉండాల్సిన రాశులు. అయ్యో అని భయపడకండి. ఏ గ్రహం ఎందుకు ఇబ్బంది పెడుతుందో, దానికి ఏం చేయాలో కూడా చెబుతాను.", "show": [("big", "కొంచెం జాగ్రత్త"), ("hint", "భయపడకండి, ఏం చేయాలో చెబుతాను")]}]})
    for r in careful:
        secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": False, "chunks": rashi_chunks(cards[r], data)})
    if lucky:
        secs.append({"kind": "tease", "title": "అదృష్ట రాశులు", "chunks": [{"voice": f"ఇక అసలు విషయానికి వద్దాం. {m} నెలలో గ్రహాలు ఎవరికి బాగా అనుకూలంగా ఉన్నాయో ఇప్పుడు చెబుతాను.",
                                                                   "show": [("big", "శుభవార్త మీ కోసం"), ("hint", f"{m} {y} అదృష్ట రాశులు")]}]})
        for r in lucky:
            secs.append({"kind": "rashi", "title": f"{cards[r]['name']} రాశి", "rashi": r, "lucky": True, "chunks": rashi_chunks(cards[r], data, True)})
    ln = " మరియు ".join(cards[r]["name"] for r in lucky)
    cn = ", ".join(cards[r]["name"] for r in careful)
    recap = f"మొత్తంగా చూస్తే, {m} నెలలో బాగా కలిసొచ్చే రాశులు {ln}. " if lucky else ""
    recap += f"{cn} రాశుల వారు కొంచెం జాగ్రత్తగా ఉండండి. " if careful else ""
    recap += "మిగిలిన రాశుల వారు కంగారు పడకుండా, ఓపికగా ముందుకు వెళ్ళండి."
    secs.append({"kind": "recap", "title": "సారాంశం", "chunks": [
        {"voice": recap, "show": [("big", "సారాంశం")] + ([("good", "అదృష్టం: " + ", ".join(cards[r]["name"] for r in lucky))] if lucky else []) + ([("bad", "జాగ్రత్త: " + cn)] if careful else [])},
        {"voice": "జాగ్రత్తగా ఉండాల్సిన రాశుల వారు శనివారం శని మంత్రం, గురువారం గురు మంత్రం జపించండి. మనసుకు ప్రశాంతత వస్తుంది. ఈ వీడియో నచ్చితే లైక్ చేయండి, ఛానల్‌ను సబ్‌స్క్రైబ్ చేయండి. మీ రాశి పేరు కింద కామెంట్‌లో రాయండి. అందరికీ శుభం కలగాలి. నమస్కారం.",
         "show": [("big", "పరిహారం"), ("line", "శనివారం: శని మంత్రం"), ("line", "గురువారం: గురు మంత్రం"), ("hint", "మీ రాశి కామెంట్‌లో రాయండి")]}]})
    return secs


def voice_script(secs: list[dict], data: dict) -> str:
    """The lines to read aloud, in order, numbered per section (S1-1 = section 1, line 1)."""
    out = [f"{data['month_te']} {data['year']} రాశి ఫలాలు: చదవడానికి స్క్రిప్ట్", "ప్రతి సెక్షన్ ఒక్కో ఆడియో ఫైల్‌గా రికార్డ్ చేయండి. లైన్ల మధ్య చిన్న విరామం ఇవ్వండి.", ""]
    for n, s in enumerate(secs, 1):
        out.append(f"=== సెక్షన్ {n}: {s['title']} ===")
        for k, ch in enumerate(s["chunks"], 1):
            out.append(f"[{n}-{k}] {ch['voice']}")
        out.append("")
    return "\n".join(out)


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
CX, CW = 100, 1080            # card column
TX, TW = 150, 960             # text inside the card
HOLD_START, HOLD_END = 2.5, 4.0   # seconds the page rests when a new rashi/section reaches the top and at the very end
FPS = 30
ELEMENT = {0: (255, 130, 80), 4: (255, 130, 80), 8: (255, 130, 80),      # fire
           1: (120, 205, 130), 5: (120, 205, 130), 9: (120, 205, 130),   # earth
           2: (120, 185, 255), 6: (120, 185, 255), 10: (120, 185, 255),  # air
           3: (185, 140, 255), 7: (185, 140, 255), 11: (185, 140, 255)}  # water
PANEL = (16, 12, 48, 128)
SYM = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


LORD = {0: ("mangala", "కుజుడు"), 1: ("shukra", "శుక్రుడు"), 2: ("budha", "బుధుడు"), 3: ("chandra", "చంద్రుడు"), 4: ("surya", "సూర్యుడు"), 5: ("budha", "బుధుడు"),
        6: ("shukra", "శుక్రుడు"), 7: ("mangala", "కుజుడు"), 8: ("guru", "గురుడు"), 9: ("shani", "శని"), 10: ("shani", "శని"), 11: ("guru", "గురుడు")}
_IMG: dict = {}


def graha_img(key: str) -> Image.Image:
    if key not in _IMG:
        _IMG[key] = Image.open(ROOT / "assets" / "images" / "deities" / f"graha_{key}.jpg").convert("RGB")
    return _IMG[key]


def banner(key: str, w: int, h: int, label: str) -> Image.Image:
    """The ruling graha's deity picture as a wide rounded banner with a soft fade at the bottom and a small caption chip."""
    src = graha_img(key)
    sw, sh = src.size
    ch = int(sw * h / w)
    top = max(0, min(sh - ch, int(sh * 0.04)))
    im = src.crop((0, top, sw, top + ch)).resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 3)).convert("RGBA")
    fade = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    fd = ImageDraw.Draw(fade)
    for i in range(70):
        fd.line([0, h - 1 - i, w, h - 1 - i], fill=(16, 12, 48, int(190 * (1 - i / 70) ** 1.4)))
    im.alpha_composite(fade)
    d = ImageDraw.Draw(im)
    f = tf(30, "Bold")
    tw = int(d.textlength(label, font=f))
    d.rounded_rectangle([20, h - 62, 20 + tw + 40, h - 16], 23, fill=(16, 12, 48, 215), outline=(255, 214, 120, 255), width=2)
    d.text((40, h - 58), label, font=f, fill=(255, 226, 150))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], 28, fill=255)
    im.putalpha(mask)
    return im


def _glow(page, cx, cy, r, col):
    g = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    for k in range(r, 0, -4):
        gd.ellipse([r - k, r - k, r + k, r + k], fill=col + (int(110 * (1 - k / r) ** 1.5) + 8,))
    page.alpha_composite(g, (cx - r, cy - r))


def rashi_block(d, page, c, s, y, draw: bool) -> int:
    """One rashi as a glowing card. Returns the bottom y of the card."""
    col = ELEMENT[c["index"]]
    items = [it for ch in s["chunks"] for it in ch["show"]]
    top = y
    y += 24
    by = y
    y += 304
    hy = y
    y += 190
    plan = []                          # (kind, text, lines, height)
    for k, txt in items:
        if k == "why":
            ls = wrap(d, txt, tf(30, "Medium"), TW - 30)
            plan.append((k, txt, ls, len(ls) * 42 + 10))
        elif k == "hello":
            ls = wrap(d, txt, tf(38, "Bold"), TW)
            plan.append((k, txt, ls, len(ls) * 50 + 14))
        elif k == "bless":
            ls = wrap(d, txt, tf(36, "Bold"), TW)
            plan.append((k, txt, ls, len(ls) * 48 + 12))
        elif k == "area":
            lab, line = txt.split("|")
            ls = wrap(d, line, tf(38, "Bold"), TW - 100)
            plan.append((k, (lab, line), ls, 62 + len(ls) * 50 + 18))
        else:
            ls = wrap(d, txt, tf(36, "Bold"), TW - 70)
            plan.append((k, txt, ls, 44 + len(ls) * 48 + 24))
    total = sum(p[3] + 12 for p in plan)
    bottom = y + total + 24
    if not draw:
        return bottom
    for w, al in ((16, 22), (10, 40), (5, 80)):
        d.rounded_rectangle([CX - w, top - w, CX + CW + w, bottom + w], 40 + w, outline=col + (al,), width=3)
    d.rounded_rectangle([CX, top, CX + CW, bottom], 40, fill=PANEL, outline=col + (255,), width=3)
    key, lord = LORD[c["index"]]
    page.alpha_composite(banner(key, CW - 40, 288, f"రాశి అధిపతి: {lord}"), (CX + 20, by))
    _glow(page, TX + 70, hy + 88, 120, col)
    z = rms.emoji(rms.ZOD[c["index"]], 128)
    if z:
        page.alpha_composite(z, (TX + 70 - z.width // 2, hy + 88 - z.height // 2))
    d.text((TX + 214, hy + 14), c["name"], font=tf(92, "Black"), fill=(20, 8, 40))
    d.text((TX + 210, hy + 8), c["name"], font=tf(92, "Black"), fill=GOLD)
    d.text((TX + 214, hy + 118), "★" * c["stars"] + "☆" * (5 - c["stars"]), font=ImageFont.truetype(SYM, 40), fill=STAR)
    if s["lucky"]:
        d.rounded_rectangle([CX + CW - 340, hy + 30, CX + CW - 40, hy + 92], 31, fill=(255, 200, 60, 255))
        ctext(d, CX + CW - 190, hy + 38, "అదృష్ట రాశి", tf(36, "Black"), (40, 20, 0))
    d.line([TX, hy + 172, CX + CW - 50, hy + 172], fill=col + (120,), width=2)
    yy = y
    for k, txt, ls, h in plan:
        if k == "hello":
            for i, ln in enumerate(ls):
                d.text((TX, yy + i * 50), ln, font=tf(38, "Bold"), fill=(255, 235, 170))
        elif k == "bless":
            for i, ln in enumerate(ls):
                ctext(d, CX + CW // 2, yy + i * 48, ln, tf(36, "Bold"), (255, 226, 150))
        elif k == "why":
            d.ellipse([TX + 2, yy + 14, TX + 14, yy + 26], fill=col + (255,))
            for i, ln in enumerate(ls):
                d.text((TX + 28, yy + i * 42), ln, font=tf(30, "Medium"), fill=(205, 205, 235))
        elif k == "area":
            lab, _line = txt
            d.rounded_rectangle([TX - 14, yy, CX + CW - 36, yy + h], 22, fill=(40, 34, 96, 190))
            ico = [i for a, l, i in rm.AREAS if l == lab]
            e = rms.emoji(ico[0], 54) if ico else None
            if e:
                page.alpha_composite(e, (TX + 6, yy + 12))
            d.text((TX + 82, yy + 10), lab, font=tf(30, "Black"), fill=STAR)
            for i, ln in enumerate(ls):
                d.text((TX + 82, yy + 52 + i * 50), ln, font=tf(38, "Bold"), fill=WHITE)
        else:
            good = k == "do"
            d.rounded_rectangle([TX - 14, yy, CX + CW - 36, yy + h], 22, fill=(24, 90, 60, 205) if good else (104, 34, 48, 205))
            d.text((TX + 8, yy + 52), "✔" if good else "✖", font=ImageFont.truetype(SYM, 40), fill=GREEN if good else RED)
            d.text((TX + 62, yy + 10), "ఇలా చేస్తే మంచిది" if good else "వీటి జోలికి వెళ్లకండి", font=tf(28, "Black"), fill=GREEN if good else RED)
            for i, ln in enumerate(ls):
                d.text((TX + 62, yy + 48 + i * 48), ln, font=tf(36, "Bold"), fill=WHITE)
        yy += h + 12
    return bottom


def plain_block(d, page, s, y, draw: bool) -> int:
    items = [it for ch in s["chunks"] for it in ch["show"]]
    top = y
    y += 50
    ops = []
    for k, txt in items:
        if k == "big":
            f = tf(74, "Black")
            for ln in wrap(d, txt, f, CW - 120):
                ops.append((ln, f, GOLD, 100))
            ops.append(("", f, GOLD, 14))
        elif k == "gcards":
            ops.append((txt, "gcards", None, 144 + 76))
        elif k == "sub":
            ops.append((txt, tf(58, "Bold"), WHITE, 86))
        elif k == "line":
            ops.append((txt, tf(46, "Bold"), WHITE, 66))
        elif k in ("good", "bad"):
            ops.append((txt, tf(44, "Black"), GREEN if k == "good" else RED, 66))
        elif k == "hint":
            ops.append(("", tf(30), WHITE, 18))
            for ln in wrap(d, txt, tf(36, "Medium"), CW - 160):
                ops.append((ln, tf(36, "Medium"), (255, 235, 150), 52))
    bottom = y + sum(o[3] for o in ops) + 40
    if not draw:
        return bottom
    for w, al in ((14, 20), (8, 40), (4, 80)):
        d.rounded_rectangle([CX - w, top - w, CX + CW + w, bottom + w], 40 + w, outline=(255, 214, 120, al), width=3)
    d.rounded_rectangle([CX, top, CX + CW, bottom], 40, fill=PANEL, outline=(255, 214, 120, 255), width=3)
    yy = y
    for txt, f, colr, h in ops:
        if f == "gcards":
            x = CX + (CW - (4 * 240 + 3 * 22)) // 2
            for key, cap in txt:
                im = graha_img(key).crop((20, 0, 529, 306)).resize((240, 144), Image.LANCZOS).convert("RGBA")
                m = Image.new("L", (240, 144), 0)
                ImageDraw.Draw(m).rounded_rectangle([0, 0, 239, 143], 18, fill=255)
                im.putalpha(m)
                page.alpha_composite(im, (x, yy))
                d.rounded_rectangle([x, yy, x + 239, yy + 143], 18, outline=(255, 214, 120, 255), width=2)
                ctext(d, x + 120, yy + 154, cap, tf(32, "Bold"), WHITE)
                x += 262
        elif txt:
            ctext(d, CX + CW // 2, yy, txt, f, colr)
        yy += h
    return bottom


def draw_page(scratch_or_d, secs, data, draw: bool, page=None) -> tuple[int, list[int]]:
    """Lay out every section down one tall page. Returns (total height, top y of each section)."""
    d = scratch_or_d
    y, tops = 100, []
    for s in secs:
        tops.append(y)
        if s["kind"] == "rashi":
            y = rashi_block(d, page, data["cards"][s["rashi"]], s, y, draw)
        else:
            y = plain_block(d, page, s, y, draw)
        y += 150
    return y + 500, tops


def wheel_layer(size: int = 1100) -> Image.Image:
    """A faint zodiac wheel (rings, spokes, the 12 signs) that turns slowly behind the text."""
    import math
    im = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = size // 2
    for r, w in ((c - 6, 3), (c - 150, 2), (c - 300, 2), (c - 420, 2)):
        d.ellipse([c - r, c - r, c + r, c + r], outline=(255, 214, 120, 150), width=w)
    for i in range(12):
        a = math.pi * 2 * i / 12
        d.line([c + math.cos(a) * (c - 420), c + math.sin(a) * (c - 420), c + math.cos(a) * (c - 6), c + math.sin(a) * (c - 6)], fill=(255, 214, 120, 90), width=2)
    for i in range(12):
        a = math.pi * 2 * (i + 0.5) / 12
        z = rms.emoji(rms.ZOD[i], 84)
        if z:
            im.alpha_composite(z, (int(c + math.cos(a) * (c - 78)) - z.width // 2, int(c + math.sin(a) * (c - 78)) - z.height // 2))
    return im


def progress_strip(done: set, cur: int | None) -> Image.Image:
    """12 small dots along the bottom: where we are in the 12 rashis."""
    st = Image.new("RGBA", (W, 50), (0, 0, 0, 0))
    d = ImageDraw.Draw(st)
    for i in range(12):
        x = W // 2 - 11 * 18 + i * 36
        if i == cur:
            d.ellipse([x - 9, 14, x + 9, 32], fill=STAR + (255,), outline=(255, 255, 255, 255), width=2)
        elif i in done:
            d.ellipse([x - 5, 18, x + 5, 28], fill=ELEMENT[i] + (230,))
        else:
            d.ellipse([x - 5, 18, x + 5, 28], fill=(150, 150, 200, 110))
    return st


def sign_shapes(n: int = 700) -> np.ndarray:
    """Star positions (13, n, 2) in [-1, 1]: the 12 zodiac glyphs (0 = Mesha ...) and a ring. Same ordering of points in every
    shape (sorted by angle), so tweening point i to point i makes the stars flow from one sign into the next."""
    fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 640)
    rng = np.random.default_rng(3)
    out = []
    for i in range(12):
        m = Image.new("L", (760, 760), 0)
        ImageDraw.Draw(m).text((380, 380), chr(0x2648 + i), font=fnt, fill=255, anchor="mm")
        ys, xs = np.nonzero(np.asarray(m) > 128)
        k = rng.choice(len(xs), n, replace=len(xs) < n)
        pts = np.stack([xs[k], ys[k]], 1).astype(np.float32)
        bb = np.array([xs.min(), ys.min()]), np.array([xs.max(), ys.max()])
        pts = (pts - (bb[0] + bb[1]) / 2) / (max(bb[1] - bb[0]) / 2)
        ang = np.arctan2(pts[:, 1], pts[:, 0])
        out.append(pts[np.argsort(ang)])
    t = np.linspace(0, 2 * np.pi, n, endpoint=False)
    ring = np.stack([np.cos(t), np.sin(t)], 1).astype(np.float32) * 0.92
    out.append(ring)
    return np.stack(out)


def smooth(x: float) -> float:
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def thumbnail(data: dict, out: Path) -> None:
    im = sky()
    for key, x in (("guru", 0), ("shani", W // 2)):        # the two big movers, Guru and Shani, glowing behind the words
        src = graha_img(key)
        half = src.crop((0, 0, src.width, src.height)).resize((W // 2, int(src.height * (W // 2) / src.width * 1.0)), Image.LANCZOS)
        half = half.resize((W // 2, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(2))
        im.paste(Image.blend(im.crop((x, 0, x + W // 2, H)), half, 0.45), (x, 0))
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
    ap.add_argument("--script-only", action="store_true", help="write onscreen.txt and script.txt, skip rendering")
    a = ap.parse_args(argv)
    data = rm.build(a.year, a.month, a.start_day)
    secs = build_script(data)
    work = a.out or ROOT / "build" / "rashi_long" / f"{a.year}-{a.month:02d}"
    work.mkdir(parents=True, exist_ok=True)
    (work / "onscreen.txt").write_text("\n\n".join(f"## {s['title']}\n" + "\n".join((", ".join(c for _g, c in t) if isinstance(t, list) else t.replace("|", ": ")) for ch in s["chunks"] for _k, t in ch["show"]) for s in secs), encoding="utf-8")
    (work / "script.txt").write_text(voice_script(secs, data), encoding="utf-8")
    if a.script_only:
        print(f"script -> {work / 'script.txt'}")
        return
    thumbnail(data, work / "thumb.jpg")
    scratch = ImageDraw.Draw(Image.new("RGBA", (W, 10)))
    total_h, tops = draw_page(scratch, secs, data, False)
    page = Image.new("RGBA", (W, total_h), (0, 0, 0, 0))
    draw_page(ImageDraw.Draw(page), secs, data, True, page)
    arr = np.asarray(page, dtype=np.uint8)
    # animated background: gradient + twinkling stars + a slowly turning zodiac wheel
    base = sky()
    gradient = np.asarray(Image.fromarray(np.asarray(base)).copy(), dtype=np.float32)
    grad = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    grad = np.array((8, 10, 40), np.float32) * (1 - grad) + np.array((46, 20, 80), np.float32) * grad
    grad = np.broadcast_to(grad, (H, W, 3))
    stars = np.clip(gradient - grad, 0, 255)
    rng = np.random.default_rng(9)
    phase = np.kron(rng.uniform(0, 6.283, (H // 24 + 1, W // 24 + 1)), np.ones((24, 24)))[:H, :W].astype(np.float32)[..., None]
    wheel = wheel_layer()
    shapes = sign_shapes()
    sec_shape = [secs[i]["rashi"] if secs[i]["kind"] == "rashi" else 12 for i in range(len(secs))]
    sec_vis = [1.0 if secs[i]["kind"] == "rashi" else 0.0 for i in range(len(secs))]
    sec_col = [ELEMENT[secs[i]["rashi"]] if secs[i]["kind"] == "rashi" else (255, 214, 120) for i in range(len(secs))]
    centers = [tops[i] + ((tops[i + 1] - 150 - tops[i]) if i + 1 < len(tops) else 400) / 2 for i in range(len(tops))]
    hdr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(hdr).text((40, 22), f"{data['month_te']} {data['year']} రాశి ఫలాలు", font=tf(28, "Bold"), fill=(255, 230, 160, 255))
    hdr = np.asarray(hdr, dtype=np.float32) / 255.0
    fade = np.ones((H, 1, 1), np.float32)
    fade[:110, 0, 0] = np.linspace(0, 1, 110)
    fade[H - 90:, 0, 0] = np.linspace(1, 0, 90)
    fade[:70, 0, 0] = 0
    step = a.speed / FPS
    y_off, t = -float(H) * 0.45, 0.0
    stops = {int(top - 150): i for i, top in enumerate(tops)}
    chapters, plan, held = [], [], set()
    end_y = total_h - 500 - H + 420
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
    rashi_tops = [(tops[i], secs[i]["rashi"]) for i in range(len(secs)) if secs[i]["kind"] == "rashi"]
    strips = {}
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-stream_loop", "-1", "-i", str(music_path), "-filter_complex", f"[1:a]afade=t=in:st=0:d=2,afade=t=out:st={total - 3:.1f}:d=3,volume=0.9[a]",
           "-map", "0:v", "-map", "[a]", "-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(work / "video.mp4")]
    pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    bg = None
    cx, cy = W // 2, H // 2 + 20
    for n, yo in enumerate(plan):
        tt = n / FPS
        if bg is None or n % 3 == 0:
            ang = tt * 2.5
            wr = wheel.rotate(ang, resample=Image.BICUBIC)
            wa = np.zeros((H, W, 4), np.float32)
            x0, y0 = cx - wr.width // 2, cy - wr.height // 2
            sx0, sy0, sx1, sy1 = max(0, x0), max(0, y0), min(W, x0 + wr.width), min(H, y0 + wr.height)
            wa[sy0:sy1, sx0:sx1] = np.asarray(wr, dtype=np.float32)[sy0 - y0:sy1 - y0, sx0 - x0:sx1 - x0]
            tw = 0.62 + 0.38 * np.sin(tt * 1.7 + phase)
            bg = grad + stars * tw
            al = wa[..., 3:4] / 255.0 * 0.10
            bg = bg * (1 - al) + wa[..., :3] * al
            # the stars that make the sign of the rashi on screen, flowing into the next sign as the page scrolls
            yp = yo + H / 2
            kk = max(0, min(len(centers) - 2, int(np.searchsorted(centers, yp) - 1)))
            ref = yo + 150                              # the line where a new card comes to rest
            kk = max(0, min(len(tops) - 2, int(np.searchsorted(tops, ref, side="right") - 1)))
            u = (ref - tops[kk]) / max(1.0, tops[kk + 1] - tops[kk])
            pm = smooth((u - 0.62) / 0.38)
            a_s, b_s = sec_shape[kk], sec_shape[kk + 1]
            pts = shapes[a_s] * (1 - pm) + shapes[b_s] * pm
            pts = pts + np.sin(np.arange(len(pts))[:, None] * 0.7 + tt * 1.3) * (0.035 + 0.12 * pm * (1 - pm))
            colr = tuple(int(sec_col[kk][c] * (1 - pm) + sec_col[kk + 1][c] * pm) for c in range(3))
            vis = sec_vis[kk] * (1 - pm) + sec_vis[kk + 1] * pm      # no shape between rashis, so no ring
            lay = Image.new("RGB", (W, H), (0, 0, 0))
            ld = ImageDraw.Draw(lay)
            R = 330
            for j, (px, py) in enumerate(pts):
                x, y = W / 2 + px * R, H / 2 + py * R
                r = 2.6 + 2.0 * (0.5 + 0.5 * np.sin(tt * 2.1 + j))
                ld.ellipse([x - r, y - r, x + r, y + r], fill=tuple(min(255, c + 60) for c in colr))
            glow = lay.filter(ImageFilter.GaussianBlur(6))
            bg = bg + (np.asarray(lay, dtype=np.float32) * 0.85 + np.asarray(glow, dtype=np.float32) * 2.1) * vis
            bg = np.minimum(bg, 255)
        yi = int(round(yo))
        view = np.zeros((H, W, 4), np.uint8)
        lo, hi = max(0, yi), min(total_h, yi + H)
        if hi > lo:
            view[lo - yi:hi - yi] = arr[lo:hi]
        al = view[..., 3:4].astype(np.float32) / 255.0 * fade
        frame = bg * (1 - al) + view[..., :3].astype(np.float32) * al
        h4 = hdr[..., 3:4]
        frame = frame * (1 - h4) + hdr[..., :3] * 255 * h4
        cur = None
        done = set()
        for ty, ri in rashi_tops:
            if ty - 150 <= yo + 40:
                done.add(ri)
                cur = ri
        key = (cur, frozenset(done - {cur}))
        if key not in strips:
            strips[key] = np.asarray(progress_strip(set(key[1]), cur), dtype=np.float32)
        sp = strips[key]
        sa = sp[..., 3:4] / 255.0
        frame[H - 56:H - 6] = frame[H - 56:H - 6] * (1 - sa) + sp[..., :3] * sa
        pr.stdin.write(np.clip(frame, 0, 255).astype(np.uint8).tobytes())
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
