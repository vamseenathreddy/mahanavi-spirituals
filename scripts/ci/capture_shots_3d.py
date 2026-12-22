"""Screenshot the web pages a 3D explainer shows as floating panels (GitHub Actions, Playwright Chromium).

    python scripts/ci/capture_shots_3d.py content/tech_3d/NAME.json data/generated/shots3d
A page that fails is skipped: its panel then shows the plain label."""
import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

from mahanavi.video import explainer_3d as E

spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch(args=["--disable-dev-shm-usage"])
    for url in E.shot_urls(spec):
        page = browser.new_page(viewport={"width": 1280, "height": 800}, device_scale_factor=1.25, locale="en-US")
        try:
            resp = page.goto(url, wait_until="domcontentloaded", timeout=60000)
            if resp is not None and resp.status >= 400:
                raise RuntimeError(f"HTTP {resp.status}")
            page.wait_for_timeout(8000)
            page.screenshot(path=str(out / E.shot_name(url)))
            print(f"captured {url}")
        except Exception as exc:  # noqa: BLE001
            print(f"::warning::no screenshot of {url}: {type(exc).__name__}: {str(exc)[:200]}")
        finally:
            page.close()
    browser.close()
