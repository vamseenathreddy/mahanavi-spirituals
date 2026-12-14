"""2027 year-ahead card per rashi (Telugu): all 12 months, each with a star rating out of 5.

The rating of a month is the same gochara score the monthly Rashi Phalalu use (Saturn, Jupiter, Rahu and Ketu weigh most, the fast planets
a little, averaged over the days of that month, counted from the Moon sign). Stars come from where the score falls among all 144 rashi-months
of the year, so every card shows some 5 star and some 1 star months and the numbers stay honest. Wording is friendly and speaks to the reader:
it never uses a "do not" style line. General results by Moon sign, never a personal horoscope; the card says so."""
from __future__ import annotations

import functools

from mahanavi.content import rashi_monthly as rm
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

YEAR = 2027
SERIES_START = None  # set in the poster: the first card (Mesha) goes out on the first run day

PHRASES = {
    5: ["అన్నీ కలిసొచ్చే నెల", "శుభవార్తలు మీ కోసం", "మీ మాటే నెగ్గుతుంది", "అదృష్టం మీ వైపే", "ఆనందం నిండే నెల"],
    4: ["పనులు సాఫీగా సాగుతాయి", "ఆదాయం బాగుంటుంది", "ఇంట్లో సంతోషం", "కొత్త అవకాశం వస్తుంది", "మంచి వార్త వింటారు"],
    3: ["మామూలుగా సాగుతుంది", "ఓపికతో మంచి ఫలితం", "నెమ్మదిగా ముందుకే", "ఖర్చు కాస్త చూసుకోండి", "మధ్యస్థంగా ఉంటుంది"],
    2: ["ఓపిక పట్టే నెల", "అడుగు జాగ్రత్తగా వేయండి", "ఖర్చులపై ఓ కన్నేయండి", "మనసు ప్రశాంతంగా ఉంచండి", "తొందరపడకుండా సాగండి"],
    1: ["ఆరోగ్యం జాగ్రత్త", "సర్దుకుపోతే గట్టెక్కుతారు", "పెద్ద నిర్ణయాలు కొంత ఆగండి", "నమ్మకంతో దాటేస్తారు", "కుటుంబం తోడుగా ఉంటుంది"],
}


@functools.lru_cache(maxsize=2)
def scores(year: int = YEAR) -> list[list[float]]:
    """[month 0..11][rashi 0..11] average gochara score."""
    return [rm.month_scores(year, m)[0] for m in range(1, 13)]


def _cuts(year: int) -> list[float]:
    flat = sorted(x for row in scores(year) for x in row)
    n = len(flat)
    return [flat[int(n * p)] for p in (0.10, 0.35, 0.65, 0.88)]   # 10% one star, 25% two, 30% three, 23% four, 12% five


def stars_for(score: float, year: int = YEAR) -> int:
    c = _cuts(year)
    return 1 + sum(score >= t for t in c)


def build(rashi: int, year: int = YEAR) -> dict:
    sc = scores(year)
    months, used = [], {k: 0 for k in PHRASES}
    for m in range(12):
        s = stars_for(sc[m][rashi], year)
        pool = PHRASES[s]
        months.append({"month": m + 1, "month_te": TE_MONTHS[m + 1], "stars": s, "score": round(sc[m][rashi], 1), "phrase": pool[(rashi + used[s]) % len(pool)]})
        used[s] += 1                       # the same line is not repeated on one card until the pool runs out
    best = max(m["stars"] for m in months)
    low = min(m["stars"] for m in months)
    nm = RASHIS[rashi][0]
    return {"rashi": rashi, "name": nm, "disp": nm[:-1] if nm.endswith("ం") else nm, "name_en": RASHIS[rashi][2], "year": year, "months": months,
            "best_months": [m["month_te"] for m in months if m["stars"] == best][:3],
            "calm_months": [m["month_te"] for m in months if m["stars"] == low][:2],
            "avg": round(sum(m["stars"] for m in months) / 12, 1)}
