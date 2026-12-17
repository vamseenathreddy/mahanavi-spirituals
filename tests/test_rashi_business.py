from mahanavi.content import rashi_business as rb

BAD = ("వద్దు", "కూడదు", "మానండి")


def test_all_rashis():
    for r in range(12):
        d = rb.build(r)
        assert d["business"] and d["good"].count(",") >= 1 and d["care"] and d["tip"]
        assert not any(b in d["tip"] for b in BAD)


def test_card_renders(tmp_path):
    from mahanavi.video import rashi_business_short as V
    V.render(tmp_path / "a.mp4", still=tmp_path / "a.png")
    assert (tmp_path / "a.png").exists()


def test_one_card_mesha(tmp_path):
    from mahanavi.video import rashi_business_one as V
    c = rb.one(0)
    assert len(c["months"]) == 12 and len(c["business"]) >= 3 and len(c["tips"]) >= 2
    assert not any(b in m["phrase"] for m in c["months"] for b in BAD)
    V.render(0, tmp_path / "a.mp4", still=tmp_path / "a.png")
    assert (tmp_path / "a.png").exists()


def test_animation_frames(tmp_path):
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    early, late = sc.frame(1.0), sc.frame(12.0)
    assert early.size == late.size and early.tobytes() != late.tobytes()
    assert len(sc.stars) == sum(m["stars"] for m in sc.c["months"])


def test_lord_and_people():
    c = rb.one(0)
    assert c["lord"] == "కుజుడు" and len(c["people"]) >= 2
    assert all(rb.one(r)["lord"] and rb.one(r)["people"] for r in range(12))


def test_animation_order_text_static_and_sound():
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    sc = A.Scene(0)
    months = sc.c["months"]
    # countdown: the weakest month lands first, the best month lands last
    assert sc.order[0] == min(range(12), key=lambda i: (months[i]["score"], i))
    assert sc.best == max(range(12), key=lambda i: (months[i]["score"], -i)) or sc.order[-1] == sc.best
    assert sc.row_land[sc.best] == max(sc.row_land.values())
    # text is static: effects only ever add light, so text pixels never get darker (checked where no star is passing over text)
    st = sc.static.astype(int)
    for t in (1.0, sc.t_final + 1.0, sc.seconds - 0.1):
        f = sc.frame_arr(t).astype(int)
        assert (f[:, :110] >= st[:, :110] - 1).all() and (f[:, 372:] >= st[:, 372:] - 1).all()
    # one ding per star, sound cues sorted, mix is finite and under the ceiling
    assert sum(1 for e in sc.sfx if e[1] == "ding") == len(sc.stars)
    assert [e[0] for e in sc.sfx] == sorted(e[0] for e in sc.sfx)
    y = A._sfx(sc.sfx, sc.seconds)
    assert len(y) == int(A.SR * sc.seconds) and np.isfinite(y).all() and np.abs(y).max() > 0.05


def test_animation_loops_seamlessly():
    """the last frame equals the first (the stars have flown slowly back into the symbol), so the Short never feels finished"""
    import numpy as np
    from mahanavi.video import rashi_business_anim as A
    from mahanavi.video.lakshmi_name_short import FPS
    sc = A.Scene(0)
    assert abs(sc.seconds * FPS - round(sc.seconds * FPS)) < 1e-6                 # whole frames
    d = np.abs(sc.frame_arr(0.0).astype(int) - sc.frame_arr(sc.seconds).astype(int)).max(axis=2)
    assert d.mean() < 0.1 and d.max() < 60
    # reverse mirrors the reveal: the best month sets off first, the weakest arrives last, every star is home again before the end
    assert sc.row_rs[sc.best] == min(sc.row_rs.values()) and sc.row_ra[sc.order[0]] == max(sc.row_ra.values())
    assert all(st["tra"] < sc.seconds - A.SETTLE + 1e-6 for st in sc.stars)
    assert sc.t_r0 > sc.t_final
