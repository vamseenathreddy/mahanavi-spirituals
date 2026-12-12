"""Screenshot the web pages an explainer video shows (runs in GitHub Actions with Playwright Chromium).

    python scripts/ci/capture_shots.py content/tech_videos/YYYY-MM-DD.json data/generated/shots
A page that fails or returns an error is skipped: that slide then shows its text only."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

spec, out = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(args=["--use-gl=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
    for i, slide in enumerate(spec["slides"]):
        v = slide["visual"]
        if v["type"] != "shot":
            continue
        page = browser.new_page(viewport={"width": 1280, "height": 860}, device_scale_factor=1.5, locale="en-US")
        try:
            resp = page.goto(v["url"], wait_until="domcontentloaded", timeout=60000)
            if resp is not None and resp.status >= 400:
                raise RuntimeError(f"HTTP {resp.status}")
            page.wait_for_timeout(int(v.get("wait", 5) * 1000))
            if v.get("click"):
                page.click(v["click"], timeout=10000)
                page.wait_for_timeout(5000)
            if v.get("scroll"):
                page.mouse.wheel(0, v["scroll"])
                page.wait_for_timeout(1500)
            page.screenshot(path=str(out / f"slide{i:02d}.png"))
            print(f"slide {i + 1}: captured {v['url']}")
        except Exception as exc:  # noqa: BLE001
            print(f"::warning::slide {i + 1}: no screenshot of {v['url']}: {type(exc).__name__}: {str(exc)[:200]}")
        finally:
            page.close()
    browser.close()
