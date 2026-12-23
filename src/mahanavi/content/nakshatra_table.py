"""One Short for all 27 nakshatras: each star's deity, its strength and one thing to grow.

Owner, 23 Dec 2026, with a screenshot of a competitor's nakshatra table Short: "Do one short on this and show change design in our way also add any
add-ons to make this better". Only the idea of a table is taken: the words are ours and warm (a thing to grow, not a fault), and the add-ons are each
star's deity on the card plus its ruling planet and deity mantra for the description and comment. Deities and planets checked against Wikipedia's
"List of Nakshatras" on 23 Dec 2026. General traits by birth star, never a personal horoscope. The Telugu is not yet proofread by the owner.
A sample goes to him first; posting waits for his OK.
"""
from __future__ import annotations

HEAD_SMALL = "27 నక్షత్రాలు"
HEAD = "మీ నక్షత్రం బలం ఏమిటి?"
COL_NAME, COL_STRENGTH, COL_GROW = "నక్షత్రం · దేవత", "బలం", "పెంచుకోండి"
ASK = "మీ నక్షత్రం కామెంట్ చేయండి"
CTA = "సబ్‌స్క్రైబ్ చేసి బెల్ నొక్కండి"
TITLE = "మీ నక్షత్రం బలం ఏమిటి? ✨ 27 నక్షత్రాలు, దేవతలు | Nakshatra Strengths"
TITLE_EN = "Your Nakshatra: Strength, Deity and One Thing to Grow (All 27)"
PER_PAGE = 9

# name, deity, strength, thing to grow, ruling planet, deity mantra
ROWS = (
    ("అశ్విని", "అశ్విని దేవతలు", "సేవాగుణం", "ఓపిక", "కేతువు", "ఓం అశ్విభ్యాం నమః"),
    ("భరణి", "యముడు", "సహనం", "పట్టువిడుపు", "శుక్రుడు", "ఓం యమాయ నమః"),
    ("కృత్తిక", "అగ్ని", "స్పష్టత", "మృదుత్వం", "సూర్యుడు", "ఓం అగ్నయే నమః"),
    ("రోహిణి", "బ్రహ్మ", "అభివృద్ధి", "మితం", "చంద్రుడు", "ఓం బ్రహ్మణే నమః"),
    ("మృగశిర", "చంద్రుడు", "జిజ్ఞాస", "స్థిరత్వం", "కుజుడు", "ఓం సోమాయ నమః"),
    ("ఆర్ద్ర", "రుద్రుడు", "విశ్లేషణ", "ప్రశాంతత", "రాహువు", "ఓం రుద్రాయ నమః"),
    ("పునర్వసు", "అదితి", "ఆశావాదం", "ఏకాగ్రత", "గురువు", "ఓం అదిత్యై నమః"),
    ("పుష్యమి", "బృహస్పతి", "పోషణ", "విశ్రాంతి", "శని", "ఓం బృహస్పతయే నమః"),
    ("ఆశ్లేష", "సర్పదేవతలు", "సూక్ష్మబుద్ధి", "నమ్మకం", "బుధుడు", "ఓం సర్పేభ్యో నమః"),
    ("మఖ", "పితృదేవతలు", "సంప్రదాయం", "వినయం", "కేతువు", "ఓం పితృభ్యో నమః"),
    ("పుబ్బ", "భగుడు", "సంతోషం", "క్రమశిక్షణ", "శుక్రుడు", "ఓం భగాయ నమః"),
    ("ఉత్తర", "అర్యముడు", "నిజాయితీ", "సర్దుబాటు", "సూర్యుడు", "ఓం అర్యమ్ణే నమః"),
    ("హస్త", "సూర్యుడు", "హస్తకళ", "నిశ్చింత", "చంద్రుడు", "ఓం సవిత్రే నమః"),
    ("చిత్త", "విశ్వకర్మ", "సృజన", "సంతృప్తి", "కుజుడు", "ఓం విశ్వకర్మణే నమః"),
    ("స్వాతి", "వాయువు", "స్వతంత్రత", "నిశ్చయం", "రాహువు", "ఓం వాయవే నమః"),
    ("విశాఖ", "ఇంద్రాగ్నులు", "లక్ష్యసాధన", "సంయమనం", "గురువు", "ఓం ఇంద్రాగ్నిభ్యాం నమః"),
    ("అనూరాధ", "మిత్రుడు", "స్నేహం", "స్వావలంబన", "శని", "ఓం మిత్రాయ నమః"),
    ("జ్యేష్ఠ", "ఇంద్రుడు", "నాయకత్వం", "వినడం", "బుధుడు", "ఓం ఇంద్రాయ నమః"),
    ("మూల", "నిరృతి", "పరిశోధన", "నిదానం", "కేతువు", "ఓం నిరృతయే నమః"),
    ("పూర్వాషాఢ", "జలదేవతలు", "ఉత్సాహం", "పరిశీలన", "శుక్రుడు", "ఓం అద్భ్యో నమః"),
    ("ఉత్తరాషాఢ", "విశ్వేదేవతలు", "ధర్మనిష్ఠ", "సరదా", "సూర్యుడు", "ఓం విశ్వేభ్యో దేవేభ్యో నమః"),
    ("శ్రవణం", "విష్ణువు", "శ్రద్ధ", "భావప్రకటన", "చంద్రుడు", "ఓం విష్ణవే నమః"),
    ("ధనిష్ఠ", "అష్టవసువులు", "ఉదారత", "పొదుపు", "కుజుడు", "ఓం వసుభ్యో నమః"),
    ("శతభిషం", "వరుణుడు", "పరిష్కారం", "పంచుకోవడం", "రాహువు", "ఓం వరుణాయ నమః"),
    ("పూర్వాభాద్ర", "అజైకపాదుడు", "సంకల్పం", "సమతుల్యం", "గురువు", "ఓం అజైకపదే నమః"),
    ("ఉత్తరాభాద్ర", "అహిర్బుధ్న్యుడు", "గాంభీర్యం", "చొరవ", "శని", "ఓం అహిర్బుధ్న్యాయ నమః"),
    ("రేవతి", "పూషుడు", "దయ", "వివేకం", "బుధుడు", "ఓం పూష్ణే నమః"),
)


def pages() -> list[list[tuple]]:
    return [list(ROWS[i:i + PER_PAGE]) for i in range(0, len(ROWS), PER_PAGE)]


def mantra_lines() -> list[str]:
    """one line per star for the description or the first comment: planet and the deity's mantra"""
    return [f"{name}: అధిపతి {lord}, {mantra}" for name, _deity, _s, _g, lord, mantra in ROWS]
