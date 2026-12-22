"""3D explainer videos for Reddy Linux: a Three.js scene rendered frame by frame in headless Chromium, English voice (edge-tts), camera that flies to what the voice explains.

Spec: content/tech_3d/<name>.json (format in content/tech_3d/README.md). Each scene has a layout, items (3D objects with labels) and beats.
A beat = one spoken sentence group + the item the camera flies to + a caption. Timing comes from the voice clips, so the picture always follows the voice.

    PYTHONPATH=src python -m mahanavi.video.explainer_3d content/tech_3d/x.json out.mp4 [--fake] [--stills DIR]
--fake uses silent stand-in clips (layout tests and offline previews: the real voice needs the network and is made in GitHub Actions)."""
from __future__ import annotations

import argparse
import base64
import hashlib
import io
import json
import shutil
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from mahanavi.video.tech_voice_short import RATE, speak

ROOT = Path(__file__).resolve().parents[3]
DIR = ROOT / "content/tech_3d"
WEB = ROOT / "web3d"
W, H, FPS = 1280, 720, 24
LAYOUTS = ("line", "ring", "stack", "grid", "bars", "arc")
SHAPES = ("box", "sphere", "globe", "cylinder", "disc", "torus", "cone", "octa", "server", "cloud", "chip", "slab")
CAMS = ("wide", "top", "low", "dolly", "orbit")
WORDS = {"short": (560, 720), "long": (1150, 1450)}      # narration words for 4 to 5 and 8 to 9 minutes
SECONDS = {"short": (240, 300), "long": (480, 540)}
BEAT_GAP, SCENE_GAP, WPS = 0.35, 0.9, 2.55


def load(path: str | Path) -> dict:
    p = Path(path)
    if not p.exists():
        p = DIR / f"{path}.json"
    g = json.loads(p.read_text(encoding="utf-8"))
    problems = check(g)
    if problems:
        raise ValueError(f"{p.name}: " + "; ".join(problems))
    return g


def words(g: dict) -> int:
    return sum(len(b["say"].split()) for s in g["scenes"] for b in s["beats"])


def check(g: dict) -> list[str]:
    bad = []
    if len(g.get("title", "")) > 100 or not g.get("title"):
        bad.append("title missing or over 100")
    if g.get("length") not in WORDS:
        bad.append("length must be short or long")
    for k in ("headline", "sub", "accent", "category", "ask", "tags", "scenes"):
        if k not in g:
            bad.append(f"missing {k}")
    if bad:
        return bad
    lo, hi = WORDS[g["length"]]
    if not lo <= words(g) <= hi:
        bad.append(f"narration has {words(g)} words, a {g['length']} video needs {lo} to {hi}")
    if len(g["headline"]) > 3 or any(len(x) > 22 for x in g["headline"]):
        bad.append("headline: up to 3 lines of 22")
    if sum(1 for s in g["scenes"] if s.get("chapter")) < 4 or not g["scenes"][0].get("chapter"):
        bad.append("need a chapter on the first scene and at least 4 chapters")
    if not g["scenes"][0].get("headline"):
        bad.append("first scene needs headline: true")
    for i, s in enumerate(g["scenes"], 1):
        if s.get("layout") not in LAYOUTS:
            bad.append(f"scene {i}: layout")
        n = len(s.get("items", []))
        if not 1 <= n <= 8:
            bad.append(f"scene {i}: 1 to 8 items")
        for it in s.get("items", []):
            if len(it.get("label", "")) > 26 or len(it.get("sub", "")) > 34:
                bad.append(f"scene {i}: label up to 26, sub up to 34 characters")
            if it.get("shape", "box") not in SHAPES:
                bad.append(f"scene {i}: shape {it.get('shape')}")
        if not s.get("beats"):
            bad.append(f"scene {i}: no beats")
        for b in s.get("beats", []):
            if not isinstance(b.get("focus", -1), int) or b.get("focus", -1) >= n:
                bad.append(f"scene {i}: focus out of range")
            if b.get("cam") and b["cam"] not in CAMS:
                bad.append(f"scene {i}: cam")
            if len(b.get("caption", "")) > 70:
                bad.append(f"scene {i}: caption over 70")
            if len(b["say"].split()) > 70:
                bad.append(f"scene {i}: a beat over 70 words")
    if "\u2014" in json.dumps(g, ensure_ascii=False):
        bad.append("em dash")
    return bad


def shot_urls(g: dict) -> list[str]:
    return list(dict.fromkeys(it["shot"] for s in g["scenes"] for it in s["items"] if it.get("shot")))


def shot_name(url: str) -> str:
    return hashlib.md5(url.encode()).hexdigest()[:12] + ".png"


def _concat_wavs(parts: list[tuple[float, Path | None]], dst: Path) -> None:
    """(silence_seconds, clip) in order; every clip is mono 16 bit at RATE"""
    with wave.open(str(dst), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        for gap, clip in parts:
            if gap:
                out.writeframes(b"\x00\x00" * int(gap * RATE))
            if clip is not None:
                with wave.open(str(clip)) as w:
                    out.writeframes(w.readframes(w.getnframes()))


def make_voice(g: dict, work: Path, fake: bool) -> tuple[dict, Path]:
    """returns the spec with start/dur on every beat, and the voice track"""
    voice = g.get("voice", "en-US-AndrewNeural")
    parts: list[tuple[float, Path | None]] = []
    t = 0.6
    parts.append((0.6, None))
    spec = json.loads(json.dumps(g))
    marks = []
    from concurrent.futures import ThreadPoolExecutor
    todo = [(si, bi, work / f"v_{si:02d}_{bi:02d}.wav", b["say"]) for si, s in enumerate(spec["scenes"]) for bi, b in enumerate(s["beats"])]
    with ThreadPoolExecutor(max_workers=1 if fake else 4) as ex:
        durs = list(ex.map(lambda x: speak(x[3], voice, x[2], fake), todo))
    clips = {(x[0], x[1]): (x[2], d) for x, d in zip(todo, durs)}
    for si, s in enumerate(spec["scenes"]):
        for bi, b in enumerate(s["beats"]):
            clip, dur = clips[(si, bi)]
            b["start"], b["dur"] = round(t, 3), round(dur + BEAT_GAP, 3)
            parts.append((0, clip))
            parts.append((BEAT_GAP, None))
            t += dur + BEAT_GAP
        if s.get("chapter"):
            marks.append((spec["scenes"][si]["beats"][0]["start"] if si else 0.0, s["chapter"]))
        parts.append((SCENE_GAP, None))
        t += SCENE_GAP
    spec["_total"] = round(t, 2)
    spec["_chapters"] = marks
    track = work / "voice.wav"
    _concat_wavs(parts, track)
    return spec, track


def _shots_data(g: dict, shots_dir: Path) -> dict:
    from PIL import Image
    out = {}
    for url in shot_urls(g):
        f = shots_dir / shot_name(url)
        if not f.exists():
            continue
        im = Image.open(f).convert("RGB")
        im.thumbnail((1280, 1280))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=82)
        out[url] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    return out


def _worker(job: tuple) -> int:
    spec, shots, frames_dir, indices, fmt = job
    from playwright.sync_api import sync_playwright
    done = 0
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--disable-dev-shm-usage"])
        pg = b.new_page(viewport={"width": W, "height": H})
        errors = []
        pg.on("pageerror", lambda e: errors.append(str(e)))
        pg.goto((WEB / "index.html").as_uri())
        pg.evaluate("([s,sh]) => window.setup(s, sh)", [spec, shots])
        if errors:
            raise RuntimeError("page error: " + errors[0])
        for name, t in indices:
            pg.evaluate("t => window.frame(t)", t)
            pg.screenshot(path=str(Path(frames_dir) / name), type="jpeg", quality=88)
            done += 1
        b.close()
    return done


def render_frames(spec: dict, shots: dict, jobs_list: list[tuple[str, float]], frames: Path, workers: int) -> None:
    frames.mkdir(parents=True, exist_ok=True)
    chunks = [jobs_list[i::workers] for i in range(workers)]
    chunks = [c for c in chunks if c]
    if len(chunks) == 1:
        _worker((spec, shots, str(frames), chunks[0], None))
        return
    with ProcessPoolExecutor(max_workers=len(chunks)) as ex:
        list(ex.map(_worker, [(spec, shots, str(frames), c, None) for c in chunks]))


def stills(spec: dict, shots: dict, out: Path) -> None:
    jobs = []
    for si, s in enumerate(spec["scenes"]):
        for bi, b in enumerate(s["beats"][:3]):
            jobs.append((f"s{si + 1:02d}_b{bi + 1}.jpg", b["start"] + min(b["dur"] - 0.3, 3.2)))
    s0 = spec["scenes"][0]["beats"][0]
    jobs.append(("thumbnail.jpg", s0["start"] + 3.5))
    render_frames(spec, shots, jobs, out, 3)


def thumbnail(spec: dict, shots_dir: Path, dst: Path) -> None:
    b = spec["scenes"][0]["beats"][0]
    tmp = Path(tempfile.mkdtemp(prefix="v3dt_"))
    try:
        render_frames(spec, _shots_data(spec, shots_dir), [("thumb.jpg", b["start"] + 3.5)], tmp, 1)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(tmp / "thumb.jpg", dst)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def render(g: dict, out_mp4: Path, shots_dir: Path, fake: bool = False, still_dir: Path | None = None, workers: int = 4) -> dict:
    work = Path(tempfile.mkdtemp(prefix="v3d_"))
    try:
        spec, track = make_voice(g, work, fake)
        shots = _shots_data(g, shots_dir)
        if still_dir:
            stills(spec, shots, still_dir)
            return spec
        n = int(spec["_total"] * FPS)
        frames = work / "frames"
        render_frames(spec, shots, [(f"{i:06d}.jpg", i / FPS) for i in range(n)], frames, workers)
        out_mp4.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", str(frames / "%06d.jpg"), "-i", str(track),
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest",
                        "-movflags", "+faststart", str(out_mp4)], check=True, timeout=3600)
        return spec
    finally:
        shutil.rmtree(work, ignore_errors=True)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("spec")
    ap.add_argument("out", type=Path)
    ap.add_argument("--fake", action="store_true")
    ap.add_argument("--stills", type=Path)
    ap.add_argument("--shots", type=Path, default=Path("data/generated/shots3d"))
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args(argv)
    spec = render(load(a.spec), a.out, a.shots, a.fake, a.stills, a.workers)
    print(f"total {spec['_total']:.0f} s, chapters {spec['_chapters']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
