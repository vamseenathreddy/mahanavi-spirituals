"""Shani (Saturn) enters Mesha on 3 June 2027: one Short for all twelve rashis (Telugu card, English description). SAMPLE for the owner's review.

The sky (Swiss Ephemeris, Lahiri sidereal, checked 2026-12-18; re-check against the channel panchang before any post):
    Thu 3 Jun 2027 05:28 IST   Meena -> Mesha
    Mon 9 Aug 2027 22:54 IST   retrograde begins, in Mesha
    Wed 20 Oct 2027 07:12 IST  back into Meena (retrograde)
    Fri 24 Dec 2027 09:04 IST  direct again, in Meena
    Wed 23 Feb 2028 19:24 IST  Mesha again, for good
The card rates the stay in Mesha (3 Jun to 19 Oct 2027), because that is what the topic is about; the stay in Meena on either side keeps the
rating the rashis already have from the first half of 2027 (a footnote on the card says Saturn returns to Meena on 20 October).

How a rashi is rated: classic gochara, the house of Saturn counted from the Moon sign (janma rashi). Saturn in the 11th is the best, the 3rd and 6th are
good, the 12th / 1st / 2nd are the three phases of Sade Sati (ఏలినాటి శని), the 4th is Ardhashtama (Kantaka) Shani and the 8th is Ashtama Shani; the
other houses are mixed. Same houses as rashi_monthly.SAT_SPECIAL and rashi_weekly, so the channel never contradicts itself. General by Moon
sign, never a personal horoscope, and every line is worded warmly (no "do not" lines). The owner proofreads all Telugu before anything is posted.

    python -m mahanavi.content.rashi_shani            # prints the review sheet
"""
from __future__ import annotations

import datetime as dt

from mahanavi.content import rashi_monthly as rm
from mahanavi.content.alert_seo import ShortSeoContent
from mahanavi.content.rashi_weekly import RASHIS

ENTRY = dt.date(2027, 6, 3)             # Saturn enters Mesha
LAST_DAY = dt.date(2027, 10, 19)        # last day in Mesha; it is back in Meena on 20 Oct
SATURN_SIGN = 0                         # Mesha
SAT = rm.SAT_SPECIAL                    # {12: ఏలినాటి శని ఆరంభం, 1: ... మధ్య దశ, 2: ... ముగింపు, 8: అష్టమ శని, 4: అర్ధాష్టమ శని}

# house of Saturn from the Moon sign -> (stars out of 5, finer score that orders the countdown, Telugu line, English twin)
BY_HOUSE: dict[int, tuple[int, float, str, str]] = {
    11: (5, 5.0, "ఆదాయం పెరిగే అద్భుత సమయం", "income rises, a wonderful time"),
    3: (4, 4.3, "ఏలినాటి శని నుంచి ఊరట", "relief from Sade Sati"),
    6: (4, 4.0, "పోటీలో విజయం, అప్పులు తగ్గుతాయి", "success in competition and lighter debts"),
    10: (3, 3.4, "పనిభారం ఉన్నా గుర్తింపు దక్కుతుంది", "heavy workload but recognition follows"),
    9: (3, 3.1, "అదృష్టం నెమ్మదిగా కలిసొస్తుంది", "luck turns your way slowly"),
    7: (3, 2.9, "భాగస్వామ్యంలో సర్దుకుపోతే మేలు", "adjusting in partnerships pays off"),
    5: (2, 2.4, "పిల్లల చదువుపై శ్రద్ధ పెట్టండి", "give extra attention to the children's studies"),
    2: (2, 2.2, f"{SAT[2]}, ఓర్పు ముఖ్యం", "last phase of Sade Sati, patience matters"),
    4: (2, 2.0, f"{SAT[4]}, ఇంట్లో ప్రశాంతత ముఖ్యం", "Ardhashtama Shani, peace at home matters"),
    12: (2, 1.9, f"{SAT[12]}, పొదుపు మేలు", "Sade Sati begins, saving pays off"),
    1: (1, 1.2, f"{SAT[1]}, ఓపికే బలం", "middle phase of Sade Sati, patience is your strength"),
    8: (1, 1.0, f"{SAT[8]}, ఆరోగ్యం జాగ్రత్త", "Ashtama Shani, take care of your health"),
}
SADE_SATI_TE = {12: "వృషభం (ఆరంభం)", 1: "మేషం (మధ్య దశ)", 2: "మీనం (ముగింపు)"}

# ---- text on the card (Telugu), all of it for the owner's proofreading
CARD_HEAD = ("శని మేష రాశిలోకి!", "మీ రాశికి ఎలా ఉంటుంది?")
FACTS_HEAD, FACTS_NOTE = "శని గోచారం 2027", "జన్మ రాశి ప్రకారం"
FACTS = ["జూన్ 3, 2027: శని మీనం నుంచి మేషంలోకి", "ఆగస్టు 9 నుంచి వక్రగతి", "అక్టోబర్ 20: తిరిగి మీనంలోకి"]
ROWS_HEAD, ROWS_NOTE = "రాశి వారీగా శని ఫలితం", "జూన్ 3 నుంచి అక్టోబర్ 19 వరకు"
REMEDY_HEAD = "శని అనుగ్రహం కోసం"
REMEDY = ["శనివారం నువ్వుల నూనె దీపం పెట్టండి", "శ్రమజీవులకు, పెద్దలకు సేవ చేయండి"]
MANTRA_HEAD, MANTRA, MANTRA_NOTE = "శని మంత్రం", "ఓం ప్రాం ప్రీం ప్రౌం సః శనయే నమః", "108 సార్లు, శనివారం ఉత్తమం"
DISCLAIMER = "సాధారణ అంచనాలు మాత్రమే, వ్యక్తిగత సలహా కాదు"


def house_of(rashi: int) -> int:
    """house of Saturn (in Mesha) counted from this rashi, 1..12"""
    return rm.house({"sat": SATURN_SIGN}, "sat", rashi)


def build() -> dict:
    """12 rows in rashi order; the countdown goes weakest first and the best rashi lands last (rows are keyed 'months' for the shared animation)"""
    rows = []
    for r in range(12):
        h = house_of(r)
        stars, score, line, line_en = BY_HOUSE[h]
        rows.append({"rashi": r, "name": RASHIS[r][0], "name_en": RASHIS[r][2], "house": h, "stars": stars, "score": score, "phrase": line,
                     "phrase_en": line_en, "month_te": RASHIS[r][0]})
    best = max(range(12), key=lambda i: (rows[i]["score"], i))
    return {"months": rows, "best": best, "year": 2027}


# ---------------------------------------------------------------- YouTube text (draft, nothing is posted)
TRANSLIT = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
TITLE_YT = "శని మేషంలోకి జూన్ 3, 2027: ఏ రాశికి ఊరట, ఏ రాశికి ఏలినాటి శని? | Shani 2027"      # 78 characters at most: " | Mahanavi Spirituals" is added on upload
TITLE_EN = "Shani Transit 2027: Saturn Enters Aries, Sade Sati for All 12 Rashis"
ENGAGE = "మీ జన్మ రాశి ఏదో కామెంట్ చేయండి."
SUBSCRIBE = "మీ రాశి శని ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఈ అంచనాలు గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు."


def _stars(n: int) -> str:
    return "★" * n + "☆" * (5 - n)


def english_block(d: dict) -> str:
    rows = d["months"]
    quick = [f"{TRANSLIT[r['rashi']]} ({r['name_en']}) {_stars(r['stars'])}: {r['phrase_en']}." for r in sorted(rows, key=lambda x: -x["score"])]
    return (
        "SHANI TRANSIT 2027 IN TELUGU: SATURN ENTERS ARIES (MESHA) ON 3 JUNE 2027\n\n"
        "Saturn (Shani) moves from Pisces (Meena) into Aries (Mesha) on 3 June 2027. It turns retrograde on 9 August, returns to Pisces on 20 October "
        "2027 and enters Aries again on 23 February 2028. What does the Shani transit mean for your Moon sign (janma rasi)? This Short gives a quick "
        "rating out of 5 stars for all twelve rashis for the stay in Aries, 3 June to 19 October 2027, with Sade Sati, Ardhashtama Shani and Ashtama Shani "
        "marked, in Telugu.\n\n"
        "Quick answers, best to weakest\n" + "\n".join(f"• {q}" for q in quick) + "\n\n"
        "Sade Sati: Taurus (Vrushabha) begins, Aries (Mesha) middle phase, Pisces (Meena) last phase. Ardhashtama Shani: Capricorn (Makara). Ashtama "
        "Shani: Virgo (Kanya). Aquarius (Kumbha) gets relief from Sade Sati for this stay.\n\n"
        "How to read the video: the Saturn sign made of stars breaks up and the stars fly to the twelve rashis, the weakest first, the best last. Once a star "
        "is placed it stays put, so you can pause and read.\n\n"
        "How the ratings are made: the house of Saturn counted from your Moon sign (gochara). Saturn in the 3rd, 6th and 11th is favourable; the 12th, 1st and "
        "2nd are the three phases of Sade Sati; the 4th is Ardhashtama (Kantaka) Shani and the 8th is Ashtama Shani. Find your Moon sign from your birth "
        "details and read your own rashi.\n\n"
        "Shani shanti: light a sesame oil lamp on Saturday, serve workers and elders, and chant the Shani beej mantra \"Om Pram Preem Proum Sah Shanaye "
        "Namah\" 108 times, Saturday is best.\n\n"
        "Tell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.\n\n"
        "General guidance only by Moon sign, not a personal horoscope. Planet dates are from the sidereal (Lahiri) sky and can differ by a few hours "
        "between panchangs."
    )


def build_seo() -> ShortSeoContent:
    d = build()
    rows = d["months"]
    lines = [f"{r['name']} {_stars(r['stars'])}: {r['phrase']}" for r in rows]
    te = [
        "శని గ్రహం జూన్ 3, 2027న మీనం నుంచి మేష రాశిలోకి ప్రవేశిస్తుంది. అక్టోబర్ 19 వరకు మేషంలో ఉంటుంది (ఆగస్టు 9 నుంచి వక్రగతి), అక్టోబర్ 20న తిరిగి "
        "మీనంలోకి వెళ్తుంది. ఈ కాలంలో మీ జన్మ రాశి ప్రకారం శని ఫలితం ఎలా ఉంటుందో 12 రాశులకు ఈ వీడియోలో చూడండి.",
        "రాశి వారీగా శని ఫలితం (జూన్ 3 నుంచి అక్టోబర్ 19 వరకు):\n" + "\n".join(lines),
        f"ఏలినాటి శని: {', '.join(SADE_SATI_TE[h] for h in (12, 1, 2))}. అర్ధాష్టమ శని: మకరం. అష్టమ శని: కన్య. కుంభం రాశికి ఈ కాలంలో ఏలినాటి శని నుంచి ఊరట. "
        "అక్టోబర్ 20 నుంచి ఫిబ్రవరి 2028 వరకు శని మళ్ళీ మీనంలో ఉంటాడు, ఆ కాలంలో ఫలితాలు మారతాయి.",
        f"శని అనుగ్రహం కోసం: శనివారం నువ్వుల నూనె దీపం, శ్రమజీవులకు, పెద్దలకు సేవ.\nశని మంత్రం: {MANTRA} ({MANTRA_NOTE})",
        f"{ENGAGE}\n{SUBSCRIBE}",
        NOTE_TE,
    ]
    words = ("శని గోచారం 2027, శని మేషంలోకి, ఏలినాటి శని 2027, అర్ధాష్టమ శని 2027, అష్టమ శని 2027, శని సాడే సాటి, "
             "shani transit 2027 telugu, saturn transit 2027 in aries, shani gochar 2027, sade sati 2027 telugu, sade sati rasi 2027, "
             "ardhashtama shani 2027, ashtama shani 2027, shani in mesha rasi, saturn in aries 2027")
    return ShortSeoContent(title=TITLE_YT, description="\n\n".join(te) + f"\n\n{english_block(d)}\n\nSearch: {words}",
                           hashtags=["#Shorts", "#శనిగోచారం", "#ShaniTransit2027", "#SadeSati", "#MahanaviSpirituals"])


def localizations() -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": f"{english_block(build())}\n\n#Shorts #ShaniTransit2027 #SadeSati #MahanaviSpirituals"}}


def review_sheet() -> str:
    """Everything the viewer will read, in one plain text file, so the owner can proofread the Telugu in one go."""
    d = build()
    out = ["SHANI 2027 SAMPLE SHORT: TELUGU FOR PROOFREADING (nothing is posted)", "", "ON THE CARD", "",
           f"Title line 1: {CARD_HEAD[0]}", f"Title line 2: {CARD_HEAD[1]}", "",
           f"Block heading: {FACTS_HEAD}      (right side: {FACTS_NOTE})"] + [f"  • {f}" for f in FACTS] + [
           "", f"Rows heading: {ROWS_HEAD}      (right side: {ROWS_NOTE})"]
    for r in d["months"]:
        out.append(f"  {r['name']:<10} {_stars(r['stars'])}   {r['phrase']}      [Saturn in house {r['house']} from this rashi]")
    out += ["", f"Block heading: {REMEDY_HEAD}"] + [f"  • {t}" for t in REMEDY] + [
            "", f"Block heading: {MANTRA_HEAD}", f"  {MANTRA}", f"  {MANTRA_NOTE}", "",
            "Subscribe lines (same as the business Shorts): రాశి ఫలితాల కోసం సబ్\u200cస్క్రైబ్ చేసి / నోటిఫికేషన్ ఆల్ ఆన్ చేయండి", f"Small note at the bottom: {DISCLAIMER}", "",
            "YOUTUBE TITLE", TITLE_YT, "", "YOUTUBE DESCRIPTION (Telugu part first, then English)", build_seo().full_caption(), "",
            "ENGLISH TITLE (for viewers whose YouTube language is English)", TITLE_EN]
    return "\n".join(out)


def main() -> None:
    print(review_sheet())


if __name__ == "__main__":
    main()
