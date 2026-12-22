from mahanavi.video import explainer_3d as E


def test_every_3d_file_is_valid():
    files = list(E.DIR.glob("*.json"))
    assert files
    for path in files:
        g = E.load(path)
        assert E.check(g) == []
        assert "\u2014" not in path.read_text(encoding="utf-8")


def test_check_rejects_bad_specs():
    g = E.load(next(E.DIR.glob("*.json")))
    g["scenes"][1]["layout"] = "spiral"
    g["scenes"][2]["beats"][0]["focus"] = 99
    assert len(E.check(g)) >= 2


def test_stills_render(tmp_path):
    g = E.load(next(E.DIR.glob("*.json")))
    E.render(g, tmp_path / "x.mp4", tmp_path / "none", fake=True, still_dir=tmp_path / "st", workers=2)
    assert (tmp_path / "st" / "thumbnail.jpg").exists()
