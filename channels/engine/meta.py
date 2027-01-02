"""Facebook Page and Instagram access for the Mahanavi Spirituals Shorts.

The key is a Meta system-user token (GitHub secret META_SYSTEM_TOKEN). The repo
is public, so its Actions logs are public too: this module prints names and
permission names only, never a token, a URL or a whole response. Tokens travel
in the Authorization header. The one call that has to carry the key in its URL
(debug_token) reports only the result.

Reels are sent straight from the rendered file (Meta's resumable upload), so
nothing has to be hosted anywhere. Standard library only, so a workflow can run
the check without installing anything.
"""
from __future__ import annotations

import json
import os
import subprocess
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

from channels.engine.reels import ASK

VERSION = "v25.0"
GRAPH = f"https://graph.facebook.com/{VERSION}"
RUPLOAD = "https://rupload.facebook.com"
VIDEO_GRAPH = f"https://graph-video.facebook.com/{VERSION}"  # Page videos of any length are published here
EDIT_GRAPH = "https://graph.facebook.com/v27.0"  # from v27.0 a post can be given the "AI info" label afterwards
CAPTION_LIMIT = 2200  # Instagram's limit; Facebook takes more
MAX_HASHTAGS = 5
HASHTAGS = ("#MahanaviSpirituals", "#Telugu")
POLLS, POLL_SECONDS = 20, 15  # five minutes for Meta to process a video
TRIES, RETRY_SECONDS = 3, 30  # Instagram uploads: tries, and the wait after a failed one
TOKEN_ENV = "META_SYSTEM_TOKEN"
PAGE_NAME = os.environ.get("META_PAGE_NAME") or "Mahanavi Spirituals"
NEEDED = (
    "pages_show_list", "pages_read_engagement", "pages_manage_posts",
    "instagram_basic", "instagram_content_publish", "ads_read", "business_management",
)
if os.environ.get("META_PAGE_NAME"):  # another Page's key: posting only, no ad reading
    NEEDED = tuple(p for p in NEEDED if p != "ads_read")
IST = timezone(timedelta(hours=5, minutes=30))
PAGE_FIELDS = "id,name,tasks,instagram_business_account{id,username}"


class MetaError(RuntimeError):
    """A failed Meta call. The message never holds a token or a URL."""


def _reason(err) -> str:
    try:
        info = json.load(err)
        detail = info.get("error") or info.get("debug_info") or {}
        return f"{detail.get('code') or detail.get('type')}: {detail.get('message', '')}".strip()
    except (ValueError, OSError, AttributeError):
        return "no detail"


def call(method: str, url: str, token: str, params: dict | None = None,
         body: bytes | None = None, headers: dict | None = None, timeout: int = 60) -> dict:
    """One request to Meta; returns the decoded JSON."""
    query = urllib.parse.urlencode(params or {})
    head = {"Authorization": f"Bearer {token}", **(headers or {})}
    data = body
    if query and method == "GET":
        url = f"{url}?{query}"
    elif query and body is None:
        data = query.encode()
    req = urllib.request.Request(url, data=data, headers=head, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as err:
        raise MetaError(f"HTTP {err.code} {_reason(err)}") from None
    except (urllib.error.URLError, TimeoutError, ValueError) as err:
        raise MetaError(f"no usable answer: {getattr(err, 'reason', type(err).__name__)}") from None


def get(path: str, token: str, **params) -> dict:
    return call("GET", f"{GRAPH}/{path}", token, params)


def mask(secret: str) -> None:
    """Ask GitHub Actions to hide a derived token if anything ever echoes it."""
    if secret and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{secret}", flush=True)


def page_token(page_id: str, token: str, get=get) -> str:
    derived = get(page_id, token, fields="access_token").get("access_token", "")
    if not derived:
        raise MetaError("no Page posting token came back")
    mask(derived)
    return derived


def check(token: str, get=get) -> tuple[list[str], list[str]]:
    """What the key can do, read only: (report lines, problems)."""
    report: list[str] = []
    problems: list[str] = []
    me = get("me", token, fields="id,name")
    report.append(f"key belongs to: {me.get('name')}")

    granted, expires = None, None
    try:
        info = get("debug_token", token, input_token=token).get("data") or {}
        granted = set(info.get("scopes") or []) or None
        expires = info.get("expires_at")
    except MetaError as err:
        report.append(f"key details not readable: {err}")
    if expires == 0:
        report.append("key expiry: never")
    elif expires:
        report.append(f"key expiry: {datetime.fromtimestamp(expires, IST):%d %b %Y}")
        problems.append("the key has an expiry date; it was meant to be 'Never'")

    if granted is None:
        try:
            rows = get("me/permissions", token).get("data") or []
            granted = {r["permission"] for r in rows if r.get("status") == "granted"}
        except MetaError as err:
            report.append(f"permission list not readable: {err}")
    if granted is not None:
        report.append("permissions: " + ", ".join(sorted(granted)))
        missing = [p for p in NEEDED if p not in granted]
        if missing:
            problems.append("missing permission: " + ", ".join(missing))

    pages = get("me/accounts", token, fields=PAGE_FIELDS).get("data") or []
    page = next((p for p in pages if p.get("name") == PAGE_NAME), None)
    if page is None:
        seen = ", ".join(str(p.get("name")) for p in pages) or "no Pages"
        problems.append(f"the key cannot see the Page '{PAGE_NAME}' (it sees: {seen})")
        return report, problems
    tasks = page.get("tasks") or []
    report.append(f"Facebook Page: {page['name']} (tasks: {', '.join(tasks) or 'not listed'})")
    if tasks and "CREATE_CONTENT" not in tasks:
        problems.append("the key may not post on the Page (no CREATE_CONTENT task)")
    posting = token
    try:
        posting = page_token(page["id"], token, get)
        report.append("Page posting token: available")
    except MetaError as err:
        problems.append(f"Page posting token not available: {err}")

    insta = page.get("instagram_business_account")
    if not insta:
        problems.append("the key sees no Instagram account linked to the Page")
        return report, problems
    report.append(f"Instagram: @{insta.get('username')}")
    try:
        rows = get(f"{insta['id']}/content_publishing_limit", posting,
                   fields="quota_usage,config").get("data") or [{}]
        total = (rows[0].get("config") or {}).get("quota_total", "?")
        report.append(f"Instagram API posts in the last 24 h: {rows[0].get('quota_usage', '?')} of {total}")
    except MetaError as err:
        problems.append(f"Instagram publishing check failed: {err}")
    return report, problems


# Sentences asking for likes, shares, comments or tags (Telugu or English): Meta's "engagement bait".
BAIT = re.compile("(లైక్|షేర్|కామెంట్|ట్యాగ్)[\\s,\u200c]*(చేయ|చెయ|చేసి)|కామెంట్[\\s\u200c]*(లో|ల్లో|రూపంలో)"
                  r"|\bcomment (your|below|if|with|yes)\b|\bin the comments\b|\bshare (this|it|with|now|to)\b"
                  r"|\blike,? (and |& )?share\b|\btag (a|your|someone)\b|\blike this (video|reel|post)\b", re.I)


def _no_bait(line: str) -> str | None:
    """the line without its engagement-bait sentences; None when nothing is left"""
    if not BAIT.search(line):
        return line
    kept = [s for s in re.split(r"(?<=[.!?🙏])\s+", line) if not BAIT.search(s)]
    return " ".join(kept).rstrip() or None


def social_caption(title: str, description: str, tags: tuple[str, ...] = HASHTAGS,
                   limit: int = CAPTION_LIMIT) -> str:
    """The YouTube title and description, fitted to Facebook and Instagram.

    Lines asking to subscribe or ring the bell and the trailing keyword list make
    no sense there, and sentences asking for likes, shares or comments are
    engagement bait, so they go. A line asking to follow goes before the hashtags,
    at most five hashtags stay, and whole lines are cut to fit.
    """
    lines = []
    for line in description.splitlines():
        low = line.lower()
        if "subscribe" in low or "bell icon" in low or "సబ్\u200cస్క్రైబ్" in line or "బెల్ ఐకాన్" in line:
            continue
        if line.count(",") >= 4 and not line.rstrip().endswith((".", "?", "!", "🙏")):
            continue
        kept = _no_bait(line.rstrip())
        if kept is not None:
            lines.append(kept)
    body = "\n".join(lines).strip()
    while "\n\n\n" in body:
        body = body.replace("\n\n\n", "\n\n")
    used = sum(word.startswith("#") for word in f"{title} {body}".split())
    extra = " ".join([t for t in tags if t not in body][: max(MAX_HASHTAGS - used, 0)])
    ask = "" if ASK in body else f"{ASK} \U0001F64F"
    room = limit - len(title) - len(ask) - len(extra) - 6
    if len(body) > room:
        body = body[: body.rfind("\n", 0, room + 1)].rstrip()
    return "\n\n".join(part for part in (title.strip(), body, ask, extra) if part)


def targets(token: str, get=get) -> dict:
    """The Page, its posting token and the linked Instagram account."""
    pages = get("me/accounts", token, fields=PAGE_FIELDS).get("data") or []
    page = next((p for p in pages if p.get("name") == PAGE_NAME), None)
    if page is None:
        raise MetaError(f"the key cannot see the Page '{PAGE_NAME}'")
    return {"page": page["id"], "token": page_token(page["id"], token, get),
            "instagram": (page.get("instagram_business_account") or {}).get("id", "")}


def _label(ai: bool) -> dict:
    """Meta requires the label on a realistic AI voice or picture; it can only be set while posting."""
    return {"is_ai_generated": "true"} if ai else {}


def on_facebook(page_id: str, posting: str, title: str, call=call) -> bool:
    rows = call("GET", f"{GRAPH}/{page_id}/video_reels", posting,
                {"fields": "description", "limit": "25"}).get("data") or []
    return any((row.get("description") or "").split("\n")[0].strip() == title for row in rows)


def on_instagram(ig_id: str, posting: str, title: str, call=call) -> bool:
    rows = call("GET", f"{GRAPH}/{ig_id}/media", posting,
                {"fields": "caption", "limit": "25"}).get("data") or []
    return any((row.get("caption") or "").split("\n")[0].strip() == title for row in rows)


def recent(token: str, look: str = "", get=get, limit: int = 6) -> list[str]:
    """The newest Reels on the Page and on Instagram (first caption line and link), read only.
    look: a Facebook video id whose state should be shown too."""
    where = targets(token, get)
    out: list[str] = []
    for name, ident, edge, field in (("facebook", where["page"], "video_reels", "description"),
                                     ("instagram", where["instagram"], "media", "caption")):
        try:
            rows = get(f"{ident}/{edge}", where["token"], limit=limit,
                       fields=f"id,{field}" + (",permalink,is_ai_generated" if name == "instagram" else "")).get("data") or []
        except MetaError as err:
            out.append(f"{name}: not readable ({err})")
            continue
        for row in rows:
            link = row.get("permalink") or f"https://www.facebook.com/reel/{row.get('id')}"
            label = " | AI info" if row.get("is_ai_generated") else ""
            out.append(f"{name}: {link} | {(row.get(field) or '').split(chr(10))[0][:80]}{label}")
        out.append(f"{name}: {len(rows)} listed")
    if look.isdigit():
        try:
            state = get(look, where["token"], fields="status,published,permalink_url")
            out.append(f"video {look}: {json.dumps(state.get('status'))[:400]} published={state.get('published')}")
        except MetaError as err:
            out.append(f"video {look}: {err}")
    return out


def _send_file(url: str, video: Path, posting: str, call=call) -> None:
    if not url.startswith(RUPLOAD + "/"):
        raise MetaError("unexpected upload address")  # the token only goes to Meta
    data = video.read_bytes()
    answer = call("POST", url, posting, body=data, timeout=600,
                  headers={"Authorization": f"OAuth {posting}", "offset": "0", "file_size": str(len(data))})
    if not answer.get("success"):
        raise MetaError("the video was not accepted")


def facebook_reel(video: Path, caption: str, page_id: str, posting: str, call=call, sleep=time.sleep,
                  ai: bool = False, thumb: Path | None = None) -> str:
    """Publish a Page Reel; returns its link. ai: put Meta's "AI info" label on it."""
    edge = f"{GRAPH}/{page_id}/video_reels"
    start = call("POST", edge, posting, {"upload_phase": "start"})
    video_id = start.get("video_id")
    if not video_id:
        raise MetaError("Facebook did not open an upload")
    _send_file(start.get("upload_url", ""), video, posting, call)
    call("POST", edge, posting, {"upload_phase": "finish", "video_id": video_id,
                                 "video_state": "PUBLISHED", "description": caption, **_label(ai)})
    link = f"https://www.facebook.com/reel/{video_id}"
    for _ in range(POLLS):
        try:
            status = call("GET", f"{GRAPH}/{video_id}", posting, {"fields": "status"}).get("status") or {}
        except MetaError:  # a new video is not always readable at once; it is already sent
            sleep(POLL_SECONDS)
            continue
        phases = [status.get(k) or {} for k in ("processing_phase", "publishing_phase")]
        if status.get("video_status") == "error" or any(p.get("status") == "error" for p in phases):
            raise MetaError("Facebook could not process the video")
        if status.get("video_status") == "ready" or phases[1].get("status") == "complete":
            if thumb:
                facebook_cover(video_id, thumb, posting, call)
            return link
        sleep(POLL_SECONDS)
    return f"{link} (still processing)"


def facebook_cover(video_id: str, picture: Path, posting: str, call=call, say=print) -> None:
    """Show our own picture as the video's thumbnail. The video is already up: a refusal is only reported."""
    mark = "mahanavi-cover-boundary"
    body = (f'--{mark}\r\nContent-Disposition: form-data; name="is_preferred"\r\n\r\ntrue\r\n'
            f'--{mark}\r\nContent-Disposition: form-data; name="source"; filename="cover.jpg"\r\n'
            "Content-Type: image/jpeg\r\n\r\n").encode() + picture.read_bytes() + f"\r\n--{mark}--\r\n".encode()
    try:
        call("POST", f"{GRAPH}/{video_id}/thumbnails", posting, body=body,
             headers={"Content-Type": f"multipart/form-data; boundary={mark}"})
        say("facebook: cover set")
    except MetaError as err:
        say(f"::warning::facebook: the cover was not taken: {err}")


def among_page_videos(page_id: str, posting: str, title: str, call=call) -> bool:
    """Is a video with this first line already on the Page, as a Reel or as a longer video?"""
    read = 0
    for edge in ("video_reels", "videos"):
        try:
            rows = call("GET", f"{GRAPH}/{page_id}/{edge}", posting,
                        {"fields": "description", "limit": "25"}).get("data") or []
        except MetaError:
            continue
        read += 1
        if any((row.get("description") or "").split("\n")[0].strip() == title for row in rows):
            return True
    if not read:
        raise MetaError("the Page's videos could not be read")
    return False


def facebook_video(url: str, caption: str, page_id: str, posting: str, call=call, sleep=time.sleep,
                   ai: bool = False, say=print, thumb: Path | None = None) -> str:
    """Publish a Page video of any length from its public address (Facebook shows it as a Reel); returns its link.

    The Reels upload stops at 90 seconds. This way takes the "AI info" label only as an edit of the post, and Meta
    refused that edit on a public post (27 Dec 2026) but took it on an unpublished one. So an AI video goes up
    unpublished, is labelled, and only then published; if either step fails it is removed again.
    """
    params = {"file_url": url, "description": caption} | ({"published": "false"} if ai else {})
    made = call("POST", f"{VIDEO_GRAPH}/{page_id}/videos", posting, params, timeout=600)
    video_id = made.get("id")
    if not video_id:
        raise MetaError("Facebook did not take the video")
    link = f"https://www.facebook.com/reel/{video_id}"

    def give_up(why: str) -> MetaError:
        try:
            call("DELETE", f"{GRAPH}/{video_id}", posting)
        except MetaError as err:
            say(f"facebook: the unused upload could not be removed: {err}")
        return MetaError(why)

    labelled, state, post = not ai, "", ""
    for _ in range(POLLS):
        try:
            info = call("GET", f"{GRAPH}/{video_id}", posting, {"fields": "status,post_id"})
        except MetaError:  # a new video is not always readable at once; it is already sent
            sleep(POLL_SECONDS)
            continue
        state = (info.get("status") or {}).get("video_status") or ""
        if state == "error":
            raise give_up("Facebook could not process the video")
        found = str(info.get("post_id") or "")
        if found:
            post = found if "_" in found else f"{page_id}_{found}"
        if not labelled and post:
            try:
                labelled = bool(call("POST", f"{EDIT_GRAPH}/{post}", posting,
                                     {"is_ai_generated": "true"}).get("success"))
            except MetaError as err:
                say(f"facebook: the AI label was not taken yet: {err}")
        if state == "ready" and labelled:
            break
        sleep(POLL_SECONDS)
    if ai:
        if not labelled:
            raise give_up('the "AI info" label could not be set')
        try:
            call("POST", f"{EDIT_GRAPH}/{post}", posting, {"is_published": "true"})
        except MetaError as err:
            try:
                public = call("GET", f"{GRAPH}/{video_id}", posting, {"fields": "published"}).get("published")
            except MetaError:
                public = False
            if not public:
                raise give_up(f"the labelled video could not be published: {err}") from err
    if thumb and state == "ready":
        facebook_cover(video_id, thumb, posting, call, say)
    return link if state == "ready" else f"{link} (still processing)"


# Owner 2026-12-30: no Facebook posting until the time written in this file (Facebook was refusing for too many
# posts). Instagram and YouTube carry on. After that time, or without the file, Facebook posts again.
PAUSE_FILE = Path(__file__).with_name("facebook_pause.txt")


def facebook_paused(now: datetime | None = None) -> bool:
    try:
        until = datetime.fromisoformat(PAUSE_FILE.read_text(encoding="utf-8").strip())
    except (OSError, ValueError):
        return False
    return (now or datetime.now(timezone.utc)) < until


def post_full(url: str, caption: str, token: str, say=print, get=get, call=call, sleep=time.sleep,
              ai: bool = False, thumb: Path | None = None) -> bool:
    """The whole video on the Page, past the 90 seconds a Reel upload allows.

    True: it is there (or may be, so nothing else should be posted). False: nothing was published.
    """
    title = caption.split("\n")[0].strip()
    if facebook_paused():
        say("facebook: paused by the owner, nothing sent")
        return True  # so the shorter cut is not tried either
    try:
        where = targets(token, get)
    except MetaError as err:
        say(f"::warning::facebook, the whole video: {err}")
        return False
    page, posting = where["page"], where["token"]
    try:
        if among_page_videos(page, posting, title, call):
            say("facebook: already posted, skipped")
            return True
    except MetaError as err:
        say(f"facebook: could not read the newest posts ({err}); posting anyway")
    try:
        say(f"facebook: posted {facebook_video(url, caption, page, posting, call, sleep, ai, say, thumb)}")
        return True
    except MetaError as err:
        say(f"::warning::facebook would not take the whole video: {err}")
        if str(err).startswith("no usable answer"):  # the request may have arrived all the same
            try:
                return among_page_videos(page, posting, title, call)
            except MetaError:
                return True
        return False


def _ready_container(video: Path, caption: str, ig_id: str, posting: str, call, sleep, ai: bool, url: str,
                     cover: str = "") -> str:
    """An Instagram container with the video processed: uploaded from the file, or fetched from url."""
    source = {"video_url": url} if url else {"upload_type": "resumable"}
    made = call("POST", f"{GRAPH}/{ig_id}/media", posting,
                {"media_type": "REELS", "caption": caption, "share_to_feed": "true", **source,
                 **({"cover_url": cover} if cover else {}), **_label(ai)})
    container = made.get("id")
    if not container:
        raise MetaError("Instagram did not open an upload")
    if not url:
        _send_file(f"{RUPLOAD}/ig-api-upload/{VERSION}/{container}", video, posting, call)
    for _ in range(POLLS):
        status = call("GET", f"{GRAPH}/{container}", posting, {"fields": "status_code,status"})
        if status.get("status_code") == "FINISHED":
            return container
        if status.get("status_code") in ("ERROR", "EXPIRED"):
            raise MetaError(f"Instagram could not process the video: {status.get('status', '')}")
        sleep(POLL_SECONDS)
    raise MetaError("Instagram was still processing the video after five minutes")


def instagram_reel(video: Path, caption: str, ig_id: str, posting: str, call=call, sleep=time.sleep,
                   ai: bool = False, url: str = "", cover: str = "") -> str:
    """Publish an Instagram Reel; returns its link. ai: put Meta's "AI info" label on it.

    When a public address of the same video is given (url), Instagram is first asked to fetch it: its upload
    server has often refused good files here. The file itself is then uploaded up to three times, each with a
    new container. Publishing itself is done once: nothing goes up twice.
    cover: public address of a JPEG to show as the Reel's cover. If every try with it fails, one more goes without.
    """
    ways = ([(url, cover)] if url else []) + [("", cover)] * TRIES + ([("", "")] if cover else [])
    for attempt, (way, picture) in enumerate(ways, 1):
        try:
            container = _ready_container(video, caption, ig_id, posting, call, sleep, ai, way, picture)
            break
        except MetaError:
            if attempt == len(ways):
                raise
            sleep(RETRY_SECONDS * attempt)
    media = call("POST", f"{GRAPH}/{ig_id}/media_publish", posting, {"creation_id": container}).get("id")
    if not media:
        raise MetaError("Instagram did not publish the Reel")
    try:
        return call("GET", f"{GRAPH}/{media}", posting, {"fields": "permalink"}).get("permalink") or media
    except MetaError:
        return media  # it is published; only the link could not be read


STORY_SECONDS = 59.5  # a Story takes 3 to 60 seconds


def story_cut(video: Path) -> Path:
    """The video itself when it fits a Story, else a smaller copy of its first 59 seconds (never sped up)."""
    try:
        seconds = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                        str(video)], capture_output=True, text=True, check=True).stdout)
        if seconds <= 60 and video.stat().st_size <= 15_000_000:
            return video
        cut = video.with_name(f"story_{video.name}")
        # Encoded afresh and kept small: Instagram's upload server refused a plain stream-copy cut.
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-t", str(STORY_SECONDS), "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "23", "-maxrate", "1800k", "-bufsize", "3600k", "-pix_fmt",
                        "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(cut)], check=True)
        return cut
    except (OSError, ValueError, subprocess.CalledProcessError) as err:
        raise MetaError(f"the video could not be cut for a Story ({type(err).__name__})") from None


def story(name: str, video: Path, ident: str, posting: str, call=call, sleep=time.sleep, ai: bool = False) -> None:
    """Put the video on the Facebook Page's or Instagram's Story. name: "facebook" or "instagram"."""
    clip = story_cut(video)
    if name == "facebook":
        edge = f"{GRAPH}/{ident}/video_stories"
        start = call("POST", edge, posting, {"upload_phase": "start"})
        video_id = start.get("video_id")
        if not video_id:
            raise MetaError("Facebook did not open an upload")
        _send_file(start.get("upload_url", ""), clip, posting, call)
        if not call("POST", edge, posting, {"upload_phase": "finish", "video_id": video_id}).get("success"):
            raise MetaError("Facebook did not publish the Story")
        return
    for attempt in range(1, TRIES + 1):
        try:
            made = call("POST", f"{GRAPH}/{ident}/media", posting,
                        {"media_type": "STORIES", "upload_type": "resumable", **_label(ai)})
            container = made.get("id")
            if not container:
                raise MetaError("Instagram did not open an upload")
            _send_file(f"{RUPLOAD}/ig-api-upload/{VERSION}/{container}", clip, posting, call)
            for _ in range(POLLS):
                status = call("GET", f"{GRAPH}/{container}", posting, {"fields": "status_code,status"})
                if status.get("status_code") in ("FINISHED", "ERROR", "EXPIRED"):
                    break
                sleep(POLL_SECONDS)
            if status.get("status_code") != "FINISHED":
                raise MetaError(f"Instagram could not process the Story: {status.get('status', '')}")
            break
        except MetaError:
            if attempt == TRIES:
                raise
            sleep(RETRY_SECONDS * attempt)
    if not call("POST", f"{GRAPH}/{ident}/media_publish", posting, {"creation_id": container}).get("id"):
        raise MetaError("Instagram did not publish the Story")


def add_story(name: str, video: Path, ident: str, posting: str, say=print, call=call, sleep=time.sleep,
              ai: bool = False) -> bool:
    """story(), but a refusal is only reported: the post itself is already up."""
    try:
        story(name, video, ident, posting, call, sleep, ai)
        say(f"{name}: story added")
        return True
    except MetaError as err:
        say(f"::warning::{name}: the Story was not added: {err}")
        return False


def post(video: Path, caption: str, token: str, to: tuple[str, ...] = ("facebook", "instagram"),
         say=print, get=get, call=call, sleep=time.sleep, ai: bool = False, url: str = "", cover: str = "",
         thumb: Path | None = None, stories: bool = False) -> int:
    """Put one video on the Page and on Instagram. Returns how many of them failed.

    One failing does not stop the other, and a Reel whose first line is already
    among the newest posts is left alone, so a re-run cannot post it twice.
    """
    if not video.is_file() or video.stat().st_size == 0:
        say(f"::warning::no video at {video}")
        return len(to)
    title = caption.split("\n")[0].strip()
    try:
        where = targets(token, get)
    except MetaError as err:
        say(f"::warning::Facebook and Instagram skipped: {err}")
        return len(to)
    plan = {"facebook": (where["page"], on_facebook, facebook_reel),
            "instagram": (where["instagram"], on_instagram, instagram_reel)}
    failed = 0
    for name in to:
        if name == "facebook" and facebook_paused():
            say("facebook: paused by the owner, nothing sent")
            continue
        ident, seen, publish = plan[name]
        try:
            if not ident:
                raise MetaError("no account is linked")
            try:
                if seen(ident, where["token"], title, call):
                    say(f"{name}: already posted, skipped")
                    continue
            except MetaError as err:
                say(f"{name}: could not read the newest posts ({err}); posting anyway")
            extra = {k: v for k, v in (("url", url), ("cover", cover)) if v and name == "instagram"}
            if thumb and name == "facebook":
                extra["thumb"] = thumb
            say(f"{name}: posted {publish(video, caption, ident, where['token'], call, sleep, ai, **extra)}")
        except MetaError as err:
            failed += 1
            say(f"::warning::{name} failed: {err}")
            continue
        if stories:  # owner, 2 Jan 2027: every new video goes on the Stories too
            add_story(name, video, ident, where["token"], say, call, sleep, ai)
    return failed


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if not argv or argv[0] not in ("check", "recent"):
        print("usage: python -m channels.engine.meta check | recent [facebook video id]")
        return 2
    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token:
        print(f"{TOKEN_ENV} is not set")
        return 2
    try:
        if argv[0] == "recent":
            print("\n".join(recent(token, argv[1] if len(argv) > 1 else "")))
            return 0
        report, problems = check(token)
    except MetaError as err:
        print(f"META CHECK: FAILED ({err})")
        return 1
    for line in report:
        print(line)
    for line in problems:
        print(f"PROBLEM: {line}")
    print("META CHECK: OK" if not problems else "META CHECK: NEEDS A FIX")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
