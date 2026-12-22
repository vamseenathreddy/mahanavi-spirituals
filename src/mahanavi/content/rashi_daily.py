"""Daily rashi phalalu card (owner 2026-12-22): "నేటి రాశి ఫలాలు" for all twelve rashis on one card, posted every morning.

Method: the classical Chandra gochara. The Moon's sidereal (Lahiri) sign at 5 AM IST is counted as a house from each rashi, and that house picks the
day's guidance (1, 3, 6, 7, 10, 11 are the helpful houses). Three wordings per house rotate with the date so the same rashi never reads the same two days
running. General guidance by Moon sign, never a personal horoscope, warm wording (tests ban వద్దు, కూడదు, మానండి). The Telugu is proofread by the owner."""
from __future__ import annotations

import datetime as dt

import swisseph as swe

from mahanavi.content.rashi_weekly import IST, RASHIS, TE_MONTHS

WEEKDAYS = ("సోమవారం", "మంగళవారం", "బుధవారం", "గురువారం", "శుక్రవారం", "శనివారం", "ఆదివారం")
NAKSHATRAS = ("అశ్విని", "భరణి", "కృత్తిక", "రోహిణి", "మృగశిర", "ఆర్ద్ర", "పునర్వసు", "పుష్యమి", "ఆశ్లేష", "మఖ", "పుబ్బ", "ఉత్తర", "హస్త", "చిత్త",
              "స్వాతి", "విశాఖ", "అనూరాధ", "జ్యేష్ఠ", "మూల", "పూర్వాషాఢ", "ఉత్తరాషాఢ", "శ్రవణం", "ధనిష్ఠ", "శతభిషం", "పూర్వాభాద్ర", "ఉత్తరాభాద్ర", "రేవతి")
TITLE = "నేటి రాశి ఫలాలు"
NOTE = "గ్రహాల గోచారం ఆధారంగా సాధారణ సూచన మాత్రమే, జాతకం కాదు"
GOOD_HOUSES = (1, 3, 6, 7, 10, 11)

# Moon's house counted from the rashi -> three wordings
TEXTS = {
    1: ("మనసు ఉత్సాహంగా ఉంటుంది. ఆరోగ్యం బాగుంటుంది, ఇష్టమైన వారితో సంతోషంగా గడుపుతారు",
        "ఆత్మవిశ్వాసం పెరుగుతుంది. కొత్త పనులు మొదలుపెట్టడానికి మంచి రోజు",
        "మాటలో మాధుర్యం ఉంటుంది. ఇంట్లో ఆనందకర వాతావరణం నెలకొంటుంది"),
    2: ("ఖర్చులు పెరగవచ్చు, బడ్జెట్ ప్రకారం నడుచుకోండి. ఓర్పుగా మాట్లాడండి",
        "డబ్బు విషయాల్లో ఆలోచించి నిర్ణయం తీసుకోండి. కుటుంబంతో ప్రేమగా మాట్లాడండి",
        "అనవసర ఖర్చులు తగ్గించుకుంటే మంచిది. మృదువైన మాటతో పని సులభమవుతుంది"),
    3: ("ధైర్యం పెరుగుతుంది. సోదరులు, స్నేహితుల సహకారంతో పనులు పూర్తవుతాయి",
        "కష్టపడిన పనికి మంచి ఫలితం దక్కుతుంది. చిన్న ప్రయాణం లాభిస్తుంది",
        "కొత్త ప్రయత్నాలకు అనుకూలమైన రోజు. మీ శ్రమకు గుర్తింపు లభిస్తుంది"),
    4: ("మనసు అలజడిగా ఉండవచ్చు. పెద్దలతో మాట్లాడితే ప్రశాంతత దొరుకుతుంది",
        "పనుల్లో ఓపికగా ముందుకు సాగండి. కాసేపు ధ్యానం మేలు చేస్తుంది",
        "ఇంటి విషయాలపై శ్రద్ధ అవసరం. తల్లి సలహా ఉపయోగపడుతుంది, విశ్రాంతి తీసుకోండి"),
    5: ("ఆలోచనలు ఎక్కువగా ఉంటాయి. నిర్ణయాలు తొందరపడకుండా, ఆలోచించి తీసుకోండి",
        "పిల్లల విషయాల్లో ప్రేమగా వ్యవహరించండి. చదువు, కళలపై దృష్టి పెడితే మంచిది",
        "పనుల్లో కొంత ఆలస్యం ఉండవచ్చు. శాంతంగా ఉంటే అన్నీ సర్దుకుంటాయి"),
    6: ("అడ్డంకులు తొలగుతాయి. ఆరోగ్యం మెరుగుపడుతుంది, పోటీలో మీదే పైచేయి",
        "పెండింగ్ పనులు పూర్తి చేయడానికి మంచి రోజు. అప్పుల భారం తగ్గే సూచనలు ఉన్నాయి",
        "ఉద్యోగంలో శ్రమకు ఫలితం కనిపిస్తుంది. వివాదాలు సులభంగా పరిష్కారమవుతాయి"),
    7: ("జీవిత భాగస్వామి, స్నేహితుల సహకారం లభిస్తుంది. భాగస్వామ్య పనులు లాభిస్తాయి",
        "కొత్త పరిచయాలు ఉపయోగపడతాయి. ఒప్పందాలకు మంచి రోజు",
        "కుటుంబంలో సంతోషం ఉంటుంది. ముఖ్యమైన వ్యక్తులను కలిసే అవకాశం ఉంది"),
    8: ("ముఖ్యమైన పనులు నెమ్మదిగా సాగుతాయి. ఆరోగ్యంపై శ్రద్ధ పెట్టండి, ఓర్పుగా ఉండండి",
        "ఖర్చులు, ప్రయాణాల్లో అప్రమత్తంగా ఉండండి. దైవ ప్రార్థన మనసుకు బలాన్నిస్తుంది",
        "కొత్త పెట్టుబడులను ఈ రోజు వాయిదా వేయడం మంచిది. పెద్దల సలహా తీసుకోండి"),
    9: ("పనుల్లో చిన్న ఆటంకాలు రావచ్చు, పట్టుదలతో దాటుతారు. పెద్దల ఆశీర్వాదం తీసుకోండి",
        "ప్రయాణాల్లో జాగ్రత్త అవసరం. గురువులు, పెద్దల మాట వింటే మేలు జరుగుతుంది",
        "ఈ రోజు సహనంతో ముందుకు సాగండి. ఇష్టదైవ ప్రార్థనతో మొదలుపెడితే విజయం"),
    10: ("ఉద్యోగం, వ్యాపారంలో విజయం లభిస్తుంది. పై అధికారుల నుంచి ప్రశంసలు అందుతాయి",
         "ఆగిన పనులు ముందుకు కదులుతాయి. మీ కృషికి గుర్తింపు, గౌరవం దక్కుతాయి",
         "కొత్త బాధ్యతలు వస్తాయి, వాటిని సమర్థంగా నిర్వహిస్తారు. ఆర్థికంగా మంచి రోజు"),
    11: ("ధనలాభం ఉంటుంది. కోరికలు నెరవేరతాయి, స్నేహితుల వల్ల మేలు జరుగుతుంది",
         "ఆదాయం పెరిగే సూచనలు ఉన్నాయి. పెద్దల ఆశీస్సులతో శుభవార్త వింటారు",
         "పాత బకాయిలు అందే అవకాశం ఉంది. కుటుంబంలో ఆనందం నిండుతుంది"),
    12: ("ఖర్చులు ఎక్కువగా ఉండవచ్చు, ముందుగా ప్రణాళిక వేసుకోండి. సరైన నిద్ర ముఖ్యం",
         "దానధర్మాలు చేస్తే మనసుకు తృప్తి కలుగుతుంది. ఆరోగ్యంపై శ్రద్ధ ఉంచండి",
         "అనవసర ప్రయాణాలు తగ్గించండి. ధ్యానం, ప్రార్థనతో ప్రశాంతత దొరుకుతుంది"),
}


def moon(day: dt.date) -> tuple[int, int]:
    """(Moon's sidereal sign index with Mesha = 0, nakshatra index 0..26) at 5 AM IST on `day`."""
    t = dt.datetime.combine(day, dt.time(5, 0), tzinfo=IST).astimezone(dt.timezone.utc)
    jd = swe.julday(t.year, t.month, t.day, t.hour + t.minute / 60)
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    lon = swe.calc_ut(jd, swe.MOON, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] % 360
    return int(lon // 30) % 12, int(lon // (360 / 27)) % 27


def house(r: int, day: dt.date) -> int:
    return (moon(day)[0] - r) % 12 + 1


def text(r: int, day: dt.date) -> str:
    return TEXTS[house(r, day)][(day.toordinal() + r * 5) % 3]


def rows(day: dt.date) -> list[tuple[int, str, str]]:
    return [(r, RASHIS[r][0], text(r, day)) for r in range(12)]


def date_line(day: dt.date) -> str:
    return f"{day.day} {TE_MONTHS[day.month]} {day.year}"


def weekday(day: dt.date) -> str:
    return WEEKDAYS[day.weekday()]


def moon_line(day: dt.date) -> str:
    sign, nak = moon(day)
    name = RASHIS[sign][0]
    name = name[:-1] if name.endswith("ం") else name                  # వృషభం -> వృషభ, so it reads "వృషభ రాశిలో"
    return f"ఈ రోజు నక్షత్రం {NAKSHATRAS[nak]}, చంద్రుడు {name} రాశిలో ఉన్నాడు"


# ---- SEO, titles, playlist (the Short goes public every morning between 4 and 5 AM IST) ----
from mahanavi.content.rashi_luck import EN_MONTHS, LuckSeo  # noqa: E402
from mahanavi.content.rashi_percent import TRANSLIT  # noqa: E402

SERIES = "నేటి రాశి ఫలాలు | Daily Rashi Phalalu in Telugu"
SERIES_DESC = ("నేటి రాశి ఫలాలు: ప్రతి రోజూ ఉదయం 12 రాశుల ఫలితాలు, చంద్ర గోచారం ఆధారంగా. "
               "Daily rashi phalalu and today horoscope in Telugu for all 12 rashis, every morning.")
EN_DAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")
ENGAGE = "మీ రాశి ఏదో కామెంట్ చేయండి, ఈ షార్ట్ మీ కుటుంబానికి, స్నేహితులకు షేర్ చేయండి."
SUBSCRIBE = "ప్రతి రోజూ ఉదయం మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఇవి గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం లేదా సలహా కాదు."


def en_date(day: dt.date) -> str:
    return f"{day.day} {EN_MONTHS[day.month]} {day.year}"


def needle(day: dt.date) -> str:
    """what the duplicate guard looks for in the channel's titles to know today's card is already there"""
    return f"నేటి రాశి ఫలాలు {date_line(day)}"


def seo_title(day: dt.date) -> str:
    return f"{needle(day)} {weekday(day)} | Today Rashi Phalalu {en_date(day)}"


def title_en(day: dt.date) -> str:
    return f"Today Rashi Phalalu, {EN_DAYS[day.weekday()]} {en_date(day)}: Daily Horoscope for All 12 Rashis in Telugu"


def english_block(day: dt.date) -> str:
    sign, nak = moon(day)
    names = ", ".join(f"{TRANSLIT[i]} ({RASHIS[i][2]})" for i in range(12))
    return (f"Today rashi phalalu for {EN_DAYS[day.weekday()]} {en_date(day)}: the daily horoscope for all twelve rashis in Telugu, from the Moon's transit (chandra gochara). "
            f"At 5 AM IST the Moon is in {RASHIS[sign][2]} ({TRANSLIT[sign]}). Rashis covered: {names}. "
            "These are general suggestions by Moon sign, not a personal horoscope.\n\nTell us your rashi in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for every morning's rashi phalalu.")


def build_seo(day: dt.date) -> LuckSeo:
    title = seo_title(day)
    body = "\n".join(f"• {name}: {txt}" for _, name, txt in rows(day))
    te = [f"{title} | Mahanavi Spirituals",
          f"{date_line(day)} {weekday(day)} నేటి రాశి ఫలాలు: మేషం నుంచి మీనం వరకు 12 రాశుల ఫలితాలు ఈ షార్ట్‌లో చూడండి. {moon_line(day)}.",
          f"నేటి రాశి ఫలాలు:\n{body}",
          f"{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    words = ("నేటి రాశి ఫలాలు, రాశి ఫలాలు ఈ రోజు, today rasi phalalu, today rashi phalalu telugu, daily horoscope telugu, ఈ రోజు రాశి ఫలితాలు, "
             f"{date_line(day)} రాశి ఫలాలు, {en_date(day)} horoscope telugu, చంద్ర గోచారం, telugu astrology, rasi phalalu today")
    desc = "\n\n".join(te) + f"\n\n{english_block(day)}\n\nSearch: {words}"
    hashtags = ["#Shorts", "#నేటిరాశిఫలాలు", "#రాశిఫలాలు", "#TodayRashiPhalalu", "#TeluguAstrology", "#MahanaviSpirituals"]
    extra = ["నేటి రాశి ఫలాలు", "రాశి ఫలాలు ఈ రోజు", f"{date_line(day)} రాశి ఫలాలు", "today rasi phalalu", "today rashi phalalu telugu", "daily horoscope telugu",
             "telugu astrology", "rasi phalalu", "చంద్ర గోచారం", "ఈ రోజు రాశి ఫలితాలు"]
    return LuckSeo(title=title, description=desc, hashtags=hashtags, extra_tags=extra)


def localizations(day: dt.date) -> dict[str, dict[str, str]]:
    return {"en": {"title": title_en(day), "description": english_block(day)}}
