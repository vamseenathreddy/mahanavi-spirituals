import asyncio
from pathlib import Path

import edge_tts

NAMES = {"A": "Red-dee", "B": "Red Dee", "C": "Red-di", "D": "Reddhi", "now": "Reddy"}


async def main() -> None:
    Path("samples").mkdir(exist_ok=True)
    for label, name in NAMES.items():
        buf, marks = bytearray(), []
        for _ in range(8):
            try:
                buf, marks = bytearray(), []
                async for c in edge_tts.Communicate(f"If you learned something, subscribe to {name} Linux.", "en-US-AndrewMultilingualNeural", rate="-6%", boundary="WordBoundary").stream():
                    if c["type"] == "audio":
                        buf.extend(c["data"])
                    elif c["type"] == "WordBoundary":
                        marks.append((c["text"], round(c["duration"] / 1e7, 2)))
                if len(buf) > 2000:
                    break
            except Exception as exc:  # noqa: BLE001
                print(label, exc)
            await asyncio.sleep(3)
        Path(f"samples/voice_{label}.mp3").write_bytes(bytes(buf))
        print("SAMPLE", label, len(buf), marks)


asyncio.run(main())
