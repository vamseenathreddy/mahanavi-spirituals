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


DESCRIPTION = """First line of the description.

మేష రాశి: శుభం జూలై, ఆగస్టు | జాగ్రత్త ఏప్రిల్, డిసెంబర్
మీ రాశి ఫలితాల కోసం ఛానల్ సబ్\u200cస్క్రైబ్ చేసి, ఆల్ నోటిఫికేషన్స్ బెల్ ఐకాన్ నొక్కండి.

A closing sentence.
మీ జన్మ రాశి ఏదో కామెంట్ చేయండి.
ఇంట్లో వాళ్లకు షేర్ చేయండి, లైక్ చేయండి.
A general guide by Moon sign. Comment your rashi and share with your family.

keyword one, keyword two, keyword three, keyword four, keyword five"""


def test_caption_drops_youtube_lines_and_keeps_few_hashtags():
    caption = meta.social_caption("Title", DESCRIPTION, tags=("#a", "#b", "#c", "#d", "#e", "#f", "#g"))
    assert caption.startswith("Title\n\nFirst line")
    assert "బెల్" not in caption and "keyword one" not in caption
    assert "మేష రాశి" in caption and "A closing sentence." in caption
    assert caption.split("\n")[-3].startswith(meta.ASK)  # ask to follow, just above the hashtags
    assert caption.split("\n")[-1] == "#a #b #c #d #e"


def test_caption_has_no_engagement_bait():
    caption = meta.social_caption("Title", DESCRIPTION)
    assert not meta.BAIT.search(caption) and "Comment" not in caption
    assert "A general guide by Moon sign." in caption  # the rest of that line stays
    assert not meta.BAIT.search(meta.ASK)
    assert not meta.BAIT.search("షేర్ మార్కెట్ లో జాగ్రత్త. Months like these are rare.")


def test_caption_is_cut_at_a_line_to_fit():
    caption = meta.social_caption("Title", "\n".join(["x" * 100] * 40), limit=500)
    assert len(caption) <= 500
    wanted = ("Title", "", "x" * 100, f"{meta.ASK} \U0001F64F", "#MahanaviSpirituals #Telugu")
    assert all(line in wanted for line in caption.split("\n"))


def fake_call(log, ig_status=("IN_PROGRESS", "FINISHED"), seen=""):
    statuses = list(ig_status)

    def call(method, url, token, params=None, body=None, headers=None, timeout=60):
        log.append((method, url, params or {}, headers or {}, token))
        if url.startswith(meta.RUPLOAD):
            return {"success": True}
        if url.endswith("/video_reels"):
            if method == "GET":
                return {"data": [{"description": seen}]}
            if params["upload_phase"] == "start":
                return {"video_id": "v1", "upload_url": meta.RUPLOAD + "/video-upload/v25.0/v1"}
            return {"success": True}
        if url.endswith("/v1"):
            return {"status": {"video_status": "ready"}}
        if url.endswith("/22/media"):
            return {"data": [{"caption": seen}]} if method == "GET" else {"id": "c1"}
        if url.endswith("/c1"):
            return {"status_code": statuses.pop(0)}
        if url.endswith("/media_publish"):
            return {"id": "m1"}
        if url.endswith("/m1"):
            return {"permalink": "https://www.instagram.com/reel/abc/"}
        raise AssertionError(url)

    return call


def run_post(tmp_path, ai=False, url="", **kwargs):
    video = tmp_path / "a.mp4"
    video.write_bytes(b"12345")
    log, said = [], []
    failed = meta.post(video, "Title\n\nBody", KEY, get=fake_get(), call=fake_call(log, **kwargs),
                       say=said.append, sleep=lambda s: None, ai=ai, url=url)
    return failed, log, "\n".join(said)


def test_post_sends_the_file_to_both(tmp_path):
    failed, log, said = run_post(tmp_path)
    assert failed == 0
    assert "facebook: posted https://www.facebook.com/reel/v1" in said
    assert "instagram: posted https://www.instagram.com/reel/abc/" in said
    uploads = [entry for entry in log if entry[1].startswith(meta.RUPLOAD)]
    assert [u[3]["file_size"] for u in uploads] == ["5", "5"]
    assert all(u[3]["Authorization"] == f"OAuth {POSTING}" for u in uploads)
    assert any(e[2].get("video_state") == "PUBLISHED" for e in log)
    assert KEY not in said and POSTING not in said


def test_an_already_posted_title_is_not_sent_again(tmp_path):
    failed, log, said = run_post(tmp_path, seen="Title\n\nold body")
    assert failed == 0 and said.count("already posted") == 2
    assert not [entry for entry in log if entry[0] == "POST"]


def test_instagram_failing_does_not_stop_facebook(tmp_path):
    failed, _, said = run_post(tmp_path, ig_status=("ERROR",) * meta.TRIES)
    assert failed == 1
    assert "facebook: posted" in said and "instagram failed" in said


def test_the_token_is_never_sent_to_another_host(tmp_path):
    video = tmp_path / "a.mp4"
    video.write_bytes(b"1")
    try:
        meta._send_file("https://example.com/upload", video, POSTING, call=None)
    except meta.MetaError as err:
        assert "unexpected upload address" in str(err)
    else:
        raise AssertionError("it was sent")


def test_the_ai_label_is_sent_only_when_asked(tmp_path):
    _, plain, _ = run_post(tmp_path)
    assert not [e for e in plain if "is_ai_generated" in e[2]]
    _, labelled, _ = run_post(tmp_path, ai=True)
    carried = [e for e in labelled if e[2].get("is_ai_generated") == "true"]
    assert [e[1].rsplit("/", 1)[-1] for e in carried] == ["video_reels", "media"]
    assert carried[0][2]["upload_phase"] == "finish"


def test_instagram_gets_a_new_container_when_an_upload_fails(tmp_path):
    failed, log, said = run_post(tmp_path, ig_status=("ERROR", "FINISHED"))
    assert failed == 0 and "instagram: posted" in said
    assert len([e for e in log if e[1].endswith("/22/media") and e[0] == "POST"]) == 2
    assert len([e for e in log if e[1].endswith("/media_publish")]) == 1


def test_a_status_that_cannot_be_read_yet_is_not_a_failure(tmp_path):
    video = tmp_path / "a.mp4"
    video.write_bytes(b"1")
    log, reads = [], []
    inner = fake_call(log)

    def call(method, url, token, *a, **k):
        if url.endswith("/v1") and method == "GET":
            reads.append(url)
            if len(reads) == 1:
                raise meta.MetaError("HTTP 400 100: Unsupported get request")
        return inner(method, url, token, *a, **k)

    link = meta.facebook_reel(video, "Title", "11", POSTING, call=call, sleep=lambda s: None)
    assert link == "https://www.facebook.com/reel/v1" and len(reads) == 2


def test_instagram_is_first_asked_to_fetch_the_public_file_and_then_gets_uploads(tmp_path):
    public = "https://cdn.example/v.mp4"
    failed, log, said = run_post(tmp_path, url=public, ig_status=("FINISHED",))
    made = [e[2] for e in log if e[1].endswith("/22/media") and e[0] == "POST"]
    assert failed == 0 and "instagram: posted" in said
    assert [m.get("video_url") for m in made] == [public] and "upload_type" not in made[0]
    failed, log, said = run_post(tmp_path, url=public, ig_status=("ERROR", "FINISHED"))
    made = [e[2] for e in log if e[1].endswith("/22/media") and e[0] == "POST"]
    assert failed == 0 and [m.get("video_url") for m in made] == [public, None]
    assert made[1]["upload_type"] == "resumable" and len([e for e in log if e[1].endswith("/media_publish")]) == 1



def test_instagram_gets_the_cover_and_drops_it_only_as_a_last_resort(tmp_path):
    video = tmp_path / "a.mp4"
    video.write_bytes(b"1")
    cover = "https://cdn.example/t.jpg"
    log = []
    assert meta.instagram_reel(video, "Title", "22", POSTING, call=fake_call(log, ig_status=("FINISHED",)),
                               sleep=lambda s: None, cover=cover)
    assert [e[2].get("cover_url") for e in log if e[1].endswith("/22/media")] == [cover]
    log = []
    assert meta.instagram_reel(video, "Title", "22", POSTING, sleep=lambda s: None, cover=cover,
                               call=fake_call(log, ig_status=("ERROR",) * meta.TRIES + ("FINISHED",)))
    assert [e[2].get("cover_url") for e in log if e[1].endswith("/22/media")] == [cover] * meta.TRIES + [None]


def whole_call(log, state="ready", refuse="", listed="", label=True):
    def call(method, url, token, params=None, body=None, headers=None, timeout=60):
        log.append((method, url, params or {}))
        if url.startswith(meta.VIDEO_GRAPH):
            if refuse:
                raise meta.MetaError(refuse)
            return {"id": "v9"}
        if url.endswith(("/video_reels", "/videos")):
            return {"data": [{"description": listed}]}
        if url.startswith(meta.EDIT_GRAPH):
            if not label:
                raise meta.MetaError("HTTP 400 no")
            return {"success": True}
        if url.endswith("/v9"):
            return {"success": True} if method == "DELETE" else {"status": {"video_status": state}, "post_id": "77"}
        raise AssertionError(url)

    return call


def run_full(**kwargs):
    log, said = [], []
    done = meta.post_full("https://x/v.mp4", "Title\n\nBody", KEY, get=fake_get(), call=whole_call(log, **kwargs),
                          say=said.append, sleep=lambda s: None, ai=True)
    return done, log, "\n".join(said)


def test_the_whole_video_is_posted_and_labelled_on_its_post():
    done, log, said = run_full()
    assert done and "facebook: posted https://www.facebook.com/reel/v9" in said
    labelled = [e for e in log if e[2].get("is_ai_generated") == "true"]
    assert [e[1] for e in labelled] == [f"{meta.EDIT_GRAPH}/11_77"]
    assert KEY not in said and POSTING not in said


def test_a_refused_upload_leaves_the_shorter_cut_to_be_posted():
    assert run_full(refuse="HTTP 403 200: not allowed")[0] is False
    done, log, _ = run_full(state="error")
    assert done is False and any(e[0] == "DELETE" for e in log)


def test_no_second_post_when_the_upload_may_have_arrived():
    assert run_full(listed="Title\n\nold")[0] is True
    log, seen = [], {"posted": False}

    def call(method, url, token, params=None, body=None, headers=None, timeout=60):
        if url.startswith(meta.VIDEO_GRAPH):
            seen["posted"] = True
            raise meta.MetaError("no usable answer: timed out")
        return {"data": [{"description": "Title" if seen["posted"] else ""}]}

    assert meta.post_full("https://x/v.mp4", "Title", KEY, get=fake_get(), call=call, say=log.append, sleep=lambda s: None)


def test_an_ai_video_is_never_published_without_its_label():
    done, log, said = run_full(label=False)
    assert done is False and any(e[0] == "DELETE" for e in log)
    assert not any(e[2].get("is_published") for e in log)


def test_it_is_published_only_after_the_label():
    _, log, _ = run_full()
    assert next(e for e in log if e[1].startswith(meta.VIDEO_GRAPH))[2]["published"] == "false"
    edits = [next(iter(e[2])) for e in log if e[1].startswith(meta.EDIT_GRAPH)]
    assert edits == ["is_ai_generated", "is_published"]
