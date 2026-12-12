from mahanavi.scripts import post_explainer
from mahanavi.video import explainer_long as E


def test_every_video_file_is_valid_and_renders(tmp_path):
    for path in E.DIR.glob("*.json"):
        g = E.load(path.stem)
        marks = E.chapters(g)
        assert marks[0][0] == 0 and len(marks) >= 3
        assert all(b[0] - a[0] >= 10 for a, b in zip(marks, marks[1:])), path.name
        title, desc, tags = post_explainer.metadata(g)
        assert len(title) <= 100 and len(desc) < 5000 and "http" not in desc
        assert "—" not in path.read_text(encoding="utf-8")
    E.render(g, tmp_path / "noshots", tmp_path / "x.mp4", stills=tmp_path / "stills")
    assert (tmp_path / "stills" / "01.jpg").exists()
