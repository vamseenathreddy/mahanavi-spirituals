from channels.engine import upload
from scripts.ci import add_to_playlist


def test_a_video_is_filed_in_its_playlist_only_once(monkeypatch):
    added = []
    monkeypatch.setattr(upload, "find_or_create_playlist", lambda yt, title, language="en": "PL1")
    monkeypatch.setattr(upload, "add_to_playlist", lambda yt, video, playlist: added.append((video, playlist)))
    monkeypatch.setattr(add_to_playlist, "playlist_video_ids", lambda yt, playlist: {"old"})

    assert add_to_playlist.add(None, "old", "Stories") == "already in the playlist PL1"
    assert add_to_playlist.add(None, "new", "Stories") == "added to the playlist PL1"
    assert added == [("new", "PL1")]
