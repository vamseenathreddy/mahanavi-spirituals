"""One Short: "2027లో డబ్బు ఎక్కువగా కలిసివచ్చే రాశులు" (owner 2026-12-21 02:02 IST: title 1 chosen, description approved, push at 6:34 AM on 22 Dec).

A ranking of the twelve rashis by the 2027 money score (the same real planet positions and gochara rule as content.rashi_percent, area "money"), with the two best money
months of each rashi. It is a relative index among the twelve rashis (the card says general guidance, not a personal horoscope). Wording is warm, no scary lines.
Telugu is proofread by the owner. No links in the description (the uploader strips them)."""
from __future__ import annotations

from mahanavi.content import rashi_percent as rp
from mahanavi.content.rashi_luck import EN_MONTHS, LuckSeo
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

YEAR = 2027
HEADLINE = "2027లో డబ్బు ఎక్కువగా కలిసివచ్చే రాశులు | Money Rashi 2027"
NEEDLE = "Money Rashi 2027"
TITLE_EN = "Which Rashis Get the Most Money in 2027? Ranking of All 12 Zodiac Signs"
NOTE_CARD = "గ్రహాల గోచారం ఆధారంగా సాధారణ సూచన, జాతకం కాదు"
ENGAGE = "మీ రాశి ఎన్నో స్థానంలో ఉందో కామెంట్ చేయండి, మీ జన్మ రాశి కూడా రాయండి. మీ స్నేహితులకు, కుటుంబానికి షేర్ చేయండి."
SUBSCRIBE = "మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "గమనిక: ఇవి గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు. ఆర్థిక నిర్ణయాలకు ఇది సలహా కాదు."
HOW = ("ఈ ర్యాంకింగ్ ఎలా చేశాము?\n2027 లో గురు, శని, శుక్ర, బుధ, రవి, కుజ, రాహు గ్రహాల నిజమైన స్థానాలను (లాహిరి సిద్ధాంతం, స్విస్ ఎఫెమెరిస్) చంద్ర రాశి ప్రకారం గోచార నియమాలతో రోజు రోజుకూ లెక్కించి, "
       "ధన స్థానాలైన 2వ, 11వ ఇళ్లకు ప్రాధాన్యం ఇచ్చాము. పన్నెండు రాశుల మధ్య పోలికగా శాతాలు ఇచ్చాము, అందుకే చివరి రాశికి కూడా 58% ఉంది.")
EFFORT = "ఏ రాశి వారైనా గుర్తుంచుకోండి: డబ్బు ప్రయత్నం, క్రమశిక్షణ, పొదుపుతో నిలుస్తుంది. గ్రహాలు దారి చూపిస్తాయి, నడిచేది మనమే."
SERIES = "2027 రాశి ఫలాలు శాతాల్లో | Rashi 2027 in Percentage"


def ranking() -> list[dict]:
    """rashis from the best money score to the quietest: index, percent, the two best money months (calendar order, 1..12)"""
    pc = rp.percents()["money"]
    mo = rp.monthly()["money"]
    out = []
    for r in sorted(range(12), key=lambda x: (-pc[x], x)):
        ms = sorted(sorted(range(12), key=lambda m: -mo[m][r])[:2])
        out.append({"r": r, "pct": pc[r], "months": [m + 1 for m in ms]})
    return out


def title_line() -> str:
    return HEADLINE


def english_block() -> str:
    rows = ", ".join(f"{rp.TRANSLIT[x['r']]} ({RASHIS[x['r']][2]}) {x['pct']}%" for x in ranking())
    return ("Which zodiac signs get the most money in 2027? Ranking of all 12 rashis by 2027 money luck with the best two months for each: " + rows +
            ". General planetary transit guidance by Moon sign, not a personal horoscope.")


def build_seo() -> LuckSeo:
    rk = ranking()
    lines = "\n".join(f"{i + 1}. {RASHIS[x['r']][0]} {x['pct']}% ({TE_MONTHS[x['months'][0]]}, {TE_MONTHS[x['months'][1]]})" for i, x in enumerate(rk))
    te = [f"{HEADLINE} | Mahanavi Spirituals",
          "2027 లో ఏ రాశికి ధన యోగం ఎక్కువ? 12 రాశులను 1 నుంచి 12 వరకు ర్యాంక్ చేశాము. మీ రాశి ఎన్నో స్థానంలో ఉందో, డబ్బు ఎక్కువగా కలిసివచ్చే రెండు నెలలు ఏవో ఈ షార్ట్‌లో చూడండి.",
          "2027 రాశుల డబ్బు ర్యాంకింగ్ (100కి శాతం)\n" + lines,
          HOW, EFFORT, f"{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    words = ("Money Rashi 2027, Dhana Yogam 2027, 2027 Rashi Phalalu Telugu, Rashi Money Ranking 2027, Lucky Rashi 2027 Telugu")
    desc = "\n\n".join(te) + f"\n\n{english_block()}\n\nSearch: {words}"
    hashtags = ["#MoneyRashi2027", "#DhanaYogam", "#Rashi2027", "#TeluguAstrology", "#RashiPhalalu", "#Shorts", "#Mahanavi"]
    extra = ["డబ్బు కలిసివచ్చే రాశులు", "2027 రాశి ఫలాలు", "ధన యోగం 2027", "2027 ధన యోగం రాశులు", "ఏ రాశికి డబ్బు ఎక్కువ", "Money Rashi 2027", "Dhana Yogam 2027",
             "Rashi Phalalu 2027 Telugu", "Telugu Astrology", "Rashi Money Ranking", "Lucky Rashi 2027", "వృశ్చిక రాశి 2027", "తుల రాశి 2027", "మకర రాశి 2027", "Telugu Jyotish Shorts"]
    return LuckSeo(title=HEADLINE, description=desc, hashtags=hashtags, extra_tags=extra)


def localizations() -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": english_block()}}
