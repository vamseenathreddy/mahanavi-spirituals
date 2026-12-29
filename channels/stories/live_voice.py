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


UNITS = {"సున్నా": 0, "ఒకటి": 1, "రెండు": 2, "మూడు": 3, "నాలుగు": 4, "నాల్గు": 4, "ఐదు": 5, "అయిదు": 5, "ఆరు": 6,
         "ఏడు": 7, "ఎనిమిది": 8, "తొమ్మిది": 9}  # with the other ways a transcript spells some of these
TEENS = {"పది": 10, "పదకొండు": 11, "పదుకొండు": 11, "పదెనిమిది": 18, "పన్నెండు": 12, "పదమూడు": 13, "పద్నాలుగు": 14, "పధ్నాలుగు": 14, "పదిహేను": 15,
         "పదహారు": 16, "పదిహేడు": 17, "పద్దెనిమిది": 18, "పద్ధెనిమిది": 18, "పంతొమ్మిది": 19, "పందొమ్మిది": 19}
TENS = {"ఇరవై": 20, "ముప్పై": 30, "ముప్ఫై": 30, "నలభై": 40, "యాభై": 50, "ఏభై": 50}


def telugu(text: str) -> str:
    """Sanskrit is often written back in Devanagari: its letters sit 0x300 below the same Telugu ones"""
    text = text.replace("\u093c", "").replace("\u0901", "\u0902")  # Hindi: nukta and chandrabindu are written loosely
    return "".join(chr(ord(c) + 0x300) if "\u0901" <= c <= "\u0963" else c for c in text)


def parts(text: str) -> tuple[list[int], str]:
    """(the numbers, in order, whether written as digits or as words; the letters of everything else)"""
    text = re.sub("ఒంటి\\s*గంట", "1 గంట", telugu(text))
    said: list[int] = []
    rest: list[str] = []
    tens = False  # the last word was a bare 'twenty', 'thirty' ...: a unit after it belongs to it
    for m in re.finditer(r"(\d+)(?:\s*[:.]\s*(\d\d))?|[\u0c00-\u0c63\u200c]+", text):
        if m.group(1):
            said.append(int(m.group(1)))
            if m.group(2) and int(m.group(2)):  # 3:00 is said as just 'three'
                said.append(int(m.group(2)))
            tens = False
            continue
        word = m.group(0).replace("\u200c", "")
        if tens and 0 < UNITS.get(word, 0):
            said[-1] += UNITS[word]
            tens = False
            continue
        joined = next((v + UNITS[word[len(t):]] for t, v in TENS.items() if word.startswith(t) and word[len(t):] in UNITS), None)
        value = TENS.get(word, TEENS.get(word, UNITS.get(word, joined)))
        tens = word in TENS
        if value is None:
            if not word.startswith(("గంట", "నిమిష")):  # 'three o'clock' is also written 3:00
                rest.append(word)
        else:
            said.append(value)
    return said, "".join(rest)


HINDI = {2027: "दो हज़ार सत्ताईस", 3: "तीन", 20: "बीस", 26: "छब्बीस"}  # the numbers the Hindi rashi scripts say


def check(script: str, heard: str) -> tuple[bool, float]:
    """the words must be close; where the script has numbers (dates, clock times) every one must be heard exactly"""
    if re.search("[\u0915-\u0939]", script):  # Hindi: the checker may write a number as digits; spell it as the script does
        heard = re.sub(r"\d+", lambda m: HINDI.get(int(m.group()), m.group()), heard)
    said, words = parts(script)
    got, other = parts(heard)
    score = difflib.SequenceMatcher(None, words, other, autojunk=False).ratio()
    # a Live voice sometimes slurs how a line begins, which the score of a whole line hides: the opening is checked too
    opening = difflib.SequenceMatcher(None, words[:4], other[:4], autojunk=False).ratio() >= 0.6
    # a voice sometimes says the end of a line twice: the score stays high, so the length is checked as well
    return score >= 0.85 and opening and len(other) <= len(words) * 1.08 + 2 and (not said or said == got), score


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


def heard(client, pcm: bytes, hindi: bool = False) -> str:
    how = ("Devanagari script, word for word. Write numbers as words." if hindi
           else "Telugu script, word for word. Write numbers and clock times as digits.")
    from google.genai import types

    clip = types.Part.from_bytes(data=as_wav(bytes(RATE) + pcm), mime_type="audio/wav")  # half a second of quiet first
    problem = ""
    for attempt in range(2):
        for model in CHECKERS:
            try:
                return client.models.generate_content(model=model, contents=[
                    clip, f"Write exactly what is spoken, in {how} Nothing else."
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


def line(client, model: str, voice: str, style: str, text: str, tries: int = 3) -> np.ndarray:
    problem = ""
    for _ in range(tries):
        try:
            pcm = asyncio.run(asyncio.wait_for(_say(client, model, voice, style, text), 120))
            words = heard(client, pcm, hindi=bool(re.search("[\u0915-\u0939]", text)))
            ok, score = check(text, words)
            if ok:
                return trim(np.frombuffer(pcm, dtype=np.int16).astype(np.float32) / 32768.0)
            problem = f"read differently from the script (match {score:.2f}, numbers {parts(words)[0]} for {parts(text)[0]})"
            print(f"check: {model} {problem} | script: {text} | heard: {' '.join(words.split())}")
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
        x = line(client, model, scene["voice"], scene.get("style", ""), narration.words_only(scene["say"]))
        if i:
            pieces.append(np.zeros(int(BETWEEN * RATE), np.float32))
            at += len(pieces[-1])
        spans.append((at / RATE, (at + len(x)) / RATE))
        pieces.append(x)
        at += len(x)
    return np.concatenate(pieces), RATE, spans
