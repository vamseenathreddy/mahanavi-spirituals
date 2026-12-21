"""'20 ఏళ్ల లోపు పిల్లలకు 2027 ఎలా ఉంటుంది?' one card per rashi (owner concept, 21 Dec 2026 21:34 IST): useful, warm guidance on anger, concentration and respect for elders.
Traditional sign traits by the ruling planet plus simple habits; months are the three best HEALTH and energy months of 2027 from the same gochara scoring as the percentage Shorts.
General guidance by Moon sign, never a personal horoscope, no scary lines (tests ban వద్దు, కూడదు, మానండి). Telugu is proofread by the owner before posting."""
from __future__ import annotations

from mahanavi.content import rashi_percent as rp
from mahanavi.content.rashi_weekly import RASHIS, TE_MONTHS

HEAD2 = "20 ఏళ్ల లోపు పిల్లలకు 2027 ఎలా ఉంటుంది?"
LABELS = ("స్వభావం", "చదువులో ఏకాగ్రత కోసం", "కోపం వచ్చినప్పుడు", "పెద్దలను గౌరవించడం నేర్పించండి", "ఎక్కువ ఉత్సాహంగా ఉండే నెలలు")
FOOT_LINES = ("పిల్లలను పొగడండి, ఓపికగా దారి చూపండి. పిల్లలే దైవ స్వరూపాలు.", "సర్వే జనాః సుఖినో భవంతు")
NOTE = "గ్రహాల గోచారం ఆధారంగా సాధారణ సూచన మాత్రమే, జాతకం కాదు"

# per rashi index (Mesha=0 ...): nature, concentration, anger, respect (months come from the scoring)
KIDS = {
    0: ("మేష రాశి పిల్లలు చురుకుగా, ధైర్యంగా ఉంటారు, ఏ పనైనా వెంటనే మొదలుపెడతారు",
        "చదువుకు ముందు 10 నిమిషాలు ఆడుకోనివ్వండి, తర్వాత ఒక్కో పని చొప్పున పూర్తి చేయమని చెప్పండి",
        "కోపం వస్తే లోతుగా 5 సార్లు శ్వాస తీసుకుని, తర్వాత మాట్లాడమని అలవాటు చేయండి",
        "పెద్దలకు రోజూ నమస్కారం చేయడం మీరు చేసి చూపండి, పిల్లలు అనుసరిస్తారు"),
    1: ("వృషభ రాశి పిల్లలు ప్రశాంతంగా, ఓపికగా ఉంటారు, ఇష్టమైన పనిని పట్టుదలతో చేస్తారు",
        "చదివే సమయం, చదివే చోటు రోజూ ఒకటే ఉండేలా చూడండి, చిన్న లక్ష్యం పూర్తి చేస్తే మెచ్చుకోండి",
        "మొండితనం చూపినప్పుడు వాదించకుండా, శాంతంగా కారణం అడిగి, ప్రేమగా చెప్పండి",
        "పెద్దలతో కలిసి భోజనం చేసి, వారి అనుభవాలు వినే అలవాటు నేర్పండి"),
    2: ("మిథున రాశి పిల్లలు తెలివిగా, ఎక్కువ మాట్లాడుతూ, కొత్త విషయాలు త్వరగా నేర్చుకుంటారు",
        "చదువును చిన్న భాగాలుగా చేసి, మధ్యలో 5 నిమిషాల విరామం ఇవ్వండి",
        "కోపంలో మాట్లాడే ముందు ఒక్క క్షణం ఆగి, మంచి మాట ఎంచుకోమని నేర్పండి",
        "పెద్దలు మాట్లాడేటప్పుడు మధ్యలో కలగజేసుకోకుండా వినడం మీరు చేసి చూపండి"),
    3: ("కర్కాటక రాశి పిల్లలు సున్నిత మనసుతో, ప్రేమగా ఉంటారు, ఇంట్లో వారికి దగ్గరగా ఉంటారు",
        "ప్రశాంతమైన వాతావరణం ఇవ్వండి, చదివే ముందు కాసేపు వారి పక్కన కూర్చోండి",
        "బాధ, కోపం వచ్చినప్పుడు మనసులోని మాట మీతో చెప్పే అవకాశం ఇవ్వండి",
        "అమ్మమ్మ, తాతయ్యలతో రోజూ కాసేపు మాట్లాడే అలవాటు చేయండి"),
    4: ("సింహ రాశి పిల్లలు ధైర్యంగా, నాయకత్వంతో ఉంటారు, అందరి మెప్పు కోరుకుంటారు",
        "ఉదయం 10 నిమిషాలు మీరూ వారితో సూర్య నమస్కారం చేయండి, చదివే చోట ఫోన్ లేకుండా చూడండి",
        "అరవకుండా, 10 వరకు లెక్కపెట్టి నీళ్లు తాగి మాట్లాడమని అలవాటు చేయండి",
        "మీరు పెద్దల మాట పూర్తిగా విని మాట్లాడి చూపండి, పిల్లలు అదే నేర్చుకుంటారు"),
    5: ("కన్య రాశి పిల్లలు శ్రద్ధగా, పద్ధతిగా ఉంటారు, ప్రతి పనిలో పరిపూర్ణత కోరుకుంటారు",
        "రోజూ చదువు కోసం చిన్న టైమ్ టేబుల్ రాసుకోనివ్వండి, పుస్తకాలు వారే సర్దుకునేలా చూడండి",
        "తప్పు జరిగితే తమను తాము నిందించుకోకుండా, మళ్లీ ప్రయత్నిద్దామని చెప్పండి",
        "పెద్దల పనుల్లో చిన్న సాయం చేసే అలవాటు చేయండి"),
    6: ("తుల రాశి పిల్లలు శాంతంగా, అందరితో కలిసిపోతూ, కళల పట్ల ఆసక్తి చూపుతారు",
        "చదువు ముందు ఆ రోజు పనుల జాబితా రాసి, ఒక్కొక్కటి పూర్తి చేయనివ్వండి",
        "అలిగినప్పుడు నచ్చిన బొమ్మ గీయడం లేదా పాట వినడం అలవాటు చేయండి",
        "పెద్దలతో మాట్లాడేటప్పుడు దయచేసి, ధన్యవాదాలు అనే మాటలు రోజూ వాడమని చెప్పండి"),
    7: ("వృశ్చిక రాశి పిల్లలు పట్టుదలతో లోతుగా ఆలోచిస్తారు, మనసులో మాట తొందరగా చెప్పరు",
        "ఇష్టమైన సబ్జెక్టులో లోతుగా చదివే అవకాశం ఇచ్చి, ఒక్కో లక్ష్యం పెట్టండి",
        "కోపాన్ని మనసులో దాచుకోకుండా మీతో చెప్పేలా ప్రేమగా అడగండి",
        "పెద్దల సలహా విలువను కథల ద్వారా చెప్పండి, వారి మాటను మీరూ గౌరవించండి"),
    8: ("ధనుస్సు రాశి పిల్లలు నిజాయితీగా, స్వేచ్ఛగా ఉంటారు, కొత్త విషయాలు తెలుసుకోవాలని ఆశపడతారు",
        "బయట ఆటలు, నడక తర్వాత చదువుకు కూర్చోబెట్టండి, ప్రశ్నలు అడగనివ్వండి",
        "మనసులో ఉన్నది నేరుగా చెప్పే అలవాటును, మంచి మాటల్లో చెప్పడం నేర్పండి",
        "పెద్దలతో మాట్లాడేటప్పుడు ముందు వినడం, తర్వాత అభిప్రాయం చెప్పడం నేర్పండి"),
    9: ("మకర రాశి పిల్లలు బాధ్యతగా, క్రమశిక్షణతో ఉంటారు, లక్ష్యం కోసం కష్టపడతారు",
        "రోజూ ఒకే సమయానికి చదువు మొదలుపెట్టండి, చిన్న విజయాలకు ప్రోత్సాహం ఇవ్వండి",
        "అలసిపోతే కోపం వస్తుంది, కాబట్టి తగినంత నిద్ర, విశ్రాంతి ఇవ్వండి",
        "ఇంట్లో చిన్న బాధ్యతలు అప్పగించి, పెద్దలకు సేవ చేయడంలో ప్రోత్సహించండి"),
    10: ("కుంభ రాశి పిల్లలు కొత్తగా ఆలోచిస్తారు, స్నేహంగా ఉంటారు, తమ దారిలో వెళ్లాలనుకుంటారు",
         "ఆసక్తి ఉన్న ప్రయోగాలు, ప్రాజెక్టులతో చదువు నేర్పండి, మొబైల్ సమయం తగ్గించండి",
         "అభిప్రాయాలు కలవకపోతే వాదించకుండా, ఇద్దరికీ నచ్చే మధ్య దారి వెతకమని చెప్పండి",
         "వారి ఆలోచనలు విని మెచ్చుకుంటూ, పెద్దల అనుభవం కూడా విలువైనదని చెప్పండి"),
    11: ("మీన రాశి పిల్లలు దయగా, ఊహాశక్తితో ఉంటారు, ఇతరుల బాధను తొందరగా అర్థం చేసుకుంటారు",
         "చదివే చోట ఫోన్, టీవీ లేకుండా చూడండి, 5 నిమిషాల ప్రార్థనతో చదువు మొదలుపెట్టండి",
         "మనసు నొచ్చుకుంటే కోపంగా మారుతుంది, దగ్గర కూర్చుని ప్రేమగా మాట్లాడండి",
         "పూజల్లో, పండుగల్లో పెద్దలతో కలిసి పాల్గొనే అలవాటు చేయండి"),
}


def energy_months(r: int) -> list[int]:
    mo = rp.monthly()["health"]
    return sorted(sorted(range(12), key=lambda m: -mo[m][r])[:3])


def rows(r: int) -> list[tuple[str, str]]:
    nature, focus, anger, respect = KIDS[r]
    months = ", ".join(TE_MONTHS[m + 1] for m in energy_months(r)) + " నెలల్లో కొత్త విషయాలు నేర్పండి"
    return [(LABELS[0], nature), (LABELS[1], focus), (LABELS[2], anger), (LABELS[3], respect), (LABELS[4], months)]


# ---- SEO, titles, playlist (owner 21 Dec 2026 22:19 IST: all 12 rashis, go live Tue 22 Dec 07:36 to 07:58 IST) ----
from mahanavi.content.rashi_luck import EN_MONTHS, LuckSeo  # noqa: E402

TRANSLIT = rp.TRANSLIT
YEAR = rp.YEAR
SERIES = "విద్యార్థుల రాశి ఫలాలు 2027 | Students Horoscope 2027 by Rashi"
SERIES_DESC = ("విద్యార్థుల రాశి ఫలాలు 2027: 20 ఏళ్ల లోపు పిల్లలకు 12 రాశుల వారీగా స్వభావం, చదువులో ఏకాగ్రత, కోపం తగ్గించే చిట్కాలు, పెద్దలను గౌరవించడం నేర్పే మార్గాలు. "
               "Students and kids horoscope 2027 by rashi for parents of children under 20, in Telugu.")
HEADLINES = tuple(f"{RASHIS[r][0]} రాశి పిల్లలకు 2027: కోపం, చదువు, గౌరవం చిట్కాలు" for r in range(12))
RULER = (("కుజుడు", "Mars"), ("శుక్రుడు", "Venus"), ("బుధుడు", "Mercury"), ("చంద్రుడు", "Moon"), ("సూర్యుడు", "Sun"), ("బుధుడు", "Mercury"),
         ("శుక్రుడు", "Venus"), ("కుజుడు", "Mars"), ("గురుడు", "Jupiter"), ("శని", "Saturn"), ("శని", "Saturn"), ("గురుడు", "Jupiter"))
ENGAGE = "మీ పిల్లల రాశి ఏదో కామెంట్ చేయండి, ఈ షార్ట్ ఇతర తల్లిదండ్రులకు షేర్ చేయండి."
SUBSCRIBE = "మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి."
NOTE_TE = "ఇవి గ్రహాల గోచారం ఆధారంగా చంద్ర రాశి వారికి చెప్పే సాధారణ సూచనలు మాత్రమే, వ్యక్తిగత జాతకం లేదా సలహా కాదు."


def build(r: int) -> dict:
    return {"name": TRANSLIT[r]}


def seo_title(r: int) -> str:
    return f"{HEADLINES[r]} | {TRANSLIT[r]} Kids {YEAR}"


def title_en(r: int) -> str:
    return f"{TRANSLIT[r]} Rashi Children {YEAR}: Anger, Focus and Respect Tips for Parents"


def needle(r: int) -> str:
    return f"{TRANSLIT[r]} Kids {YEAR}"


def english_block(r: int) -> str:
    months = ", ".join(EN_MONTHS[m + 1] for m in energy_months(r))
    names = ", ".join(f"{TRANSLIT[i]} ({RASHIS[i][2]})" for i in range(12))
    return (f"{TRANSLIT[r]} ({RASHIS[r][2]}) children under 20 in {YEAR}: a guide for parents on the child's nature, how to help with focus in studies, simple ways to handle anger, "
            f"how to teach respect for elders, and the most energetic months ({months}). The ruling planet is {RULER[r][1]}. "
            "These are general suggestions by Moon sign with the months taken from planetary transits, not a personal horoscope. "
            f"Rashis covered in this series: {names}.\n\nTell us your child's Moon sign in the comments. Subscribe to Mahanavi Spirituals and press the bell icon for all notifications.")


def build_seo(r: int) -> LuckSeo:
    nm, tr = RASHIS[r][0], TRANSLIT[r]
    title = seo_title(r)
    rr = rows(r)
    body = "\n".join(f"• {a}: {b}" for a, b in rr)
    why = f"{nm} రాశి అధిపతి {RULER[r][0]}. ఆ స్వభావానికి తగ్గట్టు పిల్లలకు చిన్న చిన్న అలవాట్లు నేర్పితే చదువులో, ప్రవర్తనలో మంచి మార్పు వస్తుంది."
    faq = ["పిల్లలకు కోపం ఎక్కువైతే ఏం చేయాలి? కోపం వచ్చినప్పుడు లోతుగా శ్వాస తీసుకోవడం, నీళ్లు తాగడం, కాసేపు ఆగి మాట్లాడటం నేర్పండి. మీరు కూడా ప్రశాంతంగా ఉండి చూపండి.",
           "చదువులో ఏకాగ్రత పెరగాలంటే? ఒకే సమయం, ఒకే చోటు, ఫోన్ లేకుండా చదివే అలవాటు, మధ్యలో చిన్న విరామం ఇవ్వండి.",
           "ఇది వ్యక్తిగత జాతకమా? కాదు. ఒకే రాశి పిల్లలందరికీ వర్తించే సాధారణ సూచనలు మాత్రమే."]
    others = ", ".join(RASHIS[i][0] for i in range(12))
    te = [f"{title} | Mahanavi Spirituals",
          f"{nm} రాశి పిల్లలకు 2027 ఎలా ఉంటుందో తల్లిదండ్రులు ఈ షార్ట్‌లో తెలుసుకోండి. స్వభావం, చదువులో ఏకాగ్రత, కోపం తగ్గే మార్గం, పెద్దలను గౌరవించడం, ఉత్సాహంగా ఉండే నెలలు.",
          f"{nm} రాశి పిల్లలకు 2027 గైడ్:\n{body}", why,
          "పిల్లలను పొగడండి, ఓపికగా దారి చూపండి. పిల్లలే దైవ స్వరూపాలు. సర్వే జనాః సుఖినో భవంతు.",
          "తరచూ అడిగే ప్రశ్నలు\n" + "\n".join(faq),
          f"మిగతా రాశుల పిల్లల గైడ్ కూడా చూడండి: {others}.\n\n{ENGAGE}\n{SUBSCRIBE}", NOTE_TE]
    words = (f"{nm} రాశి పిల్లలు 2027, పిల్లల రాశి ఫలాలు 2027, పిల్లలకు కోపం తగ్గాలంటే, చదువులో ఏకాగ్రత, పిల్లలకు పెద్దల పట్ల గౌరవం, పిల్లల పెంపకం చిట్కాలు, "
             f"{tr} rasi kids {YEAR}, {tr} rashi children {YEAR} telugu, kids horoscope {YEAR} telugu, anger management for kids, how to improve concentration in children, parenting tips telugu")
    desc = "\n\n".join(te) + f"\n\n{english_block(r)}\n\nSearch: {words}"
    hashtags = ["#Shorts", f"#{nm}రాశి", "#పిల్లలరాశిఫలాలు", "#పేరెంటింగ్", "#2027Horoscope", "#TeluguAstrology", "#MahanaviSpirituals"]
    extra = [f"{nm} రాశి పిల్లలు 2027", "పిల్లల రాశి ఫలాలు 2027", "పిల్లలకు కోపం తగ్గాలంటే", "చదువులో ఏకాగ్రత", "పెద్దల పట్ల గౌరవం", "పిల్లల పెంపకం",
             f"{tr} rasi kids {YEAR}", f"{tr} children {YEAR}", "kids horoscope 2027 telugu", "anger management for kids", "concentration tips for students", "parenting tips telugu",
             "telugu astrology", "rashi phalalu"]
    return LuckSeo(title=title, description=desc, hashtags=hashtags, extra_tags=extra)


def localizations(r: int) -> dict[str, dict[str, str]]:
    return {"en": {"title": title_en(r), "description": english_block(r)}}
