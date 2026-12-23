"""
2027 card "who never forgets a betrayal" (owner 2026-12-23 11:28 IST: "Do short like this but change design, this is idea only, give in percentage for
all rasis and highlight 3 to 5 rasis swabavam. Do for 2027").

All twelve rashis get a number out of 100 and the top four also get one line about their nature. The numbers are a relative reading of each sign's
temperament (element, quality, ruling graha), not a horoscope and not computed from 2027 planet positions.

Then (11:35) "put god photos and one mantram for cooling down this rasis": Shiva and Durga on the card, and the krodha prashamana mantra, the one widely
given for calming anger (searched 23 Dec; no scripture source was found for it, so the text never claims one).
"""
from __future__ import annotations

from mahanavi.content import rashi_topics as rt
from mahanavi.content.rashi_luck import LuckSeo
from mahanavi.content.rashi_weekly import RASHIS

YEAR = 2027
HEAD_1 = "ద్రోహం చేస్తే"
HEAD_2 = "ఎప్పటికీ మర్చిపోని రాశులు"
MANTRA_HEAD = "కోపం చల్లారాలంటే ఈ మంత్రం జపించండి"
MANTRA = ("ఓం శాంతే ప్రశాంతే", "సర్వక్రోధోపశమని స్వాహా")
FOOT = "క్షమిస్తే ముందుగా తేలికయ్యేది మీ మనసే"
TOP = 4
TITLE = "ద్రోహం చేస్తే మర్చిపోని రాశులు 💔 మీ రాశికి ఎంత %? | Rasi Phalalu 2027"
TITLE_EN = "Which Rashis Never Forget a Betrayal? All 12 Zodiac Signs Ranked (2027)"
NEEDLE = "ద్రోహం చేస్తే మర్చిపోని రాశులు"                       # duplicate guard: part of the title that no other Short of ours carries
NOTE = "ఇది రాశి స్వభావం ఆధారంగా సరదాగా ఇచ్చిన అంచనా మాత్రమే, జాతకం కాదు. ప్రతి మనిషి స్వభావం వేరు."

# (rashi index, out of 100), highest first
SCORES = [(7, 95), (1, 90), (4, 85), (3, 82), (9, 76), (0, 68), (5, 62), (10, 54), (6, 46), (8, 38), (2, 32), (11, 26)]

NATURE = {
    7: "మనసులో దాచుకుంటారు, మర్చిపోరు",
    1: "నమ్మకం పోతే మళ్లీ నమ్మరు",
    4: "గౌరవం దెబ్బతింటే దూరమవుతారు",
    3: "క్షమించినా బాధను మర్చిపోరు",
}


def table() -> list[dict]:
    """rows in rank order: rank, rashi index, names, score, and the nature line (top rows only)"""
    return [{"rank": n, "rashi": r, "name": RASHIS[r][0], "name_en": RASHIS[r][2], "score": s, "nature": NATURE.get(r, "") if n <= TOP else ""}
            for n, (r, s) in enumerate(SCORES, start=1)]


def rows_text() -> list[str]:
    """one line per rashi, highest first, with the search words Vrischika and the Telugu name plus rashi"""
    out = []
    for r in table():
        disp = r["name"][:-1] if r["name"].endswith("ం") else r["name"]
        line = f"{r['rank']}. {disp} రాశి ({rt.TRANSLIT[r['rashi']]}): {r['score']}%"
        out.append(f"{line}, {r['nature']}" if r["nature"] else line)
    return out


def mantra_line() -> str:
    return f"{MANTRA[0]} {MANTRA[1]}"


def comment_text() -> str:
    """the first comment (the channel adds its hashtags)"""
    return "\n".join(["ద్రోహం చేస్తే మర్చిపోని రాశులు", *rows_text(), "", f"{MANTRA_HEAD}:", mantra_line(), "", "మీ రాశి ఏది? క్షమిస్తారా, మర్చిపోతారా? కామెంట్ చేయండి 🙏"])


def english_block() -> str:
    return (f"Which zodiac signs find it hardest to forget a betrayal? All 12 Moon signs, Mesha to Meena (Aries to Pisces), ranked out of 100 by their "
            f"traditional temperament, in Telugu ({YEAR}). For fun and reflection only, not a personal horoscope.")


def localizations() -> dict[str, dict[str, str]]:
    return {"en": {"title": TITLE_EN, "description": english_block()}}


def build_seo() -> LuckSeo:
    faq = ["❓ ద్రోహాన్ని ఎక్కువగా గుర్తుంచుకునే రాశి ఏది?\nరాశి స్వభావం ప్రకారం వృశ్చిక రాశి ముందుంటుంది, తర్వాత వృషభం, సింహం, కర్కాటకం.",
           f"❓ కోపం తగ్గడానికి ఏ మంత్రం జపించాలి?\n{mantra_line()}",
           "❓ మీ జన్మ రాశి ఏది?\nమీరు పుట్టినప్పుడు చంద్రుడు ఉన్న రాశే మీ జన్మ రాశి."]
    te = [f"{HEAD_1} {HEAD_2} ఏవి? మేషం నుంచి మీనం వరకు 12 రాశుల స్వభావం, 100కి ఎవరికి ఎంత? {YEAR}లో మీ బంధాల్లో నమ్మకం నిలబెట్టుకోండి.",
          "\n".join(rows_text()),
          f"🕉️ {MANTRA_HEAD}:\n{mantra_line()}",
          "\n".join(faq),
          f"{FOOT} 🙏\n{rt.ENGAGE}\n{rt.SUBSCRIBE}",
          NOTE]
    words = f"కోపం తగ్గడానికి మంత్రం, mantra to control anger, రాశి స్వభావం, {YEAR} రాశి ఫలాలు, రాశి ఫలితాలు {YEAR}, rasi phalalu {YEAR}, rashi swabhavam telugu, zodiac signs in telugu, {YEAR} horoscope telugu"
    extra = ["కోపం తగ్గడానికి మంత్రం", "mantra for anger", "రాశి స్వభావం", f"{YEAR} రాశి ఫలాలు", "ద్రోహం", "క్షమించని రాశులు", f"rasi phalalu {YEAR}", f"{YEAR} rasi phalalu telugu", "rashi swabhavam",
             "zodiac signs telugu", f"{YEAR} horoscope telugu", "telugu astrology", "rasi phalalu"]
    extra += [f"{rt.TRANSLIT[i]} rasi".lower() for i in range(12)]
    return LuckSeo(title=TITLE, description="\n\n".join(te) + f"\n\n{english_block()}\n\n{words}",
                   hashtags=["#Shorts", f"#RasiPhalalu{YEAR}", "#రాశిఫలాలు", "#రాశిస్వభావం", "#ZodiacSigns", "#TeluguAstrology", "#MahanaviSpirituals"], extra_tags=extra)
