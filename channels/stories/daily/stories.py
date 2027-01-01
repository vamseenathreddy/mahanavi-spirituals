"""The day's scripts for the daily voiced animations. Each scene: what is said, and what is shown while it is said."""
from __future__ import annotations

import datetime as dt
import json
import re
from pathlib import Path

from channels.stories.daily.words import clock, number
from mahanavi.content import rashi_daily as rd

HERE = Path(__file__).resolve().parent
WARM = ("a warm, kind Telugu woman, gentle and motherly, clear and calm, unhurried but not dull, speaking with a smile")
ELDER = ("a wise old Telugu grandfather, about seventy years old, deep aged voice, calm, warm and clear, speaking with "
         "devotion, a little slow but never dull")
PADYAM = ("a Telugu scholar singing a Sanskrit shloka the way a Telugu padyam is sung: a melodious raga tune that rises and "
          "falls, the last syllable of each quarter drawn out long, a slow steady rhythm, deep devotional male voice, sung "
          "and never spoken like ordinary talk")  # the sloka only (owner, 26 Dec 2026)
TEARS = ("a Telugu woman praying to God with tears in her eyes, her voice soft, trembling and choked with emotion, "
         "slow, with small breaths and pauses, completely sincere, never theatrical")


def scene(key: str, say: str, shows: list[dict], voice: str = "Aoede", style: str = WARM, take: str = "main") -> dict:
    for show in shows:
        show.setdefault("small", "")
        show.setdefault("mark", re.sub(r"<[^>]*>", "", say).split()[0].strip(".,:!?"))
    return {"voice": voice, "take": take, "key": key, "style": style, "say": say, "show": shows, "marks": [s["mark"] for s in shows]}


def _date_words(day: dt.date) -> str:
    return f"{rd.weekday(day)}, {rd.TE_MONTHS[day.month]} {number(day.day)}"


def _date_head(day: dt.date) -> str:
    return f"{day.day} {rd.TE_MONTHS[day.month]} · {rd.weekday(day)}"


def rasi(day: dt.date) -> dict:
    rows = rd.rows(day)
    moon = rows[rd.moon(day)[0]][1]
    scenes = [scene("hook", f"ఈ రోజు {_date_words(day)}. చంద్రుడు {moon.rstrip('ం')} రాశిలో ఉన్నాడు. మీ రాశి ఫలం వినండి.",
                    [{"head": _date_head(day), "big": "నేటి\nరాశి ఫలాలు", "small": f"చంద్రుడు {moon.rstrip('ం')} రాశిలో"}])]
    for i, (_, name, text) in enumerate(rows):
        scenes.append(scene(f"r{i}", f"{name} రాశి. {text}", [{"head": f"{i + 1} / 12", "big": name, "small": text.rstrip(".")}]))
    scenes.append(scene("close", "అందరికీ శుభం కలగాలి!", [{"head": "ఆశీస్సులు", "big": "శుభం\nభూయాత్!", "small": rd.NOTE}]))
    return {"title": "rasi", "scenes": scenes}


BAD = {
    "rahu": ("రాహు కాలం", "కొత్త ఒప్పందాలు, పెట్టుబడులు, ఇంటర్వ్యూ ప్రయత్నాలు మొదలుపెట్టకండి. రోజువారీ పని చేసుకోవచ్చు.",
             "వద్దు: కొత్త ఒప్పందం, పెట్టుబడి\nరోజువారీ పని చేసుకోవచ్చు"),
    "yama": ("యమగండం", "ప్రయాణం, కొత్త చికిత్స, కొత్త పని మొదలుపెట్టకండి.", "వద్దు: ప్రయాణం, కొత్త చికిత్స,\nకొత్త పని"),
    "gulika": ("గుళిక కాలం", "ఇప్పుడు చేసిన పని మళ్లీ జరుగుతుందని నమ్మకం. అప్పు తీసుకోవడం, అంత్యక్రియల పనులు చేయకండి.",
               "చేయవద్దు: అప్పు తీసుకోవడం,\nఅంత్యక్రియల పనులు"),
    "durm": ("దుర్ముహూర్తం", "ముఖ్యమైన పనులు కాసేపు ఆపండి.", "ముఖ్యమైన పనులు కాసేపు ఆపండి"),
    "varjyam": ("వర్జ్యం", "శుభ పనులు మొదలుపెట్టకండి.", "శుభ పనులు మొదలుపెట్టకండి"),
}
GOOD_ADVICE = {
    "అభిజిత్ ముహూర్తం": ("ఉద్యోగులు ముఖ్యమైన అభ్యర్థనలకు, వ్యాపారులు ఒప్పందాలకు వాడుకోండి.", "ఉద్యోగులు: ముఖ్య అభ్యర్థనలు\nవ్యాపారులు: ఒప్పందాలు"),
}
GOOD_OTHER = ("కొత్త కొనుగోళ్లు, శుభకార్యాలు మొదలుపెట్టండి.", "మంచిది:\nకొనుగోళ్లు, శుభకార్యాలు")


def _spans(text: str) -> list[tuple[int, int]]:
    def minutes(x: str) -> int:
        h, m, half = re.match(r"\s*(\d+):(\d+)\s*([AP]M)", x).groups()
        return (int(h) % 12 + (12 if half == "PM" else 0)) * 60 + int(m)

    return [(minutes(a), minutes(b)) for a, b in (part.split(" - ") for part in text.split(",") if " - " in part)]


FREE_TIME = ("మిగతా సమయం సాధారణ సమయం. ఉద్యోగం, వ్యాపారం, చదువు, ఇంటి పనులు, ప్రయాణాలు మామూలుగా చేసుకోవచ్చు. "
             "కొత్త పనులు మాత్రం శుభ సమయంలో మొదలు పెట్టండి.")


def muhurta(day: dt.date, facts: dict) -> dict:
    periods = []  # (start, end, key, good, name, spoken advice, shown advice)
    bad = []
    for key, (name, say, show) in BAD.items():
        for a, b in _spans(facts.get(key) or ""):
            periods.append((a, b, key, False, name, say, show))
            bad.append((a, b, name))
    for name, raw in facts["good"]:
        for a, b in _spans(raw):
            say, show = GOOD_ADVICE.get(name, GOOD_OTHER)
            clash = next((n for x, y, n in bad if a < y and x < b), None)
            if clash:
                say = f"ఇందులో {clash} కలిసిన సమయాన్ని వదిలేయండి. {say}"
                advice = "ముఖ్య పనులు, ఒప్పందాలు" if name in GOOD_ADVICE else "కొనుగోళ్లు, శుభకార్యాలు"
                show = f"{clash} సమయం వదిలి\n{advice}"
            periods.append((a, b, "good", True, name, say, show))
    for a, b in _spans(facts.get("brahma") or "")[:1]:  # prayer and study, so a clash with Varjyam changes nothing
        periods.append((a, b, "brahma", True, "బ్రహ్మ ముహూర్తం", "ధ్యానం, పూజ, చదువుకు ఇది ఉత్తమ సమయం.",
                        "ధ్యానం, పూజ, చదువుకు\nఉత్తమ సమయం"))
    periods.sort()
    scenes = [scene("hook", f"శుభమస్తు! {_date_words(day)}. ఉదయం నుంచి సాయంత్రం వరకు, ఏ సమయంలో ఏం చేయాలో చూద్దాం.",
                    [{"head": _date_head(day), "big": "నేటి\nముహూర్తాలు", "small": "ఏ సమయంలో ఏం చేయాలి?"}])]
    seen: dict[str, int] = {}
    for a, b, key, good, name, say, show in periods:
        seen[key] = seen.get(key, 0) + 1
        unique = key if key not in ("good", "varjyam", "durm") else f"{key}{seen[key]}"
        short = lambda m: f"{m // 60:02d}:{m % 60:02d}"  # noqa: E731  24-hour times on screen (owner, 26 Dec 2026)
        scenes.append(scene(unique, f"{clock(a)} నుంచి {clock(b)} వరకు {name}. {say}",
                            [{"head": name, "big": f"{short(a)} - {short(b)}", "small": show,
                              "from": f"{a // 60:02d}:{a % 60:02d}", "to": f"{b // 60:02d}:{b % 60:02d}", "good": good}]))
    if day.weekday() >= 5:
        say, big, small = ("ఈ రోజు స్టాక్ మార్కెట్ సెలవు. వచ్చే వారం ప్రణాళిక వేసుకోండి.", "సెలవు", "వచ్చే వారం ప్రణాళిక వేయండి")
    else:
        say, big, small = ("స్టాక్ మార్కెట్ చూసేవారు రాహు కాలంలో తొందరపడకండి.", "జాగ్రత్త", "రాహు కాలంలో తొందర వద్దు")
    scenes.append(scene("close", f"{say} పెట్టుబడి నిర్ణయం మీ పరిశీలనతోనే.",
                        [{"head": "స్టాక్ మార్కెట్", "big": big, "small": f"{small}\nపెట్టుబడి మీ పరిశీలనతోనే"}]))
    scenes.append(scene("free", f"{FREE_TIME} శుభం భూయాత్!",  # what to do in the hours no list names (owner, 27 Dec 2026)
                        [{"head": "మిగతా సమయం", "big": "సాధారణ సమయం", "big_max": 112, "small": "రోజువారీ పనులు చేసుకోవచ్చు\nకొత్త పనులు శుభ సమయంలో"}]))
    return {"title": "muhurta", "scenes": scenes}


ORDINAL = {1: "మొదటి", 2: "రెండవ", 3: "మూడవ", 4: "నాలుగవ", 5: "ఐదవ", 6: "ఆరవ", 7: "ఏడవ", 8: "ఎనిమిదవ", 9: "తొమ్మిదవ", 10: "పదవ",
           11: "పదకొండవ", 12: "పన్నెండవ", 13: "పదమూడవ", 14: "పద్నాలుగవ", 15: "పదిహేనవ"}


def gita(day: dt.date) -> tuple[dict, dict]:
    verses = json.loads((HERE / "gita.json").read_text(encoding="utf-8"))["verses"]
    i = (day - dt.date(2026, 12, 27)).days
    if not 0 <= i < len(verses):
        raise SystemExit("::error::No Gita verse is ready for this date: add more to channels/stories/daily/gita.json")
    v = verses[i]
    where = f"{v['chapter']}వ అధ్యాయం · {v['verse']}వ శ్లోకం"

    def elder(key, say, shows, feel):
        return scene(key, say, shows, voice="Algenib", style=f"{ELDER}, {feel}")

    def said(text, hide=False):
        """on screen exactly what is spoken, a few words at a time; hidden lines only move the camera on"""
        return [{"head": "", "big": line, "hide": hide} for line in lines(text, 20)]  # short pieces, so the letters are big

    # no sound marks such as <short pause> here: the voice once read one out as words. Each part is its own reading.
    # the day's question comes first, so the first seconds give a reason to stay (owner, 1 Jan 2027)
    ask = v["hook"] if v["hook"].endswith(("?", "!", ".")) else v["hook"] + "."
    hook = f"{ask} భగవద్గీత, {ORDINAL[v['chapter']]} అధ్యాయం, {ORDINAL[v['verse']]} శ్లోకం."
    # the meaning with its background, not only a bare translation (owner, 1 Jan 2027)
    meaning = f"దీని అర్థం ఏంటంటే, {v['meaning']} {v.get('explain', '')}".strip()
    scenes = [
        elder("hook", hook, [{"head": "", "big": two(ask)}] + said(hook[len(ask):]), "intriguing, then reverent"),
        scene("sloka", f"{v['first']} । {v['second']} ॥", [{"head": "", "big": v[k], "hide": True} for k in ("first", "second")],
              voice="Algenib", style=PADYAM),
        elder("meaning", meaning, said(meaning, hide=True), "explaining gently"),
        elder("lesson", f"ఈ రోజు పాఠం. {v['lesson']}", said(f"ఈ రోజు పాఠం. {v['lesson']}"), "wise and thoughtful"),
        elder("close", "జై శ్రీకృష్ణ! ఓం నమో భగవతే వాసుదేవాయ!",
              [{"head": "", "big": "జై శ్రీకృష్ణ!"}, {"head": "", "big": "ఓం నమో భగవతే\nవాసుదేవాయ"}],
              "devotional, full of feeling, slow and clear"),
    ]
    for part in scenes:
        part["take"] = part["key"]
    approved = HERE / "voice" / f"gita_{v['chapter']}_{v['verse']}_sloka.wav"  # a chant the owner has heard and passed
    if approved.is_file():
        scenes[1]["recorded"] = str(approved)
    return {"title": "gita", "scenes": scenes, "sloka": [f"{v['first']} ।", f"{v['second']} ॥"]}, v


def two(text: str) -> str:
    """the opening question whole, in two lines of about the same length"""
    w = text.split()
    at = min(range(1, len(w)), key=lambda i: abs(len(" ".join(w[:i])) - len(" ".join(w[i:]))), default=len(w))
    return "\n".join(filter(None, [" ".join(w[:at]), " ".join(w[at:])]))


def lines(text: str, most: int = 34) -> list[str]:
    """the sentence cut at its stops and commas, and long stretches at a word, into pieces that fit two rows"""
    out = []
    for stretch in re.split(r"(?<=[.!?,:;])\s+", text.strip()):
        words_ = stretch.split()
        parts = max(1, -(-len(stretch) // most))
        step = -(-len(words_) // parts)
        out += [" ".join(words_[i: i + step]) for i in range(0, len(words_), step)]
    return out


def maata(day: dt.date) -> tuple[dict, dict]:
    topics = json.loads((HERE.parent / "manchi_maata.json").read_text(encoding="utf-8"))["topics"]
    topic = topics[(day - dt.date(2026, 12, 26)).days % len(topics)]
    head = topic["title"]
    scenes = [scene("hook", f"మంచి మాట. {head.replace(' - ', ', ')}. ఇల్లు ప్రేమగా ఉండాలంటే నాలుగు మాటలు.",
                    [{"head": head, "big": "ఇల్లు ప్రేమగా\nఉండాలంటే..."}])]
    for i, point in enumerate(topic["points"]):
        first, _, rest = point.partition(". ")
        scenes.append(scene(f"p{i + 1}", point, [{"head": head, "big": first.rstrip("."), "small": rest.rstrip(".")}]))
    end = topic["end"]
    scenes.append(scene("om", end, [{"head": head, "big": end.partition(".")[0]}]))
    return {"title": "maata", "scenes": scenes}, topic


BLESSING = {  # the line of prayer that answers the day's verse, by its theme
    "Love": "నీ ప్రేమతో నా గుండెను నింపు.", "Prayer": "నేను మొరపెట్టినప్పుడు నా ప్రార్థన ఆలకించు.",
    "Hope": "నిరాశలో ఉన్న నాకు కొత్త ఆశ ఇవ్వు.", "Faith": "నా విశ్వాసాన్ని బలపరచు.", "Peace": "కలవరంగా ఉన్న నా మనసుకు నీ శాంతి ఇవ్వు.",
    "Trust": "పూర్తిగా నిన్నే నమ్మే హృదయం ఇవ్వు.", "Courage": "నాలో భయం తీసేసి ధైర్యం నింపు.", "Strength": "అలసిపోయిన నన్ను బలపరచు.",
    "Forgiveness": "నా తప్పులు క్షమించి, క్షమించే మనసు ఇవ్వు.", "Provision": "నా ఇంటి ప్రతి అవసరాన్ని నీవే తీర్చు.",
    "Guidance": "నేను వెళ్లవలసిన దారి నాకు చూపించు.", "Gratitude": "నీవు చేసిన మేలులకు కృతజ్ఞతతో నింపు.",
    "Wisdom": "సరైన నిర్ణయం తీసుకునే జ్ఞానం ఇవ్వు.", "Family": "నా కుటుంబాన్ని ప్రేమలో నిలబెట్టు.",
    "Joy": "కన్నీటి బదులు సంతోషం ఇవ్వు.", "Health": "నా శరీరానికి, మనసుకు స్వస్థత ఇవ్వు.",
    "Healing": "నా శరీరానికి, మనసుకు స్వస్థత ఇవ్వు.", "Protection": "నన్ను, నా వాళ్ళను ప్రతి కీడు నుండి కాపాడు.",
}


def plain(say: str) -> str:
    return " ".join(re.sub(r"<[^>]*>", " ", say).split())


# Morning and night prayers (owner, 27 Dec 2026): a strong first line, the day's verse, a prayer, a closing prayer and
# the ask to subscribe. No sound marks: each part is one reading.
MORNING_HOOKS = (
    "ఆగండి... ఈ రోజు మొదలుపెట్టే ముందు, ఈ మాట మీ కోసమే.",
    "ఈ ఉదయం మీరు ఇది చూడటం యాదృచ్ఛికం కాదు.",
    "ఈ రోజు మీకు భయంగా ఉందా? ఒక్క నిమిషం ఇది వినండి.",
    "ఫోన్ పక్కన పెట్టే ముందు, ఈ రోజును దేవుని చేతిలో పెట్టండి.",
    "ఈ రోజు ఏమవుతుందో మీకు తెలియదు, కానీ ఆయనకు తెలుసు.",
)
NIGHT_HOOKS = (
    "నిద్రపోయే ముందు ఆగండి... ఈ రాత్రి మాట మీ కోసమే.",
    "ఈ రాత్రి మీకు నిద్ర పట్టడం లేదా? ఒక్క నిమిషం ఇది వినండి.",
    "ఈ రోజు ఎవరికీ చెప్పని బాధ మీ మనసులో ఉందా?",
    "కళ్ళు మూసే ముందు, మీ భారం ఆయన పాదాల దగ్గర పెట్టండి.",
    "ఈ రోజు ఎలా గడిచినా, ఈ రాత్రి మీరు ఒంటరి కాదు.",
)
NIGHT_REFS = ("Psalms 4:8", "Matthew 11:28", "1 Peter 5:7", "Psalm 55:22", "John 14:27", "Psalms 91:1", "Psalm 34:18",
              "Psalm 30:5", "Isaiah 26:3", "Psalm 121:1-2", "Isaiah 41:10", "Psalm 56:3", "John 14:1", "Lamentations 3:22-23")
NIGHT_PRAYERS = (
    ("ఈ రోజు నేను పడిన శ్రమ, మింగుకున్న కన్నీళ్లు నీకు తెలుసు. నా మనసులోని భారం తీసేయి.",
     "నా ఇంట్లో నిద్రపోతున్న ప్రతి ఒక్కరినీ నీ రెక్కల నీడలో దాచు."),
    ("ఈ రోజు తెలిసీ తెలియక చేసిన తప్పులు క్షమించు. ప్రశాంతమైన నిద్ర ఇవ్వు.",
     "నా పిల్లలను, నా తల్లిదండ్రులను ఈ రాత్రంతా కాపాడు."),
    ("అప్పులు, చింతలు, రేపటి భయం అన్నీ నీ చేతిలో పెడుతున్నాను.",
     "నా కుటుంబంలో సమాధానం నింపు. దూరమైన వారిని దగ్గర చేయి."),
    ("నా శరీరంలో ఉన్న నొప్పిని, బలహీనతను ముట్టుకో. ఈ రాత్రే స్వస్థత మొదలుపెట్టు.",
     "ఆసుపత్రిలో ఉన్నవారికి, ఒంటరిగా ఏడుస్తున్నవారికి తోడుగా ఉండు."),
    ("నన్ను బాధపెట్టిన మాటలు నా మనసులోనుంచి తీసేయి. క్షమించే హృదయం ఇవ్వు.",
     "నా ఇంటి చుట్టూ నీ దూతలను కావలిగా ఉంచు."),
)
MORNING_CLOSE = "ఈ రోజంతా నీ చేయి మా మీద ఉంచు. మా అడుగులు నడిపించు. యేసు నామంలో అడుగుతున్నాను తండ్రీ. ఆమేన్."
NIGHT_CLOSE = "ఈ రాత్రి మమ్మల్ని భద్రంగా ఉంచు. రేపు కొత్త ఆశతో మేల్కొల్పు. యేసు నామంలో అడుగుతున్నాను తండ్రీ. ఆమేన్."
ASK_LINE = "ప్రతిరోజూ ఉదయం, రాత్రి ప్రార్థన కోసం సబ్స్క్రైబ్ చేయండి."


def _verses() -> list[dict]:
    return json.loads((HERE.parents[1] / "jesus" / "data" / "verses.json").read_text(encoding="utf-8"))["verses"]


def _prayer_film(verse: dict, hook: str, prayers: list[tuple], close: str, night: bool) -> tuple[dict, dict]:
    def part(key, pieces, style, take=""):
        show = [{"head": head, "big": line, **extra} for head, text, extra in pieces for line in lines(text, 42)]
        say = " ".join(text for _, text, _ in pieces)
        return scene(key, say, show, style=style, take=take or key)

    ref = f"{verse['book_te']} {verse['chapter']}వ అధ్యాయం, {verse['verse']}వ వచనం."
    calm = "the same woman, at peace now, gentle and grateful"
    head = "రాత్రి ప్రార్థన" if night else "ఉదయ ప్రార్థన"
    scenes = [
        part("word", [(head, hook, {}), (verse["ref_te"], ref, {}), (verse["ref_te"], verse["text_te"], {})],
             "a warm, sincere Telugu woman speaking God's word with wonder and conviction, gripping from the first word"),
        part("pray", [("రండి", "నాతో కలిసి ప్రార్థన చేయండి.", {}), *prayers], TEARS),
        part("bless", [("ముగింపు ప్రార్థన", close, {})], calm, take="bless"),
        part("ask", [("", ASK_LINE, {"cta": True}), ("", "బెల్ గుర్తు నొక్కి, ఆల్ అని ఎంచుకోండి.", {"cta": True})],
             calm, take="bless"),  # one reading with the Amen
    ]
    return {"title": "jesus", "night": night, "scenes": scenes}, {"verse": verse}


def jesus(day: dt.date) -> tuple[dict, dict]:
    """the morning prayer"""
    bank = json.loads((HERE / "prayers.json").read_text(encoding="utf-8"))
    verses = _verses()
    n = (day - dt.date(2026, 12, 26)).days
    verse = verses[(n + 30) % len(verses)]
    burden, family = (plain(bank[p][n % len(bank[p])]["say"]) for p in ("burden", "family"))
    answer = BLESSING.get(verse["theme"], "నీవు ఇచ్చిన మాట నా జీవితంలో నెరవేర్చు.")
    prayers = [("ప్రార్థన", f"తండ్రీ, ఈ కొత్త రోజు కోసం నీకు వందనాలు. {answer}", {}),
               ("ప్రార్థన", burden, {}), ("కుటుంబం కోసం", family, {})]
    return _prayer_film(verse, MORNING_HOOKS[n % len(MORNING_HOOKS)], prayers, MORNING_CLOSE, False)


def jesus_night(day: dt.date) -> tuple[dict, dict]:
    """the evening prayer; night verses first, then the bank from its far end"""
    verses = _verses()
    by_ref = {v["ref_en"]: v for v in verses}
    queue = [by_ref[r] for r in NIGHT_REFS if r in by_ref]
    queue += [v for v in reversed(verses) if v["ref_en"] not in NIGHT_REFS]
    n = (day - dt.date(2026, 12, 27)).days
    verse = queue[n % len(queue)]
    own, family = NIGHT_PRAYERS[n % len(NIGHT_PRAYERS)]
    answer = BLESSING.get(verse["theme"], "నీవు ఇచ్చిన మాట నా జీవితంలో నెరవేర్చు.")
    prayers = [("ప్రార్థన", f"తండ్రీ, ఈ రోజంతా కాపాడినందుకు నీకు వందనాలు. {answer}", {}),
               ("ప్రార్థన", own, {}), ("కుటుంబం కోసం", family, {})]
    return _prayer_film(verse, NIGHT_HOOKS[n % len(NIGHT_HOOKS)], prayers, NIGHT_CLOSE, True)


# ------------------------------------------------ the last words, different for each platform (owner, 27 Dec 2026):
# YouTube asks to subscribe, Facebook and Instagram only to follow. Recorded once, so they cost no daily voice request.
def _asks(female_or_male: str) -> dict:
    return {
        "youtube": (f"ask_youtube_{female_or_male}", "ఇలాంటి వీడియోల కోసం సబ్‌స్క్రైబ్ చేసి, బెల్ నొక్కి ఆల్ ఎంచుకోండి.",
                    {"head": "", "big": "సబ్‌స్క్రైబ్\nచేయండి", "small": "బెల్ నొక్కి ALL ఎంచుకోండి"}),
        "meta": (f"ask_follow_{female_or_male}", "మరిన్ని వీడియోల కోసం ఫాలో అవ్వండి.",
                 {"head": "", "big": "ఫాలో\nఅవ్వండి", "small": "మరిన్ని వీడియోల కోసం"}),
    }


def for_platform(story: dict, platform: str) -> dict:
    """the story as YouTube ("youtube") or Facebook and Instagram ("meta") get it"""
    kind, scenes = story["title"], list(story["scenes"])
    if kind == "jesus":
        if platform == "youtube":
            return story  # the prayer already ends with the subscribe ask
        scenes = [s for s in scenes if s["key"] != "ask"]
        name, say, show = ("follow_jesus", "ప్రతిరోజూ దేవుని వాక్యం కోసం ఫాలో అవ్వండి.",
                           {"head": "", "big": "ప్రతిరోజూ దేవుని వాక్యం కోసం ఫాలో అవ్వండి.", "follow": True})
        name = f"ask_{name}"
    else:
        name, say, show = _asks("male" if kind == "gita" else "female")[platform]
        if kind == "gita":  # the Gita's painting has one block of words, under the sloka
            show = {"head": "", "big": f"{show['big'].replace(chr(10), ' ')}\n{show['small']}"}
    last = scene("ask", say, [dict(show)], take=name)
    last["recorded"] = str(HERE / "voice" / f"{name}.wav")
    return {**story, "scenes": [*scenes, last]}
