"""The 2027 "who never forgets a betrayal" card: twelve ranked rashis, the top four's nature, one mantra, no links."""
from mahanavi.content import rashi_nature_2027 as T
from mahanavi.scripts import post_rashi_nature_short as poster


def test_all_twelve_ranked_and_top_four_explained():
    rows = T.table()
    assert sorted(r["rashi"] for r in rows) == list(range(12))
    assert [r["score"] for r in rows] == sorted((r["score"] for r in rows), reverse=True)
    assert all(r["nature"] for r in rows[: T.TOP]) and not any(r["nature"] for r in rows[T.TOP:])


def test_description_fits_youtube_and_carries_the_mantra():
    seo = T.build_seo()
    caption = seo.full_caption()
    assert len(seo.title) <= 100 and T.NEEDLE in seo.title
    assert len(caption.encode("utf-8")) < 5000 and "http" not in caption
    assert T.mantra_line() in caption and T.mantra_line() in T.comment_text()
    assert T.NOTE in caption


class _Call:
    def __init__(self, result):
        self.result = result

    def list(self, **_kw):
        return self

    def execute(self):
        return self.result


class _YouTube:
    def __init__(self, comment_authors):
        self.comment_authors = comment_authors

    def channels(self):
        return _Call({"items": [{"id": "mine", "contentDetails": {"relatedPlaylists": {"uploads": "UU"}}}]})

    def playlistItems(self):  # noqa: N802
        return _Call({"items": [{"snippet": {"title": T.TITLE, "resourceId": {"videoId": "v1"}}, "status": {"privacyStatus": "public"}}]})

    def commentThreads(self):  # noqa: N802
        return _Call({"items": [{"snippet": {"topLevelComment": {"snippet": {"authorChannelId": {"value": a}}}}} for a in self.comment_authors]})


class _Uploader:
    def __init__(self):
        self.comments = []

    def post_comment(self, video_id, text):
        self.comments.append(video_id)
        return True


def test_sync_after_a_scheduled_release_comments_once(monkeypatch):
    monkeypatch.setattr(poster, "add_to_2027_playlist", lambda *a, **k: True)
    first, again = _Uploader(), _Uploader()
    assert poster.sync(first, _YouTube(["someone"]), say=lambda _m: None) == 0 and first.comments == ["v1"]
    assert poster.sync(again, _YouTube(["someone", "mine"]), say=lambda _m: None) == 0 and again.comments == []
