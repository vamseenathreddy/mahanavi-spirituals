from mahanavi.content import tech_guides
from mahanavi.scripts import post_tech_long
from mahanavi.video import tech_diagram, tech_long


def test_every_guide_fits_the_screen_and_the_time_limit():
    for key, g in tech_guides.GUIDES.items():
        assert tech_long.total_seconds(g) <= tech_long.MAX_S, key
        starts = tech_long.chapter_starts(g)
        assert starts[0][0] == 0 and len(starts) >= 3
        assert all(b[0] - a[0] >= 10 for a, b in zip(starts, starts[1:]))        # YouTube auto-chapter rules
        for ch in g["chapters"]:
            assert ch["scene"] in tech_long.LONG_SCENES or ch["scene"] in tech_diagram.SCENES, ch["scene"]
            for st in ch["steps"]:
                assert len(st["cmd"]) <= 60 and len(st["say"]) <= 190
                assert all(len(o.replace("!", "").replace("~", "").replace("+", "")) <= 46 for o in st["out"]), st["out"]
        title, desc, tags = post_tech_long.metadata(key)
        assert len(title) <= 100 and len(desc) < 5000 and "http" not in desc
        assert sum(len(t) + (2 if " " in t else 0) + 1 for t in tags) <= 500


def test_a_step_frame_renders(tmp_path):
    out = tech_long.render("kubernetes-pod-errors", None, still=tmp_path / "f.png", still_t=40.0)
    assert out.exists()
