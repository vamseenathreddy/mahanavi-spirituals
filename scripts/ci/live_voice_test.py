"""Test only: which backup voice models read our script? Keeps the clips. Posts nothing."""
import os
import sys
from pathlib import Path

from google import genai

sys.path.insert(0, str(Path(__file__).resolve().parent))
from voice_sample import speak  # noqa: E402

from channels.stories import live_voice, narration  # noqa: E402

LINES = {
    "female": ("Aoede", "warm Telugu woman", "మేష రాశి. ఈ రోజు మీ మాటకు విలువ పెరుగుతుంది. పాత బాకీ ఒకటి తిరిగి వచ్చే అవకాశం ఉంది."),
    "male": ("Algenib", "an elderly Telugu man, reverent, slow and clear",
             "ధర్మక్షేత్రే కురుక్షేత్రే సమవేతా యుయుత్సవః । మామకాః పాండవాశ్చైవ కిమకుర్వత సంజయ ॥"),
}
LIVE = ("gemini-3.8-live", "gemini-4-live", "gemini-3.1-flash-live-preview", "gemini-2.5-flash-native-audio-preview-12-2025",
        "gemini-3.8-live-extended-thinking")
OUT = Path("out_live")

key = os.environ["MAHANAVI_GEMINI_API_KEY"].strip()
client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
OUT.mkdir(exist_ok=True)
names = [m.name.removeprefix("models/") for m in client.models.list(config={"page_size": 1000})]
tts = [n for n in names if "tts" in n and not n.startswith("gemini-3.8")]
print("RESULT speech models:", ", ".join(tts))
for model in tts:
    for who, (voice, style, text) in LINES.items():
        try:
            clip = speak(key, [(text, style)], voice, model, wait=25)
            (OUT / f"{model}_{who}.wav").write_bytes(clip)
            print(f"RESULT {model} {who}: made, {len(clip) / 48000:.1f} s")
        except Exception as exc:  # noqa: BLE001
            print(f"RESULT {model} {who}: failed ({str(exc)[:140]})")
            break
for model in LIVE:
    for who, (voice, style, text) in LINES.items():
        try:
            x = live_voice.line(client, model, voice, style, text, tries=2)
            narration.write(str(OUT / f"{model}_{who}.wav"), x, live_voice.RATE)
            print(f"RESULT {model} {who}: passed the script check, {len(x) / live_voice.RATE:.1f} s")
        except Exception as exc:  # noqa: BLE001
            print(f"RESULT {model} {who}: {str(exc)[:140]}")
            if "InvalidStatus" in str(exc) or "ConnectionClosed" in str(exc):
                break
