"""Sade Sati (ఏలినాటి శని): how long it lasts for each of the twelve rashis. One Short for all twelve (Telugu card, English description). SAMPLE for the owner's review.

Why this topic (owner, 2026-12-18 23:40 IST, from the Studio list "What your audience watches"): three of the ten recent Telugu uploads were about the same
question, "until when is Sade Sati for my rashi" (Aalayam 163.8K, Supru and Sowji 419.5K) or "who must be careful in 2027" (Sai Hyderabad 421.3K).
The Shani transit sample (content/rashi_shani.py) rates the stay of Saturn in Mesha; this one answers the duration question with dates.

Rule: Sade Sati of a rashi is the time Saturn spends in the sign before it, in the sign itself and in the sign after it (houses 12, 1 and 2 from the Moon
sign). It starts when Saturn first enters the sign before and ends when Saturn finally leaves the sign after, so a short return of Saturn (it turns
retrograde) does not end or restart it. The sky is the Swiss Ephemeris (Moshier), Lahiri sidereal, computed here from the date, in IST; panchangs can differ
by a few hours and a few use another ayanamsa, so the Short says "per the Lahiri sky" nowhere on the card but the description does. Re-check against the
channel panchang before any post.

    python -m mahanavi.content.rashi_sadesati            # prints the review sheet
"""
from __future__ import annotations

import datetime as dt
import functools

import swisseph as swe

from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.content.rashi_weekly import RASHIS

IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
TODAY = dt.date(2026, 12, 18)                       # the day the sample was built: decides "now", "next" and the star rating
MONTH_TE = ["జనవరి", "ఫిబ్రవరి", "మార్చి", "ఏప్రిల్", "మే", "జూన్", "జూలై", "ఆగస్టు", "సెప్టెంబర్", "అక్టోబర్", "నవంబర్", "డిసెంబర్"]
MONTH_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
TRANSLIT = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]


@functools.lru_cache(maxsize=1)
def ingresses() -> list[tuple[dt.datetime, int, int]]:
    """every sign change of Saturn (IST, sidereal) from 2005 to 2062, retrograde returns included: (moment, from sign, to sign)"""
    swe.set_sid_mode(swe.SIDM_LAHIRI)

    def sign(jd: float) -> int:
        return int(swe.calc_ut(jd, swe.SATURN, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)[0][0] // 30) % 12

    jd, end = swe.julday(2005, 1, 1, 0.0), swe.julday(2062, 1, 1, 0.0)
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


def spans(rashi: int) -> list[tuple[dt.datetime, dt.datetime]]:
    """every Sade Sati of this rashi from 2005 on: (first entry of Saturn into the sign before, final exit from the sign after).
    Stays in the three signs are joined when Saturn is away for less than a year (a retrograde return), so such a return neither ends nor restarts it."""
    ing = ingresses()
    mine = {(rashi - 1) % 12, rashi, (rashi + 1) % 12}
    out: list[list[dt.datetime]] = []
    for k, (t, _f, to) in enumerate(ing):
        came_in = to in mine and (k == 0 or ing[k - 1][2] not in mine)
        if came_in:                                                                 # Saturn comes in from outside the three signs
            if out and t - out[-1][1] < dt.timedelta(days=366):
                out[-1][1] = dt.datetime.max.replace(tzinfo=IST)                    # a return after a short absence: the same Sade Sati goes on
            else:
                out.append([t, dt.datetime.max.replace(tzinfo=IST)])
        elif out and ing[k - 1][2] in mine and to not in mine:                      # Saturn goes out of the three signs
            out[-1][1] = t
    return [(s, e) for s, e in out if e.year < 3000]


def period(rashi: int, after: dt.date) -> tuple[dt.datetime, dt.datetime]:
    """the Sade Sati of this rashi that is on or next after `after`"""
    for s, e in spans(rashi):
        if e.date() >= after:
            return s, e
    raise ValueError("no Sade Sati found")


def last_ended(rashi: int, before: dt.date) -> tuple[dt.datetime, dt.datetime] | None:
    """the latest Sade Sati of this rashi that ended before `before`, else None"""
    done = [(s, e) for s, e in spans(rashi) if e.date() < before]
    return done[-1] if done else None


def _my(t: dt.datetime) -> str:
    return f"{MONTH_TE[t.month - 1]} {t.year}"


def _my_en(t: dt.datetime) -> str:
    return f"{MONTH_EN[t.month - 1]} {t.year}"


def status(start: dt.datetime, end: dt.datetime, today: dt.date = TODAY) -> str:
    return "now" if start.date() <= today <= end.date() else "next"


def stars_for(rashi: int, start: dt.datetime, end: dt.datetime) -> tuple[int, float]:
    """relief stars: 1 = the middle phase is on now, 2 = the first phase is on or it starts within a year, 3 = the last phase or it starts within 3.5 years,
    4 = it starts in 3.5 to 7 years, 5 = later still. The finer score orders the countdown (the most relief lands last)."""
    now = TODAY
    if start.date() <= now <= end.date():
        ing = ingresses()
        cur = [e for e in ing if e[0].date() <= now][-1][2]            # the sign Saturn is in now
        if cur == rashi:
            return 1, 1.0
        if cur == (rashi - 1) % 12:
            return 2, 2.0
        return 3, 3.0 + (end.date() - now).days / 1e5
    yrs = (start.date() - now).days / 365.25
    if yrs < 1:
        return 2, 2.2
    if yrs < 3.5:
        return 3, 3.0 + yrs / 10
    if yrs < 7:
        return 4, 4.0 + yrs / 100
    return 5, 5.0 + yrs / 100


# ---- text on the card (Telugu), all of it for the owner's proofreading
CARD_HEAD = ("ఏలినాటి శని ఎప్పటివరకు?", "మీ రాశికి తేదీలు ఇవే")
FACTS_HEAD, FACTS_NOTE = "శని గోచారం", "జన్మ రాశి ప్రకారం"
ROWS_HEAD, ROWS_NOTE = "రాశి వారీగా ఏలినాటి శని", "నక్షత్రాలు ఎక్కువ అంటే ఊరట ఎక్కువ"
REMEDY_HEAD = "శని అనుగ్రహం కోసం"
REMEDY = ["శనివారం నువ్వుల నూనె దీపం పెట్టండి", "శ్రమజీవులకు, పెద్దలకు సేవ చేయండి"]
MANTRA_HEAD, MANTRA, MANTRA_NOTE = "శని మంత్రం", "ఓం ప్రాం ప్రీం ప్రౌం సః శనయే నమః", "108 సార్లు, శనివారం మంచిది"
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def _date(t: dt.datetime) -> str:
    return f"{MONTH_TE[t.month - 1]} {t.day}, {t.year}"


def facts() -> list[str]:
    ing = ingresses()
    sat = lambda f, to, after: next(e[0] for e in ing if e[1] == f and e[2] == to and e[0].date() > after)          # noqa: E731
    now = [RASHIS[r][0] for r in (10, 11, 0)]
    jun = sat(11, 0, TODAY)
    feb = sat(11, 0, jun.date() + dt.timedelta(days=30))
    return [f"ఇప్పుడు ఏలినాటి శని: {', '.join(now)}", f"{_date(jun)}: శని మేషంలోకి, కుంభానికి ఊరట, వృషభానికి ఆరంభం",
            f"{_date(feb)}: కుంభానికి పూర్తిగా ముగింపు"]


def build() -> dict:
    """12 rows in rashi order (keyed 'months' for the shared animation); the countdown goes from the most affected to the one with the most relief"""
    rows = []
    for r in range(12):
        s, e = period(r, TODAY)
        stars, score = stars_for(r, s, e)
        now = status(s, e) == "now"
        phrase = f"ఇప్పుడు, {_my(e)} వరకు" if now else f"{_my(s)} నుంచి {_my(e)} వరకు"
        phrase_en = f"on now, until {_my_en(e)}" if now else f"{_my_en(s)} to {_my_en(e)}"
        rows.append({"rashi": r, "name": RASHIS[r][0], "name_en": RASHIS[r][2], "stars": stars, "score": score, "phrase": phrase, "phrase_en": phrase_en,
                     "month_te": RASHIS[r][0], "start": s, "end": e, "now": now})
    best = max(range(12), key=lambda i: (rows[i]["score"], i))
    return {"months": rows, "best": best, "year": 2027}


# ---------------------------------------------------------------- YouTube text (draft, nothing is posted)
TITLE_YT = "మీ రాశికి ఏలినాటి శని ఎప్పటివరకు? 12 రాశుల తేదీలు | Sade Sati End Date"           # " | Mahanavi Spirituals" is added on upload
TITLE_EN = "Sade Sati End Date for All 12 Rashis: How Long Does It Last for Your Moon Sign?"
ENGAGE = "మీ జన్మ రాశి ఏదో కామెంట్ చేయండి."
SUBSCRIBE = "మీ రాశి శని ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఈ తేదీలు శని గ్రహ గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు. పంచాంగాన్ని బట్టి తేదీల్లో కొన్ని గంటల తేడా ఉండవచ్చు."


def _stars(n: int) -> str:
    return "★" * n + "☆" * (5 - n)


def english_block(d: dict) -> str:
    rows = d["months"]
    quick = [f"{TRANSLIT[r['rashi']]} ({r['name_en']}): {r['phrase_en']}." for r in rows]
    return (
        "SADE SATI END DATE FOR YOUR RASHI, IN TELUGU\n\n"
        "Sade Sati (Elinati Shani) is the 7.5 year stay of Saturn (Shani) in the sign before your Moon sign, in your Moon sign and in the sign after it. "
        "How long does it last for your rashi, and when does it end? This Short lists the dates for all twelve rashis, with the Sade Sati that is on now, in Telugu.\n\n"
        "Quick answers\n" + "\n".join(f"• {q}" for q in quick) + "\n\n"
        "Saturn enters Aries (Mesha) on 3 June 2027: relief for Aquarius (Kumbha), the start for Taurus (Vrushabha). It returns to Pisces (Meena) on 20 October 2027 "
        "and enters Aries for good on 23 February 2028, so the Sade Sati of Kumbha ends fully on 23 February 2028.\n\n"
        "How to read the video: more stars mean more relief (1 star: the middle phase is on now, 5 stars: it is far away). Pause the Short to read the dates.\n\n"
        "Shani shanti: a sesame oil lamp on Saturday, service to workers and elders, and the Shani beej mantra \"Om Pram Preem Proum Sah Shanaye Namah\" 108 times.\n\n"
        "Tell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.\n\n"
        "General guidance only by Moon sign, not a personal horoscope. Dates use the sidereal (Lahiri) sky and can differ by a few hours between panchangs."
    )


SERIES = "శని గోచారం 2027 | Shani Transit and Sade Sati by Rashi"
SERIES_DESC = ("ఏలినాటి శని ఎప్పటివరకు, శని గోచారం 2027, మీ రాశికి శని ఫలితాలు: 12 రాశులకు తేదీలతో షార్ట్స్. Shani transit and Sade Sati dates for all 12 rashis in Telugu.")
FAQ_TE = [
    "ఏలినాటి శని అంటే ఏమిటి? శని గ్రహం మీ జన్మ రాశికి ముందు రాశిలో, మీ రాశిలో, తర్వాతి రాశిలో ఉండే సుమారు ఏడున్నర ఏళ్ల కాలం. ప్రతి రాశిలో సుమారు రెండున్నర ఏళ్లు ఉంటాడు, అందుకే మూడు దశలు: ఆరంభం, మధ్య దశ, ముగింపు.",
    "మీ జన్మ రాశి ఎలా తెలుసుకోవాలి? పుట్టిన తేదీ, సమయం, ప్రదేశం ప్రకారం పుట్టిన రోజున చంద్రుడు ఉన్న రాశే మీ జన్మ రాశి (చంద్ర రాశి).",
    "ఏలినాటి శని ఇప్పుడు ఎవరికి? కుంభం (ముగింపు దశ), మీనం (మధ్య దశ), మేషం (ఆరంభ దశ) రాశుల వారికి. వృషభ రాశికి జూన్ 3, 2027న మొదలవుతుంది.",
]


def build_seo() -> ShortSeoContent:
    d = build()
    rows = d["months"]
    lines = [f"{r['name']} {_stars(r['stars'])}: {r['phrase']}" for r in rows]
    te = [
        "ఏలినాటి శని ఎప్పటివరకు? మీ రాశికి ఏలినాటి శని ఎప్పుడు మొదలవుతుంది, ఎప్పుడు ముగుస్తుంది? కుంభం, మీనం, మేషం, వృషభం సహా 12 రాశులకు తేదీలు 2055 వరకు ఈ షార్ట్‌లో చూడండి.",
        "రాశి వారీగా ఏలినాటి శని కాలం (నక్షత్రాలు ఎక్కువ అంటే ఊరట ఎక్కువ):\n" + "\n".join(lines),
        "జూన్ 3, 2027న శని మేషంలోకి వెళ్తాడు: కుంభ రాశికి ఊరట, వృషభ రాశికి ఆరంభం. అక్టోబర్ 20న శని వక్రగతిలో మళ్ళీ మీనంలోకి వస్తాడు, ఫిబ్రవరి 23, 2028న మేషంలోకి శాశ్వతంగా వెళ్తాడు. "
        "అందుకే కుంభ రాశికి ఏలినాటి శని పూర్తిగా ముగిసేది ఫిబ్రవరి 23, 2028న.",
        "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(FAQ_TE),
        f"శని అనుగ్రహం కోసం: శనివారం నువ్వుల నూనె దీపం, శ్రమజీవులకు, పెద్దలకు సేవ.\nశని మంత్రం: {MANTRA} (108 సార్లు, శనివారం మంచిది)\n\n{ENGAGE}\n{SUBSCRIBE}",
        NOTE_TE,
    ]
    words = ("ఏలినాటి శని ఎప్పటివరకు, ఏలినాటి శని ఎప్పుడు ముగుస్తుంది, ఏలినాటి శని ఎప్పుడు మొదలవుతుంది, ఏలినాటి శని 2027, ఏలినాటి శని 2028, ఏలినాటి శని తేదీలు, ఏలినాటి శని రాశి వారీగా, "
             "శని మేషంలోకి, కుంభ రాశి ఏలినాటి శని, మీన రాశి ఏలినాటి శని, మేష రాశి ఏలినాటి శని, వృషభ రాశి ఏలినాటి శని, ఏలినాటి శని కాలవ్యవధి, "
             "sade sati end date, sade sati 2027 telugu, sade sati 2028, elinati shani telugu, elinati shani 2027, sade sati rasi wise, sade sati kumbha rashi end date, "
             "sade sati meena rashi, sade sati mesha rashi, sade sati vrushabha rashi, shani sade sati duration")
    return ShortSeoContent(title=TITLE_YT, description="\n\n".join(te) + f"\n\n{english_block(d)}\n\nSearch: {words}",
                           hashtags=["#Shorts", "#ఏలినాటిశని", "#SadeSati", "#శని", "#ShaniTransit2027", "#TeluguAstrology", "#MahanaviSpirituals"])


def localizations() -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": f"{english_block(build())}\n\n#Shorts #SadeSati #ShaniTransit2027 #MahanaviSpirituals"}}


def review_sheet() -> str:
    d = build()
    out = ["SADE SATI SAMPLE SHORT: TELUGU FOR PROOFREADING (nothing is posted)", "", "ON THE CARD", "",
           f"Title line 1: {CARD_HEAD[0]}", f"Title line 2: {CARD_HEAD[1]}", "", f"Block heading: {FACTS_HEAD}      (right side: {FACTS_NOTE})"] + [f"  • {f}" for f in facts()] + [
           "", f"Rows heading: {ROWS_HEAD}      (right side: {ROWS_NOTE})"]
    for r in d["months"]:
        out.append(f"  {r['name']:<10} {_stars(r['stars'])}   {r['phrase']}")
    out += ["", f"Block heading: {REMEDY_HEAD}"] + [f"  • {t}" for t in REMEDY] + ["", f"Block heading: {MANTRA_HEAD}", f"  {MANTRA}", f"  {MANTRA_NOTE}", "",
            "YOUTUBE TITLE", TITLE_YT, "", "YOUTUBE DESCRIPTION (Telugu part first, then English)", build_seo().full_caption(), "", "ENGLISH TITLE", TITLE_EN]
    return "\n".join(out)


def main() -> None:
    print(review_sheet())


if __name__ == "__main__":
    main()


# ---- the table card (owner 2026-12-22, from a competitor's 607K-view Short): every rashi with its dates, a status, and what "రాజయోగం" means ----
YEARS_NEAR = 8                                     # an ended Sade Sati is shown only if it ended within 8 years and the next is further than 8 years away
RAJA_RASHIS = (1, 6, 9, 10)                        # Vrushabha, Tula (Venus-ruled, Saturn is a friend), Makara, Kumbha (Saturn's own signs): the usual "mild or good" Sade Sati signs
RAJA_NAME, RAJA_TAG = "రాజయోగం", "రాజయోగ అవకాశం"
RAJA_HEAD = "రాజయోగం అంటే ఏమిటి?"
RAJA_BODY = ("పేరు, పదవి, ధనం, గౌరవం తెచ్చిపెట్టే శుభ యోగం. కొన్ని రాశుల వారికి ఏలినాటి శని కష్టాల బదులు ఎదుగుదల ఇస్తుందని నమ్మకం. "
             "అది మీ జాతకంలో శని స్థానాన్ని బట్టి ఉంటుంది.")
TABLE_HEAD = ("ఏలినాటి శని కాలవ్యవధి", "మీ రాశికి ఎప్పుడు? ఎప్పటి వరకు?")
STATUS_TE = {"ended": "ముగిసింది", "now": "నడుస్తోంది", "next": "రాబోతోంది"}


def table_rows(today: dt.date) -> list[dict]:
    """12 rows in the order the Sade Sati starts: {r, name, start, end, status, raja}"""
    rows = []
    for r in range(12):
        s, e = period(r, today)
        status = "now" if s.date() <= today <= e.date() else "next"
        if status == "next" and (s.date() - today).days > YEARS_NEAR * 365:
            last = last_ended(r, today)
            if last and (today - last[1].date()).days <= YEARS_NEAR * 365:
                (s, e), status = last, "ended"
        rows.append({"r": r, "name": RASHIS[r][0], "start": s, "end": e, "status": status, "raja": r in RAJA_RASHIS and status != "ended"})
    return sorted(rows, key=lambda x: x["start"])


# ---- SEO for the table Short ----
TABLE_TITLE = "ఏలినాటి శని కాలవ్యవధి వివరాలు ✨ #Shorts"                       # the same words as the 607K-view Short the owner picked as the model (2026-12-22)
TABLE_NEEDLE = "ఏలినాటి శని కాలవ్యవధి వివరాలు"
TABLE_TITLE_EN = "Sade Sati Duration for All 12 Rashis: Start and End Dates, What Rajayogam Means"


def _line(row: dict) -> str:
    return f"• {row['name']}: {_my(row['start'])} నుండి {_my(row['end'])} వరకు ({STATUS_TE[row['status']]})" + (f", {RAJA_TAG}" if row["raja"] else "")


def table_english(today: dt.date) -> str:
    rows = table_rows(today)
    en = "; ".join(f"{TRANSLIT[x['r']]} {_my_en(x['start'])} to {_my_en(x['end'])}" for x in rows)
    return (f"Sade Sati (Elinati Shani) duration for all twelve rashis in Telugu: {en}. "
            "Sade Sati of a rashi is the time Saturn spends in the sign before it, in the sign itself and in the sign after it, about seven and a half years. "
            "Saturn turns retrograde and briefly returns to the previous sign, and that return is counted as part of the same Sade Sati, so Kumbha ends in February 2028 and Meena in April 2030 "
            "(some panchangs show the first exit instead, June 2027 and August 2029). "
            "Rajayogam means a favourable combination that brings name, position, wealth and respect; for a few Moon signs, Vrushabha, Tula and Kumbha, Sade Sati is traditionally believed to be mild or even good. "
            "Dates use the sidereal (Lahiri) sky and can differ by a few hours between panchangs. General guidance by Moon sign, not a personal horoscope.\n\n"
            "Tell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.")


def table_seo(today: dt.date) -> ShortSeoContent:
    rows = table_rows(today)
    te = [
        f"{TABLE_NEEDLE}: మీ రాశికి ఏలినాటి శని ఎప్పుడు మొదలవుతుంది, ఎప్పటి వరకు ఉంటుంది? 12 రాశుల తేదీలు, ఇప్పుడు నడుస్తున్న రాశులు, రాజయోగం అంటే ఏమిటో ఈ షార్ట్‌లో చూడండి.",
        "రాశి వారీగా ఏలినాటి శని కాలవ్యవధి:\n" + "\n".join(_line(x) for x in rows),
        f"{RAJA_HEAD}\n{RAJA_BODY}",
        "కుంభ, మీన రాశుల ముగింపు తేదీలు ఎందుకు భిన్నంగా కనిపిస్తాయి? శని వక్రగతిలో కొన్ని నెలలు వెనక్కి వచ్చి మళ్ళీ ముందు రాశిలోకి వెళ్తాడు. ఆ కాలాన్ని కూడా కలిపి లెక్కిస్తే కుంభ రాశికి ఫిబ్రవరి 2028, మీన రాశికి ఏప్రిల్ 2030 వరకు. "
        "కొన్ని పంచాంగాలు మొదటిసారి శని బయటకు వెళ్లే తేదీని (జూన్ 2027, ఆగస్టు 2029) చూపిస్తాయి.",
        "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(FAQ_TE[:2]),
        f"{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    words = ("ఏలినాటి శని కాలవ్యవధి వివరాలు, ఏలినాటి శని కాలవ్యవధి, ఏలినాటి శని ఎప్పటివరకు, ఏలినాటి శని రాశి వారీగా, ఏలినాటి శని 2027, ఏలినాటి శని తేదీలు, రాజయోగం అంటే ఏమిటి, "
             "కుంభ రాశి ఏలినాటి శని, మీన రాశి ఏలినాటి శని, మేష రాశి ఏలినాటి శని, వృషభ రాశి ఏలినాటి శని, "
             "elinati shani kalavyavadhi, sade sati duration telugu, sade sati dates all rashis, sade sati 2027, sade sati rasi wise, rajayogam meaning telugu, shani sade sati telugu")
    return ShortSeoContent(title=TABLE_TITLE, description="\n\n".join(te) + f"\n\n{table_english(today)}\n\nSearch: {words}",
                           hashtags=["#Shorts", "#ఏలినాటిశని", "#SadeSati", "#శని", "#రాజయోగం", "#TeluguAstrology", "#MahanaviSpirituals"])


def table_localizations(today: dt.date) -> dict[str, dict[str, str]]:
    return {"en": {"title": TABLE_TITLE_EN, "description": f"{table_english(today)}\n\n#Shorts #SadeSati #Rajayogam #MahanaviSpirituals"}}
