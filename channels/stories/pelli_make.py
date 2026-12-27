"""Writes the words, facts and post text of each rasi's పెళ్లి యోగం 2027 Short (2026-12-27).

    PYTHONPATH=src:. python3 -m channels.stories.pelli_make

Guru balam: Jupiter in the 2nd, 5th, 7th, 9th or 11th from the rasi (Cancer 25 Jan-26 Jun, Leo 26 Jun-26 Nov, Virgo after).
Muhurta windows are Prokerala's (marriage-muhurat-2027), less the months Telugu families avoid; a date is not offered to a
rasi when the Moon is then in its 4th, 8th or 12th. Mesha was written by hand and is left as it is.
"""
from __future__ import annotations

import json
from pathlib import Path

import swisseph as swe

HERE = Path(__file__).parent / "pelli"
KEYS = ["mesha", "vrishabha", "mithuna", "karka", "simha", "kanya", "tula", "vrischika", "dhanu", "makara", "kumbha", "meena"]
NAMES = ["మేష", "వృషభ", "మిథున", "కర్కాటక", "సింహ", "కన్యా", "తులా", "వృశ్చిక", "ధనుస్సు", "మకర", "కుంభ", "మీన"]
EN = ["Mesha", "Vrishabha", "Mithuna", "Karkataka", "Simha", "Kanya", "Tula", "Vrischika", "Dhanu", "Makara", "Kumbha", "Meena"]
MONTH = {2: "ఫిబ్రవరి", 3: "మార్చి", 4: "ఏప్రిల్", 5: "మే", 6: "జూన్", 11: "నవంబర్", 12: "డిసెంబర్"}
ORD = {2: "రెండో", 5: "ఐదో", 7: "ఏడో", 9: "తొమ్మిదో", 11: "పదకొండో"}
# (month, day, start, end) in IST, 24 h
WINDOWS = [(2, 11, "03:05", "03:18"), (2, 22, "11:54", "04:59"), (2, 25, "09:32", "20:18"), (3, 2, "02:07", "06:28"), (3, 4, "01:05", "01:35"),
           (3, 10, "06:23", "11:19"), (3, 14, "12:32", "06:55"), (4, 18, "06:05", "21:57"), (4, 22, "03:30", "04:43"), (4, 23, "14:12", "15:54"),
           (4, 25, "14:10", "07:37"), (4, 28, "05:53", "12:31"), (5, 3, "17:39", "20:04"), (5, 7, "23:42", "05:49"), (5, 9, "05:48", "09:03"),
           (5, 16, "17:13", "11:29"), (5, 23, "05:45", "07:42"), (5, 24, "22:59", "05:45"), (5, 30, "11:32", "21:55"), (5, 31, "10:02", "05:45"),
           (6, 10, "07:12", "18:23"), (6, 13, "09:04", "16:59"), (6, 16, "19:44", "03:20"), (6, 21, "05:03", "07:51"), (11, 22, "20:43", "02:35"),
           (11, 24, "06:15", "18:52"), (11, 29, "19:47", "02:29"), (12, 2, "13:44", "02:29"), (12, 8, "06:22", "06:56"), (12, 9, "06:34", "15:15")]
CARE = [None,
        "జూన్ నుంచి ఏలినాటి శని మొదలవుతుంది. పెళ్లి ఖర్చులు ముందే లెక్క వేసుకోండి.",
        "పనుల ఒత్తిడి ఉన్నా, సంబంధాల విషయం వాయిదా వేయకండి. ఇంట్లో వారితో మనసు విప్పి మాట్లాడండి.",
        "భావోద్వేగంలో నిర్ణయం వద్దు. పెద్దల మాట విని, అన్నీ విచారించి ముందుకు వెళ్లండి.",
        "అష్టమ శని ప్రభావం ఉంది. మాట జాగ్రత్త, చిన్న అపార్థాలను వెంటనే సరిచేసుకోండి.",
        "శని ఏడో స్థానంలో ఉన్నప్పుడు చిన్న ఆలస్యాలు ఉండొచ్చు. ఓపిక పట్టండి.",
        "అందం, ఆస్తి కంటే గుణం ముఖ్యం. పూర్తిగా విచారించాకే మాట ఇవ్వండి.",
        "అనుమానాలు దరి చేరనివ్వకండి. నిజాయితీగా మాట్లాడితే బంధం బలపడుతుంది.",
        "అర్ధాష్టమ శని ప్రభావం ఉంది. ఇంట్లో అందరి అంగీకారంతో నిదానంగా అడుగు వేయండి.",
        "అవకాశం వచ్చినప్పుడు ఆలోచిస్తూ కూర్చోకండి. పెద్దల సలహాతో త్వరగా నిర్ణయం తీసుకోండి.",
        "ఏలినాటి శని చివరి దశ నడుస్తోంది. తొందరపడకుండా అన్నీ సరిచూసుకోండి.",
        "ఏలినాటి శని నడుస్తోంది. అప్పు చేసి ఆర్భాటం వద్దు, మనసులు కలవడమే ముఖ్యం."]
STARS = [None,
         [[170, 200], [300, 300], [420, 340], [560, 260], [660, 150], [470, 190]],
         [[230, 130], [260, 290], [300, 420], [590, 420], [540, 280], [500, 130]],
         [[200, 200], [380, 280], [430, 160], [500, 400], [640, 420]],
         [[650, 150], [560, 110], [490, 200], [520, 300], [300, 320], [160, 420], [300, 420]],
         [[160, 180], [300, 260], [420, 250], [520, 340], [660, 300], [450, 420]],
         [[410, 110], [240, 260], [580, 260], [240, 420], [580, 420]],
         [[650, 130], [560, 210], [430, 260], [350, 350], [250, 420], [160, 370], [180, 280]],
         [[210, 280], [330, 200], [430, 300], [540, 210], [650, 290], [480, 420], [300, 410]],
         [[170, 170], [360, 420], [660, 190], [500, 240], [320, 230]],
         [[150, 260], [260, 190], [360, 270], [470, 200], [560, 290], [660, 230]],
         [[150, 140], [240, 260], [340, 420], [460, 300], [600, 270], [660, 180]]]


def house(rasi: int, sign: int) -> int:
    return (sign - rasi) % 12 + 1


def moon(month: int, day: int, clock: str) -> int:
    h, m = map(int, clock.split(":"))
    jd = swe.julday(2027, month, day, h + m / 60 - 5.5 + 1)  # an hour into the window
    return int(swe.calc_ut(jd, swe.MOON, swe.FLG_SIDEREAL)[0][0] // 30)


def period(clock: str) -> str:
    h = int(clock.split(":")[0])
    return "తెల్లవారుజామున" if h < 5 else "ఉదయం" if h < 12 else "మధ్యాహ్నం" if h < 16 else "సాయంత్రం" if h < 19 else "రాత్రి"


def twelve(clock: str) -> tuple[int, int]:
    h, m = map(int, clock.split(":"))
    return (h % 12 or 12), m


def card(clock: str) -> str:
    h, m = twelve(clock)
    short = {"తెల్లవారుజామున": "తె.", "మధ్యాహ్నం": "మ.", "సాయంత్రం": "సా."}.get(period(clock), period(clock))
    return f"{short} {h}:{m:02d}"


def spoken(clock: str) -> str:
    h, m = twelve(clock)
    return f"{period(clock)} {h} గంటల {m} నిమిషాల"


def minutes(clock: str) -> int:
    h, m = map(int, clock.split(":"))
    return h * 60 + m


def good_dates(rasi: int, signs: list[int]) -> list[tuple]:
    """two muhurtas inside the rasi's good months: long, day-time ones first, the Moon not against"""
    span = {3: range(2, 7), 4: (11,), 5: (11, 12)}
    found = []
    for month, day, start, end in WINDOWS:
        sign = next((s for s in signs if month in span[s]), None)
        if sign is None or (sign == 4 and (month, day) > (11, 25)) or (sign == 5 and (month, day) < (11, 27)):
            continue
        if house(rasi, moon(month, day, start)) in (4, 8, 12):
            continue
        length = (minutes(end) - minutes(start)) % 1440 or 1440
        score = min(length, 600) + (600 if 300 <= minutes(start) <= 1200 else 0)
        found.append((score, month, day, start, end))
    best = sorted(sorted(found, key=lambda x: -x[0])[:2], key=lambda x: (x[1], x[2]))
    return [x[1:] for x in best]


def scene(key: str, style: str, say: str, marks: list[str]) -> dict:
    return {"key": key, "style": style, "say": say, "marks": marks}


def story(i: int) -> dict:
    name = f"{NAMES[i]} రాశి"
    signs = [s for s in (3, 4, 5) if house(i, s) in ORD]
    if 4 in signs:
        signs = [4]
    first = signs[0]
    n = ORD[house(i, first)]
    stop = ["జూలై 7 – సెప్టెం 18", "శుక్ర మూఢం, ఆగండి", "stop"]
    moudhyam = "సుమారు జూలై 7 నుంచి సెప్టెంబర్ 18 వరకు శుక్ర మూఢం."
    if first == 3:
        line = "జనవరి 25 నుంచి జూన్ 26 వరకు"
        guru = (f"శుభవార్త! {line} గురువు మీ {n} ఇంట్లో ఉంటాడు. అదే మీ గురుబలం!", ["శుభవార్త", "అదే"])
        again = 5 in signs
        third = ["నవం 26 నుంచి", "మళ్ళీ శుభ సమయం", "gold"] if again else ["సెప్టెం 18 తర్వాత", "పురోహితుడి సలహా", "plain"]
        rows = [["జన 25 – జూన్ 26", "బంగారు సమయం", "gold"], stop, third]
        last = "నవంబర్ 26 నుంచి మళ్ళీ శుభ సమయం." if again else "ఆ తర్వాత పురోహితుడి సలహాతో ముందుకు వెళ్లండి."
        when = (f"జనవరి 25 నుంచి జూన్ 26 వరకు బంగారు సమయం. {moudhyam} {last}", ["జనవరి", "సుమారు", last.split()[0]])
    elif first == 4:
        line = "జూన్ 26 నుంచి నవంబర్ 26"
        guru = (f"శుభవార్త! జూన్ 26 ఉదయం 5 గంటల 19 నిమిషాలకు గురువు మీ {n} ఇంట్లోకి వస్తాడు. నవంబర్ 26 వరకు మీకు గురుబలం!", ["శుభవార్త", "గురువు", "నవంబర్ 26"])
        rows = [["జనవరి – జూన్", "సంబంధాలు చూడండి", "plain"], stop, ["సెప్టెం 18 – నవం 26", "బంగారు సమయం", "gold"]]
        when = (f"జూన్ వరకు సంబంధాలు చూడండి. {moudhyam} సెప్టెంబర్ 18 నుంచి నవంబర్ 26 వరకు బంగారు సమయం!", ["జూన్", "సుమారు", "సెప్టెంబర్ 18 నుంచి"])
    else:
        line = "నవంబర్ 26 నుంచి"
        guru = (f"ఓపిక పట్టినవారికి శుభవార్త! నవంబర్ 26 సాయంత్రం 6 గంటల 45 నిమిషాలకు గురువు మీ {n} ఇంట్లోకి వస్తాడు. అప్పటి నుంచి మీకు గురుబలం!",
                ["ఓపిక", "గురువు", "అప్పటి"])
        rows = [["జనవరి – నవంబర్", "సంబంధాలు చూడండి", "plain"], stop, ["నవం 26 నుంచి", "బంగారు సమయం", "gold"]]
        when = (f"నవంబర్ వరకు సంబంధాలు చూస్తూ ఉండండి. {moudhyam} నవంబర్ 26 నుంచి మీ బంగారు సమయం!", ["నవంబర్ వరకు", "సుమారు", "నవంబర్ 26 నుంచి"])
    dates = good_dates(i, signs[:1])
    names = [f"{MONTH[m]} {d}" for m, d, _, _ in dates]
    starts = [f"{x} {spoken(w[2])} నుంచి" for x, w in zip(names, dates, strict=True)]
    say_dates = ", ".join(starts) + (" శుభ సమయాలు. వీటికి" if len(dates) > 1 else " శుభ సమయం. దీనికి") + " గురుబలం కలిసొస్తుంది."
    date_marks = [*names, "వీటికి" if len(dates) > 1 else "దీనికి"]
    last_one = i == 11
    end_yt = ("12 రాశుల వీడియోలు పూర్తయ్యాయి. మరిన్ని శుభ విశేషాల కోసం సబ్‌స్క్రైబ్ చేయండి!", ["12", "మరిన్ని"]) if last_one else (
        "తదుపరి రాశి కోసం సబ్‌స్క్రైబ్ చేయండి, త్వరలో వస్తుంది!", ["తదుపరి", "త్వరలో"])
    end_meta = ("12 రాశుల వీడియోలు పూర్తయ్యాయి. మరిన్ని శుభ విశేషాల కోసం ఫాలో అవ్వండి!", ["12", "మరిన్ని"]) if last_one else (
        "తదుపరి రాశి కోసం ఫాలో అవ్వండి, త్వరలో వస్తుంది!", ["తదుపరి", "త్వరలో"])
    care = CARE[i]
    cut = care.index(". ") + 2
    return {
        "title": f"{name} పెళ్లి యోగం 2027",
        "note": "Written by channels/stories/pelli_make.py. IST, Lahiri.",
        "rasi": {"name": name, "index": i, "house": house(i, first), "guru_line": line, "stars": STARS[i], "timeline": rows,
                 "rows_at": "marks", "dates": [str(w[1]) for w in dates], "months": [MONTH[w[0]] for w in dates], "month": MONTH[dates[0][0]],
                 "times": [[f"{card(w[2])} నుంచి", f"{card(w[3])} వరకు"] for w in dates],
                 "next": None if last_one else f"{NAMES[i + 1]} రాశి"},
        "scenes": [
            scene("hook", "excited, warm, full of energy", f"{name} వారూ! 2027లో మీ కళ్యాణ ఘడియ ఎప్పుడో తెలుసా?", [name, "2027లో"]),
            scene("guru", "happy, breaking good news", *guru),
            scene("time", "clear and lively", *when),
            scene("dates", "bright and joyful", say_dates, date_marks),
            scene("care", "gentle and caring", care, [care[:6].split()[0], care[cut:].split()[0]]),
            scene("remedy", "soft and devotional", "ప్రతి శుక్రవారం దీపం పెట్టి, పార్వతీ పరమేశ్వరులను ప్రార్థించండి. ఓం ఉమామహేశ్వరాభ్యాం నమః.", ["ప్రతి", "ఓం"]),
            scene("finale", "rising, motivating, a joyful blessing", "ధైర్యంగా ఉండండి! మీకోసం రాసిన బంధం మీ దారిలోనే ఉంది. శీఘ్రమేవ కళ్యాణ ప్రాప్తిరస్తు!",
                  ["ధైర్యంగా", "మీకోసం", "శీఘ్రమేవ"]),
            scene("end_yt", "friendly", *end_yt),
            scene("end_meta", "friendly", *end_meta)]}


TITLES = [  # YouTube, Facebook, Instagram
    ("{n} రాశి పెళ్లి యోగం 2027 | కళ్యాణ ఘడియ ఎప్పుడు?", "{n} రాశి వారికి 2027లో పెళ్లి ముహూర్తాలు, సమయాలు 💍", "{n} రాశీ, మీ శుభ ఘడియ వచ్చేస్తోంది! 💞"),
    ("2027లో {n} రాశి వివాహ యోగం | గురుబలం, శుభ తేదీలు", "మీ ఇంట {n} రాశి వారున్నారా? 2027 పెళ్లి సమయం ఇదే 🏠", "{n} రాశి 2027: గురుబలం ఎప్పుడు? ✨"),
    ("{n} రాశి వారికి గురుబలం ఎప్పుడు? 2027 పెళ్లి ముహూర్తాలు", "పెళ్లి సంబంధాలు చూస్తున్నారా? {n} రాశి 2027 సమయాలు 🪔", "{n} రాశి కళ్యాణ యోగం 2027 తేదీలతో 🗓️"),
    ("{n} రాశి 2027 కళ్యాణ యోగం | ముహూర్తం తేదీ, సమయం", "{n} రాశి: 2027లో ఏ తేదీల్లో గురుబలం కలిసొస్తుంది? 💐", "పెళ్లి ఎప్పుడు? {n} రాశి 2027 జవాబు 💍"),
]


def post(i: int, st: dict) -> dict:
    r, n = st["rasi"], NAMES[i]
    yt, fb, ig = (x.format(n=n) for x in TITLES[i % 4])
    facts = [f"🪐 గురుబలం: {r['guru_line']}", "⛔ శుక్ర మూఢం: సుమారు జూలై 7 – సెప్టెంబర్ 18",
             *[f"🗓️ {m} {d}: {t[0]} {t[1]}" for m, d, t in zip(r["months"], r["dates"], r["times"], strict=True)]]
    note = "ముహూర్త సమయాలు ప్రోకేరళ నుంచి. ఇది రాశి ఆధారంగా సాధారణ సూచన మాత్రమే; మీ జాతకం, లగ్నం పురోహితుడు ఖరారు చేయాలి."
    lead = (f"{n} రాశి వారికి 2027లో పెళ్లి యోగం ఎలా ఉంది? తేదీలు, సమయాలతో చూడండి 🙏",
            f"సంబంధాలు ఎప్పుడు చూడాలి, ఎప్పుడు ఆగాలి? {n} రాశి వారి కోసం స్పష్టంగా 🪔",
            f"గురుబలం, మూఢం, ముహూర్తం: {n} రాశి 2027 అన్నీ ఒకే చోట ✨")
    return {"title": yt, "needle": yt.split("|")[0].strip(),
            "description": [lead[0], "", *facts, "", note, "", f"{EN[i]} rasi pelli yogam 2027, {EN[i]} marriage horoscope 2027 telugu, vivaha yogam, marriage muhurat 2027", "",
                            "తదుపరి రాశి కోసం సబ్‌స్క్రైబ్ చేయండి 🔔"],
            "hashtags": ["#Shorts", f"#{EN[i]}Rasi", "#PelliYogam2027", "#RasiPhalalu", "#MahanaviSpirituals"],
            "tags": [f"{EN[i]} rasi 2027", f"{EN[i]} rasi marriage 2027", "pelli yogam 2027", "vivaha yogam 2027 telugu", f"{n} రాశి 2027",
                     f"{n} రాశి పెళ్లి యోగం", "rasi phalalu 2027", "mahanavi spirituals"],
            "facebook_title": fb, "facebook_description": [lead[1], "", *facts, "", note],
            "instagram_title": ig, "instagram_description": [lead[2], "", *facts, "", note],
            "meta_tags": [f"#{n}రాశి", "#పెళ్లియోగం", f"#{EN[i]}Rasi", "#RasiPhalalu2027", "#MahanaviSpirituals"],
            "comment": "శీఘ్రమేవ కళ్యాణ ప్రాప్తిరస్తు 🙏", "ai_voice": True, "cover": True}


def main() -> None:
    swe.set_sid_mode(swe.SIDM_LAHIRI)
    for i, key in enumerate(KEYS):
        path = HERE / f"{key}.json"
        st = story(i) if i else json.loads(path.read_text(encoding="utf-8"))
        if i:
            path.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")
        else:
            st["rasi"]["months"] = ["నవంబర్", "నవంబర్"]
        (HERE / f"{key}_post.json").write_text(json.dumps(post(i, st), ensure_ascii=False, indent=1), encoding="utf-8")
        r = st["rasi"]
        print(f"{key:10} house {r['house']:2} {r['guru_line']:28} " + " | ".join(f"{m} {d} {t[0]} {t[1]}" for m, d, t in zip(r["months"], r["dates"], r["times"], strict=True)))


if __name__ == "__main__":
    main()
