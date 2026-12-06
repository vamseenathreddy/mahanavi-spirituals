"""Explainer video from a JSON spec: terminal screens, captions and (when the network allows) natural narration.

    PYTHONPATH=src python -m mahanavi.scripts.tech_explainer content/explainers/oomkilled-137.json out.mp4

Narration uses edge-tts; offline it falls back to timed silence so the captioned video still renders.
Terminal screens are drawings of kubectl-style output from the spec, not captures of a live cluster."""
from __future__ import annotations

import asyncio
import html
import json
import subprocess
import sys
import tempfile
from pathlib import Path

W, H = 1920, 1080
VOICE = "en-US-AndrewNeural"

CSS = """
body{margin:0;width:1920px;height:1080px;background:radial-gradient(circle at 30% 20%,#14243f,#070b14 70%);font-family:'DejaVu Sans',sans-serif;color:#e8eefc;overflow:hidden}
.win{position:absolute;left:110px;top:70px;width:1700px;height:720px;background:#0b0f19;border:2px solid #2f6fed;border-radius:18px;box-shadow:0 20px 60px #0008}
.bar{height:56px;border-bottom:1px solid #1d2a44;display:flex;align-items:center;padding-left:24px;gap:12px;color:#7b8aa8;font-size:24px}
.dot{width:18px;height:18px;border-radius:50%}
pre{margin:0;padding:18px 40px;font-family:'DejaVu Sans Mono',monospace;font-size:30px;line-height:1.42;color:#cfe3ff;white-space:pre-wrap}
.p{color:#38d27a}.m{background:#5a4a00;color:#ffe066;border-radius:6px;padding:0 6px}
.cap{position:absolute;left:110px;right:110px;top:820px;height:200px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:42px;line-height:1.32;font-weight:600;color:#fff}
.big{position:absolute;left:0;right:0;top:300px;text-align:center}
h1{font-size:88px;margin:0 0 30px}h2{font-size:56px;margin:0;color:#6ea8ff;font-weight:600}
ul{list-style:none;padding:0;margin:40px 0 0;font-size:56px;line-height:1.7}li{color:#ffe066}
.tag{position:absolute;right:130px;top:92px;color:#6ea8ff;font-size:26px}
"""


def page(sc: dict, cap: str) -> str:
    k = sc["kind"]
    if k == "term":
        marks = set(sc.get("mark", []))
        out = "\n".join(f'<span class="m">{html.escape(l)}</span>' if i in marks else html.escape(l) for i, l in enumerate(sc["out"]))
        body = f'<div class="win"><div class="bar"><div class="dot" style="background:#ff5f56"></div><div class="dot" style="background:#ffbd2e"></div><div class="dot" style="background:#27c93f"></div><span>&nbsp;reddy@linux: ~</span></div><pre><span class="p">$</span> {html.escape(sc["cmd"])}\n{out}</pre></div>'
    elif k == "title":
        body = f'<div class="big"><h1>{html.escape(sc["heading"])}</h1><h2>{html.escape(sc["sub"])}</h2></div>'
    else:
        body = f'<div class="big"><h1>{html.escape(sc["heading"])}</h1><ul>' + "".join(f"<li>{html.escape(x)}</li>" for x in sc["lines"]) + "</ul></div>"
    capbox = "" if k == "title" else f'<div class="cap">{html.escape(cap)}</div>'
    return f"<html><head><style>{CSS}</style></head><body>{body}{capbox}<div class='tag'>Reddy Linux</div></body></html>"


def speak(text: str, out: Path) -> bool:
    try:
        import edge_tts

        asyncio.run(edge_tts.Communicate(text, VOICE, rate="-5%").save(str(out)))
        return out.exists() and out.stat().st_size > 1000
    except Exception:  # noqa: BLE001  offline: caller uses silence
        return False


def dur(p: Path) -> float:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


def build(spec_path: Path, out: Path, still_dir: Path | None = None) -> None:
    from playwright.sync_api import sync_playwright

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    tmp = Path(tempfile.mkdtemp())
    clips, voiced = [], 0
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        for i, sc in enumerate(spec["scenes"]):
            png = tmp / f"s{i}.jpg"
            pg.set_content(page(sc, sc["say"]))
            pg.screenshot(path=str(png), type="jpeg", quality=92)
            if still_dir:
                still_dir.mkdir(parents=True, exist_ok=True)
                (still_dir / f"s{i}.jpg").write_bytes(png.read_bytes())
            mp3 = tmp / f"s{i}.mp3"
            ok = speak(sc["say"], mp3)
            voiced += ok
            t = (dur(mp3) + 0.8) if ok else max(5.0, len(sc["say"].split()) / 2.2 + 1.5)
            clip = tmp / f"c{i}.part.mp4"
            cmd = ["ffmpeg", "-y", "-v", "error", "-framerate", "30", "-i", str(png)]
            cmd += ["-i", str(mp3)] if ok else ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
            cmd += ["-vf", f"format=yuv420p,loop=-1:1,trim=duration={t:.2f},fade=t=in:d=0.3", "-af", f"apad=pad_dur={t:.2f}", "-t", f"{t:.2f}",
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", "-ac", "2", "-r", "30", str(clip)]
            subprocess.run(cmd, check=True)
            final = clip.with_name(f"c{i}.mp4")
            clip.rename(final)
            clips.append(final)
        b.close()
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{c}'\n" for c in clips))
    part = out.with_name(out.stem + ".part.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(part)], check=True)
    part.rename(out)
    print(f"Rendered: {out} ({dur(out):.0f}s, narration {'on' if voiced == len(clips) else 'off (offline, captions only)'})")


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None)
