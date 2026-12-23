"""The read-only Meta key check: what it reports, and that no token is ever in it."""
from __future__ import annotations

from channels.engine import meta

KEY = "SYSTEM-KEY-VALUE"
POSTING = "PAGE-TOKEN-VALUE"


def fake_get(scopes=meta.NEEDED, expires=0, pages=None):
    page = {"id": "11", "name": meta.PAGE_NAME, "tasks": ["CREATE_CONTENT"],
            "instagram_business_account": {"id": "22", "username": "mahanavispirituals"}}

    def get(path, token, **params):
        if path == "me":
            return {"id": "9", "name": "poster"}
        if path == "debug_token":
            return {"data": {"scopes": list(scopes), "expires_at": expires}}
        if path == "me/accounts":
            return {"data": [page] if pages is None else pages}
        if path == "11":
            return {"access_token": POSTING}
        if path == "22/content_publishing_limit":
            assert token == POSTING
            return {"data": [{"quota_usage": 0, "config": {"quota_total": 100}}]}
        raise AssertionError(path)

    return get


def text(result):
    report, problems = result
    return "\n".join(report + problems)


def test_a_good_key_has_no_problems_and_prints_no_token():
    report, problems = meta.check(KEY, get=fake_get())
    assert problems == []
    assert "Instagram: @mahanavispirituals" in report
    assert "key expiry: never" in report
    assert KEY not in text((report, problems)) and POSTING not in text((report, problems))


def test_missing_permission_and_expiry_are_named():
    scopes = [p for p in meta.NEEDED if p != "instagram_content_publish"]
    _, problems = meta.check(KEY, get=fake_get(scopes=scopes, expires=1_800_000_000))
    assert any("instagram_content_publish" in p for p in problems)
    assert any("expiry date" in p for p in problems)


def test_page_not_assigned_is_reported():
    _, problems = meta.check(KEY, get=fake_get(pages=[{"id": "5", "name": "Other"}]))
    assert problems == [f"the key cannot see the Page '{meta.PAGE_NAME}' (it sees: Other)"]


def test_cli_without_the_secret(monkeypatch, capsys):
    monkeypatch.delenv(meta.TOKEN_ENV, raising=False)
    assert meta.main(["check"]) == 2
    assert "not set" in capsys.readouterr().out
