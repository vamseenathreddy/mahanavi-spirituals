"""One spoken test clip from Google's Gemini text-to-speech, so the owner can judge a voice (2026-12-23).

    MAHANAVI_GEMINI_API_KEY=... python3 scripts/ci/voice_sample.py --voice Aoede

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
import urllib.error
import urllib.request
import wave
from pathlib import Path

URL = "https://generativelanguage.googleapis.com/v1beta/interactions"
MODEL = "gemini-3.8-flash-tts"
LINE = "ఒక రోజు శివుడు, పార్వతీదేవి కైలాసంలో కూర్చుని ఉన్నారు. అప్పుడు పార్వతి ఒక ప్రశ్న అడిగింది."


def request_body(text: str, voice: str, style: str = "", model: str = MODEL) -> dict:
    part: dict = {"type": "text", "text": text}
    if style:
        part["annotations"] = [{"type": "speech_metadata", "style": style}]
    return {
        "model": model,
        "input": [{"type": "user_input", "content": [part]}],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice}]},
    }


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


def speak(key: str, text: str, voice: str, style: str = "", model: str = MODEL) -> bytes:
    body = json.dumps(request_body(text, voice, style, model)).encode("utf-8")
    request = urllib.request.Request(URL, data=body,
                                     headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            reply = json.load(response)
    except urllib.error.HTTPError as err:
        try:
            message = json.load(err)["error"]["message"]
        except (ValueError, KeyError, TypeError):
            message = err.reason
        raise SystemExit(f"Google refused the request: HTTP {err.code}: {message}") from None
    data = audio_bytes(reply)
    if not data:
        raise SystemExit(f"No audio in the reply (fields: {sorted(reply)}).")
    return as_wav(data)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--voice", default="Aoede")
    parser.add_argument("--style", default="", help="optional speaking style, in English")
    parser.add_argument("--text", default="", help="empty uses the story line")
    parser.add_argument("--out", default="out/voice_sample")
    args = parser.parse_args(argv)

    key = os.environ.get("MAHANAVI_GEMINI_API_KEY", "").strip()
    if not key:
        print("::warning::MAHANAVI_GEMINI_API_KEY is not set, so no clip was made.")
        return 0

    voice = args.voice or "Aoede"
    clip = speak(key, args.text or LINE, voice, args.style)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    name = re.sub(r"[^A-Za-z0-9_-]", "", voice).lower() or "voice"
    target = out / f"{name}.wav"
    target.write_bytes(clip)
    with wave.open(str(target)) as check:
        seconds = check.getnframes() / check.getframerate()
    print(f"{target}: {seconds:.1f} seconds, {len(clip)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
