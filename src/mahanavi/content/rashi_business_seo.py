"""YouTube title, description and hashtags for the 2027 BUSINESS Short of ONE rashi (owner 2026-12-18).

The 2027 yearly rashi Shorts already on the channel are titled "{rashi} రాశి 2027 ఫలితాలు | Aries Rasi 2027 Yearly Horoscope Telugu #Shorts" and
describe 12 star rows. The business Short must not match them: year 2027 kept, none of the "ఫలితాలు / ఫలాలు / Horoscope / Phalalu" words, and the
description is built around businesses, rating tiers and precautions. tests/test_rashi_business.py checks that the two never overlap (titles,
duplicate-guard needles and word sequences in the descriptions).

Titles: Mesha went out on 18 Dec 2026 with a business question ("which month is the profit month?") and keeps it. For every other rashi the owner
asked, on 18 Dec 2026 at 14:57 IST, for luck titles, in his words "me rasivariki adrushtam gattiga kodutundi" and "laksmidevi talupu
tattinatle": "2027లో వృషభ రాశికి అదృష్టం గట్టిగా కొడుతుంది! లక్ష్మీదేవి తలుపు తట్టినట్లే". The channel name is added after it (22 characters), so the
title stays within 78 characters; the English search words live in the description, the tags and the English localization.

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
# One line per rating, worded for a business like the lines on the card, in the owner's format "విస్తరణకు అనుకూల కాలం: జూలై" (2026-12-18)
TIER_LINE = {5: "విస్తరణకు అనుకూల కాలం", 4: "లాభాలు పెరిగే కాలం", 3: "స్థిరంగా సాగే కాలం", 2: "ఆచితూచి అడుగులు వేయాల్సిన కాలం",
             1: "పెద్ద నిర్ణయాలు ఆలస్యం చేయాల్సిన కాలం"}

# English mirror of everything the Telugu description says, for English search and for the English localization (owner 2026-12-18: "more text
# in English also in description, best SEO"). Every entry is keyed or aligned to the Telugu source, and tests/test_rashi_business.py fails if a
# Telugu line has no English twin.
MONTH_EN = {"జనవరి": "January", "ఫిబ్రవరి": "February", "మార్చి": "March", "ఏప్రిల్": "April", "మే": "May", "జూన్": "June", "జూలై": "July",
            "ఆగస్టు": "August", "సెప్టెంబర్": "September", "అక్టోబర్": "October", "నవంబర్": "November", "డిసెంబర్": "December"}
LORD_EN = ["Kuja (Mars)", "Shukra (Venus)", "Budha (Mercury)", "Chandra (Moon)", "Surya (Sun)", "Budha (Mercury)", "Shukra (Venus)",
           "Kuja (Mars)", "Guru (Jupiter)", "Shani (Saturn)", "Shani (Saturn)", "Guru (Jupiter)"]
BIZ_EN = [                      # aligned item by item with rashi_business.one(r)["business"]
    ["engineering and fabrication", "construction", "real estate", "vehicles and machinery", "fitness and sports"],
    ["gold and jewellery", "textiles and clothing", "food business"],
    ["online business", "media", "trading"],
    ["hotels", "dairy products", "catering"],
    ["consulting", "events", "government contracts"],
    ["medical services", "accounting", "the service sector"],
    ["fashion", "beauty", "interior design"],
    ["pharmacy", "research", "insurance"],
    ["education", "travel", "financial advisory"],
    ["manufacturing", "agriculture", "transport and logistics"],
    ["IT", "electronics", "tech services"],
    ["spiritual services", "health and wellness", "food products"],
]
TIP_EN = {
    "పెట్టుబడికి ముందు లెక్కలు చూసుకోండి": "check your numbers before you invest",
    "ఖర్చులను ప్లాన్ ప్రకారం ఉంచండి": "keep expenses on a plan",
    "ఒప్పందాలను రాతపూర్వకంగా చేసుకోండి": "put every agreement in writing",
    "చేతిలో కొంత నగదు నిల్వ ఉంచుకోండి": "keep some cash in hand",
    "భాగస్వాములతో స్పష్టంగా మాట్లాడండి": "speak clearly with your partners",
    "చిన్న వివరాలను రెండుసార్లు చూడండి": "check small details twice",
    "పెద్ద నిర్ణయాలకు సలహా తీసుకోండి": "take advice before big decisions",
    "అప్పు తీసుకునే ముందు బాగా ఆలోచించండి": "think well before you borrow",
    "ఒక్కో పని పూర్తి చేస్తూ ముందుకు సాగండి": "finish one task at a time",
    "ఆరోగ్యాన్ని, విశ్రాంతిని చూసుకోండి": "look after your health and rest",
    "కొత్త సాంకేతికతను ముందు పరీక్షించండి": "test new technology before you rely on it",
    "లాభాలను సురక్షితంగా దాచుకోండి": "keep your profits safe",
}
PEOPLE_EN = {
    "తొందరపెట్టి వెంటనే సంతకం కోరే వారితో జాగ్రత్తగా ఉండండి": "people who rush you to sign at once",
    "తక్కువ సమయంలో ఎక్కువ లాభం అని ఆశ చూపే వారితో జాగ్రత్తగా ఉండండి": "people who promise big profit in a short time",
    "తొందరపెట్టి నిర్ణయాలు తీసుకోమనే వారితో జాగ్రత్తగా ఉండండి": "people who push you into hasty decisions",
    "ఒప్పందాలను రాతపూర్వకంగా చేయని వారితో జాగ్రత్తగా ఉండండి": "people who will not put agreements in writing",
}


HOOK_LUCK = "అదృష్టం గట్టిగా కొడుతుంది!"            # owner 2026-12-18: "me rasivariki adrushtam gattiga kodutundi"
HOOK_LAKSHMI = "లక్ష్మీదేవి తలుపు తట్టినట్లే"          # owner 2026-12-18: "laksmidevi talupu tattinatle"
QUESTION_TITLE_RASHIS = {0}                         # Mesha is already public with the question title: it keeps it and the guards must still know it


def question_needle(rashi: int) -> str:
    """The first title style (the business question); what the duplicate guards look for to recognise a Short posted with it."""
    return f"{rb.one(rashi)['disp']} రాశి వారి వ్యాపారంలో లాభాల నెల"


def labels(rashi: int) -> tuple[str, str]:
    """(needle, title). The needle is what a duplicate guard looks for in the channel's recent titles; it never occurs in a yearly rashi title."""
    d = rb.one(rashi)
    if rashi in QUESTION_TITLE_RASHIS:
        needle = question_needle(rashi)
        return needle, f"{YEAR} లో {needle} ఏది? | {TRANSLIT[rashi]} Rasi Business"
    return f"{d['disp']} రాశికి {HOOK_LUCK[:-1]}", f"{YEAR}లో {d['disp']} రాశికి {HOOK_LUCK} {HOOK_LAKSHMI}"


# 2026-12-18 15:46 IST (owner): "You kept all title adrustam gattiga only ?". The 11 luck titles were one sentence with only the rashi name changed,
# and Studio and the Shorts feed cut a title after its first words, so every Short showed the same opening. Each rashi from Vrushabha now has its OWN
# title in the same style (the owner's two lines in a different order or form), shown to the owner before it goes on the live videos
# (scripts/retitle_rashi_business.py). Karkataka, Simha, Kanya and Dhanussu, whose best month on the card is only 3 or 4 stars, get a "which month"
# question instead of a promise that luck hits hard.
TITLE_STYLES = {
    "luck_lakshmi": f"{YEAR}లో {{R}} రాశికి {HOOK_LUCK} {HOOK_LAKSHMI}",                  # the first luck title, as posted
    "lakshmi_first": f"{{R}} రాశి వారికి {HOOK_LAKSHMI}! {YEAR} వ్యాపారంలో అదృష్టం",
    "your_rashi": f"మీ {{R}} రాశికి {YEAR}లో {HOOK_LUCK} వ్యాపారంలో లాభాల నెల ఇదే",
    "lakshmi_lead": f"{HOOK_LAKSHMI}! {YEAR}లో {{R}} రాశి వారికి వ్యాపారంలో అదృష్టం",
    "luck_which_month": f"{{R}} రాశి వారికి {YEAR}లో {HOOK_LUCK} ఏ నెలలో లాభాలు?",
    "lakshmi_month": f"{YEAR}లో {{R}} రాశికి లక్ష్మీదేవి తలుపు తట్టే నెల ఏది?",
    "luck_month": f"{YEAR}లో {{R}} రాశి వారికి అదృష్టం కలిసొచ్చే నెల ఏది?",
}
VARIANT_STYLE = {1: "luck_lakshmi", 2: "lakshmi_first", 3: "lakshmi_month", 4: "luck_month", 5: "lakshmi_month", 6: "your_rashi",
                 7: "lakshmi_lead", 8: "luck_month", 9: "your_rashi", 10: "lakshmi_first", 11: "luck_which_month"}


def variant_title(rashi: int) -> str | None:
    """The Telugu part of this rashi's OWN title (the channel name is added after it); None for Mesha, which keeps the question title."""
    style = VARIANT_STYLE.get(rashi)
    return TITLE_STYLES[style].replace("{R}", rb.one(rashi)["disp"]) if style else None


def needles(rashi: int) -> list[str]:
    """Every needle that means "this rashi's business Short is already on the channel": the first luck title, the question title (Mesha) and
    the rashi's own title. The Short may carry any of them, depending on whether the own title has been put on the live video yet."""
    own = variant_title(rashi)
    return list(dict.fromkeys([labels(rashi)[0], question_needle(rashi), *([own] if own else [])]))


def _months_by_stars(d: dict) -> dict[int, list[str]]:
    out: dict[int, list[str]] = {}
    for m in d["months"]:
        out.setdefault(m["stars"], []).append(m["month_te"])
    return out


def _en_list(items: list[str]) -> str:
    """'a, b and c'; items that already contain 'and' (engineering and fabrication) are joined with semicolons like the Telugu line."""
    if any(" and " in i for i in items):
        return "; ".join(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def _en_months(d: dict, keep) -> list[str]:
    return [MONTH_EN[m["month_te"]] for m in d["months"] if keep(m["stars"])]


def english_title(rashi: int) -> str:
    """Title shown to viewers whose YouTube language is English (the English localization)."""
    return f"{TRANSLIT[rashi]} Rasi {YEAR} Business: Luck Hits Hard, Goddess Lakshmi Knocks at Your Door (Telugu)"


def english_block(rashi: int, d: dict) -> str:
    """The English half of the description: headline, quick answers, how the video reads, the scoring basis and a plain disclaimer."""
    tr, en = TRANSLIT[rashi], d["name_en"]
    best = max(range(12), key=lambda i: (d["months"][i]["score"], i))
    best_en = MONTH_EN[d["months"][best]["month_te"]]
    biz = _en_list([BIZ_EN[rashi][i] for i in range(len(d["business"]))])
    strong, slow = _en_months(d, lambda x: x >= 4), _en_months(d, lambda x: x <= 2)
    tips = [TIP_EN[t] for t in d["tips"][:-1]]                                       # the last Telugu tip is the care-months line
    tips.append(f"plan big expenses with care in {_en_list([MONTH_EN[m] for m in d['care_months']])}")
    people = [PEOPLE_EN[t] for t in d["people"]]
    quick = [f"Best month for business in {YEAR}: {best_en}."]
    if strong:
        quick.append(f"Strong months for profit and growth (4 to 5 stars): {_en_list(strong)}.")
    if slow:
        quick.append(f"Months to go slowly (1 to 2 stars): {_en_list(slow)}.")
    quick += [f"Businesses that suit {tr} rasi: {biz}.", f"Ruling planet of {tr} rasi: {LORD_EN[rashi]}.",
              f"Precautions: {'; '.join(tips)}.", f"Be careful with: {'; '.join(people)}."]
    return (
        f"{tr.upper()} RASI ({en.upper()}) BUSINESS HOROSCOPE {YEAR} IN TELUGU\n\n"
        f"Which is the best month for {tr} rasi, the {en} Moon sign, to start, expand or invest in a business in {YEAR}? This Short is a month by month "
        f"business forecast in Telugu: the businesses that suit {tr} rasi, its ruling planet, the best month for profit, the months that need care, "
        "and simple precautions you can use in your shop, company or startup.\n\n"
        "Quick answers\n" + "\n".join(f"• {q}" for q in quick) + "\n\n"
        f"How to read the video: all twelve months of {YEAR} fly in one by one with a star score, the weakest first, and the best business month "
        "lands last, so watch till the end. Once a star is placed it stays put, so you can pause and read.\n\n"
        "How the months are scored: from the gochara, the movement of Rahu, Ketu, Saturn and Jupiter through the year, counted from the Moon sign. "
        "Find your Moon sign (janma rasi) from your birth details and read your own rasi.\n\n"
        f"Tell us in the comments which business you run or want to start, and share this Short with a friend in business. Subscribe to Mahanavi "
        f"Spirituals and press the bell icon for all notifications to get the business guide of every other rasi too.\n\n"
        "General guidance only, not a personal horoscope and not financial or investment advice. Take business and investment decisions with your own "
        "numbers and professional advice."
    )


def build_seo(rashi: int) -> ShortSeoContent:
    d = rb.one(rashi)
    _needle, title = labels(rashi)
    tiers = _months_by_stars(d)
    best = max(range(12), key=lambda i: (d["months"][i]["score"], i))          # the month the video saves for last
    rows = [f"{TIER_LINE[s]}: {', '.join(tiers[s])}" for s in sorted(tiers, reverse=True)]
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
    words = (f"{d['disp']} రాశి వ్యాపారం {YEAR}, {d['disp']} రాశి వారికి ఏ వ్యాపారం కలిసొస్తుంది, రాశి ప్రకారం వ్యాపారం, {YEAR} లో వ్యాపారం మొదలుపెట్టడానికి మంచి నెల, "
             f"{tr} rasi business {YEAR}, {tr} rashi business ideas {YEAR}, {en} business {YEAR} telugu, {en} business astrology {YEAR}, "
             f"best month to start a business in {YEAR} telugu, lucky month for business {YEAR}, rasi wise business guide telugu, telugu business astrology")
    desc = "\n\n".join(te) + f"\n\n{english_block(rashi, d)}\n\nSearch: {words}"
    return ShortSeoContent(title=title, description=desc,
                           hashtags=["#Shorts", "#వ్యాపారం", f"#{d['disp']}రాశి", f"#Business{YEAR}", "#TeluguBusiness", "#MahanaviSpirituals"])


def localizations(rashi: int) -> dict[str, dict[str, str]]:
    """English title and description for viewers whose YouTube language is English (the Telugu text stays the default)."""
    d = rb.one(rashi)
    return {"en": {"title": english_title(rashi), "description": f"{english_block(rashi, d)}\n\n#Shorts #Business{YEAR} #TeluguBusiness #MahanaviSpirituals"}}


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
