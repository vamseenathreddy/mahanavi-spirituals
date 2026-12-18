"""YouTube title, description and hashtags for the 2027 BUSINESS Short of ONE rashi (owner 2026-12-18).

The 2027 yearly rashi Shorts already on the channel are titled "{rashi} రాశి 2027 ఫలితాలు | Aries Rasi 2027 Yearly Horoscope Telugu #Shorts" and
describe 12 star rows. The business Short must not match them: its title is a business question (which month pays, in the owner's words "change
completely, as a business point of view", year 2027 kept), it has no "ఫలితాలు / ఫలాలు / Horoscope / Phalalu" words, and the description is
built around businesses, rating tiers and precautions. tests/test_rashi_business.py checks that the two never overlap (titles, duplicate-guard
needles and word sequences in the descriptions).

Rules that hold for every description: no links, no "tomorrow", no promise about how often the series posts, and a plain note that these
are general guidance by Moon sign, not financial advice.

    python -m mahanavi.content.rashi_business_seo --rashi 0
"""
from __future__ import annotations

import argparse

from mahanavi.content import rashi_business as rb
from mahanavi.content import rashi_year as ry
from mahanavi.content.alert_seo import ShortSeoContent

YEAR = ry.YEAR
SERIES = "రాశి వారీగా వ్యాపారం 2027 | Business by Rashi 2027"
SERIES_DESC = "2027 లో 12 రాశుల వారికి ఏ వ్యాపారం కలిసొస్తుంది, ఏ నెలలో లాభాలు, ఎప్పుడు జాగ్రత్త. Business guide by rashi for 2027, in Telugu."
TRANSLIT = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
SUBSCRIBE = "మీ రాశి వ్యాపార అంచనాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
ENGAGE = "మీరు ఏ వ్యాపారం చేస్తున్నారో, లేదా మొదలుపెట్టాలనుకుంటున్నారో కామెంట్ చేయండి."
DISCLAIMER = ("ఈ అంచనాలు గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే. "
              "వ్యాపారం, పెట్టుబడి నిర్ణయాలకు మీ సొంత లెక్కలు, నిపుణుల సలహా ముఖ్యం.")
STAR_WORD = {5: "5 నక్షత్రాలు", 4: "4 నక్షత్రాలు", 3: "3 నక్షత్రాలు", 2: "2 నక్షత్రాలు", 1: "1 నక్షత్రం"}
# what each rating means for a business, the same ideas as the lines on the card
TIER_NOTE = {5: "విస్తరణకు అనుకూలం", 4: "లాభాలు పెరిగే నెలలు", 3: "స్థిరంగా సాగే నెలలు", 2: "ఆచితూచి అడుగులు", 1: "పెద్ద నిర్ణయాలు ఆలస్యం చేయండి"}


def labels(rashi: int) -> tuple[str, str]:
    """(needle, title). The needle is what a duplicate guard looks for in the channel's recent titles; it never occurs in a yearly rashi title."""
    d = rb.one(rashi)
    needle = f"{d['disp']} రాశి వారి వ్యాపారంలో లాభాల నెల"
    return needle, f"{YEAR} లో {needle} ఏది? | {TRANSLIT[rashi]} Rasi Business"


def _months_by_stars(d: dict) -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    for m in d["months"]:
        out.setdefault(m["stars"], []).append(m["month_te"])
    return out


def build_seo(rashi: int) -> ShortSeoContent:
    d = rb.one(rashi)
    _needle, title = labels(rashi)
    tiers = _months_by_stars(d)
    best = max(range(12), key=lambda i: (d["months"][i]["score"], i))          # the month the video saves for last
    rows = [f"{STAR_WORD[s]} ({TIER_NOTE[s]}): {', '.join(tiers[s])}" for s in sorted(tiers, reverse=True)]
    te = [
        f"{YEAR} లో {d['disp']} రాశి వారి వ్యాపారం ఎలా ఉంటుంది? ఏ వ్యాపారం కలిసొస్తుంది, ఏ నెలలో లాభాలు పెరుగుతాయి, ఎప్పుడు జాగ్రత్త పడాలి? "
        "నెలవారీ వ్యాపార రేటింగ్ కూడా ఈ వీడియోలో చూడండి.",
        f"సరిపోయే వ్యాపారాలు: {'; '.join(d['business'])}\nరాశి అధిపతి: {d['lord']}",
        "నెలవారీ వ్యాపార రేటింగ్:\n" + "\n".join(rows) + f"\nవ్యాపారానికి బెస్ట్ నెల: {d['months'][best]['month_te']}",
        "తీసుకోవాల్సిన జాగ్రత్తలు:\n" + "\n".join(f"• {t}" for t in d["tips"]),
        "ఎవరితో జాగ్రత్తగా ఉండాలి:\n" + "\n".join(f"• {t}" for t in d["people"]),
        f"{ENGAGE}\n{SUBSCRIBE}",
        DISCLAIMER,
    ]
    tr, en = TRANSLIT[rashi], d["name_en"]
    english = (f"{tr} ({en}) rashi business outlook for {YEAR}, in Telugu: the businesses that suit this sign, every month scored from 1 to 5 stars, "
               "the best month to expand or start something new, and the precautions to take. The scores follow the gochara of Rahu, Ketu, Saturn and "
               "Jupiter through the year, counted from the Moon sign. General guidance only, not financial or investment advice.")
    words = (f"{d['disp']} రాశి వ్యాపారం {YEAR}, {d['disp']} రాశి వారికి ఏ వ్యాపారం కలిసొస్తుంది, రాశి ప్రకారం వ్యాపారం, {YEAR} లో వ్యాపారం మొదలుపెట్టడానికి మంచి నెల, "
             f"{tr} rasi business ideas {YEAR}, {en} business {YEAR} telugu, best month to start business {YEAR} telugu")
    desc = "\n\n".join(te) + f"\n\n{english}\n\nSearch: {words}"
    return ShortSeoContent(title=title, description=desc,
                           hashtags=["#Shorts", "#వ్యాపారం", f"#{d['disp']}రాశి", f"#Business{YEAR}", "#TeluguBusiness", "#MahanaviSpirituals"])


def main(argv=None) -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rashi", type=int, default=0)
    a = ap.parse_args(argv)
    seo = build_seo(a.rashi)
    print(seo.title)
    print()
    print(seo.full_caption())


if __name__ == "__main__":
    main()
