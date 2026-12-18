"""Four more rashi Shorts from the Studio list "What your audience watches" (owner 2026-12-19 00:45 IST: "do all, remove stars and just put text for each rasi").
SAMPLES for the owner's review: nothing here posts or schedules anything. Each topic is ONE Short for all twelve rashis: a card with a heading, three facts, twelve
text rows (rashi and one warm Telugu line, no stars), a short block of advice, the subscribe lines and the general-guidance note.

    careful   2027లో ఏ నెలల్లో జాగ్రత్త: the two lowest months of 2027 for each rashi (our yearly gochara scores) and one gentle tip
    ashtama   Ashtama, Ardhashtama and Sade Sati now and from 3 June 2027, by house of Saturn from the Moon sign
    shakti    the most powerful rashis in 2027: the twelve ranked by the 2027 average, with each rashi's strongest months
    guru      Guru (Jupiter) enters Karkataka on 25 Jan 2027: the result for each rashi while it stays there

Sky: Swiss Ephemeris (Moshier), Lahiri sidereal, IST. General guidance by Moon sign, never a personal horoscope; warm wording (no "do not" lines).
The owner proofreads all Telugu before anything is posted.

    python -m mahanavi.content.rashi_topics            # prints the review sheet of all four
"""
from __future__ import annotations

import datetime as dt
from dataclasses import dataclass, field

import swisseph as swe

from mahanavi.content import rashi_monthly as rm
from mahanavi.content import rashi_year as ry
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
TRANSLIT = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
MONTH_TE = ["జనవరి", "ఫిబ్రవరి", "మార్చి", "ఏప్రిల్", "మే", "జూన్", "జూలై", "ఆగస్టు", "సెప్టెంబర్", "అక్టోబర్", "నవంబర్", "డిసెంబర్"]
ENGAGE = "మీ జన్మ రాశి ఏదో కామెంట్ చేయండి."
SUBSCRIBE = "మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఈ అంచనాలు గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు. పంచాంగాన్ని బట్టి తేదీల్లో కొన్ని గంటల తేడా ఉండవచ్చు."
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


@dataclass
class Topic:
    key: str
    theme: str                      # background colours (video/rashi_business_one.THEMES)
    planet: str                     # the planet turning behind the text (video/planet_bg.KINDS)
    head: tuple[str, str]           # the two heading lines of the card
    facts_head: str
    facts_note: str
    facts: list[str]                # three lines
    rows_head: str
    rows_note: str
    rows: list[tuple[str, str]]     # twelve (left label, Telugu line); the left label is the rashi, with a rank in front for the ranking card
    foot_head: str
    foot: list[str]                 # two lines of advice
    mantra: tuple[str, str] | None = None     # (mantra, note), optional
    text_x: int = 300               # where the Telugu line of a row starts (the ranking card has a wider rashi column)
    title: str = ""                 # YouTube title without the brand (the uploader adds " | Mahanavi Spirituals")
    title_en: str = ""
    opening: str = ""               # first lines of the description: the search question
    summary_en: str = ""
    words: str = ""
    hashtags: list[str] = field(default_factory=list)


# ---------------------------------------------------------------- the sky
def _ingresses(planet: int, y0: int, y1: int) -> list[tuple[dt.datetime, int, int]]:
    swe.set_sid_mode(swe.SIDM_LAHIRI)

    def sign(jd: float) -> int:
        return int(swe.calc_ut(jd, planet, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] // 30) % 12

    jd, end = swe.julday(y0, 1, 1, 0.0), swe.julday(y1, 1, 1, 0.0)
    out, cur = [], sign(jd)
    while jd < end:
        nxt = sign(jd + 1)
        if nxt != cur:
            a, b = jd, jd + 1
            for _ in range(40):
                m = (a + b) / 2
                a, b = (m, b) if sign(m) == cur else (a, m)
            y, mo, d, h = swe.revjul(b)
            out.append((dt.datetime(y, mo, d, tzinfo=dt.timezone.utc).astimezone(IST) + dt.timedelta(hours=h), cur, nxt))
            cur = nxt
        jd += 1
    return out


def _date(t: dt.datetime) -> str:
    return f"{MONTH_TE[t.month - 1]} {t.day}, {t.year}"


def _first_clause(s: str) -> str:
    return s.split(",")[0].strip()


def _fix_ng(s: str) -> str:
    return s


# ---------------------------------------------------------------- 1. careful months
def careful() -> Topic:
    sc = ry.scores(2027)                                       # [month][rashi]
    rows = []
    for r in range(12):
        order = sorted(range(12), key=lambda m: (sc[m][r], m))
        low = sorted(order[:2])                                # the two lowest months, in calendar order
        signs = rm._signs(rm.judge_day(2027, order[0] + 1))
        bad = [(k, rm.house(signs, k, r)) for k in ("sat", "jup", "rahu")]
        bad = [(k, h) for k, h in bad if h not in rm.GOOD[k] or (k == "sat" and h in rm.SAT_SPECIAL)]
        tip = _first_clause(rm.EFFECT[bad and max(bad, key=lambda t: rm.WEIGHT[t[0]])[0] or "sat"][bad and max(bad, key=lambda t: rm.WEIGHT[t[0]])[1] or 3][1]) if bad else "ఓపికతో ముందుకు సాగండి"
        rows.append((RASHIS[r][0], f"{', '.join(MONTH_TE[m] for m in low)}: {tip}"))
    return Topic(
        key="careful", theme="maroon", planet="saturn", head=("2027లో జాగ్రత్తగా ఉండాల్సిన", "నెలలు మీ రాశికి ఇవే"),
        facts_head="2027 గోచారం", facts_note="జన్మ రాశి ప్రకారం",
        facts=["జాగ్రత్త అంటే భయం కాదు, ముందే తెలుసుకుని సిద్ధంగా ఉండటం", "శని, గురు, రాహు గోచారం ఆధారంగా ప్రతి రాశికి రెండు నెలలు", "మీ రాశి వరుసలో ఆ నెలలు, సూచన చూడండి"],
        rows_head="రాశి వారీగా జాగ్రత్త నెలలు", rows_note="ఈ సూచన పాటిస్తే చాలు", rows=rows,
        foot_head="జాగ్రత్త నెలల్లో", foot=["పెద్ద నిర్ణయాలకు ముందు పెద్దల సలహా తీసుకోండి", "రోజూ కాసేపు ప్రశాంతంగా కూర్చుని దైవ నామం చేయండి"],
        title="2027లో ఏ నెలల్లో జాగ్రత్తగా ఉండాలి? మీ రాశి ప్రకారం | Careful Months 2027",
        title_en="Careful Months in 2027 for Your Rashi: Which Months Need Extra Care?",
        opening="2027లో ఏ నెలల్లో జాగ్రత్తగా ఉండాలి? మీ రాశికి ఆ రెండు నెలలు, వాటికి సులువైన సూచన ఈ షార్ట్‌లో చూడండి.",
        summary_en="CAREFUL MONTHS IN 2027 FOR EVERY RASHI. For each of the twelve Moon signs the two months of 2027 that need extra care (from the Saturn, Jupiter and Rahu transits) with one gentle tip.",
        words="2027లో జాగ్రత్తగా ఉండాల్సిన రాశులు, 2027 జాగ్రత్త నెలలు, రాశి ఫలితాలు 2027, 2027 రాశి ఫలాలు తెలుగు, careful months 2027, rasi phalalu 2027 telugu, 2027 horoscope careful months, zodiac 2027 telugu",
        hashtags=["#Shorts", "#రాశిఫలాలు2027", "#2027", "#Rashifal2027", "#TeluguAstrology", "#MahanaviSpirituals"])


# ---------------------------------------------------------------- 2. Ashtama and Ardhashtama
STATUS = {12: "ఏలినాటి ఆరంభం", 1: "ఏలినాటి మధ్య దశ", 2: "ఏలినాటి ముగింపు", 8: "అష్టమ శని", 4: "అర్ధాష్టమ శని"}


def ashtama() -> Topic:
    rows = []
    for r in range(12):
        a, b = STATUS.get((11 - r) % 12 + 1), STATUS.get((0 - r) % 12 + 1)
        a_txt = a or "సాధారణం"
        b_txt = b or ("ఊరట" if a else "సాధారణం")
        rows.append((RASHIS[r][0], f"ఇప్పుడు: {a_txt}  |  జూన్ 3 నుంచి: {b_txt}"))
    return Topic(
        key="ashtama", theme="blue", planet="saturn", head=("అష్టమ శని, అర్ధాష్టమ శని", "ఏ రాశికి? జూన్ 3 నుంచి మార్పు"),
        facts_head="శని గోచారం 2027", facts_note="జన్మ రాశి ప్రకారం",
        facts=["శని మీనం నుంచి మేషంలోకి: జూన్ 3, 2027", "అష్టమ శని సింహం నుంచి కన్యకు, అర్ధాష్టమ శని ధనుస్సు నుంచి మకరానికి", "అక్టోబర్ 20 నుంచి ఫిబ్రవరి 23, 2028 వరకు శని మళ్ళీ మీనంలో"],
        rows_head="రాశి వారీగా శని స్థితి", rows_note="ఇప్పుడు, జూన్ 3, 2027 నుంచి", rows=rows,
        foot_head="శని అనుగ్రహం కోసం", foot=["శనివారం నువ్వుల నూనె దీపం పెట్టండి", "శ్రమజీవులకు, పెద్దలకు సేవ చేయండి"], mantra=("ఓం ప్రాం ప్రీం ప్రౌం సః శనయే నమః", "108 సార్లు, శనివారం మంచిది"),
        title="అష్టమ శని, అర్ధాష్టమ శని ఏ రాశికి? జూన్ 3 నుంచి మార్పు | Ashtama Shani 2027",
        title_en="Ashtama Shani and Ardhashtama Shani 2027: Which Rashis, and What Changes on 3 June?",
        opening="అష్టమ శని, అర్ధాష్టమ శని ఏ రాశికి ఉన్నాయి? జూన్ 3, 2027న శని మేషంలోకి వెళ్తే ఏ రాశికి ఊరట, ఏ రాశికి మార్పు? 12 రాశుల వివరాలు ఈ షార్ట్‌లో.",
        summary_en="ASHTAMA SHANI AND ARDHASHTAMA SHANI 2027. Saturn moves from Pisces to Aries on 3 June 2027: Ashtama Shani moves from Leo to Virgo and Ardhashtama Shani from Sagittarius to Capricorn. The Short lists the status of all twelve rashis now and from 3 June, with Sade Sati marked.",
        words="అష్టమ శని, అర్ధాష్టమ శని, అష్టమ శని 2027, అర్ధాష్టమ శని 2027, అష్టమ శని ఏ రాశికి, అర్ధాష్టమ శని ఏ రాశికి, శని గోచారం 2027, ashtama shani 2027, ardhashtama shani 2027, ashtama shani telugu, shani transit 2027 telugu, sade sati 2027",
        hashtags=["#Shorts", "#అష్టమశని", "#ShaniTransit2027", "#SadeSati", "#TeluguAstrology", "#MahanaviSpirituals"])


# ---------------------------------------------------------------- 3. the most powerful rashis in 2027
def shakti() -> Topic:
    sc = ry.scores(2027)
    avg = [sum(sc[m][r] for m in range(12)) / 12 for r in range(12)]
    rank = sorted(range(12), key=lambda r: (-avg[r], r))
    tier = {0: "అదృష్టం తోడుగా నిలిచే సంవత్సరం", 1: "శ్రమకు తగిన ఫలితం దక్కే సంవత్సరం", 2: "ఓర్పుతో బలం పెరిగే సంవత్సరం"}
    rows = []
    for n, r in enumerate(rank, 1):
        top = sorted(sorted(range(12), key=lambda m: (-sc[m][r], m))[:2])
        t = tier[0 if n <= 4 else 1 if n <= 8 else 2]
        rows.append((f"{n}. {RASHIS[r][0]}", f"{', '.join(MONTH_TE[m] for m in top)}: {t}"))
    return Topic(
        key="shakti", theme="bronze", planet="sun", text_x=345, head=("2027లో అత్యంత శక్తివంతమైన", "రాశులు ఏవి? 1 నుంచి 12"),
        facts_head="2027 గోచారం", facts_note="జన్మ రాశి ప్రకారం",
        facts=["ఏడాదంతా గ్రహ గోచార ఫలితాల సగటు ప్రకారం వరుస", "ప్రతి రాశికి బలమైన రెండు నెలలు కూడా ఇక్కడ చూడండి", "వరుసలో వెనక ఉన్నా, ఓర్పుతో మీ బలం పెరుగుతుంది"],
        rows_head="శక్తి వరుసలో రాశులు", rows_note="1వ స్థానం అంటే అత్యధిక బలం", rows=rows,
        foot_head="శక్తి పెరగడానికి", foot=["రోజూ ఉదయం సూర్యుడికి నమస్కారం చేయండి", "పెద్దల ఆశీస్సులు తీసుకుని పని మొదలుపెట్టండి"],
        title="2027లో అత్యంత శక్తివంతమైన రాశులు ఏవి? 1 నుంచి 12 | Powerful Rashis 2027",
        title_en="Most Powerful Rashis in 2027: Ranking of All 12 Zodiac Signs",
        opening="2027లో అత్యంత శక్తివంతమైన రాశులు ఏవి? 12 రాశుల వరుస, ప్రతి రాశికి బలమైన నెలలు ఈ షార్ట్‌లో చూడండి.",
        summary_en="MOST POWERFUL RASHIS IN 2027. The twelve Moon signs ranked by the average of the 2027 gochara (transit) scores, with the two strongest months of each rashi, in Telugu.",
        words="2027లో శక్తివంతమైన రాశులు, శక్తి ఆధారంగా రాశులు, 2027 అదృష్ట రాశులు, రాశి ఫలితాలు 2027, most powerful rashis 2027, strongest zodiac signs 2027 telugu, rasi phalalu 2027 telugu, lucky rashi 2027",
        hashtags=["#Shorts", "#రాశులు", "#2027", "#Rashifal2027", "#TeluguAstrology", "#MahanaviSpirituals"])


# ---------------------------------------------------------------- 4. Guru into Karkataka
KARKATAKA = 3


def guru_sky() -> list[tuple[dt.datetime, int, int]]:
    return [e for e in _ingresses(swe.JUPITER, 2026, 2029) if e[0].year in (2026, 2027, 2028)]


def guru() -> Topic:
    ing = guru_sky()
    into = next(e[0] for e in ing if e[2] == KARKATAKA and e[0].year == 2027)
    back = next(e[0] for e in ing if e[1] == KARKATAKA and e[2] == 4 and e[0] > into)
    kanya = next(e[0] for e in ing if e[2] == 5 and e[0] > back)
    rows = []
    for r in range(12):
        h = (KARKATAKA - r) % 12 + 1
        eff, do = rm.EFFECT["jup"][h][0], rm.EFFECT["jup"][h][1]
        rows.append((RASHIS[r][0], f"శుభం: {eff}" if h in rm.GOOD["jup"] else f"మిశ్రమం: {_first_clause(do)}"))
    return Topic(
        key="guru", theme="emerald", planet="jupiter", head=("గురువు కర్కాటకంలోకి!", "మీ రాశికి ఫలితం ఎలా ఉంటుంది?"),
        facts_head="గురు గోచారం 2027", facts_note="జన్మ రాశి ప్రకారం",
        facts=[f"{_date(into)}: గురుడు సింహం నుంచి కర్కాటకంలోకి (వక్రగతి)", f"{_date(back)}: మళ్ళీ సింహంలోకి, {_date(kanya)}: కన్యలోకి", f"కింది ఫలితాలు {MONTH_TE[into.month - 1]} {into.day} నుంచి {MONTH_TE[back.month - 1]} {back.day - 1} వరకు"],
        rows_head="రాశి వారీగా గురు ఫలితం", rows_note="గురుడు కర్కాటకంలో ఉండగా", rows=rows,
        foot_head="గురు అనుగ్రహం కోసం", foot=["గురువారం పసుపు, శనగలు దానం చేయండి", "పెద్దలను, గురువులను గౌరవించండి"], mantra=("ఓం గురవే నమః", "108 సార్లు, గురువారం మంచిది"),
        title="గురువు కర్కాటకంలోకి జనవరి 25! మీ రాశికి ఫలితం | Guru Transit 2027",
        title_en="Guru Transit 2027: Jupiter Enters Cancer (Karkataka) on 25 January, Result for Every Rashi",
        opening="గురువు కర్కాటకంలోకి జనవరి 25, 2027న ప్రవేశిస్తే మీ రాశికి ఫలితం ఏమిటి? 12 రాశుల గురు గోచార ఫలితాలు ఈ షార్ట్‌లో చూడండి.",
        summary_en=f"GURU TRANSIT 2027. Jupiter (Guru) moves from Leo into Cancer (Karkataka) on {into.day} {MONTH_TE[into.month - 1] and into.strftime('%B')} {into.year} (retrograde), returns to Leo on {back.day} {back.strftime('%B')} and enters Virgo on {kanya.day} {kanya.strftime('%B')}. The Short gives the result for all twelve rashis while Guru stays in Cancer.",
        words="గురు గోచారం 2027, గురువు కర్కాటకంలోకి, గురు మార్పు 2027, గురు గ్రహ ఫలితాలు, guru transit 2027 telugu, jupiter transit 2027 cancer, guru gochar 2027, guru peyarchi 2027, brihaspati transit 2027",
        hashtags=["#Shorts", "#గురుగోచారం", "#GuruTransit2027", "#Jupiter", "#TeluguAstrology", "#MahanaviSpirituals"])


ALL = {"careful": careful, "ashtama": ashtama, "shakti": shakti, "guru": guru}


def build_seo(t: Topic) -> ShortSeoContent:
    lines = [f"{a}: {b}" for a, b in t.rows]
    te = [t.opening, f"{t.rows_head}:\n" + "\n".join(lines), "\n".join(f"• {f}" for f in t.facts), f"{t.foot_head}: " + "; ".join(t.foot) + (f"\nమంత్రం: {t.mantra[0]} ({t.mantra[1]})" if t.mantra else "") + f"\n\n{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    en = f"{t.summary_en}\n\nTell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.\n\nGeneral guidance only by Moon sign, not a personal horoscope."
    return ShortSeoContent(title=t.title, description="\n\n".join(te) + f"\n\n{en}\n\nSearch: {t.words}", hashtags=t.hashtags)


def review_sheet(t: Topic) -> str:
    out = [f"{t.key.upper()}: TELUGU FOR PROOFREADING (nothing is posted)", "", f"Heading: {t.head[0]} / {t.head[1]}", f"{t.facts_head}  ({t.facts_note})"] + [f"  • {f}" for f in t.facts]
    out += ["", f"{t.rows_head}  ({t.rows_note})"] + [f"  {a:<14} {b}" for a, b in t.rows] + ["", t.foot_head] + [f"  • {x}" for x in t.foot]
    if t.mantra:
        out += [f"  {t.mantra[0]}  ({t.mantra[1]})"]
    out += ["", "YOUTUBE TITLE", t.title, "ENGLISH TITLE", t.title_en, "", "DESCRIPTION", build_seo(t).full_caption(), ""]
    return "\n".join(out)


def main() -> None:
    for k, f in ALL.items():
        print(review_sheet(f()))
        print("=" * 80)


if __name__ == "__main__":
    main()
