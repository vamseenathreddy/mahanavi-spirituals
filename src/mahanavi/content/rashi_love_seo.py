"""Titles of the 2027 love life Shorts (one per rashi). PROPOSED for the owner's approval: nothing posts from here yet.

Owner 2026-12-18: spoken Telugu, not dramatic, ending the way people talk ("ఏ నెలలో శుభవార్త వినబోతున్నారు?"), with the English name in the title.
Format: Telugu part | English | Mahanavi Spirituals (100 characters at most in all). Every rashi has its own wording, so the twelve do not read alike in
Studio and the feed. Rashis whose best month is only 4 stars on the card (Karkataka, Simha, Kanya, Vruschika, Dhanussu) get a plain question that
promises nothing. The Telugu is proofread by the owner before anything posts."""
from __future__ import annotations

BRAND = "Mahanavi Spirituals"
ENGLISH = ["Mesha", "Vrushabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vruschika", "Dhanussu", "Makara", "Kumbha", "Meena"]
TELUGU = [
    "మేష రాశి వారు ఏ నెలలో ప్రేమలో శుభవార్త వినబోతున్నారు?",
    "వృషభ రాశి వారికి 2027లో ప్రేమలో ఏం జరగబోతోంది?",
    "మిథున రాశి ప్రేమలో మధ్యస్థంగా ఉంది, ఆచితూచి అడుగేయండి",
    "కర్కాటక రాశి వారు 2027లో ప్రేమలో జాగ్రత్త",
    "సింహ రాశి వారు 2027లో ప్రేమలో జాగ్రత్త",
    "కన్య రాశి వారికి ప్రేమలో మంచి రోజులు ఎప్పుడు?",
    "తుల రాశి వారు ఏ నెలలో ప్రేమలో శుభవార్త వింటారు?",
    "వృశ్చిక రాశి వారికి ప్రేమలో మధురమైన నెల ఏది?",
    "ధనుస్సు రాశి వారికి ప్రేమలో కలిసి వచ్చే నెల ఏది?",
    "మకర రాశి వారికి ప్రేమలో అద్భుతమైన జీవితం ఎదురుచూస్తుంది",
    "కుంభ రాశి ప్రేమలో మధ్యస్థంగా ఉంది, ఆచితూచి అడుగేయండి",
    "మీన రాశి వారికి ప్రేమలో అద్భుతమైన జీవితం ఎదురుచూస్తుంది",
]
# Owner 2026-12-18 (second round): every title has "ప్రేమలో" in Telugu and "in Love" in English, so the English part is "{Name} in Love 2027".

# Owner 2026-12-18: the two rashis with the best love life on the cards get the "wonderful love life is waiting for you" title. Picked by the average
# stars of the 12 months, then the number of 5 star months (Makara 3.5 and five 5-star months, Meena 3.5 and four; Vruschika also 3.5 but has none).
# A test keeps this list equal to what the data says.
BEST = (9, 11)


# Owner 2026-12-18: two rashis get a gentle "be careful in love matters" title. They are the two with the lowest average stars on their cards (Simha,
# Karkataka and Dhanussu all average 2.6; the sum of the monthly scores decides: Simha -29.0, Karkataka -28.0, Dhanussu -23.9). Warm wording, no fear.
CAUTION = (3, 4)


# Owner 2026-12-18: two rashis in the middle of the ranking get a "it is average, step carefully" title: the 6th and 7th of 12 by the same order as
# above (average stars, then the sum of the monthly scores): Kumbha 3.2 and Mithuna 2.8.
MIDDLE = (2, 10)


def title(rashi: int) -> str:
    return f"{TELUGU[rashi]} | {ENGLISH[rashi]} in Love 2027 | {BRAND}"


# ---------------------------------------------------------------------------------------------------------------------------------------------
# Description, hashtags, English localization and the series playlist (owner 2026-12-18 22:21 IST: "make playlist and publish all tomorrow morning in
# abhijit muhurtham"). Rules as for the business Shorts: no links, no "tomorrow", a plain general-guidance note, Telugu first and an English mirror for
# English search and the English localization.
# ---------------------------------------------------------------------------------------------------------------------------------------------
from mahanavi.content import rashi_love as rl  # noqa: E402
from mahanavi.content.alert_seo import ShortSeoContent  # noqa: E402
from mahanavi.content.rashi_business_seo import MONTH_EN  # noqa: E402

YEAR = rl.YEAR
SERIES = "ప్రేమ జీవితం 2027 | Love Life by Rashi 2027"
SERIES_DESC = "2027 లో 12 రాశుల వారి ప్రేమ జీవితం: ఏ నెలలో శుభవార్త, ఏ నెలలో జాగ్రత్త. Love life forecast by rashi for 2027, in Telugu."
SUBSCRIBE = "మీ రాశి ప్రేమ అంచనాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
ENGAGE = "మీ రాశి ఏదో కామెంట్ చేయండి, మీ ప్రేమ కథ కూడా పంచుకోండి."
DISCLAIMER = ("ఈ అంచనాలు గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం కాదు. "
              "ప్రేమ, పెళ్లి నిర్ణయాలకు మీ సొంత విచక్షణ, పెద్దల సలహా ముఖ్యం.")
TIER_LINE = {5: "ప్రేమలో శుభవార్త వినే కాలం", 4: "అనురాగం పెరిగే కాలం", 3: "ప్రశాంతంగా సాగే కాలం", 2: "మనసు విప్పి మాట్లాడాల్సిన కాలం",
             1: "సర్దుకుపోతే బంధం బలపడే కాలం"}
TIER_EN = {5: "good news in love", 4: "affection grows", 3: "calm and steady", 2: "talk openly and be patient", 1: "adjust and the bond grows stronger"}
TIP_EN = {
    "తొందరపడి మాట అనకండి, ఒక్క క్షణం ఆగండి": "do not rush a harsh word, pause for a moment",
    "మనసులో మాటను ప్రేమగా చెప్పండి": "say what is in your heart lovingly",
    "శుక్రవారం లక్ష్మీదేవిని పూజించండి": "pray to Goddess Lakshmi on Fridays",
    "మంగళవారం హనుమాన్ చాలీసా చదవండి": "read the Hanuman Chalisa on Tuesdays",
}


def seo_title(rashi: int) -> str:
    """the YouTube title without the channel name (the uploader adds ' | Mahanavi Spirituals', which is how title() ends)"""
    return f"{TELUGU[rashi]} | {ENGLISH[rashi]} in Love {YEAR}"


def needles(rashi: int) -> list[str]:
    """what the duplicate guards look for in the channel's recent titles to know this rashi's love Short is already there"""
    return [TELUGU[rashi]]


def english_title(rashi: int) -> str:
    return f"{ENGLISH[rashi]} Rasi Love Life {YEAR}: Best Months for Love and Marriage (Telugu)"


def _en_list(items: list[str]) -> str:
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def english_block(rashi: int, d: dict) -> str:
    tr, en = ENGLISH[rashi], d["name_en"]
    ms = d["months"]
    order = sorted(range(12), key=lambda i: (-ms[i]["score"], i))
    mon = lambda ix: _en_list([MONTH_EN[ms[i]["month_te"]] for i in sorted(ix)])
    low = [i for i in sorted(range(12), key=lambda i: (ms[i]["score"], i)) if ms[i]["stars"] <= 2][:2] or [min(range(12), key=lambda i: ms[i]["score"])]
    tips = [TIP_EN[t] for t in d["tips"][:-1]] + [f"do not sulk over small things in {mon(low)}, talk openly"]
    rem = [TIP_EN[t] for t in d["remedy"]]
    quick = [f"Best months to express your love and to meet new people: {mon(order[:2])}.", f"Good months for marriage talks: {mon(order[2:4])}.",
             f"The sweetest month of {YEAR} for love: {MONTH_EN[ms[order[0]]['month_te']]}.", f"Months to talk openly and be patient: {mon(low)}.",
             f"Planet of love: Shukra (Venus).", f"Gentle advice: {'; '.join(tips)}.", f"To make the bond stronger: {'; '.join(rem)}."]
    return (
        f"{tr.upper()} RASI ({en.upper()}) LOVE LIFE {YEAR} IN TELUGU\n\n"
        f"How will love life be for {tr} rasi, the {en} Moon sign, in {YEAR}? This Short is a month by month love forecast in Telugu: the best months to say "
        "I love you, the months good for marriage talks, the months to be patient, and simple, kind advice for couples and for those looking for love.\n\n"
        "Quick answers\n" + "\n".join(f"• {q}" for q in quick) + "\n\n"
        f"How to read the video: all twelve months of {YEAR} come with a star score and a short line. Watch till the end to see the two shooting stars "
        "touch the hearts. The stars stay in place, so you can pause and read.\n\n"
        "How the months are scored: from the gochara, the movement of Venus, Jupiter, Saturn, Mars, Rahu and Mercury through the year, counted from the "
        "Moon sign, with extra weight when Venus or Jupiter stands in the houses of romance and partnership. Find your Moon sign (janma rasi) from your "
        "birth details and read your own rasi.\n\n"
        "Comment your rasi and share this Short with someone you love. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications "
        "to get the love forecast of every other rasi too.\n\n"
        "General guidance only, not a personal horoscope. Take love and marriage decisions with your own good judgment and the advice of elders."
    )


def build_seo(rashi: int) -> ShortSeoContent:
    d = rl.build(rashi)
    ms = d["months"]
    tiers: dict[int, list[str]] = {}
    for m in ms:
        tiers.setdefault(m["stars"], []).append(m["month_te"])
    rows = [f"{TIER_LINE[s]}: {', '.join(tiers[s])}" for s in sorted(tiers, reverse=True)]
    te = [
        f"{YEAR} లో {d['disp']} రాశి వారి ప్రేమ జీవితం ఎలా ఉంటుంది? ప్రేమ చెప్పడానికి, పెళ్లి మాటలకు ఏ నెలలు మంచివి, ఎప్పుడు ఓపిక పట్టాలి? "
        "నెలవారీ ప్రేమ రేటింగ్ ఈ వీడియోలో చూడండి.",
        "ఈ ఏడాది ముఖ్యాంశాలు:\n" + "\n".join(f"• {t}" for t in d["facts"]) + f"\nప్రేమ కారకుడు: {d['love_lord']}",
        "నెలవారీ ప్రేమ రేటింగ్:\n" + "\n".join(rows),
        "ప్రేమలో జాగ్రత్తలు:\n" + "\n".join(f"• {t}" for t in d["tips"]),
        "బంధం బలపడటానికి:\n" + "\n".join(f"• {t}" for t in d["remedy"]),
        f"{ENGAGE}\n{SUBSCRIBE}",
        DISCLAIMER,
    ]
    tr, en = ENGLISH[rashi], d["name_en"]
    words = (f"{d['disp']} రాశి ప్రేమ జీవితం {YEAR}, {d['disp']} రాశి వారి ప్రేమలో శుభవార్త, {YEAR} లో ప్రేమ పెళ్లి యోగం, రాశి ప్రకారం ప్రేమ ఫలితాలు, "
             f"{tr} rasi love life {YEAR}, {tr} rashi love {YEAR}, {en} love horoscope {YEAR} telugu, {en} marriage {YEAR}, best month for love {YEAR} telugu, "
             "rasi wise love forecast telugu, telugu love astrology")
    desc = "\n\n".join(te) + f"\n\n{english_block(rashi, d)}\n\nSearch: {words}"
    return ShortSeoContent(title=seo_title(rashi), description=desc,
                           hashtags=["#Shorts", "#ప్రేమ", f"#{d['disp']}రాశి", f"#LoveLife{YEAR}", "#TeluguAstrology", "#MahanaviSpirituals"])


def localizations(rashi: int) -> dict[str, dict[str, str]]:
    d = rl.build(rashi)
    return {"en": {"title": english_title(rashi), "description": f"{english_block(rashi, d)}\n\n#Shorts #LoveLife{YEAR} #TeluguAstrology #MahanaviSpirituals"}}
