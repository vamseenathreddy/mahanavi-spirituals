"""Titles of the 2027 love life Shorts (one per rashi). PROPOSED for the owner's approval: nothing posts from here yet.

Owner 2026-12-18: spoken Telugu, not dramatic, ending the way people talk ("ఏ నెలలో శుభవార్త వినబోతున్నారు?"), with the English name in the title.
Format: Telugu part | English | Mahanavi Spirituals (100 characters at most in all). Every rashi has its own wording, so the twelve do not read alike in
Studio and the feed. Rashis whose best month is only 4 stars on the card (Karkataka, Simha, Kanya, Vruschika, Dhanussu) get a plain question that
promises nothing. The Telugu is proofread by the owner before anything posts."""
from __future__ import annotations

BRAND = "Mahanavi Spirituals"
ENGLISH = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
TELUGU = [
    "మేష రాశి వారు ఏ నెలలో శుభవార్త వినబోతున్నారు?",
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


def title(rashi: int) -> str:
    return f"{TELUGU[rashi]} | {ENGLISH[rashi]} Rasi Love 2027 | {BRAND}"
