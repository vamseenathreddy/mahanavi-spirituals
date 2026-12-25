"""The thumbnail and the under-90-seconds Facebook cut of Sri Rama's family line.

The cut is made from the finished follow-ending film: whole scene files are joined as they are, two are trimmed
at a sentence break, and the finished sound is cut at the same frames with short crossfades. Nothing is re-voiced
or sped up (owner: the voice must not go fast).

    python3 -m channels.stories.toon.vamsha_extras thumb --audio voice_yt.wav --cues cues_yt.json --out thumb.jpg
    python3 -m channels.stories.toon.vamsha_extras cut --cues cues.json --work work_meta --out facebook.mp4
"""
from __future__ import annotations

import argparse
import json
import subprocess
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from channels.stories import narration
from channels.stories.toon import vamsha_film as vf
from channels.stories.toon.engine import camera
from channels.stories.toon.film import FPS

LIMIT = 89.5  # Facebook's Reels upload takes 3 to 90 seconds
FADE = 0.1  # half of each sound crossfade, seconds
# scene number, and the seconds it starts and ends at when only part of it is used (None: the whole scene)
KEEP = ((0, None, None), (1, None, None), (2, None, None), (3, None, None), (7, None, None), (12, None, None),
        (13, None, None), (14, None, None), (15, None, None), (18, 137.04, None), (19, None, None))


def thumbnail(film: vf.Film) -> np.ndarray:
    """Rama under the city, blessing, with the name of the video in large letters"""
    u = film.mark("rama", 4) + 1.0
    made = film.shot_rama(film.cut("rama") + u, u, film.span("rama"))
    # further back and aimed higher than in the film, so that he stands clear below the name
    made.eye, made.target = np.asarray(made.eye) + (0.0, 0.1, 0.55), np.asarray(made.target) + (0.0, 0.34, 0.0)
    vp = camera(made.eye, made.target, made.fov)
    image = film.renderer.render([s.arrays() for s in made.soups if s.items], vp, made.eye, made.focus, made.reach, made.look)
    film.shine(image, vp, made)
    shade = np.ones((vf.H, 1), np.float32)
    shade[:760, 0] = np.linspace(0.42, 1.0, 760) ** 1.0
    image = (image.astype(np.float32) * shade[..., None]).astype(np.uint8)

    def paint(d):
        for words, y, size, colour in (("శ్రీరాముని", 424, 184, vf.YELLOW), ("వంశవృక్షం", 628, 184, vf.WHITE)):
            f, _ = vf.fitted(words, size, 960)
            d.text((540, y), words, font=f, fill=colour, anchor="mm", stroke_width=16, stroke_fill=(48, 6, 18, 255))
        d.rounded_rectangle([70, 1338, 914, 1494], radius=78, fill=(150, 16, 36, 255), outline=vf.GOLD_T, width=9)
        f, _ = vf.fitted("బ్రహ్మ నుంచి 40 తరాలు", 90, 780)
        d.text((492, 1414), "బ్రహ్మ నుంచి 40 తరాలు", font=f, fill=vf.WHITE, anchor="mm")

    vf.layer(paint).over(image, 1.0)
    return image


def segments(cues: dict, total: float) -> list[tuple[int, int, int, int]]:
    """(scene number, first frame in the scene's file, last, first frame in the whole film) for each piece"""
    cuts = [0.0] + [s - 0.2 for s in cues["starts"][1: len(vf.ORDER) - 1]] + [total]
    frames = [round(c * FPS) for c in cuts[:-1]] + [int(np.ceil(total * FPS))]
    out = []
    for k, start, end in KEEP:
        first = frames[k] if start is None else round(start * FPS)
        last = frames[k + 1] if end is None else round(end * FPS)
        if not frames[k] <= first < last <= frames[k + 1]:
            raise SystemExit(f"scene {k}: {first}-{last} is outside {frames[k]}-{frames[k + 1]}")
        out.append((k, first - frames[k], last - frames[k], first))
    return out


def piece(work: Path, k: int, first: int, last: int, whole: int) -> Path:
    """the scene's file, or a trimmed copy of it with the same encoder settings"""
    full = work / f"shot{k:02d}.mp4"
    if first == 0 and last == whole:
        return full
    out = work / f"cut{k:02d}.mp4"
    flash = ",fade=t=in:st=0:d=0.16:color=white" if first else ""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(full), "-vf",
                    f"trim=start_frame={first}:end_frame={last},setpts=PTS-STARTPTS{flash}", "-an", "-r", str(FPS),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-maxrate", "9M", "-bufsize", "18M",
                    "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def frame_count(path: Path) -> int:
    got = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", str(path)], check=True, capture_output=True, text=True)
    return int(got.stdout.strip().strip(","))


def joined_sound(path: Path, parts: list[tuple[int, int]]) -> tuple[np.ndarray, int]:
    """the pieces (first frame in the whole film, frames) of the finished sound, crossfaded where something is left out"""
    with wave.open(str(path)) as w:
        rate, channels = w.getframerate(), w.getnchannels()
        data = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, channels).astype(np.float32)
    half = int(FADE * rate)
    total = sum(n for _, n in parts) * rate // FPS
    out = np.zeros((total, channels), np.float32)
    ramp = np.sqrt(np.linspace(0, 1, 2 * half, dtype=np.float32))[:, None]
    done = 0
    for i, (first, n) in enumerate(parts):
        a, length = first * rate // FPS, n * rate // FPS
        # pieces that follow on from each other are joined as they are: crossfading a sound with itself swells it
        lead = half if i and sum(parts[i - 1]) != first else 0
        tail = half if i < len(parts) - 1 and first + n != parts[i + 1][0] else 0
        chunk = data[a - lead: a + length + tail].copy()
        chunk = np.pad(chunk, ((0, lead + length + tail - len(chunk)), (0, 0)))
        if lead:
            chunk[: 2 * half] *= ramp
        if tail:
            chunk[-2 * half:] *= ramp[::-1]
        at = done - lead
        take = min(len(chunk), total - at)
        out[at: at + take] += chunk[:take]
        done += length
    return out, rate


def short_cut(cues: dict, work: Path, out: Path) -> float:
    with wave.open(str(work / "sound.wav")) as w:
        total = cues["total"] if "total" in cues else w.getnframes() / w.getframerate()
    files, parts = [], []
    for k, first, last, start in segments(cues, total):
        files.append(piece(work, k, first, last, frame_count(work / f"shot{k:02d}.mp4")))
        parts.append((start, last - first))
    seconds = sum(n for _, n in parts) / FPS
    if seconds > LIMIT:
        raise SystemExit(f"the cut is {seconds:.1f} s, over the {LIMIT} s limit")
    listing = work / "cut.txt"
    listing.write_text("".join(f"file '{p.name}'\n" for p in files))
    track, rate = joined_sound(work / "sound.wav", parts)
    vf.write_stereo(work / "cut.wav", track / 32768.0, rate)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-i", str(work / "cut.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false", "-ar", "48000",
                    "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", str(out)], check=True)
    return seconds


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("what", choices=("thumb", "cut"))
    ap.add_argument("--audio", type=Path)
    ap.add_argument("--cues", type=Path, required=True)
    ap.add_argument("--work", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args(argv)
    cues = json.loads(args.cues.read_text(encoding="utf-8"))
    if args.what == "cut":
        print(f"{args.out}: {short_cut(cues, args.work, args.out):.1f} s")
        return 0
    voice, rate = narration.read(str(args.audio))
    image = thumbnail(vf.Film(voice, rate, cues))
    Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB)).save(args.out, quality=90)
    print(args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
