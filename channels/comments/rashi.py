"""Answers rasi names under the two "which two rasis make a pair" videos (owner, 30 Dec: reply automatically).

Only what the two videos said is repeated; nothing new is predicted.
"""
from __future__ import annotations

import re

MARKS = ("సరిజోడి", "రాశుల జంట", "రాశులు కలిస్తే")  # words in the two videos' captions
VIDEOS = ("DhdHZMkRDML", "NCwelMn1fX4")

# name as we write it, its "to X" form, then every spelling a viewer types
SIGNS = [
    ("మేషం", "మేషానికి", "మేష మేషం mesha mesham aries"),
    ("వృషభం", "వృషభానికి", "వృషభ వృషభం vrushabha vrishabha vrushabham vrishabham taurus"),
    ("మిథునం", "మిథునానికి", "మిథున మిథునం mithuna mithunam midhuna midhunam gemini"),
    ("కర్కాటకం", "కర్కాటకానికి", "కర్కాటక కర్కాటకం karkataka karkatakam kataka katakam cancer"),
    ("సింహం", "సింహానికి", "సింహ సింహం simha simham leo"),
    ("కన్య", "కన్యకి", "కన్య కన్యా kanya virgo"),
    ("తుల", "తులకి", "తుల తులా tula thula tulaa thulaa libra"),
    ("వృశ్చికం", "వృశ్చికానికి", "వృశ్చిక వృశ్చికం vrushchika vrischika vruschika vruchika vruchikam vrushchikam vrischikam scorpio"),
    ("ధనుస్సు", "ధనుస్సుకి", "ధనుస్సు ధను ధనస్సు dhanu dhanus dhanassu dhanussu sagittarius"),
    ("మకరం", "మకరానికి", "మకర మకరం makara makaram capricorn"),
    ("కుంభం", "కుంభానికి", "కుంభ కుంభం kumbha kumbham kumba kumbam aquarius"),
    ("మీనం", "మీనానికి", "మీన మీనం meena meenam mina pisces"),
]
PAIRS = [("మేషం", "మిథునం"), ("వృషభం", "కర్కాటకం"), ("సింహం", "తుల"), ("కన్య", "వృశ్చికం"), ("ధనుస్సు", "కుంభం"),
         ("మకరం", "మీనం"), ("మేషం", "కుంభం"), ("వృషభం", "మీనం"), ("మిథునం", "సింహం"), ("కర్కాటకం", "కన్య"),
         ("తుల", "ధనుస్సు"), ("వృశ్చికం", "మకరం")]
NAMES = {w: name for name, _, spellings in SIGNS for w in spellings.split()}
DATIVE = {name: to for name, to, _ in SIGNS}
SKIP = set("and & rasi rashi raasi raashi varu rasulu jodi pair matching sir madam anna andi garu plz pls please "
           "cheppandi chepandi మరియు రాశి రాశులు వారు జంట జోడి అండి గారు సార్ చెప్పండి".split())


def ours(link: str, caption: str) -> bool:
    return any(v in link for v in VIDEOS) or any(m in caption for m in MARKS)


def partners(name: str) -> str:
    return ", ".join(b if a == name else a for a, b in PAIRS if name in (a, b))


def reply(text: str) -> str:
    """The answer when the comment is only one or two rasi names (plus filler words), else ''."""
    words = [w for w in re.split(r"[^a-z\u0c00-\u0c7f&]+", text.lower().replace("\u200c", "")) if w and w not in SKIP]
    if not words or re.search(r"\d", text) or any(w not in NAMES for w in words):
        return ""
    found = list(dict.fromkeys(NAMES[w] for w in words))
    if len(found) == 1:
        a = found[0]
        return f"{DATIVE[a]} సరిజోడి {partners(a)} అని వీడియోల్లో చెప్పాం అండి 🙏"
    if len(found) != 2:
        return ""
    a, b = found
    if (a, b) in PAIRS or (b, a) in PAIRS:
        return f"అవునండి, {a}, {b} జంట మన వీడియోలో ఉంది 🙏"
    return (f"{a}, {b} జంట గురించి వీడియోల్లో చెప్పలేదండి. {DATIVE[a]} {partners(a)}; {DATIVE[b]} {partners(b)} చెప్పాం. "
            "పెళ్లికి నక్షత్ర పొంతన చూడండి 🙏")
