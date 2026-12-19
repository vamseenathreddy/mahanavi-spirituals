"""2027 love, money and health as a percentage out of 100, per rashi (Telugu). A viewer asked for exactly this (YouTube comment, 19 Dec 2026): "tell it in
percentage: love, money, health for the whole year out of 100". One Short per rashi.

How a percentage is made: the same real planet positions as the other rashi cards (Lahiri sidereal, Swiss Ephemeris), judged day by day for every Moon sign by
the classic gochara rule (a planet in a good house counts for the rashi, in another house against it), but with the weights of each area:
  love   Venus 3, Jupiter 3, Saturn 2, Mars 1, Rahu 1, Mercury 1, a bonus for Venus or Jupiter in the 5th or 7th house (the love score of content.rashi_love)
  money  Jupiter 3, Saturn 2, Venus 2, Mercury 2, Sun 1, Mars 1, Rahu 1, a bonus for Jupiter, Venus, Mercury or Saturn in the 2nd or 11th house (wealth and gains)
  health Saturn 3, Mars 3, Jupiter 2, Sun 2, Rahu 2, Ketu 1, a penalty when Saturn, Mars, Rahu or Ketu stand in the 1st or 8th house (strain on the body)
The days of 2027 are averaged for each rashi; the twelve yearly averages of an area are then spread over 58 to 96 so that the best rashi of that area shows 96 and the
quietest 58 (a relative index among the twelve rashis, not a prediction in absolute terms, and the card says "general guidance"). General results by Moon sign, never a
personal horoscope. Wording is warm: no scary lines. The Telugu is proofread by the owner before anything posts."""
from __future__ import annotations

import datetime as dt
import functools

from mahanavi.content import rashi_monthly as rm
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

YEAR = 2027
LO, HI = 58, 96                     # the percentage range the twelve rashis are spread over
AREAS = ("love", "money", "health")
AREA_TE = {"love": "ప్రేమ", "money": "డబ్బు", "health": "ఆరోగ్యం"}
TRANSLIT = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
RULER = ["mars", "venus", "mercury", "moon", "sun", "mercury", "venus", "mars", "jupiter", "saturn", "saturn", "jupiter"]      # planet shown on each card
RULER_TE = ["కుజుడు", "శుక్రుడు", "బుధుడు", "చంద్రుడు", "సూర్యుడు", "బుధుడు", "శుక్రుడు", "కుజుడు", "గురుడు", "శని", "శని", "గురుడు"]

GOOD = {
    "love": {"ven": {1, 2, 3, 4, 5, 8, 9, 11, 12}, "jup": {2, 5, 7, 9, 11}, "sat": {3, 6, 11}, "mars": {3, 6, 11}, "rahu": {3, 6, 10, 11}, "merc": {2, 4, 6, 8, 10, 11}},
    "money": {"jup": {2, 5, 7, 9, 11}, "sat": {3, 6, 11}, "ven": {1, 2, 3, 4, 5, 8, 9, 11, 12}, "merc": {2, 4, 6, 8, 10, 11}, "sun": {3, 6, 10, 11},
              "mars": {3, 6, 11}, "rahu": {3, 6, 10, 11}},
    "health": {"sat": {3, 6, 11}, "mars": {3, 6, 11}, "jup": {2, 5, 7, 9, 11}, "sun": {3, 6, 10, 11}, "rahu": {3, 6, 10, 11}, "ketu": {3, 6, 11}},
}
WEIGHT = {
    "love": {"ven": 3, "jup": 3, "sat": 2, "mars": 1, "rahu": 1, "merc": 1},
    "money": {"jup": 3, "sat": 2, "ven": 2, "merc": 2, "sun": 1, "mars": 1, "rahu": 1},
    "health": {"sat": 3, "mars": 3, "jup": 2, "sun": 2, "rahu": 2, "ketu": 1},
}
BONUS = {"love": {"ven": ({5, 7}, 1.0), "jup": ({5, 7}, 2.0)},
         "money": {"jup": ({2, 11}, 2.0), "ven": ({2, 11}, 1.0), "merc": ({2, 11}, 1.0), "sat": ({11}, 1.0)},
         "health": {}}
STRAIN = {"sat": {1, 8}, "mars": {1, 8}, "rahu": {1, 8}, "ketu": {1, 8}}          # health only: -1.5 each
STRAIN_COST = 1.5


@functools.lru_cache(maxsize=2)
def monthly(year: int = YEAR) -> dict[str, list[list[float]]]:
    """{area: [month 0..11][rashi 0..11]} average daily score of the month"""
    out = {a: [] for a in AREAS}
    for m in range(1, 13):
        last = (dt.date(year + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
        tot = {a: [0.0] * 12 for a in AREAS}
        for d in range(1, last + 1):
            s = rm._signs(dt.date(year, m, d))
            for r in range(12):
                for a in AREAS:
                    v = 0.0
                    for k, w in WEIGHT[a].items():
                        h = (s[k] - r) % 12 + 1
                        v += w * (1 if h in GOOD[a][k] else -1)
                        if k in BONUS[a] and h in BONUS[a][k][0]:
                            v += BONUS[a][k][1]
                        if a == "health" and k in STRAIN and h in STRAIN[k]:
                            v -= STRAIN_COST
                    tot[a][r] += v
        for a in AREAS:
            out[a].append([x / last for x in tot[a]])
    return out


@functools.lru_cache(maxsize=2)
def percents(year: int = YEAR) -> dict[str, list[int]]:
    """{area: [percent for rashi 0..11]}: the yearly averages spread over LO..HI"""
    mo = monthly(year)
    res = {}
    for a in AREAS:
        avg = [sum(mo[a][m][r] for m in range(12)) / 12 for r in range(12)]
        lo, hi = min(avg), max(avg)
        res[a] = [round(LO + (HI - LO) * (x - lo) / (hi - lo)) if hi > lo else (LO + HI) // 2 for x in avg]
    return res


def best_months(r: int, year: int = YEAR, n: int = 2) -> list[int]:
    """the n best months (1..12, calendar order) of rashi r over the three areas together: every area is compared with the rashi's own average first,
    so no single area (health has the largest raw numbers) decides alone"""
    mo = monthly(year)
    z = [0.0] * 12
    for a in AREAS:
        row = [mo[a][m][r] for m in range(12)]
        mean = sum(row) / 12
        sd = (sum((x - mean) ** 2 for x in row) / 12) ** 0.5 or 1.0
        for m in range(12):
            z[m] += (row[m] - mean) / sd
    top = sorted(range(12), key=lambda m: (-z[m], m))[:n]
    return sorted(m + 1 for m in top)


LEVEL = [(90, "అద్భుతం"), (80, "చాలా బాగుంది"), (70, "బాగుంది"), (60, "మధ్యస్థం"), (0, "ఓర్పుతో మెరుగవుతుంది")]
TIP = {"love": ["మనసు విప్పి మాట్లాడితే బంధం బలపడుతుంది", "ఓపికతో ప్రేమ నిలుస్తుంది"],
       "money": ["పొదుపు చేస్తే ఏడాది అంతా నిశ్చింత", "ఖర్చులను ప్లాన్ ప్రకారం ఉంచండి"],
       "health": ["రోజూ కొంచెం నడక, సమయానికి భోజనం", "నిద్ర, విశ్రాంతి మీ బలం"]}
FOOT = ["మీ కృషి, ఓపికే మీ అసలు బలం", "శాతం చిన్న సూచన, ప్రయత్నమే అసలు బలం"]


def level(p: int) -> str:
    return next(t for lo, t in LEVEL if p >= lo)


def build(r: int, year: int = YEAR) -> dict:
    p = percents(year)
    nm = RASHIS[r][0]
    disp = nm[:-1] if nm.endswith("ం") else nm
    rows = [{"area": a, "te": AREA_TE[a], "pct": p[a][r], "level": level(p[a][r]), "tip": TIP[a][(r + AREAS.index(a)) % 2]} for a in AREAS]
    bm = best_months(r, year)
    return {"rashi": r, "name": nm, "disp": disp, "en": TRANSLIT[r], "name_en": RASHIS[r][2], "year": year, "rows": rows, "months": bm,
            "months_te": ", ".join(TE_MONTHS[m] for m in bm), "ruler": RULER[r], "ruler_te": RULER_TE[r], "foot": FOOT[r % 2]}


# ------------------------------------------------------------------ titles and SEO
ENGAGE = "మీ రాశికి ఎంత శాతం వచ్చిందో కామెంట్ చేయండి, మీ జన్మ రాశి కూడా రాయండి."
SUBSCRIBE = "మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఈ శాతాలు గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు. పన్నెండు రాశుల మధ్య పోలికగా శాతాలు ఇచ్చాము."
DISCLAIMER_CARD = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"
CARD_HEAD = "ప్రేమ, డబ్బు, ఆరోగ్యం శాతాలు"


def seo_title(r: int) -> str:
    d = build(r)
    l, m, h = (x["pct"] for x in d["rows"])
    return f"{d['disp']} రాశి {YEAR}: ప్రేమ {l}%, డబ్బు {m}%, ఆరోగ్యం {h}% | {d['en']} Percentage"


def title_en(r: int) -> str:
    d = build(r)
    l, m, h = (x["pct"] for x in d["rows"])
    return f"{d['en']} Rashi {YEAR}: Love {l}%, Money {m}%, Health {h}% for the Whole Year"


def english_block(r: int) -> str:
    d = build(r)
    l, m, h = (x["pct"] for x in d["rows"])
    names = ", ".join(f"{TRANSLIT[i]} ({RASHIS[i][2]})" for i in range(12))
    return (f"{d['en']} ({d['name_en']}) {YEAR}: love {l} out of 100, money {m} out of 100, health {h} out of 100 for the whole year, with the best months. "
            f"The percentages come from the daily transits of Saturn, Jupiter, Venus, Mercury, Sun, Mars, Rahu and Ketu counted from the Moon sign, with the weight of each planet set for each area, "
            f"and are shown as a comparison among the twelve rashis. They are general guidance for the Moon sign, not a personal horoscope. Rashis covered in this series: {names}.\n\n"
            "Tell us your Moon sign and your percentage in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.")


def build_seo(r: int) -> ShortSeoContent:
    d = build(r)
    nm, rows = d["disp"], d["rows"]
    lines = "\n".join(f"• {x['te']}: {x['pct']}% ({x['level']})" for x in rows)
    tips = "\n".join(f"• {x['te']}: {x['tip']}" for x in rows)
    faq = ["ఈ శాతాలు ఎలా వచ్చాయి? 2027లోని ప్రతి రోజు శని, గురు, శుక్ర, బుధ, సూర్య, కుజ, రాహు, కేతు గ్రహాలు మీ చంద్ర రాశి నుంచి ఏ ఇంట్లో ఉన్నాయో చూసి, ప్రేమ, డబ్బు, ఆరోగ్యానికి ఒక్కో గ్రహం ప్రభావాన్ని లెక్కించాం. పన్నెండు రాశుల మధ్య పోలికగా శాతం ఇచ్చాం.",
           "శాతం తక్కువ ఉంటే ఏమవుతుంది? అది మిగతా రాశులతో పోలిక మాత్రమే. ఓపిక, మంచి అలవాట్లు, సరైన ప్రణాళికతో ఏ రాశి వారైనా ఏడాదిని బాగా మార్చుకోవచ్చు.",
           "మీ జన్మ రాశి ఎలా తెలుసుకోవాలి? పుట్టిన తేదీ, సమయం, ప్రదేశం ప్రకారం పుట్టిన రోజున చంద్రుడు ఉన్న రాశే మీ జన్మ రాశి (చంద్ర రాశి)."]
    others = ", ".join(RASHIS[i][0] for i in range(12))
    te = [f"{YEAR} లో {nm} రాశి వారికి ప్రేమ, డబ్బు, ఆరోగ్యం 100కి ఎంత శాతం? ఏడాది మొత్తానికి శాతాలు, మంచి నెలలు ఈ వీడియోలో చూడండి.",
          f"{YEAR} లో {nm} రాశి శాతాలు (100కి):\n{lines}",
          f"మంచి నెలలు: {d['months_te']}",
          "మీ కోసం చిట్కాలు:\n" + tips,
          "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(faq),
          f"మిగతా రాశుల శాతాలు కూడా చూడండి: {others}.\n\n{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    en, tr = d["name_en"], d["en"]
    words = (f"{nm} రాశి {YEAR} ప్రేమ డబ్బు ఆరోగ్యం శాతం, {nm} రాశి {YEAR} శాతం, {nm} రాశి వారికి 2027 ఎంత శాతం, రాశి ఫలాలు {YEAR} శాతాల్లో, రాశి ప్రకారం ప్రేమ డబ్బు ఆరోగ్యం, "
             f"{YEAR} లో ప్రేమ శాతం, {YEAR} లో డబ్బు శాతం, {YEAR} లో ఆరోగ్య శాతం, {tr} rasi {YEAR} percentage, {tr} rashi love money health {YEAR} telugu, {en} {YEAR} horoscope percentage, "
             f"love money health percentage {YEAR} telugu, rasi phalalu {YEAR} telugu, {YEAR} horoscope telugu")
    desc = "\n\n".join(te) + f"\n\n{english_block(r)}\n\nSearch: {words}"
    return ShortSeoContent(title=seo_title(r), description=desc,
                           hashtags=["#Shorts", f"#{nm}రాశి", "#రాశిఫలాలు2027", "#2027Horoscope", "#ప్రేమ", "#TeluguAstrology", "#MahanaviSpirituals"])


def localizations(r: int) -> dict[str, dict[str, str]]:
    return {"en": {"title": title_en(r), "description": english_block(r)}}


def review_sheet() -> str:
    out = ["PERCENTAGE SHORTS: TELUGU FOR PROOFREADING (nothing is posted)", ""]
    for r in range(12):
        d = build(r)
        seo = build_seo(r)
        out += [f"=== {r + 1}. {d['name']} ===", f"Title: {seo.title} | Mahanavi Spirituals ({len(seo.title) + 21} chars)",
                "  " + "   ".join(f"{x['te']} {x['pct']}% ({x['level']})" for x in d["rows"]), f"  మంచి నెలలు: {d['months_te']}", ""]
    out += ["", "=== FULL DESCRIPTION (Mesha) ===", build_seo(0).full_caption()]
    return "\n".join(out)


def needle(r: int) -> str:
    """what the duplicate guards look for in the channel's recent titles to know this rashi's percentage Short is already there"""
    return f"{build(r)['disp']} రాశి {YEAR}: ప్రేమ"


SERIES = "2027 రాశి ఫలాలు శాతాల్లో | Rashi 2027 in Percentage"
SERIES_DESC = ("2027 లో 12 రాశుల వారికి ప్రేమ, డబ్బు, ఆరోగ్యం 100కి ఎంత శాతం? ఏడాది మొత్తానికి శాతాలు, మంచి నెలలు. "
               "Love, money and health in percentage for all 12 rashis in 2027, in Telugu.")
