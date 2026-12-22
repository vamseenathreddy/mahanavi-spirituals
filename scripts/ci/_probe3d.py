"""temporary: look at sources while building the engine"""
import json, re, subprocess, sys, asyncio
from pathlib import Path
sys.path.insert(0, "src")
from mahanavi.video.explainer_3d_assets import get
out = Path("/tmp/preview"); out.mkdir(parents=True, exist_ok=True); log = []
def p(*a):
    s = " ".join(str(x) for x in a); print(s); log.append(s)
h = get("https://root-servers.org/").decode("utf-8", "replace")
p("html", len(h)); p("json refs", sorted(set(re.findall(r"[\"'(]([^\"'() ]*json[^\"'() ]*)[\"')]", h)))[:30]); p("scripts", re.findall(r"<script[^>]*src=[\"']([^\"']+)", h)[:20])
i = h.find("operational instances"); p("context", re.sub(r"<[^>]+>", " ", h[max(0, i - 400):i + 200]))
for m in list(re.finditer(r"[Ll]atitude|\"lat\"|L\.marker|latLng", h))[:3]: p("geo", h[max(0, m.start() - 300):m.start() + 300].replace("\n", " "))
for u in ("https://root-servers.org/root/A/json/", "https://root-servers.org/root/a/json/", "https://root-servers.org/archives/", "https://root-servers.org/data/", "https://root-servers.org/js/"):
    try: b = get(u, 30, 1); p("GET", u, len(b), b[:300])
    except Exception as e: p("GET", u, type(e).__name__, str(e)[:100])
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(); seen = []
    pg.on("response", lambda r: seen.append((r.status, r.url))); pg.goto("https://root-servers.org/", wait_until="networkidle", timeout=60000); p("requests", [x for x in seen if "tile" not in x[1]][:60]); b.close()
for c in (["dig", "+trace", "+nodnssec", "nasa.gov"], ["dig", "@1.1.1.1", "+trace", "+nodnssec", "nasa.gov"], ["dig", "@8.8.8.8", "+trace", "+nodnssec", "example.com"]):
    r = subprocess.run(c, capture_output=True, text=True, timeout=90); p("$", " ".join(c)); p(r.stdout[-3500:], r.stderr[-300:])
async def v():
    import edge_tts
    for n in ("en-US-AndrewMultilingualNeural", "en-US-BrianMultilingualNeural", "en-US-AndrewNeural"):
        m, k = [], 0
        try:
            async for c in edge_tts.Communicate("There are only thirteen names at the top. Open nasa.gov, and dig plus trace shows it.", n, boundary="WordBoundary").stream():
                if c["type"] == "audio": k += len(c["data"])
                else: m.append((round(c["offset"] / 1e7, 2), round(c["duration"] / 1e7, 2), c["text"]))
            p("voice", n, k, m)
        except Exception as e: p("voice", n, type(e).__name__, e)
asyncio.run(v())
(out / "probe.txt").write_text("\n".join(log), encoding="utf-8")
