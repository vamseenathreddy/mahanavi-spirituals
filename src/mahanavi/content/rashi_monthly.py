"""Monthly Rashi Phalalu (Telugu only), computed from the month's real planet positions (Lahiri sidereal, Swiss Ephemeris).

How a rashi is judged (classic gochara, counted from the Moon sign / janma rashi): Saturn, Jupiter, Rahu and Ketu are weighed most,
the Sun, Mars, Mercury and Venus a little. Good houses per planet are the traditional ones. The month is judged on its middle day
(or the day after a big sign change inside the month). The ranking is RELATIVE: top 5 "comparatively favourable", bottom 3 "be careful".
Text is general (by Moon sign), never a personal horoscope; cards say so. Owner proofreads the Telugu before anything posts.
"""
from __future__ import annotations

import datetime as dt

import swisseph as swe

from mahanavi.content.rashi_weekly import PLANETS, RASHIS, TE_MONTHS

GOOD = {"sat": {3, 6, 11}, "jup": {2, 5, 7, 9, 11}, "rahu": {3, 6, 10, 11}, "ketu": {3, 6, 11}, "sun": {3, 6, 10, 11},
        "mars": {3, 6, 11}, "merc": {2, 4, 6, 8, 10, 11}, "ven": {1, 2, 3, 4, 5, 8, 9, 11, 12}}
WEIGHT = {"sat": 3, "jup": 3, "rahu": 2, "ketu": 1, "sun": 1, "mars": 1, "merc": 1, "ven": 1}
SWE = {"sat": swe.SATURN, "jup": swe.JUPITER, "rahu": swe.MEAN_NODE, "sun": swe.SUN, "mars": swe.MARS, "merc": swe.MERCURY, "ven": swe.VENUS}
NAME_TE = {"sat": "శని", "jup": "గురుడు", "rahu": "రాహువు", "ketu": "కేతువు"}
MANTRA_KEY = {"sat": "saturn", "jup": "jupiter", "rahu": "rahu"}
SAT_SPECIAL = {12: "ఏలినాటి శని ఆరంభం", 1: "ఏలినాటి శని మధ్య దశ", 2: "ఏలినాటి శని ముగింపు", 8: "అష్టమ శని", 4: "అర్ధాష్టమ శని"}

AREAS = [("career", "ఉద్యోగం", "💼"), ("money", "ధనం", "💰"), ("health", "ఆరోగ్యం", "💚"), ("family", "కుటుంబం", "🏠")]
LINES = {
    "career": {"good": ["పనిలో గుర్తింపు, కొత్త అవకాశాలు", "ప్రయత్నాలకు మంచి ఫలితం"],
               "mixed": ["పని నెమ్మదిగా, ఓపిక అవసరం", "మార్పులకు ముందు బాగా ఆలోచించండి"],
               "careful": ["పనిలో ఒత్తిడి, తొందరపడకండి", "పై అధికారులతో మాట జాగ్రత్త"]},
    "money": {"good": ["ఆదాయం పెరిగే సూచన", "ఆగిన డబ్బు చేతికి వచ్చే అవకాశం"],
              "mixed": ["ఖర్చులు ఆదాయంతో సమానం", "పొదుపు మీద దృష్టి పెట్టండి"],
              "careful": ["అనవసర ఖర్చులు, అప్పులు వద్దు", "పెట్టుబడిలో తొందర వద్దు"]},
    "health": {"good": ["ఆరోగ్యం బాగుంటుంది", "ఉత్సాహంగా ఉంటారు"],
               "mixed": ["చిన్న అలసట, విశ్రాంతి తీసుకోండి", "ఆహారంలో క్రమం పాటించండి"],
               "careful": ["ఆరోగ్యం మీద శ్రద్ధ అవసరం", "నిద్ర, ఆహారం నిర్లక్ష్యం వద్దు"]},
    "family": {"good": ["ఇంట్లో ఆనందం, శుభవార్త", "బంధువులతో సంబంధాలు బలపడతాయి"],
               "mixed": ["చిన్న అభిప్రాయ భేదాలు రావచ్చు", "మాటల్లో సంయమనం మంచిది"],
               "careful": ["కుటుంబంలో మాట తూలకండి", "వాదనలకు దూరంగా ఉండండి"]},
}
LEVEL_STARS = {"good": 4, "mixed": 3, "careful": 2}
GOOD_T, CAREFUL_T = 0.0, -5.5   # a rashi is "favourable" when its month score is >= 0 and "be careful" when <= -5.5 (so the counts vary by month)

# (effect, do, avoid) by planet and house counted from the rashi. Classical gochara meanings, kept short for a card.
EFFECT = {
    "sat": {1: ("శ్రమ, పనుల్లో ఆలస్యం", "క్రమశిక్షణ, వ్యాయామం", "అలసత్వం, తొందరపాటు"),
            2: ("ధనం, కుటుంబంలో ఒత్తిడి", "ఖర్చుల లెక్క, మృదువైన మాట", "కఠినంగా మాట్లాడటం"),
            3: ("ధైర్యం, ప్రయత్నాలకు ఫలితం", "కొత్త పనులు మొదలుపెట్టండి", "అతి నమ్మకం"),
            4: ("మనశ్శాంతి లోపం, ఇంటి చింత", "ఇంట్లో పెద్దలతో సమయం", "ఆస్తి, వాహన నిర్ణయాల తొందర"),
            5: ("సంతానం, చదువులో ఆలస్యం", "పిల్లల చదువుపై శ్రద్ధ", "ఊహాత్మక పెట్టుబడులు"),
            6: ("శత్రు జయం, అప్పుల నుంచి ఉపశమనం", "అప్పులు తీర్చండి, ఆగిన పనులు ముగించండి", "సోమరితనం"),
            7: ("భాగస్వామ్యంలో ఒత్తిడి", "జీవిత భాగస్వామితో సమయం", "వాదనలు"),
            8: ("అష్టమ శని, ఆటంకాలు", "ఓపిక, శనివారం శని పూజ", "రిస్క్ పనులు, హామీలు"),
            9: ("భాగ్యం ఆలస్యం, ప్రయాణ ఆటంకం", "పెద్దల ఆశీస్సులు తీసుకోండి", "దూర ప్రయాణాలు"),
            10: ("పనిలో భారం, ఒత్తిడి", "బాధ్యతగా పని చేయండి", "ఉద్యోగ మార్పు తొందర"),
            11: ("ఆదాయం, లాభం", "ఆదాయ మార్గాలు పెంచండి", "అతి ఖర్చు"),
            12: ("ఏలినాటి శని, ఖర్చులు, నిద్రలేమి", "పొదుపు, ధ్యానం", "అనవసర ప్రయాణం, అప్పులు")},
    "jup": {1: ("తొందరపాటు, ఆరోగ్యంపై శ్రద్ధ", "ఆరోగ్య పరీక్షలు", "అతి విశ్వాసం"),
            2: ("ధన లాభం, కుటుంబ సౌఖ్యం", "పొదుపు, శుభకార్య ప్రణాళిక", "మాటలో గర్వం"),
            3: ("ప్రయత్నాల్లో ఆటంకం", "సోదరులతో సఖ్యత", "అనవసర ప్రయాణ శ్రమ"),
            4: ("మనశ్శాంతి లోపం", "ఇంట్లో కుటుంబంతో సమయం", "ఆస్తి నిర్ణయాల తొందర"),
            5: ("సంతానం, విద్య, శుభ ఫలం", "పిల్లల చదువు, పుణ్యకార్యం", "అతి నమ్మకంతో పెట్టుబడి"),
            6: ("ఆరోగ్యం, అప్పులు, శత్రు బాధ", "ఆరోగ్యం జాగ్రత్త, గురు మంత్రం", "హామీలు, కొత్త అప్పులు"),
            7: ("వివాహ, భాగస్వామ్య యోగం", "శుభ చర్చలు మొదలుపెట్టండి", "నిర్ణయాల్లో ఆలస్యం"),
            8: ("ఆకస్మిక ఖర్చులు, చింత", "గురు మంత్రం, ఓపిక", "రిస్క్ పనులు"),
            9: ("భాగ్యం, పెద్దల ఆశీస్సులు", "దైవ దర్శనం, శుభ ప్రయాణం", "బద్ధకం"),
            10: ("ఉద్యోగంలో ఒత్తిడి", "పనిలో నిలకడ", "ఉద్యోగ మార్పు తొందర"),
            11: ("ఆదాయం, లాభం, కోరికలు నెరవేరడం", "వచ్చిన అవకాశాలు వాడుకోండి", "అతి ఖర్చు"),
            12: ("ఖర్చులు పెరుగుదల", "పొదుపు, దానం", "ఆడంబర ఖర్చులు")},
    "rahu": {1: ("మానసిక అలజడి", "ధ్యానం, ప్రశాంతత", "తొందరపాటు మాటలు"),
             2: ("ధనం, మాటలో ఇబ్బంది", "మాట అదుపు", "అనవసర ఖర్చు"),
             3: ("ధైర్యం, పనుల్లో విజయం", "కొత్త ప్రయత్నాలు", "అతి సాహసం"),
             4: ("మనశ్శాంతి, ఇంటి ఆందోళన", "ఇంటి పెద్దల సలహా", "వాహన నిర్ణయాల తొందర"),
             5: ("సంతానం, పెట్టుబడిలో గందరగోళం", "చదువుపై శ్రద్ధ", "ఊహాత్మక పెట్టుబడి"),
             6: ("శత్రు జయం, ఆరోగ్యం మెరుగు", "ఆగిన పనులు పూర్తి చేయండి", "అలసత్వం"),
             7: ("భాగస్వామ్యంలో అపార్థాలు", "మనసు విప్పి మాట్లాడండి", "వాదనలు"),
             8: ("ఆకస్మిక చింతలు", "ఆరోగ్య జాగ్రత్త", "రిస్క్ పనులు"),
             9: ("భాగ్యానికి ఆటంకం", "పెద్దల సలహా", "దూర ప్రయాణం"),
             10: ("పనిలో గుర్తింపు, పురోగతి", "ఉద్యోగ ప్రయత్నాలు", "అతి ఆశ"),
             11: ("ఆదాయం, లాభం", "ఆదాయ అవకాశాలు వాడుకోండి", "అతి ఖర్చు"),
             12: ("ఖర్చులు, నిద్రలేమి", "ధ్యానం, నిద్ర క్రమం", "అనవసర ఖర్చు")},
}


def _signs(day: dt.date) -> dict[str, int]:
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    jd = swe.julday(day.year, day.month, day.day, 6.0)
    s = {k: int(swe.calc_ut(jd, p, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] // 30) % 12 for k, p in SWE.items()}
    s["ketu"] = (s["rahu"] + 6) % 12
    return s


def judge_day(year: int, month: int, start_day: int = 1) -> dt.date:
    """Middle of the month, but never before start_day (so a mid-month sign change like Rahu on 6 Dec is already counted)."""
    last = (dt.date(year + (month == 12), month % 12 + 1, 1) - dt.timedelta(days=1)).day
    return dt.date(year, month, max(start_day, (start_day + last) // 2))


def month_scores(year: int, month: int, start_day: int = 1) -> tuple[list[float], dict[str, int]]:
    """Average score per rashi over the days start_day..end of month, and the sign positions on the judged day."""
    last = (dt.date(year + (month == 12), month % 12 + 1, 1) - dt.timedelta(days=1)).day
    tot = [0.0] * 12
    days = list(range(start_day, last + 1))
    for d in days:
        s = _signs(dt.date(year, month, d))
        for r in range(12):
            tot[r] += sum(WEIGHT[k] * (1 if ((s[k] - r) % 12 + 1) in GOOD[k] else -1) for k in GOOD)
    return [x / len(days) for x in tot], _signs(judge_day(year, month, start_day))


def house(signs: dict[str, int], planet: str, rashi: int) -> int:
    return (signs[planet] - rashi) % 12 + 1


def reasons(signs: dict[str, int], r: int) -> str:
    """One honest Telugu line: the planets that decide this rashi's month (Saturn first)."""
    parts = []
    hs = house(signs, "sat", r)
    parts.append(f"శని {hs}వ ఇంట, {SAT_SPECIAL[hs]}" if hs in SAT_SPECIAL else f"శని {hs}వ ఇంట")
    for k in ("jup", "rahu"):
        h = house(signs, k, r)
        parts.append(f"{NAME_TE[k]} {h}వ ఇంట ({'అనుకూలం' if h in GOOD[k] else 'ప్రతికూలం'})")
    return ", ".join(parts)


def advice(signs: dict[str, int], r: int, level: str) -> dict:
    """Why (which planet in which house), what to do, what to avoid. Good rashis: the helpful planets. Careful rashis: the troubling ones."""
    ph = [(k, house(signs, k, r)) for k in ("sat", "jup", "rahu")]
    helpful = [(k, h) for k, h in ph if h in GOOD[k] and not (k == "sat" and h in SAT_SPECIAL)]
    trouble = [(k, h) for k, h in ph if h not in GOOD[k] or (k == "sat" and h in SAT_SPECIAL)]
    pick = (helpful if level == "good" else trouble) or ph
    if level == "mixed":
        pick = helpful or trouble
    pick = sorted(pick, key=lambda t: -WEIGHT[t[0]])
    why = " | ".join(f"{NAME_TE[k]} {h}వ ఇంట: {EFFECT[k][h][0]}" for k, h in pick[:2])
    k, h = pick[0]
    return {"why": why, "do": EFFECT[k][h][1], "avoid": EFFECT[k][h][2]}


def build(year: int, month: int, start_day: int = 1) -> dict:
    scores, signs = month_scores(year, month, start_day)
    order = sorted(range(12), key=lambda r: -scores[r])
    best5 = [r for r in order if scores[r] >= GOOD_T]                         # however many the sky gives (name kept for callers)
    worst3 = [r for r in reversed(order) if scores[r] <= CAREFUL_T]
    cards = []
    for r in range(12):
        lvl = "good" if r in best5 else "careful" if r in worst3 else "mixed"
        sat_h = house(signs, "sat", r)
        planet = "sat" if sat_h in SAT_SPECIAL else ("rahu" if house(signs, "rahu", r) not in GOOD["rahu"] else "jup")   # remedy planet
        _pid, m_te, _m_hi, _en, _fav = PLANETS[MANTRA_KEY[planet]]
        cards.append({"index": r, "name": RASHIS[r][0], "name_en": RASHIS[r][2], "level": lvl, "stars": LEVEL_STARS[lvl] + (1 if r == order[0] else 0),
                      "rows": [(lab, ico, LINES[a][lvl][(r + i) % 2]) for i, (a, lab, ico) in enumerate(AREAS)],
                      "reason": reasons(signs, r), **advice(signs, r, lvl), "mantra": m_te, "score": round(scores[r], 1)})
    rahu_good = [r for r in range(12) if house(signs, "rahu", r) in GOOD["rahu"]]
    rahu_bad = [r for r in range(12) if house(signs, "rahu", r) in {1, 5, 8, 12}]
    return {"year": year, "month": month, "month_te": TE_MONTHS[month], "best5": best5, "worst3": worst3, "cards": cards,
            "rahu_good": rahu_good, "rahu_bad": rahu_bad, "signs": signs}
