"""One spoken test clip from Google's Gemini text-to-speech, so the owner can judge a voice (2026-12-23).

    MAHANAVI_GEMINI_API_KEY=... python3 scripts/ci/voice_sample.py --voice Aoede
    MAHANAVI_GEMINI_API_KEY=... python3 scripts/ci/voice_sample.py --voice Sulafat,Aoede \
        --story channels/stories/ganesha_fruit.json
    MAHANAVI_GEMINI_API_KEY=... python3 scripts/ci/voice_sample.py --voice cast --story channels/stories/squirrel_rama.json

Uses a free-tier key from Google AI Studio (no billing). The key travels in a header and is never
printed, because this repository's logs are public. Nothing is posted anywhere.
"""

from __future__ import annotations

import argparse
import base64
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash-tts"
LINE = "ఒక రోజు శివుడు, పార్వతీదేవి కైలాసంలో కూర్చుని ఉన్నారు. అప్పుడు పార్వతి ఒక ప్రశ్న అడిగింది."


def request_body(parts: list[tuple[str, str]], voice: str, model: str = MODEL) -> dict:
    """parts are (words, speaking style); each becomes its own turn with its own feeling"""
    content = []
    for text, style in parts:
        part: dict = {"type": "text", "text": text}
        if style:
            part["annotations"] = [{"type": "speech_metadata", "style": style}]
        content.append(part)
    return {
        "model": model,
        "input": [{"type": "user_input", "content": content}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }


def joined(scenes: list[dict], marks: bool = True) -> list[tuple[str, str]]:
    """scenes as parts, with a long pause between them so they can be told apart in the clip"""
    return [(scene["say"] + (" <long pause>" if marks and i < len(scenes) - 1 else ""), scene.get("style", ""))
            for i, scene in enumerate(scenes)]


def story_parts(path: str) -> list[tuple[str, str]]:
    return joined(json.loads(Path(path).read_text(encoding="utf-8"))["scenes"])


def cast_parts(path: str) -> dict[str, list[tuple[str, str]]]:
    """for a story whose scenes name their own voice: each voice's scenes, in story order. Scenes with a
    "take" are read in one request per take, so a long story is split reliably; its clip is <voice>_<take>"""
    story = json.loads(Path(path).read_text(encoding="utf-8"))
    scenes = story["scenes"]
    keys = dict.fromkeys((s["voice"], s.get("take", "")) for s in scenes)
    return {f"{voice}_{take}" if take else voice: joined([s for s in scenes if (s["voice"], s.get("take", "")) == (voice, take)],
                                                           story.get("marks", True))
            for voice, take in keys}


def audio_bytes(reply) -> bytes | None:
    """the first audio block anywhere in the reply"""
    if isinstance(reply, dict):
        if reply.get("type") == "audio" and reply.get("data"):
            return base64.b64decode(reply["data"])
        reply = list(reply.values())
    if isinstance(reply, list):
        for item in reply:
            found = audio_bytes(item)
            if found:
                return found
    return None


def as_wav(data: bytes) -> bytes:
    """the reply is normally a whole WAV file; bare 24 kHz 16-bit mono samples get a header"""
    if data[:4] == b"RIFF":
        return data
    buf = io.BytesIO()
    with wave.open(buf, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(24000)
        out.writeframes(data)
    return buf.getvalue()


def speak(key: str, parts: list[tuple[str, str]], voice: str, model: str = MODEL, wait: int = 45) -> bytes:
    body = json.dumps(request_body(parts, voice, model)).encode("utf-8")
    request = urllib.request.Request(URL, data=body,
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                reply = json.load(response)
            break
        except urllib.error.HTTPError as err:
            try:
                message = json.load(err)["error"]["message"]
            except (ValueError, KeyError, TypeError):
                message = err.reason
            if err.code not in (429, 500, 503) or attempt == 2:
                raise RuntimeError(f"Google refused the request: HTTP {err.code}: {message}") from None
            time.sleep(wait)
    data = audio_bytes(reply)
    if not data:
        raise RuntimeError(f"No audio in the reply (fields: {sorted(reply)}).")
    return as_wav(data)


def live(key: str, path: str, model: str, out: Path) -> int:
    """a story's takes on a Live model (no daily limit): each line is read alone and checked against the script"""
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from channels.stories import live_voice

    scenes = json.loads(Path(path).read_text(encoding="utf-8"))["scenes"]
    for voice, take in dict.fromkeys((s["voice"], s["take"]) for s in scenes):
        samples, rate, _ = live_voice.take(key, [s for s in scenes if (s["voice"], s["take"]) == (voice, take)], model)
        target = out / f"{voice.lower()}_{take}.wav"
        with wave.open(str(target), "wb") as clip:
            clip.setnchannels(1)
            clip.setsampwidth(2)
            clip.setframerate(rate)
            clip.writeframes((samples.clip(-1, 1) * 32767).astype("<i2").tobytes())
        print(f"{target}: {len(samples) / rate:.1f} seconds")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", default="Aoede", help="one name, or several separated by commas")
    parser.add_argument("--style", default="", help="optional speaking style for --text, in English")
    parser.add_argument("--text", default="", help="empty uses the story line")
    parser.add_argument("--story", default="", help="a channels/stories/*.json file, instead of --text")
    parser.add_argument("--model", default="", help="empty uses gemini-3.8-flash-tts; each model has its own free daily quota")
    parser.add_argument("--out", default="out/voice_sample")
    args = parser.parse_args(argv)

    key = os.environ.get("MAHANAVI_GEMINI_API_KEY", "").strip()
    if not key:
        print("::warning::MAHANAVI_GEMINI_API_KEY is not set, so no clip was made.")
        return 0

    if args.story and args.voice.split(":")[0] == "cast":  # one clip per character voice; "cast:Puck" for one of them
        wanted = [v.strip() for v in args.voice.partition(":")[2].split(",") if v.strip()]
        jobs = [(name, parts) for name, parts in cast_parts(args.story).items()
                if not wanted or name in wanted or name.split("_")[0] in wanted]
    else:
        parts = story_parts(args.story) if args.story else [(args.text or LINE, args.style)]
        jobs = [(v.strip(), parts) for v in args.voice.split(",") if v.strip()] or [("Aoede", parts)]
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if "live" in args.model or "native-audio" in args.model:
        return live(key, args.story, args.model, out)
    made = 0
    for n, (label, parts) in enumerate(jobs):
        if n and len(jobs) > 2:
            time.sleep(21)  # the free tier allows only a few requests a minute
        try:
            clip = speak(key, parts, label.split("_")[0], args.model or MODEL)
        except RuntimeError as err:
            print(f"::warning::{label}: {err}")
            continue
        name = re.sub(r"[^A-Za-z0-9_-]", "", label).lower() or "voice"
        target = out / f"{name}.wav"
        target.write_bytes(clip)
        with wave.open(str(target)) as check:
            seconds = check.getnframes() / check.getframerate()
        print(f"{target}: {seconds:.1f} seconds, {len(clip)} bytes")
        made += 1
    return 0 if made else 1  # what was made is kept even if one voice failed


if __name__ == "__main__":
    sys.exit(main())
