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
    "career": {"good": ["పనిలో మంచి గుర్తింపు వస్తుంది, కొత్త అవకాశాలు కనిపిస్తాయి", "మీ ప్రయత్నాలకు మంచి ఫలితం దక్కుతుంది", "సహోద్యోగుల సహకారం దొరుకుతుంది", "కొత్త బాధ్యతలు, పదోన్నతి వచ్చే అవకాశం ఉంది"],
               "mixed": ["పని నెమ్మదిగా సాగుతుంది, ఓపికగా ఉండండి", "మార్పుల ముందు బాగా ఆలోచించండి", "పనిలో స్థిరత్వం ఉంటుంది, పెద్ద మార్పులు ఉండవు", "కష్టపడితే గుర్తింపు నెమ్మదిగా వస్తుంది"],
               "careful": ["పనిలో ఒత్తిడి ఉంటుంది, తొందరపడకండి", "పై అధికారులతో మాట జాగ్రత్తగా మాట్లాడండి", "పనిభారం పెరుగుతుంది, ప్రశాంతంగా ఉండండి", "ఉద్యోగంలో ఒత్తిడి ఉన్నా ఓర్పుతో నెగ్గుకురండి"]},
    "money": {"good": ["ఆదాయం పెరిగే అవకాశం ఉంది", "ఆగిపోయిన డబ్బు చేతికి వస్తుంది", "చేతికి డబ్బు ఆడుతుంది, పొదుపు కూడా పెరుగుతుంది", "కొత్త ఆదాయ మార్గం కనిపిస్తుంది"],
              "mixed": ["ఖర్చులు ఆదాయానికి సమానంగా ఉంటాయి", "పొదుపుపై దృష్టి పెట్టండి", "రాబడి స్థిరంగా ఉంటుంది, పెద్ద లాభం లేదు, నష్టం కూడా లేదు", "అవసరమైన ఖర్చులకు డబ్బు సరిపోతుంది"],
              "careful": ["అనవసర ఖర్చులు, అప్పులు చేయకండి", "పెట్టుబడుల్లో తొందరపడకండి", "చేతిలో డబ్బు నిలవదు, ఖర్చులు అదుపులో పెట్టుకోండి", "అప్పు ఇవ్వడం, తీసుకోవడం రెండూ మానండి"]},
    "health": {"good": ["అంతా బాగుంటుంది", "ఉత్సాహంగా ఉంటారు", "శక్తి, ఉత్సాహం బాగా ఉంటాయి", "పాత ఆరోగ్య సమస్యలు తగ్గుముఖం పడతాయి"],
               "mixed": ["కొంచెం అలసట ఉంటుంది, విశ్రాంతి తీసుకోండి", "ఆహారం సమయానికి తీసుకోండి", "పర్వాలేదు, కానీ నిర్లక్ష్యం చేయకండి", "రోజూ కొంచెం నడవండి, నీళ్లు ఎక్కువగా తాగండి"],
               "careful": ["ఆరోగ్యంపై శ్రద్ధ పెట్టండి", "నిద్ర, ఆహారం విషయంలో నిర్లక్ష్యం వద్దు", "నీరసం, ఒళ్లు నొప్పులు వేధించవచ్చు, అవసరమైతే డాక్టర్‌ను కలవండి", "ప్రయాణాల్లో, భోజనంలో జాగ్రత్తగా ఉండండి"]},
    "family": {"good": ["ఇంట్లో ఆనందం, శుభవార్త వింటారు", "బంధువులతో సంబంధాలు బలపడతాయి", "పెద్దల ఆశీస్సులు, ఇంట్లో శాంతి ఉంటాయి", "కుటుంబంతో సరదాగా గడిపే సమయం దొరుకుతుంది"],
               "mixed": ["చిన్న చిన్న అభిప్రాయ భేదాలు రావచ్చు", "మాటల్లో సంయమనం పాటించండి", "ఇంట్లో అంతా మామూలుగానే ఉంటుంది", "జీవిత భాగస్వామితో మనసు విప్పి మాట్లాడండి"],
               "careful": ["కుటుంబంలో మాట తూలకండి", "వాదనలకు దూరంగా ఉండండి", "ఇంట్లో కోపాన్ని అదుపులో పెట్టుకోండి", "చిన్న విషయాలు పెద్దవి కాకుండా చూసుకోండి"]},
}
LEVEL_STARS = {"good": 4, "mixed": 3, "careful": 2}
GOOD_T, CAREFUL_T = 0.0, -5.5   # a rashi is "favourable" when its month score is >= 0 and "be careful" when <= -5.5 (so the counts vary by month)

# (effect, do, avoid) by planet and house counted from the rashi. Classical gochara meanings, kept short for a card.
EFFECT = {
    "sat": {1: ("శ్రమ పెరిగి, పనులు ఆలస్యం అవుతాయి", "క్రమశిక్షణగా ఉండండి, రోజూ వ్యాయామం చేయండి", "బద్ధకించకండి, తొందరపడకండి"),
            2: ("ఖర్చులు, ఇంట్లో ఒత్తిడి పెరుగుతాయి", "ఖర్చులకు లెక్క వేసుకోండి, మాట మృదువుగా ఉంచండి", "కఠినంగా మాట్లాడకండి"),
            3: ("ధైర్యం పెరిగి, ప్రయత్నాలు ఫలిస్తాయి", "ఆగిన పనులను ధైర్యంగా మొదలుపెట్టండి", "అతి నమ్మకంతో ఉండకండి"),
            4: ("మనశ్శాంతి తగ్గి, ఇంటి చింత పెరుగుతుంది", "ఇంట్లో పెద్దలతో సమయం గడపండి", "ఇల్లు, వాహనం విషయంలో తొందరపడకండి"),
            5: ("పిల్లల చదువు, శుభకార్యాల్లో ఆలస్యం ఉంటుంది", "పిల్లల చదువుపై శ్రద్ధ పెట్టండి", "రిస్క్ ఉన్న పెట్టుబడులు పెట్టకండి"),
            6: ("శత్రువులపై గెలుపు, అప్పుల భారం తగ్గుతుంది", "అప్పులు తీర్చండి, ఆగిన పనులు ముగించండి", "సోమరితనానికి చోటు ఇవ్వకండి"),
            7: ("భాగస్వామ్యంలో, దాంపత్యంలో ఒత్తిడి ఉంటుంది", "జీవిత భాగస్వామితో మనసు విప్పి మాట్లాడండి", "చిన్న విషయాలకు వాదనకు దిగకండి"),
            8: ("ఆటంకాలు ఎదురవుతాయి (అష్టమ శని)", "ఓపికగా ఉండండి, శనివారం శని పూజ చేయండి", "ఇతరులకు హామీలు ఇవ్వకండి, రిస్క్ తీసుకోకండి"),
            9: ("అదృష్టం ఆలస్యమై, ప్రయాణాల్లో ఆటంకాలు ఉంటాయి", "పెద్దల ఆశీస్సులు తీసుకోండి", "అనవసరంగా దూర ప్రయాణాలు పెట్టుకోకండి"),
            10: ("పనిభారం, ఒత్తిడి పెరుగుతాయి", "బాధ్యతగా పని చేసి మంచి పేరు నిలుపుకోండి", "ఉద్యోగ మార్పు కోసం తొందరపడకండి"),
            11: ("ఆదాయం పెరిగి, లాభాలు కలుగుతాయి", "ఆదాయం పెంచే మార్గాలను వదులుకోకండి", "వచ్చిన డబ్బును అనవసరంగా ఖర్చు చేయకండి"),
            12: ("ఖర్చులు పెరిగి, నిద్ర తగ్గుతుంది (ఏలినాటి శని)", "పొదుపు చేయండి, రోజూ కాసేపు ధ్యానం చేయండి", "అప్పులు చేయకండి, అనవసర ప్రయాణాలు వద్దు")},
    "jup": {1: ("తొందరపాటు పెరిగి, ఆరోగ్యం కొంచెం ఇబ్బంది పెడుతుంది", "ఆరోగ్య పరీక్షలు చేయించుకోండి", "అతి నమ్మకంతో నిర్ణయాలు తీసుకోకండి"),
            2: ("ధనలాభం, ఇంట్లో సంతోషం కలుగుతాయి", "పొదుపు చేయండి, శుభకార్యాలకు ప్రణాళిక వేయండి", "మాటలో గర్వం చూపకండి"),
            3: ("ప్రయత్నాల్లో ఆటంకాలు ఎదురవుతాయి", "తోబుట్టువులతో సఖ్యతగా ఉండండి", "అనవసర ప్రయాణాలతో అలసిపోకండి"),
            4: ("మనశ్శాంతి తగ్గుతుంది", "కుటుంబంతో ఎక్కువ సమయం గడపండి", "ఆస్తి విషయాల్లో తొందరపడకండి"),
            5: ("పిల్లలు, చదువు విషయంలో శుభ ఫలితాలు వస్తాయి", "పుణ్యకార్యాలు చేయండి, పిల్లల చదువును ప్రోత్సహించండి", "అతి నమ్మకంతో పెట్టుబడి పెట్టకండి"),
            6: ("ఆరోగ్యం, అప్పులు, శత్రువుల వల్ల ఇబ్బందులు వస్తాయి", "ఆరోగ్యం జాగ్రత్త, గురు మంత్రం జపించండి", "ఇతరులకు హామీలు ఇవ్వకండి, కొత్త అప్పులు చేయకండి"),
            7: ("పెళ్లి, భాగస్వామ్య విషయాల్లో మంచి అవకాశాలు వస్తాయి", "శుభ చర్చలు ఇప్పుడే మొదలుపెట్టండి", "నిర్ణయాల్లో ఆలస్యం చేయకండి"),
            8: ("ఆకస్మిక ఖర్చులు, చింతలు వస్తాయి", "ఓపికగా ఉండండి, గురు మంత్రం జపించండి", "రిస్క్ ఉన్న పనుల్లో దిగకండి"),
            9: ("అదృష్టం కలిసివస్తుంది, పెద్దల ఆశీస్సులు ఉంటాయి", "దైవ దర్శనానికి వెళ్లండి", "బద్ధకంతో అవకాశాలు వదులుకోకండి"),
            10: ("ఉద్యోగంలో ఒత్తిడి ఉంటుంది", "ఉన్న పనిలో నిలకడగా ఉండండి", "ఉద్యోగ మార్పు కోసం తొందరపడకండి"),
            11: ("ఆదాయం పెరిగి, కోరికలు నెరవేరతాయి", "వచ్చిన అవకాశాలను వాడుకోండి", "అనవసర ఖర్చులు చేయకండి"),
            12: ("ఖర్చులు పెరుగుతాయి", "పొదుపు చేయండి, దానం చేయండి", "ఆడంబరాలకు ఖర్చు చేయకండి")},
    "rahu": {1: ("మనసులో అలజడి ఉంటుంది", "రోజూ కాసేపు ప్రశాంతంగా కూర్చోండి", "తొందరపడి మాట తూలకండి"),
             2: ("ధనం, మాట విషయంలో ఇబ్బందులు వస్తాయి", "మాటను అదుపులో ఉంచుకోండి", "అనవసర ఖర్చులు చేయకండి"),
             3: ("ధైర్యం పెరిగి, పనుల్లో విజయం దక్కుతుంది", "కొత్త ప్రయత్నాలు మొదలుపెట్టండి", "అతి సాహసం చేయకండి"),
             4: ("ఇంట్లో ఆందోళన, మనశ్శాంతి లోపం ఉంటాయి", "ఇంట్లో పెద్దల సలహా తీసుకోండి", "వాహనం విషయంలో తొందరపడకండి"),
             5: ("పిల్లలు, పెట్టుబడి విషయంలో గందరగోళం ఉంటుంది", "చదువుపై శ్రద్ధ పెట్టండి", "ఊహాత్మక పెట్టుబడులు పెట్టకండి"),
             6: ("శత్రువులపై గెలుపు, ఆరోగ్యం మెరుగవుతాయి", "ఆగిన పనులు పూర్తి చేయండి", "బద్ధకించకండి"),
             7: ("భాగస్వామ్యంలో అపార్థాలు వస్తాయి", "మనసు విప్పి మాట్లాడండి", "వాదనలకు దిగకండి"),
             8: ("ఆకస్మిక చింతలు వస్తాయి", "ఆరోగ్యం జాగ్రత్త", "రిస్క్ తీసుకోకండి"),
             9: ("అదృష్టానికి ఆటంకాలు ఎదురవుతాయి", "పెద్దల సలహా తీసుకోండి", "దూర ప్రయాణాలు పెట్టుకోకండి"),
             10: ("పనిలో గుర్తింపు, పురోగతి లభిస్తాయి", "ఉద్యోగంలో కొత్త ప్రయత్నాలు చేయండి", "అత్యాశకు పోకండి"),
             11: ("ఆదాయం, లాభాలు పెరుగుతాయి", "వచ్చిన అవకాశాలను వాడుకోండి", "అనవసర ఖర్చులు చేయకండి"),
             12: ("ఖర్చులు పెరిగి, నిద్ర తగ్గుతుంది", "ధ్యానం చేయండి, నిద్ర వేళలు పాటించండి", "అనవసర ఖర్చులు చేయకండి")},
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
    key = lambda t: -WEIGHT[t[0]]  # noqa: E731
    if level == "mixed" and helpful and trouble:      # a balanced month: say what helps and what holds back, advice from each
        gk, gh = sorted(helpful, key=key)[0]
        bk, bh = sorted(trouble, key=key)[0]
        why = f"{NAME_TE[gk]} {gh}వ ఇంట ఉండటం వల్ల {EFFECT[gk][gh][0]} | {NAME_TE[bk]} {bh}వ ఇంట ఉండటం వల్ల {EFFECT[bk][bh][0]}"
        return {"why": why, "do": EFFECT[gk][gh][1], "avoid": EFFECT[bk][bh][2], "balanced": True}
    if level == "mixed":
        pick = helpful or trouble
    pick = sorted(pick, key=key)
    why = " | ".join(f"{NAME_TE[k]} {h}వ ఇంట ఉండటం వల్ల {EFFECT[k][h][0]}" for k, h in pick[:2])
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
                      "rows": [(lab, ico, LINES[a][lvl][(r + i) % len(LINES[a][lvl])]) for i, (a, lab, ico) in enumerate(AREAS)],
                      "reason": reasons(signs, r), **advice(signs, r, lvl), "mantra": m_te, "score": round(scores[r], 1)})
    rahu_good = [r for r in range(12) if house(signs, "rahu", r) in GOOD["rahu"]]
    rahu_bad = [r for r in range(12) if house(signs, "rahu", r) in {1, 5, 8, 12}]
    return {"year": year, "month": month, "month_te": TE_MONTHS[month], "best5": best5, "worst3": worst3, "cards": cards,
            "rahu_good": rahu_good, "rahu_bad": rahu_bad, "signs": signs}
