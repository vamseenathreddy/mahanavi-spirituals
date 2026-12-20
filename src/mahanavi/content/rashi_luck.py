"""2027: "అదృష్టం తలుపు తట్టాలంటే ఏ రాశి వారు ఏమి చేయాలి?" one card per rashi (owner 2026-12-20 07:14). SAMPLES for the owner's review; nothing here posts.

Each card: the rashi's ruling planet's deity and day, one good habit, the two best months of 2027 (the same gochara scoring as the percentage Shorts), a small daan,
the lucky colour and number. These are the traditional suggestions by ruling planet, worded as general guidance for the Moon sign, never as a personal horoscope."""
from __future__ import annotations

from dataclasses import dataclass, field

from mahanavi.content import rashi_percent as rp
from mahanavi.content.alert_seo import ShortSeoContent

CARD_LINES = ("2027 లో అదృష్టం", "తలుపు తట్టాలంటే", "ఏమి చేయాలో", "తెలుసుకోండి")
FOOT = "అదృష్టం కష్టపడేవారిని మాత్రమే వరిస్తుంది, బద్ధకస్తులను, నిర్లక్ష్యంగా ఉండేవారిని కాదు"
CTA = "మరిన్ని రాశి ఫలితాలకు సబ్‌స్క్రైబ్ చేయండి"
NOTE = "సాంప్రదాయ సూచనలు మాత్రమే, వ్యక్తిగత సలహా కాదు"
LABELS = ("పూజించవలసిన దైవం, రోజు", "ఈ అలవాట్లకు దగ్గరగా ఉండండి", "కలిసివచ్చే నెలలు", "కుదిరినప్పుడు చేయవలసిన దానం", "కలిసివచ్చే రంగు, సంఖ్య")

# per rashi: (deity and day, habit, daan, colour, number)
DATA = (
    ("ఆంజనేయ స్వామి, మంగళవారం", "ఉదయం కొంత వ్యాయామం చేయండి, మాటను మృదువుగా ఉంచండి", "ఎర్ర పప్పు", "ఎరుపు", "9"),
    ("మహాలక్ష్మి అమ్మవారు, శుక్రవారం", "ఇంటిని శుభ్రంగా, సువాసనతో ఉంచండి, ప్రతి నెలా కొంత పొదుపు చేయండి", "బియ్యం లేదా పంచదార", "తెలుపు", "6"),
    ("శ్రీమహావిష్ణువు, బుధవారం", "ప్రతి నెలా ఒక కొత్త విషయం నేర్చుకోండి, ఇచ్చిన మాట నిలబెట్టుకోండి", "పెసలు", "ఆకుపచ్చ", "5"),
    ("శివపార్వతులు, సోమవారం", "ఇంట్లో అందరితో ప్రేమగా మాట్లాడండి, రోజూ కాసేపు ధ్యానం చేయండి", "పాలు లేదా బియ్యం", "తెలుపు", "2"),
    ("సూర్య భగవానుడు, ఆదివారం", "ఉదయాన్నే సూర్య నమస్కారం చేయండి, పెద్దలను గౌరవించండి", "గోధుమలు లేదా బెల్లం", "బంగారు, నారింజ", "1"),
    ("వినాయకుడు, బుధవారం", "ప్రణాళిక రాసుకుని పని చేయండి, ఆరోగ్య నియమాలు పాటించండి", "పెసలు లేదా ఆకుకూరలు", "ఆకుపచ్చ", "5"),
    ("మహాలక్ష్మి అమ్మవారు, శుక్రవారం", "నిర్ణయాలను ఆలస్యం చేయకుండా తీసుకోండి, సంబంధాలను చక్కగా చూసుకోండి", "తెల్లని పువ్వులు లేదా పంచదార", "తెలుపు, లేత గులాబీ", "6"),
    ("సుబ్రహ్మణ్య స్వామి, మంగళవారం", "ఓర్పుతో పని చేయండి, మనసులోని పట్టుదలను మంచి పనుల వైపు మళ్లించండి", "ఎర్ర పప్పు", "ఎరుపు", "9"),
    ("గురు దత్తాత్రేయుడు, గురువారం", "గురువులను, పెద్దలను గౌరవించండి, చదువుకు సాయం చేయండి", "శనగలు లేదా పసుపు", "పసుపు", "3"),
    ("ఆంజనేయ స్వామి, శనివారం", "రోజూ ఒకే సమయానికి పని మొదలుపెట్టండి, శ్రమించే వారికి సాయం చేయండి", "నల్ల నువ్వులు", "నీలం", "8"),
    ("వేంకటేశ్వర స్వామి, శనివారం", "మీ కొత్త ఆలోచనలను అమలు చేయండి, నలుగురికి మేలు చేయండి", "అన్నదానం", "నీలం", "8"),
    ("శ్రీమహావిష్ణువు, గురువారం", "రోజూ కాసేపు మౌనంగా ప్రార్థన చేయండి, ఇతరులకు సాయం చేయండి", "అరటిపండ్లు లేదా శనగలు", "పసుపు", "3"),
)


def build(r: int) -> dict:
    p = rp.build(r)
    deity, habit, daan, colour, number = DATA[r]
    values = (deity, habit, p["months_te"], daan, f"{colour}, {number}")
    return {"rashi": r, "disp": p["disp"], "name": p["name"], "en": p["en"], "name_en": p["name_en"], "rows": list(zip(LABELS, values)),
            "months_te": p["months_te"], "foot": FOOT, "cta": CTA, "note": NOTE}


TRANSLIT = rp.TRANSLIT
YEAR = rp.YEAR

HEADLINES = (
    "మేష రాశి వారికి 2027 లో అదృష్టం తలుపు తట్టాలంటే ఇలా చేయండి",
    "వృషభ రాశి 2027: అదృష్టం తలుపు తట్టాలంటే ఏం చేయాలి?",
    "మిథున రాశి వారి అదృష్టం 2027 లో ఎప్పుడు తలుపు తడుతుంది?",
    "కర్కాటక రాశి 2027 అదృష్టం కోసం ఈ దైవాన్ని ఇలా పూజించండి",
    "సింహ రాశి వారికి అదృష్టం కలిసి రావాలంటే 2027 లో ఇవి చేయండి",
    "కన్య రాశి వారి అదృష్టం 2027 లో: శుభ నెలలు, రంగు, సంఖ్య ఇవే",
    "తుల రాశి 2027: అదృష్టం తలుపు తట్టాలంటే ఏమి చేయాలి?",
    "వృశ్చిక రాశి వారి 2027 అదృష్టం: ఏ దైవం, ఏ దానం?",
    "ధనుస్సు రాశి వారికి 2027 లో అదృష్టం పెరగాలంటే ఇలా చేయండి",
    "మకర రాశి 2027: అదృష్టం కలిసి రావాలంటే ఈ అలవాట్లు ముఖ్యం",
    "కుంభ రాశి 2027: అదృష్టం పెంచే దైవం, దానం, శుభ రంగు ఏవి?",
    "మీన రాశి వారి అదృష్టం 2027 లో వెలిగిపోవాలంటే ఇది చేయండి",
)
# ruling planet (Telugu, English), the deity in English, the colour in English
RULER = (("కుజుడు", "Mars"), ("శుక్రుడు", "Venus"), ("బుధుడు", "Mercury"), ("చంద్రుడు", "Moon"), ("సూర్యుడు", "Sun"), ("బుధుడు", "Mercury"),
         ("శుక్రుడు", "Venus"), ("కుజుడు", "Mars"), ("గురుడు", "Jupiter"), ("శని", "Saturn"), ("శని", "Saturn"), ("గురుడు", "Jupiter"))
DEITY_EN = ("Lord Hanuman, Tuesday", "Goddess Mahalakshmi, Friday", "Lord Vishnu, Wednesday", "Lord Shiva and Goddess Parvati, Monday", "Lord Surya, Sunday", "Lord Ganesha, Wednesday",
            "Goddess Mahalakshmi, Friday", "Lord Subrahmanya, Tuesday", "Guru Dattatreya, Thursday", "Lord Hanuman, Saturday", "Lord Venkateswara, Saturday", "Lord Vishnu, Thursday")
EN_MONTHS = ("", "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")
ENGAGE = "మీ రాశి ఏదో కామెంట్ చేయండి, ఈ షార్ట్ మీ రాశి స్నేహితులకు షేర్ చేయండి."
SUBSCRIBE = "మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఇవి గ్రహాధిపతి, గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాంప్రదాయ సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం లేదా సలహా కాదు."
SERIES = "2027 అదృష్టం తలుపు | Luck Door 2027 by Rashi"
SERIES_DESC = ("2027 లో అదృష్టం తలుపు తట్టాలంటే 12 రాశుల వారు ఏమి చేయాలి? ఇష్ట దైవం, మంచి అలవాట్లు, కలిసివచ్చే నెలలు, దానం, శుభ రంగు, సంఖ్య. "
               "What each of the 12 rashis can do for good luck in 2027, in Telugu.")


@dataclass(frozen=True, slots=True)
class LuckSeo(ShortSeoContent):
    """a ShortSeoContent that also carries search tags (they go into the YouTube tags box, not into the visible hashtags)"""
    extra_tags: list[str] = field(default_factory=list)


def seo_title(r: int) -> str:
    return f"{HEADLINES[r]} | {TRANSLIT[r]} Luck {YEAR}"


def title_en(r: int) -> str:
    return f"{TRANSLIT[r]} Rashi {YEAR} Luck: What to Do for Good Luck to Knock on Your Door"


def needle(r: int) -> str:
    """what the duplicate guards and the playlist sync look for in the channel's titles to know this rashi's luck Short is there (each title ends with it)"""
    return f"{TRANSLIT[r]} Luck {YEAR}"


def english_block(r: int) -> str:
    d = build(r)
    months = ", ".join(EN_MONTHS[m] for m in rp.best_months(r))
    names = ", ".join(f"{TRANSLIT[i]} ({rp.RASHIS[i][2]})" for i in range(12))
    ruler_en = RULER[r][1]
    return (f"{d['en']} ({d['name_en']}) {YEAR} luck guide: the deity to pray to and the day ({DEITY_EN[r]}, linked to the ruling planet {ruler_en}), good habits to keep, "
            f"the best months ({months}), a small donation to make when you can, and the lucky colour and number. "
            f"These are traditional general suggestions for the Moon sign, with the best months taken from the daily transits of the planets counted from the Moon sign. "
            f"They are not a personal horoscope. Luck comes to those who work for it. Rashis covered in this series: {names}.\n\n"
            "Tell us your Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.")


def build_seo(r: int) -> LuckSeo:
    d = build(r)
    nm, tr = d["disp"], d["en"]
    title = seo_title(r)
    deity, habit, daan, colour, number = DATA[r]
    rows = "\n".join(f"• {label}: {value}" for label, value in d["rows"])
    ruler_te = RULER[r][0]
    dname, dday = deity.split(", ")
    dname = dname.replace("అమ్మవారు", "అమ్మవారి")
    why = (f"{nm} రాశి అధిపతి {ruler_te}. అందుకే ఈ రాశి వారికి {dname} ఆరాధన మంచిదని, ఆ గ్రహానికి ఇష్టమైన రోజున ({dday}) ఇచ్చే దానం శుభమని సంప్రదాయం చెబుతుంది.")
    faq = ["అదృష్టం తలుపు తట్టాలంటే ఏం చేయాలి? ఇష్ట దైవాన్ని ప్రతి వారం ఆ రోజున స్మరించండి, మంచి అలవాట్లను పాటించండి, కుదిరినప్పుడు చిన్న దానం చేయండి, కలిసివచ్చే నెలల్లో పనులు మొదలుపెట్టండి. అన్నింటికంటే ముఖ్యం మీ కృషి.",
           f"కలిసివచ్చే నెలలు ఎలా తెలుసుకున్నారు? 2027 లోని ప్రతి రోజు గ్రహాలు మీ చంద్ర రాశి నుంచి ఏ ఇంట్లో ఉన్నాయో చూసి, ప్రేమ, డబ్బు, ఆరోగ్యం మూడింటిలో బాగా ఉన్న రెండు నెలలను ఎంచుకున్నాం.",
           "ఇది వ్యక్తిగత జాతకమా? కాదు. ఒకే రాశి వారందరికీ వర్తించే సాధారణ సూచనలు మాత్రమే. మీ జన్మ రాశి (చంద్ర రాశి) పుట్టిన తేదీ, సమయం, ప్రదేశం ప్రకారం తెలుస్తుంది."]
    others = ", ".join(rp.RASHIS[i][0] for i in range(12))
    te = [f"{title} | Mahanavi Spirituals",
          f"{nm} రాశి వారు 2027 లో అదృష్టం తలుపు తట్టాలంటే ఏమి చేయాలో ఈ షార్ట్‌లో తెలుసుకోండి. ఇష్ట దైవం, రోజు, మంచి అలవాట్లు, కలిసివచ్చే నెలలు, దానం, శుభ రంగు, సంఖ్య అన్నీ ఇక్కడ ఉన్నాయి.",
          f"{nm} రాశి 2027 అదృష్టం గైడ్:\n{rows}",
          why,
          "అదృష్టం కష్టపడేవారిని మాత్రమే వరిస్తుంది, బద్ధకస్తులను, నిర్లక్ష్యంగా ఉండేవారిని కాదు.",
          "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(faq),
          f"మిగతా రాశుల అదృష్టం కూడా చూడండి: {others}.\n\n{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    words = (f"{nm} రాశి 2027 అదృష్టం, {nm} రాశి అదృష్ట రంగు సంఖ్య, {nm} రాశి 2027 రాశి ఫలాలు, 2027 లో అదృష్టం కలిసి రావాలంటే, అదృష్టం తలుపు తట్టాలంటే, రాశి ప్రకారం దైవం, "
             f"రాశి ప్రకారం దానం, అదృష్ట నెలలు 2027, అదృష్ట రంగు, అదృష్ట సంఖ్య, రాశి పరిహారాలు, {tr} rasi {YEAR} luck, {tr} rashi lucky colour number {YEAR} telugu, "
             f"{YEAR} luck remedies by rashi, rasi phalalu {YEAR} telugu, {YEAR} horoscope telugu, how to get good luck in {YEAR}, lucky months {YEAR}")
    desc = "\n\n".join(te) + f"\n\n{english_block(r)}\n\nSearch: {words}"
    hashtags = ["#Shorts", f"#{nm}రాశి", "#రాశిఫలాలు2027", "#అదృష్టం", "#2027Horoscope", "#TeluguAstrology", "#MahanaviSpirituals"]
    extra = [f"{nm} రాశి 2027", f"{nm} రాశి అదృష్టం", "2027 రాశి ఫలాలు", "2027 లో అదృష్టం", "అదృష్టం కలిసి రావాలంటే", "అదృష్ట రంగు", "అదృష్ట సంఖ్య", "రాశి ప్రకారం దైవం",
             "రాశి పరిహారాలు", f"{tr} rasi {YEAR}", f"{tr} luck {YEAR}", f"{YEAR} horoscope telugu", "rasi phalalu 2027 telugu", "lucky colour lucky number", "luck remedies by rashi",
             "lakshmi devi", "telugu astrology", "rashi phalalu"]
    return LuckSeo(title=title, description=desc, hashtags=hashtags, extra_tags=extra)


def localizations(r: int) -> dict[str, dict[str, str]]:
    return {"en": {"title": title_en(r), "description": english_block(r)}}
