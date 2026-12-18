"""The subscribe reminder shown on every Telugu card Short, two lines at a larger size.

2026-11-14 (owner request): the generic "you may never see this channel again" line is replaced by a topic-specific
one in the same place on the card, e.g. "రేపటి ముహూర్తాల కోసం సబ్‌స్క్రైబ్ చేసి / ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి".
`lines_for(topic)` returns the two lines for a card type."""

_TOPICS = {
    "muhurtam": "రేపటి ముహూర్తాల కోసం",
    "gita": "రేపటి గీతా శ్లోకం కోసం",
    "purana": "రేపటి పురాణ కథ కోసం",
    "purana_concept": "రేపటి పురాణ విశేషాల కోసం",
    "rashi": "మీ రాశి మంత్రం కోసం",
    "rashi_year": "రేపటి రాశి ఫలితాల కోసం",
    "rashi_business": "రాశి ఫలితాల కోసం",          # 2026-12-18 (owner): the 2027 business Short has no "tomorrow" in it
    "default": "రేపటి వీడియో కోసం",
}
_BELL = "ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి"
_SECOND = {"muhurtam": "నోటిఫికేషన్ ఆల్ ఆన్ చేయండి", "rashi_year": "నోటిఫికేషన్ ఆల్ ఆన్ చేయండి",
           "rashi_business": "నోటిఫికేషన్ ఆల్ ఆన్ చేయండి"}


def lines_for(topic: str = "default") -> tuple[str, str]:
    return (f"{_TOPICS.get(topic, _TOPICS['default'])} సబ్‌స్క్రైబ్ చేసి", _SECOND.get(topic, _BELL))


OPINION_LINES = lines_for("muhurtam")
OPINION_TE = " ".join(OPINION_LINES)
OPINION_SIZE_FRAC = 0.062
