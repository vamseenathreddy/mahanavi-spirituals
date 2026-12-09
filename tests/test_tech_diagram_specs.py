from mahanavi.content import tech_bank
from mahanavi.video import tech_diagram, tech_specs


def test_every_scene_matches_a_card_and_is_consistent():
    hooks = {c[1] for c in tech_bank.CARDS}
    for hook, spec in tech_specs.SPECS.items():
        assert hook in hooks, hook
        ids = {n["id"] for n in spec["nodes"]}
        assert len(ids) == len(spec["nodes"]), hook
        for e in spec["edges"]:
            assert e["a"] in ids and e["b"] in ids, (hook, e)
            assert all(p in (0, 1, 2) for p in (e["st"] or {})), (hook, e)
        for n in spec["nodes"]:
            assert all(p in (0, 1, 2) for p in (n["st"] or {})), (hook, n["id"])
            assert 40 <= n["x"] - n["w"] / 2 and n["x"] + n["w"] / 2 <= 940, (hook, n["id"], "outside the picture")
        assert len(spec["cmd"]) == 3 and len(spec["note"]) == 3
        for cmd in spec["cmd"]:
            assert cmd is None or len(cmd) <= 46, (hook, cmd)


def test_scenes_draw_in_every_phase():
    for hook, scene in tech_diagram.SCENES.items():
        for t in (1.0, 6.0, 11.0):
            scene(tech_diagram.Cv(), t)
