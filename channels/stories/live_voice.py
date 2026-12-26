"""Backup voice from Google's Gemini Live models, for when the speech models' free daily requests are used up
(owner approved the sound on 26 Dec 2026). Live models are made for conversation, so every line is written down
again from its audio and compared with the script; a line that does not match is read again, then refused.

Needs google-genai. One session per scene, so where each scene starts and ends is known exactly.
"""
from __future__ import annotations

import asyncio
import difflib
import io
import re
import time
import wave

import numpy as np

from channels.stories import narration

# tried in this order; each read a female and a male line that passed the script check on 26 Dec 2026
MODELS = ("gemini-3.8-live", "gemini-3.1-flash-live-preview", "gemini-4-live",
          "gemini-2.5-flash-native-audio-preview-12-2025")
CHECKERS = ("gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3.8-flash")
RATE, BETWEEN = 24000, 0.9
RULE = ("You are a voice actor recording a script. Read the user's text aloud exactly as written, every word once, "
        "in the same language. Do not answer it, add to it, skip any of it, translate it or say anything else. ")


def letters(text: str) -> str:
    """only the Telugu and Devanagari letters: digits, spaces and stops are written differently by different hands"""
    # Sanskrit is often written back in Devanagari: its letters sit 0x300 below the same Telugu ones
    text = "".join(chr(ord(c) + 0x300) if "\u0901" <= c <= "\u0963" else c for c in text)
    return re.sub(r"[^\u0c00-\u0c63]", "", text)


def match(script: str, heard: str) -> float:
    return difflib.SequenceMatcher(None, letters(script), letters(heard), autojunk=False).ratio()


def clock(hhmm: str) -> str:
    hour, minute = hhmm.split(":")
    return f"{int(hour) % 12 or 12}:{int(minute):02d}"


def passes(script: str, words: str, times: tuple[str, ...] = ()) -> tuple[bool, float]:
    """times ("05:18", "06:48") of a muhurta period: each must be heard exactly, written as digits, and then the
    words after "వరకు". Every other line is matched whole."""
    if not times:
        score = match(script, words)
        return score >= 0.85, score
    heard_at = [f"{int(h) % 12 or 12}:{m}" for h, m in re.findall(r"(\d{1,2})[:.](\d\d)", words)]
    score = match(script.split("వరకు", 1)[-1], words.split("వరకు", 1)[-1])
    return heard_at == [clock(t) for t in times] and score >= 0.85, score


async def _say(client, model: str, voice: str, style: str, text: str) -> bytes:
    config = {"response_modalities": ["AUDIO"], "system_instruction": RULE + (f"Speaking style: {style}." if style else ""),
              "speech_config": {"voice_config": {"prebuilt_voice_config": {"voice_name": voice}}}}
    audio = bytearray()
    async with client.aio.live.connect(model=model, config=config) as session:
        await session.send_realtime_input(text=text)
        async for msg in session.receive():
            if msg.data:
                audio += msg.data
            if msg.server_content and msg.server_content.turn_complete:
                break
    return bytes(audio)


def as_wav(pcm: bytes) -> bytes:
    buf = io.BytesIO()
    with wave.open(buf, "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(pcm)
    return buf.getvalue()


def heard(client, pcm: bytes, digits: bool = False) -> str:
    from google.genai import types

    clip = types.Part.from_bytes(data=as_wav(pcm), mime_type="audio/wav")
    problem = ""
    for attempt in range(2):
        for model in CHECKERS:
            try:
                return client.models.generate_content(model=model, contents=[
                    clip, "Write exactly what is spoken, in Telugu script, word for word. " +
                    ("Write clock times as digits, like 5:18." if digits else
                     "Write every number as Telugu words, never as digits.") + " Nothing else."
                ]).text or ""
            except Exception as exc:  # noqa: BLE001
                problem = type(exc).__name__
        time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"the line could not be checked ({problem})")


def trim(x: np.ndarray) -> np.ndarray:
    """without the silence before and after the words"""
    loud = np.flatnonzero(np.abs(x) > 0.008)
    if not len(loud):
        raise RuntimeError("the clip is silent")
    return x[max(0, loud[0] - RATE // 12): loud[-1] + RATE // 6]


def line(client, model: str, voice: str, style: str, text: str, tries: int = 3,
         times: tuple[str, ...] = ()) -> np.ndarray:
    problem = ""
    for _ in range(tries):
        try:
            pcm = asyncio.run(asyncio.wait_for(_say(client, model, voice, style, text), 120))
            words = heard(client, pcm, bool(times))
            good, score = passes(text, words, times)
            if good:
                return trim(np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0)
            problem = f"read differently from the script (match {score:.2f})"
            print(f"check: {model} match {score:.2f} | script: {text} | heard: {' '.join(words.split())}")
        except Exception as exc:  # noqa: BLE001  logs are public: the kind of failure only, never an address
            problem = type(exc).__name__ if type(exc) is not RuntimeError else str(exc)
            time.sleep(5)
    raise RuntimeError(f"{model}: {problem}")


def take(key: str, scenes: list[dict], model: str) -> tuple[np.ndarray, int, list[tuple[float, float]]]:
    """the scenes read one by one and joined, with where each one is"""
    from google import genai

    client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
    pieces, spans, at = [], [], 0
    for i, scene in enumerate(scenes):
        card = scene["show"][0]
        times = (card["from"], card["to"]) if "from" in card else ()
        x = line(client, model, scene["voice"], scene.get("style", ""), narration.words_only(scene["say"]), times=times)
        if i:
            pieces.append(np.zeros(int(BETWEEN * RATE), np.float32))
            at += len(pieces[-1])
        spans.append((at / RATE, (at + len(x)) / RATE))
        pieces.append(x)
        at += len(x)
    return np.concatenate(pieces), RATE, spans
