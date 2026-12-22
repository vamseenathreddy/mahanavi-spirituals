#!/usr/bin/env bash
# Tools for the 3D explainer machines (usage: setup_3d.sh PIP_ARGUMENTS...). Everything comes from PyPI and the Playwright CDN, with retries.
# 2026-12-22: one of 15 machines failed because the Ubuntu mirror was slow, and the whole video was lost. So: no apt unless something is really missing.
set -u
again() { local i; for i in 1 2 3 4; do timeout 300 "$@" && return 0; echo "::warning::try $i failed: $*"; sleep $((i * 8)); done; return 1; }
again pip install -q "$@" imageio-ffmpeg playwright || exit 1
command -v ffmpeg >/dev/null || sudo ln -sf "$(python -c 'import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())')" /usr/local/bin/ffmpeg
again python -m playwright install --only-shell chromium || exit 1
python - <<'PY' || { echo "::warning::the browser needs system libraries"; again sudo "$(command -v python)" -m playwright install-deps chromium || exit 1; }
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    print("browser", b.version)
    b.close()
PY
ffmpeg -hide_banner -version | head -1
