"""Words and post text of the 2027 by-rasi Shorts: new house, vehicle, students, abroad, children (owner 2026-12-28).

    PYTHONPATH=src:. python3 -m channels.stories.y2027_make

Planets: Lahiri, Swiss Ephemeris. House and vehicle dates are Prokerala's 2027 muhurta tables; a date is not offered to a
rasi when the Moon is then in its 4th, 8th or 12th. Guru balam: Jupiter in the 2nd, 5th, 7th, 9th or 11th from the rasi.
"""
from __future__ import annotations

import json
from pathlib import Path

import swisseph as swe

from channels.stories.pelli_make import EN, KEYS, NAMES, STARS, card, house, moon, spoken

HERE = Path(__file__).parent / "y2027"
MONTH = ["", "జనవరి", "ఫిబ్రవరి", "మార్చి", "ఏప్రిల్", "మే", "జూన్", "జూలై", "ఆగస్టు", "సెప్టెంబర్", "అక్టోబర్", "నవంబర్", "డిసెంబర్"]
ORD = {1: "ఒకటో", 2: "రెండో", 3: "మూడో", 4: "నాలుగో", 5: "ఐదో", 6: "ఆరో", 7: "ఏడో", 8: "ఎనిమిదో", 9: "తొమ్మిదో", 10: "పదో",
       11: "పదకొండో", 12: "పన్నెండో"}
GOOD = {2, 5, 7, 9, 11}
# (month, day, start, end) IST: Prokerala griha pravesh 2027 and vehicle buying 2027, daytime-friendly rows
HOUSE_DATES = [(1, 14, "13:59", "23:18"), (1, 20, "06:39", "16:17"), (3, 10, "06:23", "10:52"), (3, 15, "06:20", "10:51"),
               (3, 22, "06:15", "16:13"), (5, 20, "13:20", "16:29"), (6, 14, "05:46", "17:28"), (8, 11, "05:59", "09:13"),
               (10, 4, "06:01", "00:43"), (11, 1, "06:06", "09:57"), (11, 10, "06:09", "09:11"),
               (12, 2, "13:44", "02:29"), (12, 8, "06:22", "16:12"), (12, 13, "06:25", "21:38")]
VEHICLE_DATES = [(1, 10, "06:37", "15:11"), (1, 14, "13:59", "14:13"), (2, 21, "06:32", "13:50"), (3, 10, "06:23", "15:37"),
                 (3, 14, "12:32", "09:26"), (3, 17, "06:45", "05:07"), (4, 11, "06:02", "14:53"), (4, 16, "08:18", "05:58"),
                 (4, 18, "06:05", "06:08"), (4, 21, "05:56", "03:30"), (5, 16, "05:46", "05:46"), (5, 20, "16:29", "14:50"),
                 (6, 10, "07:12", "18:23"), (6, 13, "05:45", "05:46"), (8, 8, "05:59", "22:24"), (9, 2, "06:01", "14:19"),
                 (9, 12, "06:01", "06:04"), (10, 1, "05:35", "06:01"), (10, 31, "09:31", "09:57"), (11, 10, "06:09", "10:21"),
                 (12, 2, "13:44", "16:13"), (12, 8, "06:22", "17:54")]
PERIODS = [  # sign Jupiter is in, short label, spoken, months
    (3, "జన 25 – జూన్ 26", "జనవరి చివరి నుంచి జూన్ 26 వరకు", (2, 3, 4, 5, 6)),
    (4, "జూన్ 26 – నవం 26", "జూన్ 26 నుంచి నవంబర్ 26 వరకు", (7, 8, 9, 10, 11)),
    (5, "నవం 26 నుంచి", "నవంబర్ 26 తర్వాత", (12,))]
SHANI = {12: "ఏలినాటి శని మొదలవుతుంది", 1: "ఏలినాటి శని నడుస్తోంది", 2: "ఏలినాటి శని చివరి దశ", 8: "అష్టమ శని సమయం",
         4: "అర్ధాష్టమ శని సమయం"}

CATS = {
 "illu": {
  "name": "కొత్త ఇల్లు యోగం", "en": "new house", "ques": "సొంత ఇల్లు ఎప్పుడు?", "hook": "2027లో మీ సొంత ఇంటి కల నెరవేరుతుందా?",
  "good": "ఇల్లు, స్థలం పనులకు అనుకూలం", "slow": "పత్రాలు చూసుకుంటూ నిదానం", "gold": "ఇంటికి మంచి సమయం", "plain": "పొదుపు, పత్రాలు",
  "head": "గృహప్రవేశ ముహూర్తాలు", "say_dates": "గృహప్రవేశానికి అనుకూలం.", "confirm": "ప్రోకేరళ సమయాలు · లగ్నం పురోహితుడు ఖరారు చేయాలి",
  "care_label": "పత్రాలు చూశాకే అడ్వాన్స్", "remedy": "ప్రతి మంగళవారం సుబ్రహ్మణ్య స్వామిని ప్రార్థించండి. ఓం శరవణభవ.",
  "remedy_head": "సుబ్రహ్మణ్య స్వామి", "mantra": "ఓం శరవణభవ", "picture": "murugan_1",
  "final": "ఓర్పుతో అడుగు వేయండి! మీ సొంత ఇంటి కల నిజమవుతుంది. శుభమస్తు!", "bless": ("శుభ", "గృహప్రాప్తిరస్తు!"), "brave": "ఓర్పుతో అడుగు!",
  "care": ["స్థలం కొనేముందు పత్రాలు, అనుమతులు పక్కాగా చూడండి.", "ఆదాయానికి మించిన ఈఎంఐ పెట్టుకోకండి.", "నోటి మాట మీద అడ్వాన్స్ ఇవ్వకండి. రాత పూర్వకంగా తీసుకోండి.",
           "లింక్ డాక్యుమెంట్లు, ఈసీ న్యాయవాదికి చూపించండి.", "బంధువుల ఒత్తిడితో తొందరపడి కొనకండి.", "నిర్మాణం ఆలస్యం కావచ్చు. బిల్డర్ గడువు రాతలో ఉంచుకోండి.",
           "భాగస్వామ్యంలో కొంటే పేర్లు, వాటాలు స్పష్టంగా రాసుకోండి.", "లోన్ ముందే మంజూరు చేయించుకుని ముందుకు వెళ్లండి.", "ఉన్న పొదుపు మొత్తం ఒకేసారి పెట్టకండి.",
           "రెరా నమోదు ఉందో లేదో తప్పకుండా చూడండి.", "వాస్తు కంటే ముందు నీరు, రోడ్డు, భద్రత చూడండి.", "అప్పు చేసి ఆర్భాటం వద్దు. స్తోమతకు తగ్గ ఇల్లు చూడండి."]},
 "vahanam": {
  "name": "వాహన యోగం", "en": "vehicle", "ques": "బండి, కారు ఎప్పుడు కొనాలి?", "hook": "2027లో కొత్త బైక్ లేదా కారు కొంటున్నారా?",
  "good": "వాహనం కొనడానికి అనుకూలం", "slow": "అవసరం అయితేనే కొనండి", "gold": "వాహనానికి మంచి సమయం", "plain": "తొందర వద్దు",
  "head": "వాహన ముహూర్తాలు", "say_dates": "వాహనం కొనడానికి అనుకూలం.", "confirm": "ప్రోకేరళ సమయాలు · రాహుకాలం విడిచిపెట్టండి",
  "care_label": "హెల్మెట్, సీటు బెల్టు తప్పనిసరి", "remedy": "కొత్త వాహనానికి పూజ చేసి, ఆంజనేయ స్వామిని ప్రార్థించండి. ఓం హనుమతే నమః.",
  "remedy_head": "ఆంజనేయ స్వామి", "mantra": "ఓం హనుమతే నమః", "picture": "hanuman_1",
  "final": "క్షేమంగా ప్రయాణించండి! ఇంట్లో మీ కోసం ఎదురు చూసేవారు ఉన్నారు. శుభయాత్ర!", "bless": ("శుభ", "యాత్ర ప్రాప్తిరస్తు!"), "brave": "క్షేమంగా వెళ్లండి!",
  "care": ["వేగం తగ్గించండి. కోపంలో బండి నడపకండి.", "బీమా, ఆర్‌సీ, లైసెన్స్ ఎప్పుడూ సరిచూసుకోండి.", "నడుపుతూ ఫోన్ ముట్టుకోకండి.",
           "రాత్రి పూట దూర ప్రయాణం తగ్గించండి.", "ఇతరులకు బండి ఇచ్చే ముందు లైసెన్స్ చూడండి.", "బ్రేకులు, టైర్లు నెలకోసారి చూయించండి.",
           "సెకండ్ హ్యాండ్ కొంటే పత్రాలు, చలానాలు పరిశీలించండి.", "నిద్ర మత్తులో అస్సలు నడపకండి.", "ఆఫర్ చూసి తొందరపడకండి. టెస్ట్ డ్రైవ్ చేయండి.",
           "వర్షంలో, మంచులో నిదానంగా వెళ్లండి.", "ఈఎంఐ మీ బడ్జెట్‌లో ఉందో లేదో లెక్క వేయండి.", "మద్యం తాగి నడపకండి. మీ ప్రాణం విలువైనది."]},
 "vidya": {
  "name": "విద్యార్థుల ఫలితం", "en": "students education", "ques": "పరీక్షల్లో విజయం?", "hook": "2027లో చదువు, పరీక్షలు ఎలా ఉంటాయి?",
  "good": "పరీక్షలు, ప్రవేశాలకు అనుకూలం", "slow": "ఎక్కువ సాధన అవసరం", "gold": "చదువుకు మంచి సమయం", "plain": "సాధన పెంచండి",
  "head": "విద్యకు శుభ దినాలు", "say_dates": "", "confirm": "చదువు మొదలుపెట్టడానికి మంచి రోజులు",
  "care_label": "రోజూ కొంత సాధన", "remedy": "ప్రతి రోజు చదివే ముందు సరస్వతీ దేవిని ప్రార్థించండి. ఓం సరస్వత్యై నమః.",
  "remedy_head": "సరస్వతీ దేవి", "mantra": "ఓం సరస్వత్యై నమః", "picture": "saraswati_n1",
  "final": "మిమ్మల్ని మీరు నమ్మండి! కష్టపడితే విజయం మీదే. విద్యాప్రాప్తిరస్తు!", "bless": ("విద్యా", "ప్రాప్తిరస్తు!"), "brave": "మిమ్మల్ని నమ్మండి!",
  "care": ["తొందరగా రాసి తప్పులు చేయకండి. జవాబు మళ్లీ చూడండి.", "రోజూ ఒకే సమయానికి చదివే అలవాటు చేసుకోండి.", "ఫోన్ పక్కన పెట్టి అరగంట ఏకాగ్రతతో చదవండి.",
           "భయం వేస్తే ఇంట్లో వారితో మాట్లాడండి.", "తెలిసిందని వదిలేయకండి. మళ్లీ మళ్లీ రాసి చూడండి.", "అన్నీ ఒకేసారి కాదు, చిన్న లక్ష్యాలు పెట్టుకోండి.",
           "స్నేహితులతో పోలిక వద్దు. మీ పురోగతి చూడండి.", "పరీక్ష ముందు రాత్రంతా మేల్కోకండి.", "పాత ప్రశ్నపత్రాలు ఎక్కువగా సాధన చేయండి.",
           "వాయిదా వేయకండి. ఈ రోజు పాఠం ఈ రోజే చదవండి.", "నిద్ర, భోజనం సమయానికి ఉండేలా చూసుకోండి.", "ఒక పరీక్ష ఫలితంతో నిరాశ పడకండి. మళ్లీ ప్రయత్నించండి."]},
 "videsi": {
  "name": "విదేశీ యోగం", "en": "foreign travel abroad", "ques": "విదేశాలకు వెళ్తారా?", "hook": "2027లో మీకు విదేశాలకు వెళ్లే అవకాశం ఉందా?",
  "good": "వీసా, ప్రయాణ ప్రయత్నాలకు అనుకూలం", "slow": "పత్రాలు, పరీక్షలు సిద్ధం చేసుకోండి", "gold": "ప్రయత్నానికి మంచి సమయం", "plain": "సిద్ధం అవ్వండి",
  "head": "గురు మార్పు తేదీలు", "say_dates": "", "confirm": "వీసా ఫలితం మీ అర్హత, పత్రాలపై ఆధారపడుతుంది",
  "care_label": "నకిలీ ఏజెంట్లు జాగ్రత్త", "remedy": "ప్రతి బుధవారం విష్ణు సహస్రనామం వినండి. ఓం నమో నారాయణాయ.",
  "remedy_head": "శ్రీ మహావిష్ణువు", "mantra": "ఓం నమో నారాయణాయ", "picture": "vishnu_g1",
  "final": "ప్రయత్నం ఆపకండి! సరైన పత్రాలు, పట్టుదల మిమ్మల్ని ముందుకు నడిపిస్తాయి. శుభమస్తు!", "bless": ("విదేశీ", "యాత్ర సిద్ధిరస్తు!"), "brave": "ప్రయత్నం ఆపకండి!",
  "care": ["నకిలీ ఏజెంట్లకు డబ్బు కట్టకండి.", "యూనివర్సిటీ, కంపెనీ నిజమైనదో కాదో మీరే చూడండి.", "పాస్‌పోర్ట్ గడువు ముందే సరిచూసుకోండి.",
           "అప్పు మొత్తం, తిరిగి కట్టే ప్రణాళిక ముందే లెక్క వేయండి.", "వీసా పత్రాల్లో తప్పుడు సమాచారం ఇవ్వకండి.", "భాషా పరీక్షకు ముందే సిద్ధం అవ్వండి.",
           "ఉన్న ఉద్యోగం వీసా వచ్చాకే వదలండి.", "కుటుంబంతో ఖర్చుల గురించి స్పష్టంగా మాట్లాడండి.", "ఒకే దేశం మీద ఆధారపడకండి. రెండో మార్గం ఉంచుకోండి.",
           "తొందరలో సంతకం పెట్టకండి. ఒప్పందం చదవండి.", "అక్కడి నియమాలు, జీవన ఖర్చు ముందే తెలుసుకోండి.", "ఆలస్యం అయినా నిరుత్సాహ పడకండి. పత్రాలు సిద్ధంగా ఉంచండి."]},
 "santanam": {
  "name": "సంతాన యోగం", "en": "children santana yogam", "ques": "సంతాన భాగ్యం ఎప్పుడు?", "hook": "2027లో సంతాన భాగ్యం కోసం ఎదురు చూస్తున్నారా?",
  "good": "సంతాన ప్రయత్నాలకు అనుకూలం", "slow": "ఆరోగ్యం మీద శ్రద్ధ పెట్టండి", "gold": "గురు అనుగ్రహ సమయం", "plain": "ఆరోగ్యం, ప్రశాంతత",
  "head": "గురు మార్పు తేదీలు", "say_dates": "", "confirm": "రాశి సూచన మాత్రమే · వైద్యుడి సలహా తప్పనిసరి",
  "care_label": "వైద్యుడి సలహా ముఖ్యం", "remedy": "ప్రతి గురువారం సంతాన గోపాల స్వామిని ప్రార్థించండి. ఓం క్లీం కృష్ణాయ నమః.",
  "remedy_head": "శ్రీ కృష్ణ పరమాత్మ", "mantra": "ఓం క్లీం కృష్ణాయ నమః", "picture": "krishna_n1",
  "final": "ఆశ వదలకండి! భక్తితో పాటు సరైన వైద్యం తీసుకోండి. మీ ఇంట చిరునవ్వులు విరియాలి.", "bless": ("సంతాన", "ప్రాప్తిరస్తు!"), "brave": "ఆశ వదలకండి!",
  "care": ["భార్యాభర్తలిద్దరూ కలిసి వైద్యుడిని కలవండి.", "ఒత్తిడి తగ్గించుకోండి. ఒకరినొకరు నిందించుకోకండి.", "నిద్ర, ఆహారం, నడక మీద శ్రద్ధ పెట్టండి.",
           "ఇతరుల మాటలు మనసుకు తీసుకోకండి.", "వైద్య పరీక్షలు వాయిదా వేయకండి.", "పని ఒత్తిడి ఇంటికి తీసుకురాకండి.",
           "నాటు మందులు, అపరిచిత చికిత్సలు నమ్మకండి.", "ఒకరికొకరు ధైర్యం చెప్పుకోండి.", "వైద్యుడు చెప్పిన చికిత్స మధ్యలో ఆపకండి.",
           "పొగ, మద్యం అలవాట్లు మానేయండి.", "బరువు, థైరాయిడ్, షుగర్ పరీక్షలు చేయించుకోండి.", "ఫలితం ఆలస్యమైనా కుంగిపోకండి. మరో వైద్యుడి సలహా తీసుకోండి."]},
}
ORDER = list(CATS)


def good_dates(i: int, table: list, signs: list[int], months: dict, skip_house: bool) -> list[tuple]:
    """two dates: inside a Guru-balam period where possible, the Moon not against, day-time first"""
    def ok(m, d):
        return not skip_house or not ((m, d) < (2, 6) and (m, d) >= (1, 8) or (7, 4) <= (m, d) <= (8, 2) or (9, 1) <= (m, d) <= (9, 30))
    found = []
    for m, d, a, b in table:
        if not ok(m, d) or house(i, moon(m, d, a)) in (4, 8, 12):
            continue
        sign = next((s for s, _, _, ms in PERIODS if m in ms), 4)
        score = (1000 if sign in signs else 0) + (100 if 5 <= int(a[:2]) < 17 else 0)
        found.append((score, m, d, a, b))
    return [x[1:] for x in sorted(sorted(found, key=lambda x: -x[0])[:2], key=lambda x: (x[1], x[2]))]


def scene(key: str, style: str, say: str, marks: list[str]) -> dict:
    at = [say.index(m) for m in marks]
    assert at == sorted(at), (key, say, marks)
    return {"key": key, "style": style, "say": say, "marks": marks}


def story(cat: str, i: int) -> dict:
    c, name = CATS[cat], f"{NAMES[i]} రాశి"
    signs = [s for s, *_ in PERIODS if house(i, s) in GOOD]
    lead = 4 if 4 in signs else signs[0]
    h = house(i, lead)
    _, short, said, _ = next(p for p in PERIODS if p[0] == lead)
    hs = house(i, 0)
    guru = f"శుభవార్త! {said} గురువు మీ {ORD[h]} ఇంట్లో ఉంటాడు. ఇది {c['good']}."
    rows, parts = [], []
    for s, lab, sp, _ in PERIODS:
        good = s in signs
        rows.append([lab, c["gold"] if good else c["plain"], "gold" if good else "plain"])
        parts.append((sp, c["good"] if good else c["slow"]))
    when = " ".join(f"{a}, {b}." for a, b in parts)
    when_marks = [a.split()[0] if n != 1 else "జూన్ 26 నుంచి" for n, (a, _) in enumerate(parts)]
    if cat in ("illu", "vahanam"):
        ds = good_dates(i, HOUSE_DATES if cat == "illu" else VEHICLE_DATES, signs, {}, cat == "illu")
        dates, months = [str(d) for _, d, _, _ in ds], [MONTH[m] for m, *_ in ds]
        times = [[f"{card(a)} నుంచి", f"{'మరునాడు ' if b <= a else ''}{card(b)} వరకు"] for _, _, a, b in ds]
        names = [f"{MONTH[m]} {d}" for m, d, _, _ in ds]
        say_d = ", ".join(f"{n} {spoken(x[2])} నుంచి" for n, x in zip(names, ds, strict=True)) + f". ఈ సమయాలు {c['say_dates']}"
        marks_d = [*names, "ఈ సమయాలు"]
    elif cat == "vidya":
        dates, months = ["11", "9"], ["ఫిబ్రవరి", "అక్టోబర్"]
        times = [["వసంత పంచమి", "అక్షరాభ్యాసం"], ["విజయదశమి", "విద్యారంభం"]]
        say_d = "ఫిబ్రవరి 11 వసంత పంచమి, అక్టోబర్ 9 విజయదశమి. కొత్త చదువు మొదలుపెట్టడానికి ఇవి శుభ దినాలు."
        marks_d = ["ఫిబ్రవరి 11", "అక్టోబర్ 9", "కొత్త"]
    else:
        dates, months = ["26", "26"], ["జూన్", "నవంబర్"]
        times = [["గురువు సింహ", "రాశిలోకి"], ["గురువు కన్యా", "రాశిలోకి"]]
        say_d = "జూన్ 26న గురువు సింహ రాశిలోకి, నవంబర్ 26న కన్యా రాశిలోకి మారతాడు. ఈ రెండు తేదీలు గుర్తు పెట్టుకోండి."
        marks_d = ["జూన్ 26న", "నవంబర్ 26న", "ఈ రెండు"]
    shani = f"{SHANI[hs]}, ఓపిక ముఖ్యం. " if hs in SHANI else "ఒక్క మాట గుర్తుంచుకోండి. "
    care = shani + c["care"][i]
    end = c["final"]
    first = end.split()[0]
    second = end[end.index("!") + 2:].split()[0]
    third = end[:-1].split(". ")[-1].split()[0] if ". " in end[end.index("!") + 2:] else end.split()[-2]
    return {
        "title": f"{name} {c['name']} 2027", "cat": cat,
        "rasi": {"name": name, "index": i, "house": h, "guru_line": short, "stars": STARS[i] or [[150, 420], [330, 230], [560, 200], [680, 290]], "timeline": rows, "rows_at": "marks",
                 "dates": dates, "months": months, "month": months[0], "times": times,
                 "next": None if i == 11 else f"{NAMES[i + 1]} రాశి"},
        "scenes": [
            scene("hook", "excited, warm, full of energy, a small breath before the question", f"{name} వారూ! {c['hook']}", [name, "2027లో"]),
            scene("guru", "happy, breaking good news", guru, ["శుభవార్త", "గురువు", "ఇది"]),
            scene("time", "clear and lively", when, when_marks),
            scene("dates", "bright and joyful", say_d, marks_d),
            scene("care", "gentle and caring", care, [care.split()[0], c["care"][i].split()[0]]),
            scene("remedy", "soft and devotional", c["remedy"], [c["remedy"].split()[0], c["mantra"].split()[0]]),
            scene("finale", "rising, motivating, a joyful blessing", end, [first, second, third])],
    }


END_YT = scene("end_yt", "friendly", "తదుపరి రాశి కోసం సబ్‌స్క్రైబ్ చేయండి, త్వరలో వస్తుంది!", ["తదుపరి", "త్వరలో"])
END_META = scene("end_meta", "friendly", "తదుపరి రాశి కోసం ఫాలో అవ్వండి, త్వరలో వస్తుంది!", ["తదుపరి", "త్వరలో"])

TITLES = {  # (YouTube, Facebook, Instagram) x 3, rotated by rasi
    "illu": [("{n} రాశి సొంత ఇల్లు యోగం 2027 🏠 ఎప్పుడు కొనాలి?", "{n} రాశి వారి ఇంటి కల 2027లో నెరవేరుతుందా? 🏡", "{e} 2027: కొత్త ఇంటి తాళం ఎప్పుడు? 🔑"),
             ("2027లో {n} రాశి గృహ యోగం | ముహూర్తం తేదీలు 🏡", "అద్దె ఇంటి నుంచి సొంత ఇంటికి: {n} రాశి 2027 🏠", "{n} రాశీ, మీ సొంతింటి సమయం ✨"),
             ("{n} New House Yogam 2027 | గృహప్రవేశం ఎప్పుడు?", "{n} రాశి: స్థలం, ఇల్లు కొనేవారు ఇది చూడండి 📜", "ఇల్లు కొనాలా? ఆగాలా? {n} 2027 🏘️")],
    "vahanam": [("{n} రాశి వాహన యోగం 2027 🚗 బైక్, కారు ఎప్పుడు?", "{n} రాశి వారికి కొత్త బండి ముహూర్తం 2027 🏍️", "{e} 2027: కొత్త కారు కల ✨🚘"),
                ("2027లో {n} బండి కొనేముందు ఇది చూడండి ⚠️", "బైక్ కొంటున్నారా? {n} రాశి 2027 మంచి తేదీలు 🏍️", "{n} రాశీ, జాగ్రత్తగా నడపండి 🙏🚗"),
                ("{n} Vehicle Muhurat 2027 | తేదీ, సమయం 🚘", "{n} రాశి: వాహనం, జాగ్రత్తలు 2027 🛵", "కొత్త బండి ఎప్పుడు? {n} 2027 🔑")],
    "vidya": [("{n} రాశి విద్యార్థులకు 2027 ఎలా ఉంటుంది? 📚", "మీ పిల్లలది {n} రాశా? 2027 చదువు ఫలితం 🎓", "{e} Students 2027 ✨ Exam luck"),
              ("{n} రాశి Exams 2027 | పరీక్షల్లో విజయం 📝", "{n} రాశి విద్యార్థులు తప్పక వినాల్సిన మాట 📖", "చదువు, ర్యాంక్, సీటు: {n} 2027 🎯"),
              ("2027 {n} విద్యా యోగం | మంచి నెలలు 🎓", "పరీక్షల భయమా? {n} రాశి 2027 ధైర్యం 🙏", "{n} రాశీ, ఈ ఏడాది మీదే 📚")],
    "videsi": [("{n} రాశి విదేశీ యోగం 2027 ✈️ వీసా ఎప్పుడు?", "{n} రాశి వారికి విదేశాలకు వెళ్లే సమయం 2027 🌍", "{e} 2027: Abroad కల ✈️✨"),
               ("2027లో {n} Abroad Chance? | విదేశీ యోగం 🌍", "చదువుకా, ఉద్యోగానికా విదేశం? {n} రాశి 2027 🛫", "{n} రాశీ, passport సిద్ధమా? 🛂"),
               ("{n} Foreign Yogam 2027 | ఈ నెలలు చూడండి ✈️", "{n} రాశి: వీసా ప్రయత్నం చేసేవారికి 2027 సూచన 🧳", "విమానం ఎక్కే సమయం? {n} 2027 🛫")],
    "santanam": [("{n} రాశి సంతాన యోగం 2027 👶 గురు అనుగ్రహం", "{n} రాశి దంపతులకు 2027 శుభ సమయం 🍼", "{n} 2027: ఇంట్లో కొత్త చిరునవ్వు 👶✨"),
                 ("2027లో {n} సంతాన భాగ్యం | ఎప్పుడు? 🙏", "సంతానం కోసం ఎదురుచూస్తున్న {n} రాశి వారికి 🌸", "{n} రాశీ, ఆశ వదలకండి 🤱"),
                 ("{n} Santana Yogam 2027 | గురుబలం నెలలు 🪔", "{n} రాశి: 2027లో గురు అనుగ్రహం ఎప్పుడు? 👨‍👩‍👧", "చిన్నారి అడుగుల కోసం: {n} 2027 🐣")],
}


def post(cat: str, i: int, st: dict) -> dict:
    c, r, n = CATS[cat], st["rasi"], NAMES[i]
    yt, fb, ig = (x.format(n=n, e=EN[i]) for x in TITLES[cat][i % 3])
    if cat in ("illu", "vahanam"):
        dates = [f"🗓️ {m} {d}: {t[0]} {t[1]}" for m, d, t in zip(r["months"], r["dates"], r["times"], strict=True)]
        note = "ముహూర్త సమయాలు ప్రోకేరళ నుంచి. ఇది రాశి ఆధారంగా సాధారణ సూచన మాత్రమే; మీ జాతకం పురోహితుడు చూడాలి."
    else:
        dates = [f"🗓️ {m} {d}: {t[0]} {t[1]}" for m, d, t in zip(r["months"], r["dates"], r["times"], strict=True)]
        note = "ఇది గురు, శని గోచారం ఆధారంగా చెప్పిన సాధారణ సూచన మాత్రమే."
        if cat == "santanam":
            note += " సంతానం విషయంలో వైద్యుడి సలహా తప్పనిసరి."
    facts = [f"🪐 గురు అనుకూలం: {r['guru_line']}", *dates, f"⚠️ {c['care'][i]}", f"🙏 {c['mantra']}"]
    leads = (f"{n} రాశి వారికి 2027 {c['name']}: {c['ques']}", f"{n} రాశి వారి కోసం 2027 {c['name']}, తేదీలతో స్పష్టంగా 🪔",
             f"{c['ques']} {n} రాశి 2027 పూర్తి వివరం ✨")
    return {"title": yt, "needle": yt.split("|")[0].strip(),
            "description": [leads[0], "", *facts, "", note, "", f"{EN[i]} rasi {c['en']} 2027 telugu, {EN[i]} horoscope 2027, 2027 rasi phalalu", "",
                            "తదుపరి రాశి కోసం సబ్‌స్క్రైబ్ చేయండి 🔔"],
            "hashtags": ["#Shorts", f"#{EN[i]}Rasi", "#RasiPhalalu2027", "#MahanaviSpirituals"],
            "tags": [f"{EN[i]} rasi 2027", f"{EN[i]} {c['en']} 2027", f"{n} రాశి 2027", f"{n} రాశి {c['name']}", "rasi phalalu 2027", "mahanavi spirituals"],
            "facebook_title": fb, "facebook_description": [leads[1], "", *facts, "", note],
            "instagram_title": ig, "instagram_description": [leads[2], "", *facts, "", note],
            "meta_tags": [f"#{n}రాశి", f"#{c['name'].replace(' ', '')}", f"#{EN[i]}Rasi", "#RasiPhalalu2027", "#MahanaviSpirituals"],
            "comment": f"{c['mantra']} 🙏", "ai_voice": True, "cover": True}


def main() -> None:
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    HERE.mkdir(exist_ok=True)
    for cat in ORDER:
        for i, key in enumerate(KEYS):
            st = story(cat, i)
            st["scenes"] += [END_YT, END_META]
            (HERE / f"{cat}_{key}.json").write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
            (HERE / f"{cat}_{key}_post.json").write_text(json.dumps(post(cat, i, st), ensure_ascii=False, indent=1), encoding="utf-8")
        for t in range(3):  # one spoken take per four rasis; the two closing lines are read once
            parts = [s for key in KEYS[4 * t: 4 * t + 4] for s in json.loads((HERE / f"{cat}_{key}.json").read_text(encoding="utf-8"))["scenes"][:-2]]
            (HERE / f"take_{cat}_{t + 1}.json").write_text(json.dumps({"scenes": [*parts, END_YT, END_META]}, ensure_ascii=False, indent=1),
                                                          encoding="utf-8")
            print(cat, t + 1, "chars", sum(len(s["say"]) for s in parts))


if __name__ == "__main__":
    main()
