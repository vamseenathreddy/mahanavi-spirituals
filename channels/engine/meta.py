"""Facebook Page and Instagram access for the Mahanavi Spirituals Shorts.

The key is a Meta system-user token (GitHub secret META_SYSTEM_TOKEN). The repo
is public, so its Actions logs are public too: this module prints names and
permission names only, never a token, a URL or a whole response. Tokens travel
in the Authorization header. The one call that has to carry the key in its URL
(debug_token) reports only the result.

Standard library only, so a workflow can run it without installing anything.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

GRAPH = "https://graph.facebook.com/v25.0"
TOKEN_ENV = "META_SYSTEM_TOKEN"
PAGE_NAME = "Mahanavi Spirituals"
NEEDED = (
    "pages_show_list", "pages_read_engagement", "pages_manage_posts",
    "instagram_basic", "instagram_content_publish", "ads_read", "business_management",
)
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


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv != ["check"]:
        print("usage: python -m channels.engine.meta check")
        return 2
    token = os.environ.get(TOKEN_ENV, "").strip()
    if not token:
        print(f"{TOKEN_ENV} is not set")
        return 2
    try:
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
