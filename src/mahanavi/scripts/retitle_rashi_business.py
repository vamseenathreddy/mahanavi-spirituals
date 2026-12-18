"""Gives each live 2027 business Short its OWN title (owner 2026-12-18 15:46 IST: "You kept all title adrustam gattiga only ?").

    python -m mahanavi.scripts.retitle_rashi_business [--apply] [--rashi 2,3,4]

A dry run unless --apply: it only reads the channel and prints, for every rashi from Vrushabha (1) to Meena (11), the video it found, its title now
and the title it would get (content/rashi_business_seo.variant_title plus the channel name). With --apply it changes ONLY the title: the video's
title and the Telugu localization's title. The description, tags, category, languages, thumbnail, playlist, privacy and the English
localization are sent back exactly as YouTube holds them. A rashi with no matching video, or with more than one, is reported and skipped (never
guessed). Running it twice changes nothing the second time. Exit code 0 = fine, 1 = a problem with some rashi, 2 = YouTube's quota or upload
limit is used up (the rest was not tried).
"""
from __future__ import annotations

import argparse
import sys

from mahanavi.config import get_settings
from mahanavi.content import rashi_business_seo as seo_mod
from mahanavi.content.branding import brand_title
from mahanavi.publishers.youtube_shorts_uploader import YouTubeShortsUploader

ALL_RASHIS = list(range(1, 12))           # Mesha (0) keeps its question title
STOP_REASONS = ("quotaExceeded", "uploadLimitExceeded", "rateLimitExceeded")
WRITABLE_SNIPPET = ("title", "description", "tags", "categoryId", "defaultLanguage", "defaultAudioLanguage")


def want_title(rashi: int) -> str:
    own = seo_mod.variant_title(rashi)
    if not own:
        raise ValueError(f"rashi {rashi} has no own title")
    return brand_title(own)


def find_videos(yt, rashis: list[int], max_pages: int = 8) -> dict[int, list[dict]]:
    """rashi -> the uploads whose title carries one of that rashi's needles (the first luck title or the own title). Normally exactly one."""
    uploads = yt.channels().list(part="contentDetails", mine=True).execute()["items"][0]["contentDetails"]["relatedPlaylists"]["uploads"]
    found: dict[int, list[dict]] = {r: [] for r in rashis}
    token = None
    for _ in range(max_pages):
        resp = yt.playlistItems().list(part="snippet,status", playlistId=uploads, maxResults=50, pageToken=token).execute()
        for it in resp.get("items", []):
            title = it["snippet"]["title"]
            for r in rashis:
                if any(n in title for n in seo_mod.needles(r)):
                    found[r].append({"id": it["snippet"]["resourceId"]["videoId"], "title": title, "privacy": it.get("status", {}).get("privacyStatus", "?")})
        token = resp.get("nextPageToken")
        if not token:
            break
    return found


def retitle(yt, video_id: str, new_title: str) -> dict:
    """Change only the title of one video (and the Telugu localization's title). Returns the video as YouTube holds it afterwards."""
    cur = yt.videos().list(part="snippet,localizations", id=video_id).execute()["items"][0]
    sn = cur["snippet"]
    snippet = {k: sn[k] for k in WRITABLE_SNIPPET if k in sn}
    snippet["title"] = new_title
    body: dict = {"id": video_id, "snippet": snippet}
    part = "snippet"
    loc = cur.get("localizations") or {}
    if loc:
        if "te" in loc:
            loc["te"] = {**loc["te"], "title": new_title}
        body["localizations"], part = loc, "snippet,localizations"
    yt.videos().update(part=part, body=body).execute()
    return yt.videos().list(part="snippet,localizations", id=video_id).execute()["items"][0]


def _stop_reason(exc: Exception) -> bool:
    return any(k in str(exc) for k in STOP_REASONS)


def run(yt, rashis: list[int], apply: bool, say=print) -> int:
    say("Mode: APPLY (the titles on YouTube are changed)" if apply else "Mode: DRY RUN (nothing is changed)")
    found = find_videos(yt, rashis)
    changed = already = problems = 0
    for r in rashis:
        name, new = seo_mod.TRANSLIT[r], want_title(r)
        hits = found[r]
        if len(hits) != 1:
            problems += 1
            say(f"Rashi {r} ({name}): PROBLEM, {len(hits)} matching videos on the channel ({', '.join(h['id'] for h in hits) or 'none'}); skipped.")
            continue
        h = hits[0]
        if h["title"] == new:
            already += 1
            say(f"Rashi {r} ({name}) {h['id']}: already has its own title.")
            continue
        say(f"Rashi {r} ({name}) {h['id']} [{h['privacy']}]\n  now: {h['title']}\n  new: {new} ({len(new)} characters)")
        if not apply:
            changed += 1
            continue
        try:
            after = retitle(yt, h["id"], new)
        except Exception as exc:  # noqa: BLE001  one failed update must not hide the rest; a used-up quota stops everything
            problems += 1
            say(f"  FAILED: {type(exc).__name__}: {str(exc)[:200]}")
            if _stop_reason(exc):
                say(f"Stopped: YouTube's quota or upload limit is used up; rashi {r} and the ones after it were not changed.")
                return 2
            continue
        ok = after["snippet"]["title"] == new
        problems += 0 if ok else 1
        changed += 1 if ok else 0
        say("  done: the title on YouTube is now the new one." if ok else f"  CHECK FAILED: YouTube shows '{after['snippet']['title']}'.")
    verb = "changed" if apply else "to change"
    say(f"Summary: {changed} {verb}, {already} already set, {problems} problem(s).")
    return 1 if problems else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--apply", action="store_true", help="really change the titles (without it, a dry run that only reads)")
    ap.add_argument("--rashi", default="", help="only these rashis, 1 to 11, separated by commas (default: all eleven)")
    a = ap.parse_args(argv)
    try:
        rashis = [int(x) for x in a.rashi.replace(" ", "").split(",") if x] or ALL_RASHIS
    except ValueError:
        print("::error::--rashi takes numbers 1 to 11 separated by commas.", file=sys.stderr)
        return 1
    if any(r not in ALL_RASHIS for r in rashis):
        print("::error::--rashi takes numbers 1 to 11 (Mesha keeps its title).", file=sys.stderr)
        return 1
    yt = YouTubeShortsUploader(get_settings())._build_service()  # noqa: SLF001
    return run(yt, rashis, a.apply)


if __name__ == "__main__":
    sys.exit(main())
