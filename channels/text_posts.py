"""The daily "నేటి రాశి ఫలాలు" and "నేటి ముహూర్తాలు" posts as plain text cards (owner 2026-12-29, from 30 Dec:
"same old text format, no animation, no video, only text" on all three).

YouTube takes no picture or text posts through its API, so it gets the card held still as a Short with the music.
The Facebook Page and Instagram get the card as a photo post, with every line in the caption as text.

    python -m channels.text_posts --caption CAPTION.txt --url PUBLIC_JPG_ADDRESS
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import subprocess
import sys
import time
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

from channels.engine import meta

FIRST_DAY = dt.date(2026, 12, 30)  # 29 Dec already went out as animations
BOTTOM = {"rasi": 1710, "muhurta": 1530}  # where each card's words end, on the 1080 x 1920 card
FEED = (1080, 1350)  # the tallest picture an Instagram post takes


def still_card(kind: str, day: dt.date, out: Path) -> Path:
    """The old card with nothing on it moving: the travelling light on the borders is switched off."""
    if kind == "rasi":
        from mahanavi.video import rashi_daily_card as card
    else:
        from mahanavi.video import muhurta_today_card as card
    layers = dict(card.layers(day))
    layers["boxes"] = [dict(b, border=np.zeros_like(b["border"]), **({"bm": np.zeros_like(b["bm"])} if "bm" in b else {}))
                       for b in layers["boxes"]]
    out.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(card.frame(layers, 0.0)).save(out, quality=93, subsampling=0)
    return out


def still_video(picture: Path, out: Path, seconds: float = 10.0) -> Path:
    from mahanavi.config import get_settings
    from mahanavi.video import rashi_business_anim as A

    wav = out.with_suffix(".mix.wav")
    A._write_wav(wav, A._mix([], get_settings().alert_short_music_path, seconds, False))  # noqa: SLF001  music only
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", str(picture), "-i", str(wav),
                    "-t", f"{seconds}", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "18",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    wav.unlink(missing_ok=True)
    return out


def feed_picture(kind: str, picture: Path, out: Path) -> Path:
    """The same card inside 4:5: the empty bottom is cut off and the sides are filled with its own blurred colours."""
    card = Image.open(picture).convert("RGB").crop((0, 0, 1080, BOTTOM[kind]))
    back = card.resize(FEED).filter(ImageFilter.GaussianBlur(30))
    scale = min(FEED[0] / card.width, FEED[1] / card.height)
    front = card.resize((round(card.width * scale), round(card.height * scale)), Image.LANCZOS)
    back.paste(front, ((FEED[0] - front.width) // 2, (FEED[1] - front.height) // 2))
    back.save(out, quality=93, subsampling=0)
    return out


def prepare(kind: str, picture: Path, title: str, description: str) -> None:
    """Leave the photo and its caption beside the card for the Facebook and Instagram step."""
    folder = picture.parent
    feed_picture(kind, picture, folder / "text_feed.jpg")
    (folder / "text_caption.txt").write_text(meta.social_caption(title, description), encoding="utf-8")


def _on_page(page: str, posting: str, title: str, call) -> bool:
    rows = call("GET", f"{meta.GRAPH}/{page}/published_posts", posting, {"fields": "message", "limit": "25"}).get("data") or []
    return any((r.get("message") or "").split("\n")[0].strip() == title for r in rows)


def _instagram(ig: str, posting: str, url: str, caption: str, call, sleep) -> str:
    box = call("POST", f"{meta.GRAPH}/{ig}/media", posting, {"image_url": url, "caption": caption}).get("id")
    if not box:
        raise meta.MetaError("Instagram did not take the picture")
    for _ in range(meta.POLLS):
        status = call("GET", f"{meta.GRAPH}/{box}", posting, {"fields": "status_code"}).get("status_code")
        if status == "FINISHED":
            break
        if status in ("ERROR", "EXPIRED"):
            raise meta.MetaError("Instagram could not process the picture")
        sleep(5)
    media = call("POST", f"{meta.GRAPH}/{ig}/media_publish", posting, {"creation_id": box}).get("id")
    if not media:
        raise meta.MetaError("Instagram did not publish the picture")
    return media


def post_photo(url: str, caption: str, token: str, say=print, get=meta.get, call=meta.call, sleep=time.sleep) -> int:
    """One photo on the Page and on Instagram. Returns how many failed. A first line already there is left alone."""
    title = caption.split("\n")[0].strip()
    where = meta.targets(token, get)
    page, ig, posting = where["page"], where["instagram"], where["token"]
    failed = 0
    for name in ("facebook", "instagram"):
        if name == "facebook" and meta.facebook_paused():
            say("facebook: paused by the owner, nothing sent")
            continue
        try:
            if name == "instagram" and not ig:
                raise meta.MetaError("no account is linked")
            try:
                seen = _on_page(page, posting, title, call) if name == "facebook" else meta.on_instagram(ig, posting, title, call)
            except meta.MetaError as err:
                say(f"{name}: could not read the newest posts ({err}); posting anyway")
                seen = False
            if seen:
                say(f"{name}: already posted, skipped")
                continue
            if name == "facebook":
                made = call("POST", f"{meta.GRAPH}/{page}/photos", posting, {"url": url, "caption": caption})
                if not made.get("id"):
                    raise meta.MetaError("Facebook did not take the picture")
                say(f"facebook: posted https://www.facebook.com/{made.get('post_id') or made['id']}")
            else:
                say(f"instagram: posted (media {_instagram(ig, posting, url, caption, call, sleep)})")
        except meta.MetaError as err:
            failed += 1
            say(f"::warning::{name} failed: {err}")
    return failed


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--caption", required=True, type=Path)
    ap.add_argument("--url", required=True)
    a = ap.parse_args(argv)
    token = os.environ.get(meta.TOKEN_ENV, "").strip()
    if not token:
        print(f"::error::{meta.TOKEN_ENV} is not set")
        return 2
    try:
        return 1 if post_photo(a.url, a.caption.read_text(encoding="utf-8"), token) else 0
    except meta.MetaError as err:
        print(f"::error::Facebook and Instagram skipped: {err}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
