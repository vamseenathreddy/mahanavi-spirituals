"""Titles of the 2027 love life Shorts (one per rashi). PROPOSED for the owner's approval: nothing posts from here yet.

Owner 2026-12-18: spoken Telugu, not dramatic, ending the way people talk ("ఏ నెలలో శుభవార్త వినబోతున్నారు?"), with the English name in the title.
Format: Telugu part | English | Mahanavi Spirituals (100 characters at most in all). Every rashi has its own wording, so the twelve do not read alike in
Studio and the feed. Rashis whose best month is only 4 stars on the card (Karkataka, Simha, Kanya, Vruschika, Dhanussu) get a plain question that
promises nothing. The Telugu is proofread by the owner before anything posts."""
from __future__ import annotations

BRAND = "Mahanavi Spirituals"
ENGLISH = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
TELUGU = [
    "మేష రాశి వారు ఏ నెలలో ప్రేమ శుభవార్త వినబోతున్నారు?",
    "వృషభ రాశి వారి ప్రేమ జీవితం 2027లో ఎలా ఉంటుంది?",
    "మిథున రాశి వారికి ప్రేమ, పెళ్లి ఎప్పుడు కుదురుతుంది?",
    "కర్కాటక రాశి వారి ప్రేమలో మంచి నెల ఏది?",
    "సింహ రాశి వారి ప్రేమ 2027లో ఎలా సాగుతుంది?",
    "కన్య రాశి వారికి ప్రేమ ఎప్పుడు కలిసి వస్తుంది?",
    "తుల రాశి వారు ఏ నెలలో ప్రేమ శుభవార్త వింటారు?",
    "వృశ్చిక రాశి వారి ప్రేమలో మధురమైన నెల ఏది?",
    "ధనుస్సు రాశి వారికి ప్రేమ ఏ నెలలో కలిసి వస్తుంది?",
    "మకర రాశి వారికి ప్రేమ, పెళ్లి యోగం ఎప్పుడు?",
    "కుంభ రాశి వారు ప్రేమలో శుభవార్త ఎప్పుడు వింటారు?",
    "మీన రాశి వారు ఏ నెలలో ప్రేమ శుభవార్త వినబోతున్నారు?",
]


# Owner 2026-12-18: the two rashis with the best love life on the cards get the "wonderful love life is waiting for you" title. Picked by the average
# stars of the 12 months, then the number of 5 star months (Makara 3.5 and five 5-star months, Meena 3.5 and four; Vruschika also 3.5 but has none).
# A test keeps this list equal to what the data says.
BEST = (9, 11)
BEST_TELUGU = "{name} రాశి వారికి అద్భుతమైన ప్రేమ జీవితం 2027లో ఎదురుచూస్తుంది"
NAMES_TE = ["మేష", "వృషభ", "మిథున", "కర్కాటక", "సింహ", "కన్య", "తుల", "వృశ్చిక", "ధనుస్సు", "మకర", "కుంభ", "మీన"]


# Owner 2026-12-18: two rashis get a gentle "be careful in love matters" title. They are the two with the lowest average stars on their cards (Simha,
# Karkataka and Dhanussu all average 2.6; the sum of the monthly scores decides: Simha -29.0, Karkataka -28.0, Dhanussu -23.9). Warm wording, no fear.
CAUTION = (3, 4)
CAUTION_TELUGU = "{name} రాశి వారు 2027లో ప్రేమ వ్యవహారాలలో జాగ్రత్త"


# Owner 2026-12-18: two rashis in the middle of the ranking get a "it is average, step carefully" title: the 6th and 7th of 12 by the same order as
# above (average stars, then the sum of the monthly scores): Kumbha 3.2 and Mithuna 2.8.
MIDDLE = (2, 10)
MIDDLE_TELUGU = "{name} రాశి ప్రేమ మధ్యస్థంగా ఉంది, ఆచితూచి అడుగు వేయండి 2027"


def title(rashi: int) -> str:
    if rashi in MIDDLE:
        return f"{MIDDLE_TELUGU.format(name=NAMES_TE[rashi])} | {ENGLISH[rashi]} Love | {BRAND}"
    if rashi in CAUTION:
        return f"{CAUTION_TELUGU.format(name=NAMES_TE[rashi])} | {ENGLISH[rashi]} Rasi Love 2027 | {BRAND}"
    if rashi in BEST:
        return f"{BEST_TELUGU.format(name=NAMES_TE[rashi])} | {ENGLISH[rashi]} Love | {BRAND}"
    return f"{TELUGU[rashi]} | {ENGLISH[rashi]} Rasi Love 2027 | {BRAND}"
