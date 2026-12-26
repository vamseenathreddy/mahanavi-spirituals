"""2027 job (ఉద్యోగం) Shorts, one per rashi (owner, 2026-12-26). Writes the 12 story files and draws them with the
voiced rashi film. Nothing here posts.

    python3 -m channels.stories.job_2027 write
    python3 -m channels.stories.job_2027 timing|film ...      (same options as rashi_2027_film)

Months are the same Lahiri gochara judging as the other rashi cards with job weights (Jupiter, Saturn, Sun,
Mercury, Mars, Rahu; extra for the 10th and 11th). General by Moon sign, never a personal horoscope.
"""
import datetime as dt
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

from channels.stories import rashi_2027_film as rf
from mahanavi.content import rashi_monthly as rm

HERE = Path(__file__).resolve().parent
OUT = HERE / "job2027"
SLUGS = "mesha vrishabha mithuna karka simha kanya tula vrischika dhanu makara kumbha meena".split()
M = rf.mf.MONTHS
WEIGHT = {"jup": 3, "sat": 3, "sun": 2, "merc": 2, "mars": 1, "rahu": 1}
GOOD = {"jup": {2, 5, 7, 9, 11}, "sat": {3, 6, 11}, "sun": {3, 6, 10, 11}, "merc": {2, 4, 6, 8, 10, 11}, "mars": {3, 6, 11}, "rahu": {3, 6, 10, 11}}
BONUS = {"jup": {2, 10, 11}, "sun": {10, 11}, "merc": {10}, "sat": {11}}
ORD = {1: "ఒకటో", 2: "రెండో", 3: "మూడో", 4: "నాలుగో", 5: "ఐదో", 6: "ఆరో", 7: "ఏడో", 8: "ఎనిమిదో", 9: "తొమ్మిదో", 10: "పదో", 11: "పదకొండో", 12: "పన్నెండో"}


def months(r: int) -> tuple[list[int], list[int]]:
    """(four best months, three months for patience) of rashi r for work"""
    score = []
    for m in range(1, 13):
        total = 0.0
        for d in range(1, 29):
            s = rm._signs(dt.date(2027, m, d))
            for k, w in WEIGHT.items():
                h = (s[k] - r) % 12 + 1
                total += w * (1 if h in GOOD[k] else -1) + (1 if h in BONUS.get(k, ()) else 0)
        score.append(total / 28)
    order = sorted(range(12), key=lambda i: (-score[i], i))
    return sorted(i + 1 for i in order[:4]), sorted(i + 1 for i in order[-3:])


def span(ms: list[int]) -> str:
    """[1, 7, 8, 9] -> జనవరి · జూలై–సెప్టెంబర్"""
    runs: list[list[int]] = []
    for m in ms:
        if runs and m == runs[-1][-1] + 1:
            runs[-1].append(m)
        else:
            runs.append([m])
    return " · ".join(M[r[0] - 1] if len(r) == 1 else f"{M[r[0] - 1]}–{M[r[-1] - 1]}" for r in runs)


# what each rashi hears: the two big words, the meaning of the year's sky, four good things, three cautions
PLAN = [
    ("కష్టానికి", "ఫలితం!", "కొత్త బాధ్యతలు ధైర్యంగా తీసుకుంటే పేరు వస్తుంది.",
     ["work", "కొత్త ఉద్యోగం"], ["news", "ఇంటర్వ్యూ విజయం"], ["book", "కొత్త నైపుణ్యం"], ["money", "అదనపు ఆదాయం"],
     ["work", "ఉద్యోగ మార్పు", "కొత్తది ఖాయమయ్యాకే", "కొత్త ఉద్యోగం ఖాయమయ్యాకే పాతది వదలండి"],
     ["speech", "పై అధికారులు", "వాదనలు వద్దు", "పై అధికారులతో వాదనలు వద్దు"],
     ["health", "విశ్రాంతి", "అలసట పెంచుకోకండి", "పని ఒత్తిడిలో విశ్రాంతి మరవకండి"]),
    ("తొలి సగం", "బంగారం!", "ఏడాది మొదట్లోనే మీ పనులు ముందుకు కదులుతాయి.",
     ["money", "జీతం పెరుగుదల"], ["work", "కొత్త అవకాశం"], ["news", "శుభవార్త"], ["book", "కోర్సు పూర్తి"],
     ["loan", "ఖర్చులు", "అప్పులు చేయకండి", "జీతం నమ్ముకుని కొత్త అప్పులు చేయకండి"],
     ["work", "రాజీనామా", "తొందర వద్దు", "తొందరపడి రాజీనామా చేయకండి"],
     ["health", "నిద్ర", "సమయానికి పడుకోండి", "నిద్ర తగ్గకుండా చూసుకోండి"]),
    ("లాభాల", "కాలం!", "లాభ స్థానంలో శని ఉద్యోగులకు మంచి మార్పు.",
     ["money", "జీతం పెరుగుదల"], ["work", "ప్రమోషన్"], ["news", "మంచి ఆఫర్"], ["book", "పరీక్షలో విజయం"],
     ["work", "పాత పనులు", "పెండింగ్ ఉంచకండి", "పాత పనులు పెండింగ్ ఉంచకండి"],
     ["speech", "సహోద్యోగులు", "రహస్యాలు చెప్పకండి", "సహోద్యోగులకు మీ ప్రణాళికలు ముందే చెప్పకండి"],
     ["health", "ఆరోగ్యం", "భోజనం సమయానికి", "సమయానికి భోజనం చేయండి"]),
    ("రెండో సగం", "మీదే!", "కర్మ స్థానంలో శని పని భారం పెంచినా, నిలబడితే గుర్తింపు ఇస్తాడు.",
     ["work", "స్థిరమైన పని"], ["money", "ఆదాయం"], ["news", "మంచి పేరు"], ["book", "కొత్త నైపుణ్యం"],
     ["work", "పని భారం", "ప్లాన్ ప్రకారం చేయండి", "పని పెరిగినా ప్లాన్ ప్రకారం చేయండి"],
     ["speech", "మాట", "సహనంగా ఉండండి", "ఆఫీసులో సహనంగా మాట్లాడండి"],
     ["health", "ఒత్తిడి", "రోజూ నడవండి", "ఒత్తిడి తగ్గడానికి రోజూ నడవండి"]),
    ("ఓర్పుతో", "విజయం!", "అష్టమ శని వెళ్ళిపోతాడు. పెద్ద భారం తగ్గుతుంది.",
     ["work", "కొత్త అవకాశం"], ["news", "పిలుపులు"], ["money", "ఆదాయం"], ["book", "పరీక్షల ఫలితం"],
     ["work", "మార్పు", "ఆలోచించి చేయండి", "ఉద్యోగ మార్పు బాగా ఆలోచించి చేయండి"],
     ["speech", "అహం", "పక్కన పెట్టండి", "అహం పక్కన పెట్టి అందరితో కలిసి పనిచేయండి"],
     ["money", "పొదుపు", "కొంత దాచండి", "ప్రతి నెలా కొంత దాచండి"]),
    ("ప్రయత్నమే", "బలం!", "అష్టమ శని సమయం. కొత్త సాహసాల కన్నా నిలకడ మేలు.",
     ["work", "పనిలో పురోగతి"], ["news", "ఇంటర్వ్యూ పిలుపు"], ["book", "కోర్సులు"], ["money", "పాత బకాయిలు"],
     ["work", "రాజీనామా", "ఇప్పుడు వద్దు", "చేతిలో కొత్తది లేకుండా రాజీనామా వద్దు"],
     ["loan", "సంతకాలు", "చదివి పెట్టండి", "పత్రాలు చదివాకే సంతకం పెట్టండి"],
     ["health", "ఆరోగ్యం", "పరీక్షలు చేయించుకోండి", "అలసట అనిపిస్తే ఆరోగ్య పరీక్ష చేయించుకోండి"]),
    ("గురుబలంతో", "ముందుకు!", "గురువు లాభ స్థానంలోకి రావడం ప్రమోషన్లకు మంచి సూచన.",
     ["work", "ప్రమోషన్"], ["money", "జీతం పెరుగుదల"], ["news", "మంచి ఆఫర్"], ["book", "విదేశీ ప్రయత్నం"],
     ["speech", "హామీలు", "ఆలోచించి ఇవ్వండి", "చేయలేని హామీలు ఇవ్వకండి"],
     ["work", "భాగస్వామ్యం", "జాగ్రత్తగా ఉండండి", "కొత్త భాగస్వామ్యంలో జాగ్రత్తగా ఉండండి"],
     ["health", "విశ్రాంతి", "వారానికి ఒక రోజు", "వారంలో ఒక రోజు విశ్రాంతి తీసుకోండి"]),
    ("పోటీలో", "మీరే!", "పోటీలు, ఇంటర్వ్యూలలో శని మీకు బలం ఇస్తాడు.",
     ["work", "కొత్త ఉద్యోగం"], ["book", "పోటీ పరీక్షలు"], ["work", "ప్రమోషన్"], ["money", "ఆదాయం"],
     ["speech", "కోపం", "అదుపులో ఉంచండి", "ఆఫీసులో కోపం అదుపులో ఉంచండి"],
     ["work", "బాధ్యత", "తప్పించుకోకండి", "ఇచ్చిన బాధ్యత తప్పించుకోకండి"],
     ["loan", "అప్పులు", "హామీ ఉండకండి", "ఎవరి అప్పుకూ హామీ ఉండకండి"]),
    ("భాగ్యం", "తోడు!", "భాగ్య స్థానంలో గురువు ఆగిన పనులు కదిలిస్తాడు.",
     ["work", "కొత్త ఉద్యోగం"], ["news", "శుభవార్త"], ["book", "ఉన్నత చదువు"], ["money", "ఆదాయం"],
     ["work", "గడువులు", "ముందే పూర్తి చేయండి", "గడువుకు ముందే పని పూర్తి చేయండి"],
     ["speech", "విమర్శలు", "పట్టించుకోకండి", "చిన్న విమర్శలకు బాధపడకండి"],
     ["money", "పెట్టుబడి", "తొందర వద్దు", "తెలియని చోట డబ్బు పెట్టకండి"]),
    ("నిలకడే", "గెలుపు!", "అర్ధాష్టమ శని మొదలవుతుంది. ఇంటినీ పనినీ సమతుల్యం చేసుకోండి.",
     ["work", "ప్రమోషన్"], ["money", "జీతం పెరుగుదల"], ["news", "మంచి పేరు"], ["home", "అనుకూల బదిలీ"],
     ["home", "ఇల్లు, పని", "సమయం పంచండి", "ఇంటికీ పనికీ సమయం పంచండి"],
     ["work", "ఉద్యోగ మార్పు", "తొందర వద్దు", "తొందరపడి ఉద్యోగం మారకండి"],
     ["health", "ఆరోగ్యం", "శ్రద్ధ పెట్టండి", "ఆరోగ్యం మీద శ్రద్ధ పెట్టండి"]),
    ("ధైర్యంగా", "అడుగు!", "ఏలినాటి శని పూర్తవుతుంది. శని మూడో ఇంట్లోకి రావడం గొప్ప ఊరట.",
     ["work", "కొత్త ఉద్యోగం"], ["news", "ఇంటర్వ్యూ విజయం"], ["money", "ఆదాయం"], ["book", "కొత్త నైపుణ్యం"],
     ["work", "ప్రయత్నం", "ఆపకండి", "ప్రయత్నం మధ్యలో ఆపకండి"],
     ["speech", "మాట", "స్పష్టంగా చెప్పండి", "మీ పని గురించి స్పష్టంగా చెప్పండి"],
     ["money", "ఖర్చులు", "లెక్క రాయండి", "ఖర్చులకు లెక్క రాయండి"]),
    ("క్రమశిక్షణే", "రక్ష!", "ఏలినాటి శని చివరి దశ. క్రమశిక్షణ ఉంటే పని నిలుస్తుంది.",
     ["work", "పనిలో స్థిరత్వం"], ["news", "కొత్త పిలుపు"], ["money", "ఆదాయం"], ["book", "శిక్షణ"],
     ["work", "సమయపాలన", "ఆలస్యం వద్దు", "ఆఫీసుకు సమయానికి వెళ్ళండి"],
     ["speech", "వాదనలు", "దూరంగా ఉండండి", "ఆఫీసు రాజకీయాలకు దూరంగా ఉండండి"],
     ["loan", "అప్పులు", "కొత్తవి వద్దు", "కొత్త అప్పులు చేయకండి"]),
]
GURU_GOOD = {2, 5, 7, 9, 11}


def shani_line(h: int) -> str:
    return {12: "ఏలినాటి శని మొదలు", 1: "ఏలినాటి శని నడుస్తోంది", 2: "ఏలినాటి శని చివరి దశ", 8: "అష్టమ శని", 4: "అర్ధాష్టమ శని",
            10: "కర్మ స్థానంలో శని", 3: "తొందరపాటు వద్దు", 6: "తొందరపాటు వద్దు", 11: "తొందరపాటు వద్దు"}.get(h, "నిలకడే ముఖ్యం")


def story(r: int) -> dict:
    src = json.loads((HERE / f"{SLUGS[r]}_2027.json").read_text(encoding="utf-8"))
    old = {s["key"]: s for s in src["scenes"]}
    scr = src.get("screen") or {
        "hero": "graha_mangala", "hero_crop": [0, 0, 549, 288], "stars": [["అశ్విని", "4 పాదాలు"], ["భరణి", "4 పాదాలు"], ["కృత్తిక", "1వ పాదం"]],
        "yours": "మీది మేష రాశి!", "remedy_picture": "deities/hanuman_1.jpg", "remedy_crop": [0, 0, 1254, 1040],
        "remedy_lines": ["మంగళవారం: హనుమాన్ చాలీసా", "శనివారం: నువ్వుల నూనె దీపం"], "mantra": ["ఓం", "హనుమతే నమః"]}
    name = src["title"].replace(" 2027", "")
    big1, big2, meaning, *rest = PLAN[r]
    cards, rows = rest[:4], rest[4:]
    good, care = months(r)
    hs, hg = (0 - r) % 12 + 1, (4 - r) % 12 + 1          # Shani into Mesha, Guru back in Simha
    balam = "గురుబలం!" if hg in GURU_GOOD else "శని బలం!" if hs in (3, 6, 11) else "ఓర్పే బలం!"
    guru_house = ORD[hg] + " ఇంట్లో" if hg != 1 else "మీ రాశిలో"
    shani_house = ORD[hs] + " ఇంట్లోకి" if hs != 1 else "మీ రాశిలోకి"
    sub = shani_line(hs)
    who_marks = old["who"].get("marks") or ["అశ్విని", "భరణి", "కృత్తిక", "మేష"]
    remedy_marks = old["remedy"].get("marks") or ["మంగళవారం", "శనివారం", "ఓం"]
    scenes = [
        {"key": "hook", "say": f"{name} వారూ! రెండు వేల ఇరవై ఏడులో మీ ఉద్యోగం ఎలా ఉంటుంది?", "marks": ["రెండు", "ఉద్యోగం"]},
        {"key": "who", "say": old["who"]["say"], "marks": who_marks},
        {"key": "sky", "say": f"జూన్ మూడున శని {shani_house} వస్తాడు. జూన్ చివర్లో గురువు {guru_house} ఉంటాడు. {meaning}",
         "marks": ["శని", "గురువు", meaning.split()[0]]},
        {"key": "lucky", "say": f"<breath> {', '.join(M[m - 1] for m in good)} నెలలు ఉద్యోగానికి బాగా కలిసొస్తాయి. "
         + ", ".join(c[1] for c in cards) + ".", "marks": [M[m - 1] for m in good] + [c[1] for c in cards]},
        {"key": "careful", "say": f"ఇక జాగ్రత్త. {sub}. " + " ".join(x[3] + "." for x in rows)
         + f" {', '.join(M[m - 1] for m in care)} నెలల్లో ఓపిక పట్టండి.",
         "marks": [sub.split()[0]] + [x[3].split()[0] for x in rows] + [M[care[0] - 1]]},
        {"key": "remedy", "say": old["remedy"]["say"], "marks": remedy_marks},
        {"key": "close", "say": "ప్రయత్నం ఆపకండి. శుభం!", "marks": ["ప్రయత్నం", "శుభం"]},
        {"key": "subscribe", "say": "మరిన్ని రాశి ఫలితాల కోసం సబ్‌స్క్రైబ్ చేయండి.", "marks": ["మరిన్ని"]},
    ]
    for s in scenes:
        s["style"] = "warm, confident, energetic Telugu woman speaking to one person with a smile, clear and unhurried"
    scr.update({
        "good": [big1, big2], "sky_head": "ఉద్యోగంపై గ్రహాలు",
        "planets": [["graha_shani", f"జూన్ 3 · శని {shani_house}" if hs != 1 else "జూన్ 3 · శని మీ రాశిలోకి"],
                    ["graha_guru", f"జూన్ 26 నుంచి · గురువు {guru_house}"]],
        "balam": balam, "lucky_head": "ఉద్యోగానికి మంచివి", "lucky_range": span(good), "lucky_months": good, "lucky_peek": "graha_guru",
        "cards": cards, "care_head": "జాగ్రత్త!", "care_sub": sub, "rows": [x[:3] for x in rows],
        "patience": f"{span(care)}: ఓపిక", "care_months": care, "remedy_head": "ఇలా చేయండి", "blessing": "శుభం!", "brave": "ప్రయత్నం ఆపకండి"})
    return {"title": f"{name} ఉద్యోగం 2027", "note": "Owner approves before anything posts.", "scenes": scenes, "screen": scr}


class Film(rf.Film):
    """opens on the cover itself: big words from the very first frame, so every app's thumbnail shows them"""

    def header(self, f, t: float) -> None:
        if t >= self.edges[1] - 0.1:
            super().header(f, t)

    def hook(self, f, t: float, out: float) -> None:
        mf = rf.mf
        f.put(self.cover_name, 540, 405, 1.0, out)
        self.hero.put(f, 540, 782, t / self.edges[1], out)
        beat = 1 + 0.02 * mf.bump(t, self.cue["hook"][1], 0.7)
        for line, y in zip(self.cover_big, (1160, 1308), strict=True):
            f.put(line, 540, y, beat, out)
        f.put(self.cover_year, 540, 1425, beat, out)

    def build(self) -> None:
        super().build()
        _cover_words(self)
        self.question = [rf.mf.words("కొత్త ఉద్యోగమా?", 122, rf.mf.GOLD, 790), rf.mf.words("ప్రమోషన్ ఎప్పుడు?", 122, rf.mf.AMBER, 790)]


def _cover_words(self) -> None:
    mf = rf.mf
    self.cover_name = mf.words(self.name.replace(" ఉద్యోగం 2027", ""), 150, mf.CREAM, 860)
    self.cover_big = [mf.words("ఉద్యోగంలో", 180, mf.GOLD, 770), mf.words("ఎలా ఉంటుంది?", 170, mf.GOLD, 770)]
    self.cover_year = mf.words("2027", 112, mf.AMBER, 400)


def both(slug: str, audio: Path, out: Path) -> None:
    """youtube.mp4 (asks to subscribe), meta.mp4 (asks to follow) and thumb.jpg; the frames up to the closing
    scene are the same in both, so they are drawn once"""
    mf = rf.mf
    d = json.loads((OUT / f"{slug}.json").read_text(encoding="utf-8"))
    cuts = {n: json.loads((audio / f"cues{x}.json").read_text(encoding="utf-8")) for n, x in (("youtube", "_yt"), ("meta", ""))}
    films = {"youtube": Film(d, cuts["youtube"], "subscribe"), "meta": Film(d, cuts["meta"], "follow")}
    split = int((films["meta"].edges[6] - 0.5) * mf.FPS)
    out.mkdir(parents=True, exist_ok=True)

    def encode(film, first, last, path):
        enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{mf.W}x{mf.H}", "-r", str(mf.FPS), "-i", "-",
                                "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", str(path)],
                               stdin=subprocess.PIPE)
        hidden = set()
        for i in range(first, last):
            f = film.draw(i / mf.FPS)
            hidden.update(mf.unsafe(f.boxes))
            enc.stdin.write(f.img.data)
        enc.stdin.close()
        if enc.wait():
            raise SystemExit("ffmpeg failed")
        if hidden:
            print("outside the safe area:", list(hidden)[:4])

    Image.fromarray(films["youtube"].draw(0.0).img).save(out / "thumb.jpg", quality=92)
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        encode(films["youtube"], 0, split, work / "head.mp4")
        for name, x in (("youtube", "_yt"), ("meta", "")):
            film = films[name]
            encode(film, split, round(film.total * mf.FPS), work / f"tail_{name}.mp4")
            (work / "list.txt").write_text(f"file 'head.mp4'\nfile 'tail_{name}.mp4'\n")
            mf.soundtrack(audio / f"voice{x}.wav", cuts[name], work / f"{name}.wav", work)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(work / "list.txt"), "-i", str(work / f"{name}.wav"),
                            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", str(rf.SR), "-shortest",
                            "-movflags", "+faststart", str(out / f"{name}.mp4")], check=True)
    print(f"{slug}: {films['youtube'].total:.1f} s / {films['meta'].total:.1f} s")


def main() -> int:
    if sys.argv[1:2] == ["both"]:
        both(sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4]))
        return 0
    if sys.argv[1:] == ["write"]:
        OUT.mkdir(exist_ok=True)
        for r, slug in enumerate(SLUGS):
            d = story(r)
            for s in d["scenes"]:
                at = [s["say"].index(k) for k in s["marks"]]
                assert at == sorted(at), (slug, s["key"], at)
            (OUT / f"{slug}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
            sc = d["screen"]
            print(slug, sc["lucky_range"], "|", sc["patience"], "|", sc["balam"], sc["care_sub"], "| chars", sum(len(s["say"]) for s in d["scenes"][:-1]))
        return 0
    rf.Film = Film
    return rf.main(sys.argv[1:])


if __name__ == "__main__":
    raise SystemExit(main())
