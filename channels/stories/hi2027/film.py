"""The Mahanavi 2027 rashi film with Hindi words. Import this before drawing: it swaps the lettering to Devanagari.

    python3 -m channels.stories.hi2027.film stills KEY CLIP.wav OUT_DIR
    python3 -m channels.stories.hi2027.film render KEY DIR        (DIR holds voice.wav and cues.json)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from PIL import Image, ImageFont

from channels.stories import mesha_2027_film as mf
from channels.stories import narration
from channels.stories import rashi_2027_film as rf

HERE = Path(__file__).resolve().parent
FONT = mf.ROOT / "assets" / "fonts" / "NotoSerifDevanagari.ttf"


def font(size: int, weight: int = 900, width: int = 100) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(FONT), size, layout_engine=ImageFont.Layout.RAQM)
    f.set_variation_by_axes([weight, width])
    return f


def weight(part: str) -> int:
    return sum(1 for c in part if c.isalnum() or "\u0900" <= c <= "\u0963")


def phrases(say: str):
    return [(m.start(), m.group()) for m in rf.re.finditer(r"[^,.!?:–।\s][^,.!?:–।]*", narration.words_only(say))]


mf.font = font
mf.MONTHS = "जनवरी फ़रवरी मार्च अप्रैल मई जून जुलाई अगस्त सितंबर अक्टूबर नवंबर दिसंबर".split()
rf.weight, rf.phrases = weight, phrases


class Film(rf.Film):
    def build(self) -> None:
        super().build()
        self.question = [mf.words("भाग्य कब?", 122, mf.GOLD, 790), mf.words("सावधानी कहाँ?", 122, mf.AMBER, 790)]
        self.h_who = mf.words("आपका जन्म नक्षत्र यही है?", 72, mf.CREAM, 860)
        self.more = mf.words("और राशिफल के लिए", 52, mf.CREAM, 790)
        self.press = mf.plain("सब्सक्राइब करें", 52, (255, 255, 255), 500)


def story(key: str) -> dict:
    return json.loads((HERE / f"{key}.json").read_text(encoding="utf-8"))


def timing(key: str, clip: Path, out: Path) -> dict:
    """voice.wav and cues.json from one clip that holds all the scenes, the subscribe line last"""
    scenes = story(key)["scenes"]
    x, rate = narration.read(str(clip))
    says = [s["say"] for s in scenes]
    x, spans = rf.unhurried(x, rate, says, narration.scene_spans(x, rate, says))
    voice, starts = narration.assemble(x, rate, spans, gap=rf.GAP, lead=rf.LEAD, tail=rf.TAIL)
    total = len(voice) / rate
    cues = {"total": round(total, 2), "starts": [round(s, 2) for s in starts[:-1]]}
    ends = [s - rf.GAP for s in starts[1:]] + [total - rf.TAIL]
    for scene, a, b in zip(scenes, starts, ends, strict=False):
        cues[scene["key"]] = [round(a + t, 2) for t in rf.mark_times(voice[int(a * rate): int(b * rate)], rate, scene["say"], scene["marks"])]
    out.mkdir(parents=True, exist_ok=True)
    narration.write(str(out / "voice.wav"), voice, rate)
    (out / "cues.json").write_text(json.dumps(cues, ensure_ascii=False), encoding="utf-8")
    return cues


def cover(key: str, out: Path) -> None:
    """thumbnail: name, picture and question, all inside the middle square"""
    d = story(key)["screen"]
    f = mf.Frame(mf.background())
    f.put(mf.words(story(key)["title"], 150, mf.GOLD, 960), 540, 540)
    mf.Picture(d["hero"], 960, 534, tuple(d["hero_crop"])).put(f, 540, 930, 0.0)
    q = d["question"].split()
    cut = (len(q) + 1) // 2
    for k, line in enumerate((" ".join(q[:cut]), " ".join(q[cut:]))):
        f.put(mf.words(line, 110, mf.CREAM if k == 0 else mf.AMBER, 940), 540, 1290 + 150 * k)
    Image.fromarray(f.img).save(out, quality=92)


def render(key: str, work: Path) -> Path:
    cues = json.loads((work / "cues.json").read_text(encoding="utf-8"))
    out = work / f"{key}.mp4"
    rf.render(Film(story(key), cues, "subscribe"), work / "voice.wav", cues, str(out))
    cover(key, work / f"{key}.jpg")
    return out


if __name__ == "__main__":
    what, key = sys.argv[1], sys.argv[2]
    if what == "stills":
        work = Path(sys.argv[4])
        cues = timing(key, Path(sys.argv[3]), work)
        film = Film(story(key), cues, "subscribe")
        for t in (cues["hook"][1] + 0.8, cues["who"][3] + 0.6, cues["sky"][2] + 0.6, cues["lucky"][-1] + 0.8, cues["careful"][-1] + 1.5,
                  cues["remedy"][2] + 1.2, cues["total"] - 0.3):
            f = film.draw(t)
            Image.fromarray(f.img).resize((360, 640)).save(work / f"t{int(t):02d}.jpg")
            for line in mf.unsafe(f.boxes):
                print("unsafe", round(t, 1), line)
        cover(key, work / f"{key}.jpg")
    else:
        print(render(key, Path(sys.argv[3])))
