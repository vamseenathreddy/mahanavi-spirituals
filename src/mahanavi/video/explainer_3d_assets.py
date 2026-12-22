"""Real material for the 3D explainer videos (runs in GitHub Actions, where the internet is open).

    python -m mahanavi.video.explainer_3d_assets search "data center aisle; submarine cable" OUT    contact sheets of free photos to choose from
    python -m mahanavi.video.explainer_3d_assets build content/tech_3d/NAME.json OUT                fetch everything a spec asks for, write OUT/assets.json

Photos come from Wikimedia Commons and only with a licence that allows commercial use and editing without share-alike: public domain, CC0, CC BY.
The author and licence are kept and shown in the video and the description. Photos get a depth map so the camera can move into them.
Pages are screenshots of public websites; the exact words to highlight are located on the page. Terminal output is captured by really running the command."""
from __future__ import annotations

import html
import io
import json
import re
import shlex
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

UA = "ReddyLinuxExplainer/2.0 (https://github.com/vamseenathreddy/mahanavi-spirituals; educational videos)"
API = "https://commons.wikimedia.org/w/api.php"
DEPTH_MODEL = "https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx"      # Apache 2.0
SAFE_COMMANDS = ("dig", "nslookup", "host", "ping", "traceroute", "curl", "openssl", "uname", "lscpu", "lsblk", "free", "df", "uptime", "ip", "ss", "git", "docker", "python3", "ls", "cat", "file", "sha256sum", "date")


def get(url: str, timeout: int = 60, tries: int = 4) -> bytes:
    for k in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as r:
                return bytes(r.read())
        except Exception:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))
    raise RuntimeError("unreachable")


def _plain(s: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


def licence_ok(meta: dict) -> tuple[bool, str]:
    """(usable, short name). Share-alike, non-commercial and no-derivatives are refused, and so are pictures with personality rights."""
    v = lambda k: _plain((meta.get(k) or {}).get("value", ""))  # noqa: E731
    name, code, lim = v("LicenseShortName"), v("License").lower(), v("Restrictions").lower()
    low = (name + " " + code).lower()
    if "personality" in lim or re.search(r"\b(sa|nc|nd)\b", low.replace("-", " ")):
        return False, name
    if re.search(r"public domain|\bpd\b|cc0|cc-zero", low) or low.startswith("pd"):
        return True, name or "Public domain"
    return bool(re.search(r"cc[ -]by", low)), name


def _info(params: dict) -> list[dict]:
    """file pages with their picture details. The service hands the details out in portions, so keep asking until every page has them."""
    q = {"action": "query", "format": "json", "formatversion": "2", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": "640", **params}
    seen: dict[str, dict] = {}
    cont: dict[str, str] = {}
    for k in range(40):
        r = json.loads(get(API + "?" + urllib.parse.urlencode({**q, **cont})))
        if r.get("error"):      # busy or throttled: wait and ask again
            print(f"photo service says: {r['error'].get('code')} {str(r['error'].get('info'))[:120]}")
            if k > 20:
                break
            time.sleep(8)
            continue
        for p in r.get("query", {}).get("pages", []):
            seen.setdefault(p["title"], p).update({k: v for k, v in p.items() if k == "imageinfo"})
        cont = r.get("continue", {})
        if not cont or all(p.get("imageinfo") for p in seen.values()):
            break
    return list(seen.values())


def _entry(p: dict) -> dict | None:
    ii = (p.get("imageinfo") or [{}])[0]
    if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff"):
        return None
    ok, lic = licence_ok(ii.get("extmetadata") or {})
    m = ii.get("extmetadata") or {}
    author = _plain((m.get("Artist") or {}).get("value", "")) or "unknown author"
    return {"file": p["title"], "ok": ok, "licence": lic, "licence_url": (m.get("LicenseUrl") or {}).get("value", ""), "author": author[:80], "w": ii.get("width", 0), "h": ii.get("height", 0), "thumb": ii.get("thumburl"),
            "url": ii.get("url"), "page": ii.get("descriptionurl"), "about": _plain((m.get("ImageDescription") or {}).get("value", ""))[:240], "date": _plain((m.get("DateTimeOriginal") or {}).get("value", ""))[:40]}


def search(queries: list[str], out: Path, per: int = 12) -> None:
    from PIL import Image, ImageDraw, ImageFont
    out.mkdir(parents=True, exist_ok=True)
    font = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", s)  # noqa: E731
    allr = {}
    for qi, q in enumerate(queries, 1):
        raw = [e for e in (_entry(p) for p in sorted(_info({"generator": "search", "gsrsearch": f"filetype:bitmap {q}", "gsrnamespace": "6", "gsrlimit": "50"}), key=lambda p: p.get("index", 999))) if e]
        found = [e for e in raw if e["ok"] and e["w"] >= 1500 and .6 < e["w"] / max(1, e["h"]) < 2.6][:per]
        allr[q] = found
        W, H, rows = 480, 380, (len(found) + 3) // 4
        sheet = Image.new("RGB", (W * 4, 60 + H * max(1, rows)), (18, 20, 28))
        d = ImageDraw.Draw(sheet)
        d.text((16, 14), f"{qi}. {q}  ({len(found)} usable)", font=font(28), fill="white")
        for i, e in enumerate(found):
            x, y = (i % 4) * W, 60 + (i // 4) * H
            try:
                im = Image.open(io.BytesIO(get(e["thumb"]))).convert("RGB")
                im.thumbnail((W - 12, 290))
                sheet.paste(im, (x + 6, y))
            except Exception as exc:  # noqa: BLE001
                d.text((x + 8, y + 40), f"no preview: {type(exc).__name__}", font=font(16), fill="orange")
            d.text((x + 8, y + 294), f"#{i + 1} {e['w']}x{e['h']} {e['licence']}", font=font(16), fill=(140, 220, 170))
            t = e["file"][5:]
            d.text((x + 8, y + 316), t[:50], font=font(15), fill="white")
            d.text((x + 8, y + 336), t[50:100], font=font(15), fill="white")
            d.text((x + 8, y + 356), e["author"][:52], font=font(14), fill=(170, 180, 200))
        sheet.save(out / f"photos_{qi:02d}.jpg", quality=86)
        print(f"{q}: {len(raw)} pictures, {sum(e['ok'] for e in raw)} with a usable licence, {len(found)} shown")
        time.sleep(4)
    (out / "photos.json").write_text(json.dumps(allr, indent=1, ensure_ascii=False), encoding="utf-8")


_SESSION: Any = None


def depth_map(im: Any, dst: Path) -> bool:
    """near = white. Any failure only means the photo stays flat."""
    global _SESSION
    try:
        import numpy as np
        import onnxruntime as ort
        from PIL import Image, ImageFilter
        if _SESSION is None:
            model = Path.home() / ".cache/depth_v2_small.onnx"
            if not model.exists():
                model.parent.mkdir(parents=True, exist_ok=True)
                model.write_bytes(get(DEPTH_MODEL, 300))
            _SESSION = ort.InferenceSession(str(model), providers=["CPUExecutionProvider"])
        w, h = im.size
        k = 518 / min(w, h)
        nw, nh = int(round(w * k / 14)) * 14, int(round(h * k / 14)) * 14
        x = np.asarray(im.convert("RGB").resize((nw, nh), Image.Resampling.BICUBIC), dtype=np.float32) / 255
        x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype(np.float32)
        y = np.squeeze(_SESSION.run(None, {_SESSION.get_inputs()[0].name: x})[0]).astype(np.float32)
        lo, hi = np.percentile(y, 1), np.percentile(y, 99)
        y = np.clip((y - lo) / max(1e-6, hi - lo), 0, 1)
        d = Image.fromarray((y * 255).astype("uint8")).resize((1024, int(1024 * h / w)), Image.Resampling.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
        d.save(dst)
        return True
    except Exception as exc:  # noqa: BLE001
        print(f"::warning::no depth map ({type(exc).__name__}: {str(exc)[:160]}): the photo stays flat")
        return False


def photo(key: str, a: dict, out: Path) -> dict:
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    name = a["commons"] if a["commons"].startswith("File:") else "File:" + a["commons"]
    e = next((x for x in (_entry(p) for p in _info({"titles": name, "iiurlwidth": "2560"})) if x), None)
    if not e:
        raise RuntimeError(f"photo {key}: {name} not found on Wikimedia Commons")
    if not e["ok"]:
        raise RuntimeError(f"photo {key}: licence '{e['licence']}' is not allowed (use public domain, CC0 or CC BY)")
    im = Image.open(io.BytesIO(get(e["thumb"] if e["w"] > 2560 else e["url"], 180))).convert("RGB")
    if a.get("crop"):      # [left, top, right, bottom] as fractions
        w, h = im.size
        c = a["crop"]
        im = im.crop((int(c[0] * w), int(c[1] * h), int(c[2] * w), int(c[3] * h)))
    im.thumbnail((2560, 2560), Image.Resampling.LANCZOS)
    im.save(out / f"photo_{key}.jpg", quality=90)
    dep = a.get("depth", True) and depth_map(im, out / f"photo_{key}_depth.png")
    lic = e["licence"] if not re.search(r"public domain|^pd", e["licence"], re.I) else "public domain"
    print(f"photo {key}: {e['file']} | {e['author']} | {lic} | {im.size} | depth {bool(dep)}")
    return {"src": f"photo_{key}.jpg", **({"depth": f"photo_{key}_depth.png"} if dep else {}), "credit": f"Photo: {a.get('author') or e['author']} / {lic} / Wikimedia Commons", "page": e["page"], "file": e["file"], "licence": e["licence"], "licence_url": e["licence_url"]}


FIND_JS = r"""(phrases) => {
  // find the words on the page ("/.../" = regular expression), bring them into view, and return their exact boxes line by line (without leading spaces)
  const nodes = [], w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let s = '', n;
  while ((n = w.nextNode())) { const p = n.parentElement; if (!p || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(p.tagName)) continue; const r = p.getBoundingClientRect(); if (!r.width || !r.height) continue; for (let i = 0; i < n.data.length; i++) { const c = n.data[i]; if (/\s/.test(c)) { if (s.length && s[s.length - 1] !== ' ') { s += ' '; nodes.push([n, i]); } } else { s += c; nodes.push([n, i]); } } }
  const low = s.toLowerCase(), out = []; let first = true;
  for (const q of phrases) {
    let k = -1, len = 0; if (q.length > 2 && q.startsWith('/') && q.endsWith('/')) { const m = new RegExp(q.slice(1, -1), 'i').exec(s); if (m) { k = m.index; len = m[0].length; } } else { const t = q.toLowerCase().replace(/\s+/g, ' '); k = low.indexOf(t); len = t.length; }
    if (k < 0) { out.push(null); continue; } const cs = nodes.slice(k, k + len); out.push(cs);
    if (first) { const r = document.createRange(); r.setStart(cs[0][0], cs[0][1]); r.setEnd(cs[0][0], cs[0][1] + 1); window.scrollTo({ top: Math.max(0, window.scrollY + r.getBoundingClientRect().top - innerHeight * .42), behavior: 'instant' }); first = false; }
  }
  return new Promise(res => setTimeout(() => res(out.map(cs => { if (!cs) return null; const L = []; for (const [nd, i] of cs) { if (/\s/.test(nd.data[i])) continue; const r = document.createRange(); r.setStart(nd, i); r.setEnd(nd, i + 1); const c = r.getBoundingClientRect(); if (c.width < .5) continue; const m = L.find(q => Math.abs(q[1] - c.top) < c.height * .5); if (m) { const x1 = Math.max(m[0] + m[2], c.right); m[0] = Math.min(m[0], c.left); m[2] = x1 - m[0]; m[1] = Math.min(m[1], c.top); m[3] = Math.max(m[3], c.height); } else L.push([c.left, c.top, c.width, c.height]); } return L; })), 900));
}"""


def pages(todo: dict, out: Path) -> dict:
    from playwright.sync_api import sync_playwright
    res: dict[str, dict] = {}
    if not todo:
        return res
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"])
        for key, a in todo.items():
            phone = a.get("device") == "phone"
            W, H = (390, 760) if phone else (a.get("width", 1280), a.get("height", 752))
            opts: dict[str, Any] = {"viewport": {"width": W, "height": H}, "device_scale_factor": 3 if phone else 2, "is_mobile": phone, "has_touch": phone, "locale": "en-US", "color_scheme": a.get("theme", "light")}
            if phone:
                opts["user_agent"] = "Mozilla/5.0 (Linux; Android 15; Pixel 9) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Mobile Safari/537.36"
            cx = b.new_context(**opts)
            pg = cx.new_page()
            try:
                r = pg.goto(a["url"], wait_until="domcontentloaded", timeout=60000)
                if r is not None and r.status >= 400:
                    raise RuntimeError(f"HTTP {r.status}")
                pg.wait_for_timeout(int(a.get("wait", 7) * 1000))
                for sel in a.get("close", []) + [".cn-closeButton", "#centralNotice .cn-close", "button[aria-label='Close banner']"]:      # close a banner or survey the way a visitor would
                    try:
                        loc = pg.locator(sel)
                        for i in range(min(loc.count(), 8)):
                            if loc.nth(i).is_visible():
                                loc.nth(i).click(timeout=2500)
                                pg.wait_for_timeout(900)
                                break
                    except Exception:  # noqa: BLE001, S110
                        pass
                if a.get("scroll"):
                    pg.mouse.wheel(0, a["scroll"])
                    pg.wait_for_timeout(1500)
                marks = pg.evaluate(FIND_JS, a["find"]) if a.get("find") else []
                for f, m in zip(a.get("find", []), marks):
                    if not m:
                        raise RuntimeError(f"text not found on the page: '{f}'")
                pg.screenshot(path=str(out / f"page_{key}.png"))
                res[key] = {"src": f"page_{key}.png", "url": a["url"], "w": W, "h": H, "marks": marks}
                print(f"page {key}: {a['url']} marks {[len(m or []) for m in marks]}")
            finally:
                cx.close()
        b.close()
    return res


def terminal(key: str, a: dict) -> dict:
    cmd = shlex.split(a["run"])
    if cmd[0] not in SAFE_COMMANDS or re.search(r"[;&|`$<>]", a["run"]):
        raise RuntimeError(f"terminal {key}: only a plain command starting with one of {SAFE_COMMANDS} is allowed")
    for k in range(4):
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=90)
        lines = [ln.replace("\t", "  ").rstrip() for ln in (r.stdout or r.stderr).splitlines()]
        need = a.get("need", [])
        if all(any(n in ln for ln in lines) for n in need) and lines:
            break
        time.sleep(5)
    else:
        raise RuntimeError(f"terminal {key}: '{a['run']}' never showed {need}; last output:\n" + "\n".join(lines[-20:]))
    got = {}
    for n, rx in a.get("vars", {}).items():      # e.g. {"ip": "nasa\\.gov\\..*IN\\s+A\\s+([0-9.]+)"}
        hit = next((q for q in (re.search(rx, ln) for ln in lines) if q), None)
        if not hit:
            raise RuntimeError(f"terminal {key}: '{rx}' not found in the output of '{a['run']}'")
        got[n] = hit.group(1)
    if a.get("keep"):
        lines = [ln for ln in lines if any(re.search(k, ln) for k in a["keep"])]
    for rx, n in a.get("few", {}).items():      # keep only the first n of many similar lines
        seen, out = 0, []
        for ln in lines:
            if re.search(rx, ln):
                seen += 1
                if seen > n:
                    continue
            out.append(ln)
        lines = out
    for old, new in a.get("tidy", []):
        lines = [re.sub(old, new, ln) for ln in lines]
    lines = [ln for ln in lines if ln.strip()] if a.get("noblank", True) else lines
    lines = [ln[: a.get("cols", 84)] for ln in lines][: a.get("max", 24)]
    print(f"terminal {key}: {a['run']}\n    " + "\n    ".join(lines))
    return {"run": a.get("show") or a["run"], "lines": lines, "vars": got}


def root_instances() -> list:
    """true positions of the DNS root server instances from root-servers.org: [lat, lon, number of instances]"""
    sites: dict[tuple[float, float], int] = {}
    shown = False
    for letter in "ABCDEFGHIJKLM":
        try:
            d = json.loads(get(f"https://root-servers.org/root/{letter}/json/"))
            rows = next((v for v in d.values() if isinstance(v, list) and v and isinstance(v[0], dict) and "Latitude" in v[0]), [])
            if not shown:
                print("root data fields:", sorted(d), "| one place:", rows[0] if rows else None)
                shown = True
            for i in rows:
                n = next((int(i[k]) for k in ("Instances", "Sites", "Count") if isinstance(i.get(k), int)), 1)
                k = (round(float(i["Latitude"]), 1), round(float(i["Longitude"]), 1))
                sites[k] = sites.get(k, 0) + n
        except Exception as exc:  # noqa: BLE001
            print(f"::warning::root {letter}: {type(exc).__name__}: {str(exc)[:160]}")
    out = [[a, b, n] for (a, b), n in sites.items()]
    print(f"root instances: {sum(x[2] for x in out)} at {len(out)} places")
    return out


DATASETS = {"root-servers": root_instances}


def build(spec_path: Path, out: Path) -> dict:
    g = json.loads(spec_path.read_text(encoding="utf-8"))
    a = g.get("assets", {})
    out.mkdir(parents=True, exist_ok=True)
    m = {"photos": {k: photo(k, v, out) for k, v in a.get("photos", {}).items()}, "pages": pages(a.get("pages", {}), out), "terminals": {k: terminal(k, v) for k, v in a.get("terminals", {}).items()}, "data": {}}
    for k, v in a.get("data", {}).items():
        m["data"][k] = v if isinstance(v, list) else DATASETS[v["source"]]()
        if not m["data"][k]:
            raise RuntimeError(f"data {k} is empty")
    (out / "assets.json").write_text(json.dumps(m, ensure_ascii=False), encoding="utf-8")
    return m


if __name__ == "__main__":
    if sys.argv[1] == "search":
        search([q.strip() for q in sys.argv[2].split(";") if q.strip()], Path(sys.argv[3]))
    else:
        build(Path(sys.argv[2]), Path(sys.argv[3]))
