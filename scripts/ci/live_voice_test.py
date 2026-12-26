"""Test only: can a Gemini Live model read our script word for word? Saves clips and what was heard. Posts nothing."""
import asyncio
import os
import re
import wave
from pathlib import Path

from google import genai

LINES = {
    "rasi": "మేష రాశి. ఈ రోజు మీ మాటకు విలువ పెరుగుతుంది. పాత బాకీ ఒకటి తిరిగి వచ్చే అవకాశం ఉంది.",
    "sloka": "ధర్మక్షేత్రే కురుక్షేత్రే సమవేతా యుయుత్సవః । మామకాః పాండవాశ్చైవ కిమకుర్వత సంజయ ॥",
}
RULE = ("You are a narrator, a warm Telugu woman. Read the user's text aloud exactly as written, every word once, "
        "with feeling. Do not answer it, add to it, translate it or say anything else.")
OUT = Path("out_live")


async def read(client, model, name, text):
    config = {"response_modalities": ["AUDIO"], "system_instruction": RULE, "output_audio_transcription": {},
              "speech_config": {"voice_config": {"prebuilt_voice_config": {"voice_name": "Aoede"}}}}
    audio, heard = bytearray(), []
    async with client.aio.live.connect(model=model, config=config) as session:
        await session.send_realtime_input(text=text)
        async for msg in session.receive():
            content = msg.server_content
            if msg.data:
                audio += msg.data
            if content and content.output_transcription and content.output_transcription.text:
                heard.append(content.output_transcription.text)
            if content and content.turn_complete:
                break
    with wave.open(str(OUT / f"{model}_{name}.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(24000)
        w.writeframes(bytes(audio))
    print(f"{model} {name}: {len(audio) / 48000:.1f} s | heard: {''.join(heard)}")


async def main():
    client = genai.Client(api_key=os.environ["MAHANAVI_GEMINI_API_KEY"].strip())
    OUT.mkdir(exist_ok=True)
    every = [m.name.removeprefix("models/") for m in client.models.list(config={"page_size": 1000})]
    models = [m for m in every if re.search("live|native-audio", m)]
    print("live models:", ", ".join(models) or f"none among {len(every)}")
    wanted = [m for m in models if not re.search("translat|transcri|extended", m)]
    for model in sorted(wanted, reverse=True)[:4]:
        for name, text in LINES.items():
            try:
                await asyncio.wait_for(read(client, model, name, text), 90)
            except Exception as exc:  # noqa: BLE001  logs are public: no addresses
                print(f"{model} {name}: failed ({type(exc).__name__}: {re.sub(r'(https?|wss?)://\\S+|key=\\S+', '', str(exc))[:200]})")


asyncio.run(main())
