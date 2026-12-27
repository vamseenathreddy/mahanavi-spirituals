"""2027 date lists (owner, 2026-12-28): ఏకాదశి, పౌర్ణమి, అమావాస్య, గ్రహణాలు. One animated Short each: the dates on
pages that change as a woman's voice speaks. Dates: Drik Panchang's New Delhi days as listed by hindutone.com,
read 2026-12-28; tithi times match a Swiss ephemeris run. Nothing here posts.

    PYTHONPATH=src:. python3 -m channels.stories.dates_2027 write                  (post specs)
    PYTHONPATH=src:. python3 -m channels.stories.dates_2027 build --kind K --dir D (needs MAHANAVI_GEMINI_API_KEY)
    PYTHONPATH=src:. python3 -m channels.stories.dates_2027 stills --kind K --dir D
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

from channels.stories import letgo_film as lf
from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories import talasnanam as tn
from mahanavi.video.rashi_business_anim import SR

END_YT = "మరిన్ని ధర్మ విశేషాల కోసం సబ్‌స్క్రైబ్ చేయండి!"
END_META = "మరిన్ని ధర్మ విశేషాల కోసం ఫాలో అవ్వండి!"
STYLE = "warm, lively Telugu woman sharing a panchangam list, clear and unhurried"


def rows(text: str) -> list[tuple[str, str]]:
    return [tuple(line.split("|")) for line in text.strip().splitlines()]


KINDS = {
    "ekadashi": {
        "title": "ఏకాదశి 2027", "sub": "పూర్తి తేదీల పట్టిక", "count": "25 ఏకాదశులు",
        "note": "కొన్ని సార్లు వైష్ణవ ఏకాదశి మరుసటి రోజు. స్థానిక పంచాంగం చూడండి.",
        "pages": [
            ("జనవరి – మార్చి", rows("జన 3|సఫల\nజన 18|పుత్రదా\nఫిబ్ర 2|షట్తిల\nఫిబ్ర 17|జయ\nమార్చి 4|విజయ\nమార్చి 18|ఆమలకి"),
             "జనవరి నుంచి మార్చి వరకు ఏకాదశులు ఇవి."),
            ("ఏప్రిల్ – జూన్", rows("ఏప్రి 2|పాపమోచని\nఏప్రి 17|కామద\nమే 2|వరూథిని\nమే 16|మోహిని\nజూన్ 1|అపర\nజూన్ 14|నిర్జల\nజూన్ 30|యోగిని"),
             "ఇవి ఏప్రిల్ నుంచి జూన్ వరకు. నిర్జల ఏకాదశి ఎంతో విశేషం."),
            ("జూలై – సెప్టెంబర్", rows("జూలై 14|తొలి ఏకాదశి\nజూలై 29|కామిక\nఆగ 12|పుత్రదా\nఆగ 28|అజ\nసెప్టెం 11|పరివర్తిని\nసెప్టెం 26|ఇందిర"),
             "జూలైలో తొలి ఏకాదశి. అక్కడి నుంచి పండుగలు మొదలు."),
            ("అక్టోబర్ – డిసెంబర్", rows("అక్టో 11|పాశాంకుశ\nఅక్టో 25|రమా\nనవం 10|ఉత్థాన\nనవం 24|ఉత్పన్న\nడిసెం 9|మోక్షద\nడిసెం 23|సఫల"),
             "చివరగా అక్టోబర్ నుంచి డిసెంబర్ వరకు. మోక్షద ఏకాదశి గీతా జయంతి.")],
        "hook": "2027లో ఏకాదశి ఉపవాసం ఏ రోజుల్లో? పూర్తి పట్టిక ఇదిగో. సేవ్ చేసుకోండి!",
    },
    "pournami": {
        "title": "పౌర్ణమి 2027", "sub": "వ్రతం చేసే తేదీలు", "count": "12 పౌర్ణములు",
        "note": "శ్రావణ, కార్తీక స్నాన దానాలు మరుసటి రోజు (ఆగ 17, నవం 14).",
        "pages": [
            ("జనవరి – జూన్", rows("జన 22|పుష్య\nఫిబ్ర 20|మాఘ\nమార్చి 22|ఫాల్గుణ · హోళీ\nఏప్రి 20|చైత్ర\nమే 20|వైశాఖ · బుద్ధ\nజూన్ 18|జ్యేష్ఠ"),
             "జనవరి నుంచి జూన్ వరకు పౌర్ణమి తేదీలు ఇవి. సత్యనారాయణ వ్రతానికి ఎంతో మంచి రోజులు."),
            ("జూలై – డిసెంబర్", rows("జూలై 18|గురు పౌర్ణమి\nఆగ 16|శ్రావణ\nసెప్టెం 15|భాద్రపద\nఅక్టో 15|ఆశ్వయుజ\nనవం 13|కార్తీక\nడిసెం 13|మార్గశిర"),
             "జూలైలో గురు పౌర్ణమి, నవంబర్‌లో కార్తీక పౌర్ణమి. మిగతావి పట్టికలో చూడండి.")],
        "hook": "2027లో పౌర్ణమి ఎప్పుడెప్పుడు? పన్నెండు తేదీలు ఒకే చోట!",
    },
    "amavasya": {
        "title": "అమావాస్య 2027", "sub": "పూర్తి తేదీల పట్టిక", "count": "13 అమావాస్యలు",
        "note": "* తర్పణం (దర్శ అమావాస్య) ముందు రోజు: మార్చి 7, జూలై 3, సెప్టెం 29, నవం 27.",
        "pages": [
            ("జనవరి – జూన్", rows("జన 7|మార్గశిర\nఫిబ్ర 6|పుష్య\nమార్చి 8 *|మాఘ · సోమవతి\nఏప్రి 6|ఫాల్గుణ\nమే 6|చైత్ర\nజూన్ 4|వైశాఖ"),
             "జనవరి నుంచి జూన్ వరకు అమావాస్య తేదీలు ఇవి. పితృ తర్పణానికి ముఖ్యమైన రోజులు."),
            ("జూలై – డిసెంబర్", rows("జూలై 4 *|జ్యేష్ఠ\nఆగ 2|ఆషాఢ · సోమవతి\nఆగ 31|శ్రావణ\nసెప్టెం 30 *|మహాలయ\nఅక్టో 29|దీపావళి\nనవం 28 *|కార్తీక\nడిసెం 27|మార్గశిర · సోమవతి"),
             "అక్టోబర్‌లో దీపావళి అమావాస్య. నక్షత్రం గుర్తు ఉన్నవాటికి తర్పణం ముందు రోజు.")],
        "hook": "2027లో అమావాస్య తేదీలు తెలుసా? పదమూడు అమావాస్యలు ఒకే పట్టికలో!",
    },
    "grahanalu": {
        "title": "గ్రహణాలు 2027", "sub": "భారత్‌లో కనిపించేవి ఏవి?", "count": "సూర్య · చంద్ర గ్రహణాలు",
        "note": "సూర్యుడిని నేరుగా చూడకండి. సూతకం, ఆచారాలు పెద్దలను అడగండి.",
        "pages": [
            ("సూర్య గ్రహణాలు", rows("ఫిబ్ర 6|భారత్‌లో కనిపించదు\nఆగ 2|పాక్షికంగా కనిపిస్తుంది\nహైదరాబాద్|సా. 3:58 – 5:33"),
             "ముఖ్యమైనది ఆగస్టు రెండు సూర్య గ్రహణం. మన దగ్గర సాయంత్రం పాక్షికంగా కనిపిస్తుంది."),
            ("చంద్ర గ్రహణాలు (ఉపఛాయ)", rows("ఫిబ్ర 21|తెల్లవారుజామున, స్వల్పం\nజూలై 18|గుర్తించలేనంత స్వల్పం\nఆగ 17|భారత్‌లో కనిపించదు"),
             "చంద్ర గ్రహణాలు మూడూ ఉపఛాయ గ్రహణాలే. వీటికి సాధారణంగా సూతకం పాటించరు.")],
        "hook": "2027లో గ్రహణాలు ఎన్ని? మన దగ్గర ఏది కనిపిస్తుంది?",
    },
}


class Film:
    def __init__(self, kind: str, cues: dict):
        k = KINDS[kind]
        self.k, self.total, self.keys, self.starts = k, cues["total"], cues["keys"], cues["starts"]
        self.bg = lf.sky((6, 26, 52), (20, 70, 92), (66, 24, 60), (30, 10, 40), (40, 16, 50), 160, False)
        self.title = mf.words(k["title"], 140, mf.GOLD, 940)
        self.sub = mf.words(k["sub"], 70, mf.CREAM, 900)
        self.row = mf.panel(900, 88, (0.10, 0.03, 0.14, 0.93), 28, 3)
        self.head = mf.panel(900, 92, (0.95, 0.70, 0.12, 1.0), 30, 4)
        self.pages = [(mf.plain(h, 52, (60, 8, 20), 820),
                       [(mf.words(a, 46, mf.GOLD, 250), mf.words(b, 46, mf.CREAM, 560)) for a, b in r])
                      for h, r, _ in k["pages"]]
        self.note = mf.words(k["note"], 36, mf.CREAM, 880)
        self.end = {e: [mf.words("మరిన్ని ధర్మ విశేషాల కోసం", 46, mf.CREAM, 850),
                        mf.words(t, 50, mf.GOLD, 850)] for e, t in (("end_yt", "సబ్‌స్క్రైబ్ చేయండి"), ("end_meta", "ఫాలో అవ్వండి"))}

    def draw(self, t: float) -> mf.Frame:
        n = max([i for i, s in enumerate(self.starts) if t >= s - 0.12] or [0])
        key = self.keys[n]
        page = int(key[1]) if key[0] == "p" else (0 if key == "hook" else len(self.pages) - 1)
        since = t - (self.starts[n] if key[0] == "p" else 0)
        f = mf.Frame(self.bg)
        f.put(self.title, 540, 340, 1 + 0.012 * math.sin(t * 2.4))
        f.put(self.sub, 540, 480)
        head, lines = self.pages[page]
        f.put(self.head, 540, 598)
        f.put(head, 540, 598)
        for i, (day, name) in enumerate(lines):
            y = 700 + i * 96
            s, a = mf.pop(since, 0.05 + i * 0.12, 0.4)
            f.put(self.row, 540, y, s, a)
            f.put(day, 250, y, s, a)
            f.put(name, 685, y, s, a)
        for i in range(12):  # twinkles beside the table
            a = max(0.0, math.sin(t * 2.2 + i * 1.7))
            f.put(tn.Film.drop(self, 5), 45 if i % 2 else 1035, 620 + i * 78, 1.0, a)
        if key.startswith("end"):
            for j, line in enumerate(self.end[key]):
                f.put(line, 540, 1415 + j * 66)
        else:
            f.put(self.note, 540, 1440)
        return f

    _drops: dict = {}


def cover(kind: str, film: Film, out: Path) -> None:
    """everything inside the middle square (y 420..1500)"""
    k = KINDS[kind]
    word, year = k["title"].split()
    f = mf.Frame(film.bg)
    f.put(mf.words(word, 210, mf.GOLD, 960), 540, 610)
    f.put(mf.words(year, 280, mf.CREAM, 900), 540, 890)
    f.put(mf.panel(940, 180, (0.70, 0.02, 0.10, 0.98), 48, 6), 540, 1145)
    f.put(mf.words(k["count"], 90, mf.CREAM, 880), 540, 1145)
    f.put(mf.words("తేదీలు సేవ్ చేసుకోండి!", 82, mf.GOLD, 940), 540, 1370)
    Image.fromarray(f.img).save(out, quality=93)


def lines_for(kind: str) -> list[tuple[str, str]]:
    k = KINDS[kind]
    return [("hook", k["hook"]), *[(f"p{i}", p[2]) for i, p in enumerate(k["pages"])], ("end_yt", END_YT), ("end_meta", END_META)]


def build(kind: str, d: Path) -> None:
    tn.LINES, tn.STYLE = lines_for(kind), STYLE
    tn.speak(d)
    for end, name in (("meta", "meta.mp4"), ("yt", "youtube.mp4")):
        cues = tn.assemble(d, end)
        film = Film(kind, cues)
        silent, mix = d / f"silent_{end}.mp4", d / f"mix_{end}.wav"
        lf.encode(film, 0, round(film.total * tn.FPS), silent)
        bells = {"total": film.total, "remedy": [0, 0, cues["starts"][1]], "close": [0, cues["starts"][-1]]}
        mf.soundtrack(d / f"voice_{end}.wav", bells, mix, d)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-c:a", "aac", "-b:a", "128k", "-ar", str(SR), "-shortest", "-movflags", "+faststart", str(d / name)], check=True)
        print(name, film.total, "s")
    cover(kind, film, d / "thumb.jpg")


def write() -> None:
    heads = {
        "ekadashi": ("2027 ఏకాదశి తేదీలు 🙏 25 ఏకాదశుల పూర్తి జాబితా", "ఉపవాసం ఏ రోజు? ఏకాదశి 2027 క్యాలెండర్ 🪔", "ఏకాదశి 2027 ✨ Save చేసుకోండి", "Ekadashi 2027 dates list telugu"),
        "pournami": ("2027 పౌర్ణమి తేదీలు 🌕 పూర్తి జాబితా", "సత్యనారాయణ వ్రతం ఎప్పుడు? పౌర్ణమి 2027 🌕", "పౌర్ణమి 2027 🌕 12 తేదీలు ఒకే చోట", "Pournami 2027 dates telugu"),
        "amavasya": ("2027 అమావాస్య తేదీలు 🌑 13 అమావాస్యలు", "పితృ తర్పణం రోజులు: అమావాస్య 2027 🪔", "అమావాస్య 2027 🌑 Save చేసుకోండి", "Amavasya 2027 dates telugu"),
        "grahanalu": ("2027 గ్రహణాలు 🌞🌚 భారత్‌లో కనిపించేవి", "ఆగస్టు 2న సూర్యగ్రహణం! 2027 గ్రహణాల లిస్ట్", "గ్రహణాలు 2027 ✨ ఏది మనకు కనిపిస్తుంది?", "grahanam 2027 dates india telugu surya grahan"),
    }
    out = Path(__file__).parent / "y2027"
    for kind, (yt, fb, ig, search) in heads.items():
        k = KINDS[kind]
        table = []
        for head, r, _ in k["pages"]:
            table += [head, *[f"{a} : {b}" for a, b in r], ""]
        source = ("సమయాలు ఖగోళ గణన ఆధారంగా సుమారు." if kind == "grahanalu"
                  else "తేదీలు దృక్ పంచాంగం (ఢిల్లీ) ప్రకారం. స్థానిక పంచాంగంతో సరిచూసుకోండి.")
        spec = {"title": yt, "needle": yt[:14],
                "description": [f"{k['title']}: {k['sub']} 🙏", "", *table, k["note"], source, "", search, "", END_YT + " 🔔"],
                "hashtags": ["#Shorts", "#2027", "#Panchangam", "#DharmaSandehalu", "#MahanaviSpirituals"],
                "tags": [search, k["title"], "2027 telugu calendar", "panchangam 2027", "mahanavi spirituals"],
                "facebook_title": fb, "facebook_description": [f"ఇంట్లో అందరికీ పనికొచ్చే {k['title']} జాబితా 🪔", "", *table, k["note"], source],
                "instagram_title": ig, "instagram_description": [f"{k['count']}, ఒక్క వీడియోలో ✨", "", *table, k["note"], source],
                "meta_tags": [f"#{k['title'].split()[0]}2027", "#పంచాంగం", "#ధర్మసందేహాలు", "#TeluguDevotional", "#MahanaviSpirituals"],
                "comment": "ఓం నమో నారాయణాయ 🙏" if kind != "grahanalu" else "ఓం నమః శివాయ 🙏", "ai_voice": True, "cover": True}
        (out / f"dates_{kind}_post.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("write", "build", "stills"))
    ap.add_argument("--kind", choices=list(KINDS))
    ap.add_argument("--dir", type=Path)
    a = ap.parse_args()
    if a.what == "write":
        return write()
    a.dir.mkdir(parents=True, exist_ok=True)
    if a.what == "stills":
        keys = [k for k, _ in lines_for(a.kind)[:-1]]
        film = Film(a.kind, {"total": 40.0, "keys": keys, "starts": [0.2 + 5 * i for i in range(len(keys))]})
        for t in (8, 13):
            Image.fromarray(film.draw(t).img).save(a.dir / f"s{t}.jpg")
        cover(a.kind, film, a.dir / "thumb.jpg")
        return
    build(a.kind, a.dir)


if __name__ == "__main__":
    main()
