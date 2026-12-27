"""Part 2 of "ఈ రెండు రాశులు కలిస్తే" (owner, 27 Dec 2026, after Part 1 passed 1.1K views on Instagram): six more pairs,
all twelve signs once, none repeated from Part 1, each three and eleven signs apart. Says up front that it is the follow-up.

    python3 -m channels.stories.toon.pair2_film story                    # writes rashi_pairs_2.json for the voice
    python3 -m channels.stories.toon.pair2_film stills|render --dir DIR  # DIR holds voice_raw.wav
"""
import argparse
import json
import subprocess
from pathlib import Path

import cv2

from channels.stories import narration
from channels.stories.toon import pair_film as pf
from channels.stories.toon import scenic_film as sf
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.film import FPS, encode
from mahanavi.video.rashi_2027_table import font

STORY = Path("channels/stories/rashi_pairs_2.json")
PAIRS = (  # first sign, second sign (0 = Mesha), strengths, promise, spoken line
    (0, 10, "ధైర్యం\n+ కొత్త ఆలోచన", "కలిస్తే సాహసమే", "మేషం, కుంభం. ధైర్యం, కొత్త ఆలోచన కలిసే జంట. వీళ్లు కలిస్తే ప్రతి రోజూ ఒక సాహసమే!"),
    (1, 11, "స్థిరత్వం\n+ సున్నితత్వం", "ప్రశాంతమైన బంధం", "వృషభం, మీనం. స్థిరత్వం, సున్నితత్వం కలిసే జంట. వీళ్ల బంధం ఎంతో ప్రశాంతం!"),
    (2, 4, "చమత్కారం\n+ ఆత్మవిశ్వాసం", "నవ్వులే నవ్వులు", "మిథునం, సింహం. చమత్కారం, ఆత్మవిశ్వాసం కలిసే జంట. వీళ్ల ఇంట్లో నవ్వులే నవ్వులు!"),
    (3, 5, "మమకారం\n+ క్రమశిక్షణ", "చక్కని సంసారం", "కర్కాటకం, కన్య. మమకారం, క్రమశిక్షణ కలిసే జంట. సంసారాన్ని చక్కగా తీర్చిదిద్దుతారు!"),
    (6, 8, "స్నేహం\n+ ఉత్సాహం", "సరదా ప్రయాణం", "తుల, ధనుస్సు. స్నేహం, ఉత్సాహం కలిసే జంట. వీళ్ల జీవితం ఒక సరదా ప్రయాణం!"),
    (7, 9, "లోతైన ప్రేమ\n+ పట్టుదల", "మాట మీద నిలబడతారు", "వృశ్చికం, మకరం. లోతైన ప్రేమ, పట్టుదల కలిసే జంట. ఇచ్చిన మాట మీద నిలబడతారు!"),
)
STYLE = "a lively, warm young Telugu woman telling something delightful, full of energy and curiosity, clear, natural pace, not rushed"


def scene(key, say, head, big, small):
    return {"key": key, "style": STYLE, "say": say, "show": {"head": head, "big": big, "small": small}}


def scenes():
    out = [scene("hook", "రెండు రాశుల జంటలు, రెండో భాగం వచ్చేసింది! <short pause> మొదటిది మీకు నచ్చింది. మరి ఈసారి మీ జంట ఉందో లేదో చూడండి!",
                 "భాగం 2", "ఇంకో ఆరు\nసరిజోడీలు!", "మీ జంట ఇందులో ఉందా?")]
    for n, (_, _, big, small, say) in enumerate(PAIRS, 1):
        out.append(scene(f"p{n}", say, f"భాగం 2 · జంట {n} / 6", big, small))
    out.append(scene("close", "ఇది రాశుల స్వభావం ప్రకారం మాత్రమే. పెళ్లికి నక్షత్రాలు, జాతకం తప్పక చూడండి. <short pause> ప్రేమ, గౌరవం ఉంటే ప్రతి జంటా మంచి జంటే!",
                     "గుర్తుంచుకోండి", "ప్రేమ, గౌరవం\nఉంటే చాలు", "పెళ్లికి జాతకం చూడాలి"))
    return out


def plate(d, text, y, size, fill, box):
    f = font(size, 800)
    w = f.getlength(text) / 2 + 44
    d.rounded_rectangle([540 - w, y - size, 540 + w, y + size], radius=size, fill=box, outline=(255, 214, 90, 255), width=5)
    d.text((540, y + size * 0.14), text, font=f, fill=fill, anchor="mm")


class Film(pf.PairFilm):
    def __init__(self, voice, rate, starts, ask):
        pf.PAIRS = PAIRS
        cues = {"starts": starts}
        story = []
        for s, at in zip(scenes(), starts, strict=True):
            cues[s["key"]] = [at]
            story.append({"key": s["key"], "show": [s["show"]]})
        super().__init__("pair", voice, rate, cues, story)
        self.ask = vf.layer(lambda d: plate(d, ask, 1425, 50, sf.WHITE, (178, 14, 34, 245)))

    def frame(self, t):
        image = super().frame(t)
        if t >= self.cuts[-2] + 1.0:  # the last scene
            self.ask.over(image, min(1.0, (t - self.cuts[-2] - 1.0) / 0.4))
        return image


def cover(film, path):
    """everything inside the middle square, so it reads on every grid"""
    image = pf.space.sky(2.0, 2)
    pf.space.constellation(image, vf.stamp, 2.0, 0, 0, 1.0, (90, 900, 330, 230))
    pf.space.constellation(image, vf.stamp, 2.0, 10, 10, 1.0, (660, 900, 330, 230))
    pf.heart(image, 0.3, 1.0)

    def paint(d):
        plate(d, "భాగం 2", 500, 70, sf.WHITE, (178, 14, 34, 255))
        for text, y, size, fill in (("ఈ రెండు రాశులు", 660, 108, sf.WHITE), ("కలిస్తే?", 805, 120, sf.YELLOW)):
            d.text((540, y), text, font=font(size, 800), fill=fill, anchor="mm", stroke_width=10, stroke_fill=sf.INK)
        plate(d, "మీ జంట ఇందులో ఉందా?", 1345, 62, sf.WHITE, (178, 14, 34, 255))

    vf.layer(paint).over(image, 1.0)
    cv2.imwrite(str(path), image, [cv2.IMWRITE_JPEG_QUALITY, 92])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=("story", "stills", "render"))
    ap.add_argument("--dir", type=Path)
    a = ap.parse_args()
    if a.what == "story":
        STORY.write_text(json.dumps({"title": "rashi pairs 2", "scenes": scenes()}, ensure_ascii=False, indent=1), encoding="utf-8")
        return 0
    x, rate = narration.read(str(a.dir / "voice_raw.wav"))
    spans = narration.scene_spans(x, rate, [s["say"] for s in scenes()])
    voice, starts = narration.assemble(x, rate, spans, gap=0.3, lead=0.15, tail=1.6)
    for name, ask in (("youtube", "సబ్‌స్క్రైబ్ చేయండి"), ("meta", "మరిన్ని కోసం ఫాలో అవ్వండి")):
        film = Film(voice, rate, starts, ask)
        if a.what == "stills":
            times = [1.5, starts[1] + 2, starts[4] + 2, starts[-1] + 4]
            sheet = cv2.hconcat([cv2.resize(film.frame(t), (360, 640)) for t in times])
            cv2.imwrite(str(a.dir / "sheet.jpg"), sheet)
            cover(film, a.dir / "thumb.jpg")
            print(round(film.length, 1), "seconds", [round(s, 1) for s in starts])
            return 0
        silent, wav = a.dir / "silent.mp4", a.dir / "track.wav"
        encode(film, 0, int(film.length * FPS), silent)
        track, out_rate = sf.soundtrack("pair", film)
        vf.write_stereo(wav, track, out_rate)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-af",
                        "loudnorm=I=-15:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
                        "-shortest", str(a.dir / f"{name}.mp4")], check=True)
        silent.unlink()
        wav.unlink()
        print(name, round(film.length, 1), "seconds")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
