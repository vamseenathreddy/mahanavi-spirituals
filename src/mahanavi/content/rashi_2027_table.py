"""One Short for all twelve rashis: the good months and the careful months of 2027.

Owner, 23 Dec 2026: "make short and post with best title with 2027 rasi and based on content, also make it visually soothing and add a good word", after a
competitor's 2027 table Short did well. Only the idea of a table is taken. The months come from our own 2027 gochara scores (content/rashi_year), the same ones
behind our careful-months and powerful-rashis Shorts, so the three never disagree. The wording is warm and the card ends with a good word.

General results by Moon sign, never a personal horoscope. A sample goes to the owner first; posting waits for his OK.
"""
from __future__ import annotations

from mahanavi.content import rashi_topics as rt
from mahanavi.content import rashi_year as ry
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.content.rashi_weekly import RASHIS

YEAR = 2027
HEAD_SMALL = "2027 రాశి ఫలాలు"
HEAD = "మీ రాశికి శుభ నెలలు ఏవి?"
LEAD = "ఈ ఏడాది ముందంజలో"
COL_RASHI, COL_GOOD, COL_CARE = "రాశి", "శుభ నెలలు", "జాగ్రత్త నెలలు"
WORD_HEAD = "మంచి మాట"
WORD = ("గ్రహాలు దారి చూపిస్తాయి,", "మీ కృషే మిమ్మల్ని గెలిపిస్తుంది")
NOTE = "శని, గురు, రాహు గోచారం ప్రకారం · సాధారణ సూచనలు మాత్రమే"
TITLE = "2027లో మీ రాశికి శుభ నెలలు ఏవి? 12 రాశుల ఫలాలు | Rasi Phalalu 2027"
TITLE_EN = "2027 Rashi Phalalu: Good Months and Careful Months for All 12 Rashis"
NEEDLE = "2027లో మీ రాశికి శుభ నెలలు ఏవి"                       # duplicate guard: part of the title that no other Short of ours carries


def table(year: int = YEAR) -> list[dict]:
    """twelve rows, Mesha to Meena: the two highest and the two lowest months of the year for each rashi, in calendar order"""
    sc = ry.scores(year)                                        # [month][rashi]
    out = []
    for r in range(12):
        col = [sc[m][r] for m in range(12)]
        good = sorted(sorted(range(12), key=lambda m: (-col[m], m))[:2])
        care = sorted(sorted(range(12), key=lambda m: (col[m], m))[:2])
        out.append({"rashi": r, "name": RASHIS[r][0], "name_en": RASHIS[r][2], "good": [rt.MONTH_TE[m] for m in good], "care": [rt.MONTH_TE[m] for m in care]})
    return out


def leaders(n: int = 3, year: int = YEAR) -> list[str]:
    """the rashis with the highest average over the year (the same order as the powerful-rashis Short)"""
    sc = ry.scores(year)
    avg = [sum(sc[m][r] for m in range(12)) / 12 for r in range(12)]
    return [RASHIS[r][0] for r in sorted(range(12), key=lambda r: (-avg[r], r))[:n]]


def lead_line(year: int = YEAR) -> str:
    return f"{LEAD}: {' · '.join(leaders(3, year))}"


def month_text(months: list[str]) -> str:
    return " · ".join(months)


def english_block(year: int = YEAR) -> str:
    names = ", ".join(f"{rt.TRANSLIT[r]} ({RASHIS[r][2]})" for r in range(12))
    return (f"{TITLE_EN.upper()}. For each of the twelve Moon signs, the two most favourable months of {year} and the two months that need extra care, "
            "from our sidereal transit calculation.\n\n"
            f"Rashis covered: {names}.\n\nTell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.\n\n"
            "General guidance only by Moon sign, not a personal horoscope. Dates use the sidereal (Lahiri) sky and can differ by a few hours between panchangs.")


def localizations(year: int = YEAR) -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": english_block(year)}}


def build_seo(year: int = YEAR) -> ShortSeoContent:
    rows = table(year)
    lines = [f"{r['name']}: శుభం {', '.join(r['good'])}; జాగ్రత్త {', '.join(r['care'])}" for r in rows]
    top = ", ".join(leaders(3, year))
    faq = [
        f"{year}లో ఏ రాశికి ఎక్కువ కలిసొస్తుంది? మా గోచార లెక్కల ప్రకారం ఏడాది సగటులో {top} రాశులు ముందంజలో ఉన్నాయి.",
        "శుభ నెలలు, జాగ్రత్త నెలలు ఎలా తీశారు? శని, గురు, రాహు, కేతు, మిగతా గ్రహాల గోచారాన్ని జన్మ రాశి నుంచి లెక్కించి, ప్రతి రాశికి అత్యంత అనుకూలమైన రెండు నెలలు, జాగ్రత్త అవసరమైన రెండు నెలలు తీశాము.",
        f"{year}లో ముఖ్యమైన గ్రహ మార్పులు ఏవి? గురుడు జనవరి 25న కర్కాటకంలోకి, శని జూన్ 3న మేషంలోకి వస్తారు.",
        "మీ జన్మ రాశి ఎలా తెలుసుకోవాలి? పుట్టిన తేదీ, సమయం, ప్రదేశం ప్రకారం పుట్టిన రోజున చంద్రుడు ఉన్న రాశే మీ జన్మ రాశి.",
    ]
    te = [f"{year} రాశి ఫలాలు: మీ రాశికి ఏ నెలలు శుభంగా ఉంటాయి, ఏ నెలల్లో జాగ్రత్తగా ఉండాలి? 12 రాశుల వివరాలు ఈ షార్ట్‌లో చూడండి.",
          f"రాశి వారీగా {year} శుభ నెలలు, జాగ్రత్త నెలలు:\n" + "\n".join(lines),
          lead_line(year),
          "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(faq),
          "జాగ్రత్త నెలల్లో పెద్ద నిర్ణయాలకు ముందు పెద్దల సలహా తీసుకోండి, రోజూ కాసేపు దైవ నామం చేయండి.",
          f"{WORD_HEAD}: {WORD[0]} {WORD[1]}.\n\n{rt.ENGAGE}\n{rt.SUBSCRIBE}",
          rt.NOTE_TE]
    words = (f"{year} రాశి ఫలాలు, రాశి ఫలితాలు {year}, {year} మీ రాశికి ఎలా ఉంటుంది, {year} శుభ నెలలు, {year} జాగ్రత్త నెలలు, "
             + ", ".join(f"{r['name']} రాశి {year}" for r in rows)
             + f", rasi phalalu {year} telugu, {year} horoscope telugu, lucky months {year}, zodiac {year} telugu, {year} rashifal telugu")
    return ShortSeoContent(title=TITLE, description="\n\n".join(te) + f"\n\n{english_block(year)}\n\nSearch: {words}",
                           hashtags=["#Shorts", f"#రాశిఫలాలు{year}", f"#RasiPhalalu{year}", f"#{year}Horoscope", "#శుభనెలలు", "#TeluguAstrology", "#MahanaviSpirituals"])


def review_sheet() -> str:
    out = ["2027 ALL-RASHI TABLE: TELUGU FOR PROOFREADING (nothing is posted)", "", f"{HEAD_SMALL} / {HEAD}", lead_line(), "",
           f"{COL_RASHI} | {COL_GOOD} | {COL_CARE}"]
    out += [f"  {r['name']} | {month_text(r['good'])} | {month_text(r['care'])}" for r in table()]
    out += ["", f"{WORD_HEAD}: {WORD[0]} {WORD[1]}", NOTE, "", "YOUTUBE TITLE", TITLE, "ENGLISH TITLE", TITLE_EN, "", "DESCRIPTION", build_seo().full_caption(), ""]
    return "\n".join(out)


if __name__ == "__main__":
    print(review_sheet())
