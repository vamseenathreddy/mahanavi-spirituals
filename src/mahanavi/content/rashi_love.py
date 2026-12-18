"""2027 love life outlook per rashi (Telugu): one card with 12 months, each with a star rating out of 5. SAMPLE for the owner's review (Mesha first).

How a month is rated (classic gochara, counted from the Moon sign, same planet positions as the other rashi cards: Lahiri sidereal, Swiss Ephemeris,
averaged over every day of the month): Venus, the planet of love, and Jupiter, the planet of marriage and blessings, weigh most; Saturn next;
Mars, Rahu and Mercury a little. Jupiter in the 5th or 7th house from the Moon sign (love and partnership) and Venus in the 5th or 7th add a bonus.
Stars come from where the score falls among all 144 rashi-months, so every card has some 5 star and some 1 star months.
General results by Moon sign, never a personal horoscope; the card says so. Wording is warm and speaks to the reader, with no scary line.
The Telugu is proofread by the owner before anything posts."""
from __future__ import annotations

import datetime as dt
import functools

from mahanavi.content import rashi_monthly as rm
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

YEAR = 2027
GOOD = {"ven": {1, 2, 3, 4, 5, 8, 9, 11, 12}, "jup": {2, 5, 7, 9, 11}, "sat": {3, 6, 11}, "mars": {3, 6, 11}, "rahu": {3, 6, 10, 11},
        "merc": {2, 4, 6, 8, 10, 11}}
WEIGHT = {"ven": 3, "jup": 3, "sat": 2, "mars": 1, "rahu": 1, "merc": 1}
LOVE_HOUSES = {5, 7}                 # 5th: romance, 7th: partner and marriage
BONUS = {"ven": 1.0, "jup": 2.0}     # extra for these planets standing in a love house
LORD_OF_LOVE = "శుక్రుడు"

# two wordings per level, alternated by month so a card does not repeat one line
PHRASE = {
    5: ["ప్రేమలో శుభవార్త వింటారు", "మనసులు కలిసే అద్భుత సమయం"],
    4: ["అనురాగం పెరిగే నెల", "ప్రేమ మాటలు మధురంగా సాగుతాయి"],
    3: ["ప్రశాంతంగా సాగే నెల", "ఒకరినొకరు అర్థం చేసుకునే సమయం"],
    2: ["మనసు విప్పి మాట్లాడండి", "ఓపికతో బంధం నిలుస్తుంది"],
    1: ["సర్దుకుపోతే బంధం బలపడుతుంది", "మాటల్లో మృదుత్వం చూపండి"],
}


@functools.lru_cache(maxsize=2)
def scores(year: int = YEAR) -> list[list[float]]:
    """[month 0..11][rashi 0..11] average love score over the days of the month"""
    out = []
    for m in range(1, 13):
        last = (dt.date(year + (m == 12), m % 12 + 1, 1) - dt.timedelta(days=1)).day
        tot = [0.0] * 12
        for d in range(1, last + 1):
            s = rm._signs(dt.date(year, m, d))
            for r in range(12):
                v = 0.0
                for k, good in GOOD.items():
                    h = (s[k] - r) % 12 + 1
                    v += WEIGHT[k] * (1 if h in good else -1)
                    if k in BONUS and h in LOVE_HOUSES:
                        v += BONUS[k]
                tot[r] += v
        out.append([x / last for x in tot])
    return out


def _cuts(year: int) -> list[float]:
    flat = sorted(x for row in scores(year) for x in row)
    n = len(flat)
    return [flat[int(n * p)] for p in (0.10, 0.35, 0.65, 0.88)]      # 10% one star, 25% two, 30% three, 23% four, 12% five


def stars_for(score: float, year: int = YEAR) -> int:
    return 1 + sum(score >= t for t in _cuts(year))


# per-rashi lines for the two bottom blocks (Mesha written first; the others use the default until the owner has approved the format)
CARE = {0: ["తొందరపడి మాట అనేసి బాధ పడకండి, ఒక్క క్షణం ఆగి మాట్లాడండి"]}
CARE_DEFAULT = ["మనసులో మాటను ప్రేమగా, స్పష్టంగా చెప్పండి"]
REMEDY = {0: ["శుక్రవారం లక్ష్మీదేవిని పూజిస్తే ప్రేమ బంధం బలపడుతుంది", "మంగళవారం హనుమాన్ చాలీసా చదవండి"]}
REMEDY_DEFAULT = ["శుక్రవారం లక్ష్మీదేవిని పూజిస్తే ప్రేమ బంధం బలపడుతుంది"]


def build(rashi: int, year: int = YEAR) -> dict:
    sc = scores(year)
    ms = []
    for m in range(12):
        s = stars_for(sc[m][rashi], year)
        ms.append({"month_te": TE_MONTHS[m + 1], "stars": s, "score": round(sc[m][rashi], 2)})
    used = {k: 0 for k in PHRASE}
    for m in ms:
        m["phrase"] = PHRASE[m["stars"]][used[m["stars"]] % 2]
        used[m["stars"]] += 1
    order = sorted(range(12), key=lambda i: (-ms[i]["score"], i))
    low = sorted(range(12), key=lambda i: (ms[i]["score"], i))
    care = [i for i in low if ms[i]["stars"] <= 2][:2] or low[:1]
    names = lambda ix: ", ".join(ms[i]["month_te"] for i in sorted(ix))
    nm = RASHIS[rashi][0]
    facts = [f"ప్రేమ చెప్పడానికి, కొత్త పరిచయాలకు మంచి నెలలు: {names(order[:2])}",
             f"పెళ్లి మాటలకు, నిశ్చితార్థానికి అనుకూలం: {names(order[2:4])}",
             f"అన్నిటికన్నా మధురమైన నెల: {ms[order[0]]['month_te']}"]
    tips = list(CARE.get(rashi, CARE_DEFAULT))
    tips.append(f"{names(care)} {'నెలలో' if len(care) == 1 else 'నెలల్లో'} చిన్న విషయాలకు అలగకండి, మనసు విప్పి మాట్లాడండి")
    return {"rashi": rashi, "disp": nm[:-1] if nm.endswith("ం") else nm, "name_en": RASHIS[rashi][2], "year": year, "months": ms,
            "facts": facts, "tips": tips, "remedy": list(REMEDY.get(rashi, REMEDY_DEFAULT)), "love_lord": LORD_OF_LOVE}
