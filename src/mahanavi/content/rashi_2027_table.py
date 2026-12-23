"""One Short for all twelve rashis: the good months and the careful months of 2027.

Owner, 23 Dec 2026: "make short and post with best title with 2027 rasi and based on content, also make it visually soothing and add a good word", after a
competitor's 2027 table Short did well. Only the idea of a table is taken. The months come from our own 2027 gochara scores (content/rashi_year), the same ones
behind our careful-months and powerful-rashis Shorts, so the three never disagree. The wording is warm and the card ends with a good word.

General results by Moon sign, never a personal horoscope. A sample goes to the owner first; posting waits for his OK.
"""
from __future__ import annotations

from mahanavi.content import rashi_topics as rt
from mahanavi.content import rashi_year as ry
from mahanavi.content.rashi_luck import LuckSeo
from mahanavi.content.rashi_weekly import RASHIS

YEAR = 2027
HEAD_SMALL = "2027 రాశి ఫలాలు"
HEAD = "మీ రాశికి శుభ నెలలు ఏవి?"
LEAD = "ఈ ఏడాది ముందంజలో"
COL_RASHI, COL_GOOD, COL_CARE = "జన్మ రాశి", "శుభ నెలలు", "జాగ్రత్త నెలలు"
WORD = ("గ్రహాలు దారి చూపిస్తాయి,", "మీ కృషే మిమ్మల్ని గెలిపిస్తుంది")
TITLE = "2027లో మీకు కలిసొచ్చే నెలలు ఏవి? ✨ 12 రాశి ఫలాలు | Rasi Phalalu 2027"
TITLE_EN = "2027 Rasi Phalalu: Which Months Favour Your Rashi? All 12 Signs"
NEEDLE = "2027లో మీకు కలిసొచ్చే నెలలు ఏవి"                       # duplicate guard: part of the title that no other Short of ours carries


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


def rows_text(year: int = YEAR) -> list[str]:
    """one line per rashi for the description and the comment, with the search forms "మేష రాశి" and "Mesha" and full month names"""
    out = []
    for r in table(year):
        disp = r["name"][:-1] if r["name"].endswith("ం") else r["name"]
        out.append(f"{disp} రాశి ({rt.TRANSLIT[r['rashi']]}): శుభం {', '.join(r['good'])} | జాగ్రత్త {', '.join(r['care'])}")
    return out


def comment_text(year: int = YEAR) -> str:
    """the card's content as the first comment (the channel adds its hashtags)"""
    return "\n".join([f"{year} రాశి ఫలాలు: శుభ నెలలు, జాగ్రత్త నెలలు", *rows_text(year), "", "మీ జన్మ రాశి ఏదో కామెంట్ చేయండి 🙏"])


def english_block(year: int = YEAR) -> str:
    return (f"Rasi Phalalu {year} in Telugu: the months that favour you and the months that need extra care for all 12 Moon signs, Mesha to Meena (Aries to Pisces). "
            f"A general {year} horoscope by Moon sign, not a personal one. Comment your rashi and share with your family.")


def localizations(year: int = YEAR) -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": english_block(year)}}


def build_seo(year: int = YEAR) -> LuckSeo:
    top = ", ".join(leaders(3, year))
    faq = [f"❓ {year}లో ఏ రాశికి ఎక్కువ కలిసొస్తుంది?\nగోచార లెక్కల ప్రకారం ఏడాది సగటులో {top} రాశులు ముందంజలో ఉన్నాయి.",
           f"❓ {year}లో పెద్ద గ్రహ మార్పులు ఎప్పుడు?\nజనవరి 25న గురుడు కర్కాటకంలోకి, జూన్ 3న శని మేషంలోకి వస్తారు.",
           "❓ మీ జన్మ రాశి ఏది?\nమీరు పుట్టినప్పుడు చంద్రుడు ఉన్న రాశే మీ జన్మ రాశి."]
    te = [f"{year} రాశి ఫలాలు (Rasi Phalalu {year}): మీ రాశికి కలిసొచ్చే నెలలు, జాగ్రత్తగా ఉండాల్సిన నెలలు ఏవి? మేషం నుంచి మీనం వరకు 12 రాశుల వివరాలు.",
          "మీ రాశి నెలలు స్క్రీన్\u200cషాట్ తీసి పెట్టుకోండి, ఇంట్లో వాళ్లకు షేర్ చేయండి.",
          f"రాశి వారీగా {year} శుభ నెలలు, జాగ్రత్త నెలలు\n" + "\n".join(rows_text(year)),
          "\n".join(faq),
          "జాగ్రత్త నెలల్లో పెద్ద నిర్ణయాలకు ముందు పెద్దల సలహా తీసుకోండి, రోజూ కాసేపు దైవ నామం చేయండి.",
          f"{WORD[0]} {WORD[1]} 🙏\n{rt.ENGAGE}\n{rt.SUBSCRIBE}",
          "ఇవి చంద్ర రాశి ప్రకారం సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు."]
    words = f"{year} రాశి ఫలాలు, రాశి ఫలితాలు {year}, {year} మీ రాశికి ఎలా ఉంటుంది, rashi phalalu {year} telugu, {year} horoscope telugu, lucky months {year}"
    extra = [f"{year} రాశి ఫలాలు", f"రాశి ఫలితాలు {year}", f"{year} శుభ నెలలు", f"rasi phalalu {year}", f"{year} rasi phalalu telugu", f"rashi phalalu {year}",
             f"{year} horoscope telugu", f"{year} rashifal telugu", f"lucky months {year}", f"yearly horoscope {year}", "telugu astrology", "rasi phalalu"]
    extra += [f"{rt.TRANSLIT[i]} rasi {year}".lower() for i in range(12)]
    return LuckSeo(title=TITLE, description="\n\n".join(te) + f"\n\n{english_block(year)}\n\n{words}",
                   hashtags=["#Shorts", f"#RasiPhalalu{year}", f"#రాశిఫలాలు{year}", f"#{year}Horoscope", "#రాశిఫలాలు", "#TeluguAstrology", "#MahanaviSpirituals"], extra_tags=extra)


def review_sheet() -> str:
    out = ["2027 ALL-RASHI TABLE: TELUGU FOR PROOFREADING (nothing is posted)", "", f"{HEAD_SMALL} / {HEAD}", lead_line(), "",
           f"{COL_RASHI} | {COL_GOOD} | {COL_CARE}"]
    out += [f"  {r['name']} | {month_text(r['good'])} | {month_text(r['care'])}" for r in table()]
    out += ["", f"{WORD[0]} {WORD[1]}", "", "YOUTUBE TITLE", TITLE, "ENGLISH TITLE", TITLE_EN, "", "DESCRIPTION", build_seo().full_caption(), ""]
    return "\n".join(out)


if __name__ == "__main__":
    print(review_sheet())
