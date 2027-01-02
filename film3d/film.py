"""నీలకంఠుడు, 3D sample. film.py OUT --frames a-b | --at t,t [--scale 50] [--spp 24]"""
import sys, os, math, argparse, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, numpy as np
from mathutils import Vector, Matrix
import hero, shiva as sh, sets as st
from hero import conv
FPS = 24; TOTAL = 27.2
CUTS = [0.0, 4.50, 8.95, 11.00, 14.30, 15.62, 21.50, TOTAL]
ease = lambda u: (lambda q: q * q * (3 - 2 * q))(max(0.0, min(1.0, u)))
seg = lambda t, a, b: ease((t - a) / (b - a))
mix = lambda a, b, u: tuple(np.array(a, float) + (np.array(b, float) - np.array(a, float)) * u)

def pull_pose(H, lean, reach, side=0):
    """hauling on the rope: body leans back, one leg braced in front"""
    P = {"root": [((1, 0, 0), -lean)], "spine03": [((1, 0, 0), lean * 0.5 + 6)], "neck02": [((1, 0, 0), 6)]}
    P.update(upperleg(H, 30 + lean * 0.5, -22 + lean * 0.8, 20, 24))
    m = (0, 3.0, 0)
    P.update(hero.arm(H, "L", (0.35 + 2.1 * side, 3.1, 2.6 + reach), (1, -0.8, -0.3), (-0.6, -0.3, 0), (-0.5, -0.1, 1), curl=72, lift=2)); P.update(hero.arm(H, "R", (-0.45 + 2.1 * side, 2.9, 3.9 + reach), (-1, -0.8, -0.3), (0.6, -0.3, 0), (0.5, -0.1, 1), curl=72, lift=2)); return P

def upperleg(H, left, right, kl, kr):
    return {"upperleg01.L": [((1, 0, 0), -left)], "lowerleg01.L": [((1, 0, 0), kl)], "upperleg01.R": [((1, 0, 0), -right)], "lowerleg01.R": [((1, 0, 0), kr)], "foot.L": [((1, 0, 0), left - kl)], "foot.R": [((1, 0, 0), right - kr)]}

def stand(man, V):  # put the lowest foot on z = 0
    return -V[:13380, 2].min()

def churn(seed=1):
    st.sky((1.0, 0.36, 0.10), (0.42, 0.16, 0.20), (0.05, 0.07, 0.17), (0.75, 0.33, 0.22), 0.56, 0, 0.9)
    mt = st.mandara(); R = 45.5; path = [(-19, -330, 11.6), (-27, -230, 11.6), (-38, -120, 11.6), (-46, -45, 12)]
    for a in np.linspace(180, -360, 28): path.append((R * math.cos(math.radians(a)), R * math.sin(math.radians(a)), 13 + 14 * (180 - a) / 540))
    path += [(46, -45, 17), (38, -120, 11.6), (27, -230, 11.6), (19, -330, 11.6)]; snake, slide = st.serpent(path, 1.45, 1900, 26)
    sea = st.Sea(); rk = st.rock_mat("ledge", (0.03, 0.027, 0.028), (0.085, 0.072, 0.066), None, 0.14)
    for sx in (-1, 1):  # rocky banks for the two teams
        nu, nv = 60, 300; U, W = np.meshgrid(np.linspace(-1, 1, nu), np.linspace(0, 1, nv)); y = -38 - 330 * W; x = sx * (48 - 29 * W + 1.0) + U * (10 + 1.5 * np.sin(W * 40)); P = np.stack([x, y, x * 0], -1).reshape(-1, 3)
        n = st.fbm(P, 0.10, 6).reshape(x.shape); z = np.where(np.abs(U) < 0.62, -0.25 + 0.45 * n, -0.25 + 0.45 * n - (np.abs(U) - 0.62) * 34 + 3 * n); P[:, 2] = z.ravel(); P[:, 0] += (n * 2.5 * np.sign(U) * (np.abs(U) > 0.6)).ravel(); st.grid_mesh("ledge", P, nu, nv, rk)
    hair = st.plain("h", (0.012, 0.008, 0.007), 0.45); gold = st.plain("gold", (0.95, 0.60, 0.16), 0.25, 1.0); teams = []; bpy.context.scene.view_settings.exposure = 0.55
    for sx, tg, sk, cl in ((-1, st.face(0.8, 0.2, 0.0), ((0.36, 0.17, 0.095), (0.48, 0.25, 0.15)), ((0.75, 0.60, 0.34), (0.6, 0.3, 0.05))), (1, st.face(0.3, 0.0, 0.7), ((0.075, 0.032, 0.024), (0.15, 0.065, 0.045)), ((0.30, 0.025, 0.020), (0.1, 0.1, 0.1)))):
        skin = st.man_skin("sk%d" % sx, *sk); dh = st.cloth("dh%d" % sx, *cl); men = [st.Man(tg, skin, dh, hair) for _ in range(3)]
        for m in men:  # crowns for one side, wild topknots for the other
            top = m.R[:13380, 2].max()
            if sx < 0: bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=0.98, radius2=0.18, depth=1.9, location=(0, -0.35, top + 0.55)); o = bpy.context.object; o.data.materials.append(gold)
            else: bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=0.62, location=(0, 0.1, top + 0.30)); o = bpy.context.object; o.data.materials.append(hair)
            bpy.ops.object.shade_smooth(); bpy.context.scene.collection.objects.unlink(o); m.col.objects.link(o); m.hat = o; m.hat0 = o.matrix_world.copy()
        inst = []
        for i in range(17):
            W = (i * 12.5 + 26) / 330; y = -38 - 330 * W; xr = sx * np.interp(-y, [45, 120, 230, 330], [46, 38, 27, 19]); m = men[i % 3]; e = m.place((xr - sx * 2.3, y, 0), math.pi + sx * 0.10, 1.0 + 0.05 * math.sin(i * 7)); inst.append((e, m))
        teams.append((sx, men, inst))
    sun = st.sun((0.80, 0.62, -0.34), 5.0, (1.0, 0.62, 0.34), 1.5); fill = st.sun((-0.45, -1, -0.20), 2.6, (1.0, 0.45, 0.2), 2)
    def run(t):
        c = math.sin(t * 2 * math.pi / 2.3); mt.rotation_euler.z = 0.55 * c; slide.outputs[0].default_value = 3.6 * c
        for sx, men, inst in teams:
            for k, m in enumerate(men):
                q = math.sin(t * 2 * math.pi / 2.3 + k * 0.25) * -sx; P = pull_pose(m.H, 13 + 11 * q, -0.9 * q, -sx); V = m.pose(P); m.z = stand(m, V); M = m.H.M["head"]; X = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); m.hat.matrix_world = X @ M @ X.inverted() @ m.hat0
            for e, m in inst: e.location.z = m.z - 0.1
    return dict(run=run, sea=sea, sun=sun, fill=fill, mt=mt)

def shot_a(cam):
    D = churn()
    def f(t):
        D["run"](t); D["sea"].at(t); u = t / 4.5; e = ease(u * 0.9 + 0.05)
        e = ease((t - 0.25) / 3.6); cam.location = mix((-9, -172, 16), (4, -205, 48), e); st.look(cam, mix((-33, -126, 12.5), (0, -40, 40), e)); cam.data.lens = 24 - 3 * e; cam.data.dof.use_dof = False
    return f

def shot_b(cam):
    D = churn(); cl, v = st.smoke((150, 150, 75), (0, 0, 66)); glow = st.point((0, -62, 6), 0, 14, (0.25, 0.45, 1.0)); w = bpy.context.scene.world.node_tree.nodes["Background"]
    def f(t):
        s = t - 4.5; D["run"](4.5 * 1.0 + 0.35 * min(s, 0.8)); g = 1 - math.exp(-s * 0.75); D["sea"].at(t, 0.12 + 0.95 * g); v["time"].default_value = s * 1.5; v["grow"].default_value = 0.10 + 0.92 * g; fl = 1 + 0.15 * math.sin(t * 21) + 0.1 * math.sin(t * 34)
        v["power"].default_value = (9 + 12 * math.exp(-s * 1.5)) * fl; glow.data.energy = 0.35e6 * (0.5 + 1.6 * math.exp(-s * 2.0)) * fl; D["sun"].data.energy = 5.0 - 4.5 * ease(s / 1.6); w.inputs[1].default_value = 0.9 - 0.68 * ease(s / 1.6)
        sk = 0.9 * math.exp(-s * 1.6); cam.location = np.array(mix((8, -140, 14), (-3, -215, 36), ease(s / 4.45))) + sk * np.array([math.sin(t * 61), 0, math.sin(t * 47)]); st.look(cam, mix((0, -30, 20), (0, 0, 50), ease(s / 3.5)), 0.02 * sk * math.sin(t * 53)); cam.data.lens = 23
    return f

def shot_c(cam):  # the gods cannot face it
    st.sky((0.10, 0.05, 0.22), (0.05, 0.03, 0.12), (0.01, 0.012, 0.04), (0.14, 0.07, 0.26), 0.6, 0, 0.8); gold = st.plain("gold", (0.95, 0.60, 0.16), 0.22, 1.0); hair = st.plain("h", (0.012, 0.008, 0.007), 0.45); men = []; E = {"expression/units/caucasian/mouth-open": 0.35, "expression/units/caucasian/eye-left-closure": 0.12, "expression/units/caucasian/eye-right-closure": 0.12}
    for i, (x, y, tg, sk, cl) in enumerate(((-0.6, 0, st.face(0.7, 0.2, 0.1), ((0.22, 0.095, 0.05), (0.32, 0.15, 0.08)), (0.62, 0.30, 0.05)), (5.6, 7.5, st.face(0.5, 0.5, 0.0), ((0.16, 0.07, 0.04), (0.24, 0.11, 0.06)), (0.55, 0.06, 0.05)), (-7.0, 9.5, st.face(0.9, 0.0, 0.1), ((0.26, 0.12, 0.07), (0.36, 0.18, 0.10)), (0.10, 0.16, 0.42)))):
        m = st.Man({**tg, **E}, st.man_skin("sk%d" % i, *sk), st.cloth("c%d" % i, cl, cl), hair, 1); H = m.H; m.pose({}); top = m.R[:13380, 2].max(); g = []
        for sd in "lr":
            ids = sorted({a for f, q in zip(H.faces, H.groups) if q == f"helper-{sd}-eye" for a in f}); q = m.R[ids]; g.append(sh.eyeball(tuple((q.max(0) + q.min(0)) / 2), (q.max(0) - q.min(0)).max() / 2))
        prof = [(0.99, -0.62), (1.05, -0.5), (1.0, -0.3), (0.93, 0.0), (0.98, 0.25), (0.80, 0.55), (0.66, 0.95), (0.52, 1.1), (0.40, 1.5), (0.16, 1.75), (0.22, 1.9), (0.02, 2.1)]; n = 64; T = np.linspace(0, 2 * np.pi, n, endpoint=False)
        g.append(st.grid_mesh("crown", np.array([(r * (1 + 0.035 * math.cos(16 * a)) * math.cos(a) * 0.86, r * (1 + 0.035 * math.cos(16 * a)) * math.sin(a) * 1.02 - 0.28, top + z - 0.16) for r, z in prof for a in T]), n, len(prof), gold, True))
        from mathutils.bvhtree import BVHTree
        sh.find_marks(H); bv = BVHTree.FromPolygons([tuple(p) for p in m.R], [f for f, q in zip(H.faces, H.groups) if q == "body"]); g.append(sh.strands("brows", sh.brows(bv, m.R[sh.BROW_MID], np.random.default_rng(i)), 0.0036, sh.hair_material("bh")))
        for o in g: bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth()
        bpy.context.view_layer.update(); e = m.place((x, y, 8.45)); men.append((m, [(o, o.matrix_world.copy()) for o in g], e, (x, y)))
        from mathutils.bvhtree import BVHTree
        bv = BVHTree.FromPolygons([tuple(p) for p in m.R], [f for f, q in zip(H.faces, H.groups) if q == "body"]); ne = H.point("neck01"); m.nk = []
        for a in np.linspace(-1.5, 1.5, 34):
            p = (0.85 * math.sin(a), ne[2] + 0.25 - 1.5 * math.cos(a) ** 0.8); h = bv.ray_cast(Vector((p[0], -6, p[1])), Vector((0, 1, 0)))
            if h[0]: bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=0.10, location=h[0] + Vector((0, -0.07, 0))); o = bpy.context.object; o.data.materials.append(gold); bpy.ops.object.shade_smooth(); m.nk.append((o, o.location.copy()))
    sea = st.Sea(520, 260, -12.0, (0, 180)); mt = st.mandara(); mt.location = (-26, 330, -12); mt.scale = (1.1, 1.1, 1.0); P = np.array([(q * math.cos(a), q * math.sin(a) + 4, -0.1 - 0.012 * q * q - (q > 15) * (q - 15) * 2.5) for q in np.linspace(0.1, 20, 40) for a in np.linspace(0, 2 * np.pi, 80, endpoint=False)]); P[:, 2] += st.fbm(P, 0.2, 5) * 0.4; st.grid_mesh("rock", P, 80, 40, st.rock_mat("l", (0.03, 0.027, 0.028), (0.085, 0.072, 0.066)), True)
    fog, v = st.smoke((60, 60, 40), (0, 95, 24), "bank"); key = st.area((-5, -16, 14), 0, 6, (0.50, 0.58, 1.0), (0, 0, 14)); k2 = st.area((9, -12, 3), 0, 5, (0.05, 1.0, 0.65), (0, 0, 14)); st.area((8, -14, 20), 5200, 4, (1.0, 0.58, 0.30), (0, 0, 14)); st.area((-9, 12, 20), 6000, 6, (0.35, 0.30, 1.0), (0, 0, 14)); X = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
    def f(t):
        s = t - 8.95; fl = 1 + 0.18 * math.sin(t * 19) + 0.12 * math.sin(t * 31); sea.at(t, 1.0); key.data.energy = 5200 * fl * (0.6 + 0.4 * ease(s)); k2.data.energy = 700 * fl; v["time"].default_value = 3 + s * 1.3; v["grow"].default_value = 0.55 + 0.18 * s; v["power"].default_value = 10 * fl
        for i, (m, hats, e, (x, y)) in enumerate(men):
            k = ease((s - 0.10 * i) / 0.7); H = m.H; wob = 1.5 * math.sin(t * 5 + i); d = (1, -1, 1)[i]; a = "R" if d > 0 else "L"; b = "L" if d > 0 else "R"; sg = -1 if a == "R" else 1
            P = {"spine03": [((1, 0, 0), -9 * k + wob * 0.4)], "spine02": [((0, 1, 0), d * 12 * k)], "neck02": [((0, 1, 0), d * 16 * k), ((1, 0, 0), 7 * k)], "head": [((0, 1, 0), d * 14 * k), ((0, 0, 1), d * 7 * k)]}
            P.update(hero.arm(H, a, mix((sg * 3.2, 1.5, 2.5), (sg * 1.35, 8.1 + 0.04 * wob, 3.5), k), (sg, -0.6, 0.2), (0, 0.1, 1), (-sg * 0.45, 1, 0.1), curl=14, lift=8, spread=5)); P.update(hero.arm(H, b, mix((-sg * 3.0, 1.0, 2.5), (-sg * 2.1, 5.2, 4.6), k), (-sg, -0.7, 0), (0, 0.15, 1), (-sg * 0.1, 1, 0.25), curl=12, lift=4, spread=6))
            e.location.y = y + 1.1 * k; m.pose(P); M = X @ H.M["head"] @ X.inverted(); C = X @ H.M["spine02"] @ X.inverted()
            for o, w0 in hats: o.matrix_world = Matrix.Translation(e.location) @ M @ w0
            for o, l0 in m.nk: o.location = e.location + C @ l0
        cam.location = mix((-1.5, -20, 11.5), (0.6, -17, 12.5), ease(s / 2.05)); st.look(cam, (0.1, 0.5, 14.6), 0.01 * math.sin(t * 7)); cam.data.lens = 38; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = 18; cam.data.dof.aperture_fstop = 0.35
    return f

def himalaya():
    n = 260; X, Y = np.meshgrid(np.linspace(-900, 900, n), np.linspace(180, 1300, n)); P = np.stack([X, Y, X * 0], -1).reshape(-1, 3); h = st.fbm(P + np.array([370, 90, 5.0]), 0.0021, 9, True).reshape(X.shape); h = (h - h.min()) / (h.max() - h.min()); P[:, 2] = (-130 + 330 * h ** 1.3 * np.clip((Y - 180) / 350, 0.05, 1)).ravel()
    st.grid_mesh("hima", P, n, n, st.rock_mat("hm", (0.03, 0.035, 0.05), (0.07, 0.075, 0.10), (0.55, 0.64, 0.84), 0.018, 0.36))

class Shiva:
    bless = False
    def __init__(s, orb=True):
        s.H0 = hero.Hero(sh.TARGETS); H0 = s.H0; s.mouth = H0.head["oris05"]; m = s.mouth
        s.D = D = sh.build(s.pose(0.0, 0.0), 1.0); H = D["H"]; s.H = H; ob = bpy.data.objects; s.base = H.v0.copy(); s.deltas = {}
        for k, tg in (("open", {"expression/units/caucasian/mouth-open": 0.20}), ("shut", {"expression/units/caucasian/eye-left-closure": 0.72, "expression/units/caucasian/eye-right-closure": 0.72}), ("smile", {"expression/units/caucasian/mouth-corner-puller": 0.35})): s.deltas[k] = hero.morph(s.base, tg) - s.base
        body = [f for f, g in zip(H.faces, H.groups) if g == "body"]; lash = [f for f, g in zip(H.faces, H.groups) if "eyelashes" in g]; s.uses = [(ob["body"], sorted({i for f in body for i in f})), (ob["lash"], sorted({i for f in lash for i in f}))]
        skirt = [f for f, g in zip(H.faces, H.groups) if g == "helper-skirt"]; o, used = hero.mesh_from("skin_cloth", D["V"], skirt); m, N, L, b = st.nodes("tiger"); g = st.G(N, L); a = o.data.attributes.new("rest", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", D["R"][used].astype(np.float32).ravel()); a = N.new("ShaderNodeAttribute"); a.attribute_name = "rest"; mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.5, 0.5, 2.4); L.new(a.outputs["Vector"], mp.inputs["Vector"]); n = g.noise(mp.outputs[0], 1.1, 5, 0.6); stripe = g.ramp(g.m("ABSOLUTE", g.m("SUBTRACT", n, 0.5)), 0.018, 0.045); L.new(g.mix(stripe, (0.012, 0.008, 0.006), (0.55, 0.22, 0.05)), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8; b.inputs["Sheen Weight"].default_value = 0.5; o.data.materials.append(m); md = o.modifiers.new("s", "SUBSURF"); md.levels = md.render_levels = 2; so = o.modifiers.new("t", "SOLIDIFY"); so.thickness = -0.12
        rud = sh.rudraksha(); arms = {k: v for k, v in s.pose(0, 0).items() if k[:5] != "clavi" and not any(q in k for q in ("arm", "wrist", "finger"))}
        from mathutils.bvhtree import BVHTree
        V = conv(H.pose(arms)); bv = BVHTree.FromPolygons([tuple(q) for q in V], body); ne = H.point("neck01")
        def on(x, z, side, gap):
            h = bv.ray_cast(Vector((x, -6.0 if side < 0 else 6.0, z)), Vector((0, 1 if side < 0 else -1, 0))); return np.array([x, (h[0].y if h[0] else 0.0) + side * gap, z])
        D["rest_on"] = on; sh.necklace(D, 1.5, 0.95, 0.085, rud, 46); sh.necklace(D, 2.7, 1.1, 0.10, rud, 58); s.on = on
        # cobra lying round the base of the neck, hood raised over his left shoulder
        q = [on(-1.75, ne[2] - 2.1, -1, .16), on(-1.5, ne[2] - 1.2, -1, .17), on(-1.25, ne[2] - 0.35, -1, .18), np.array([-1.15, ne[1] + 0.35, ne[2] + 0.22]), np.array([-0.55, ne[1] + 0.95, ne[2] + 0.42]), np.array([0.5, ne[1] + 0.98, ne[2] + 0.42]), np.array([1.2, ne[1] + 0.60, ne[2] + 0.22]), np.array([1.62, ne[1] + 0.15, ne[2] + 0.10]), np.array([1.80, ne[1] - 0.10, ne[2] + 0.42]), np.array([1.72, ne[1] - 0.10, ne[2] + 0.95]), np.array([1.68, ne[1] - 0.25, ne[2] + 1.38]), np.array([1.66, ne[1] - 0.68, ne[2] + 1.52])]
        n = 420; r = np.interp(np.linspace(0, 1, n), [0, 0.3, 0.75, 0.86, 0.93, 0.965, 0.985, 1], [0.05, 0.17, 0.18, 0.16, 0.17, 0.15, 0.13, 0.02]); o, _ = st.serpent(q, r, n, 24); me = o.data; P = np.empty(len(me.vertices) * 3); me.vertices.foreach_get("co", P); P = P.reshape(n, 24, 3); u = np.linspace(0, 1, n); hood = np.exp(-((u - 0.895) / 0.038) ** 2); c = P.mean(1, keepdims=True); off = P - c; off[:, :, 0] *= 1 + 1.9 * hood[:, None]; P = c + off; me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.update()
        for sx in (-1, 1): bpy.ops.mesh.primitive_uv_sphere_add(radius=0.03, location=(1.66 + sx * 0.10, ne[1] - 0.55, ne[2] + 1.58)); bpy.context.object.data.materials.append(st.plain("se", (0, 0, 0), 0.05))
        # crescent moon in the hair
        a = np.linspace(-1.25, 1.25, 50); k = D["brow"]; out = [(0.52 * math.sin(x), -0.52 * math.cos(x)) for x in a]; inn = [(0.60 * math.sin(x) * 0.83, -0.60 * math.cos(x) * 0.72 + 0.13) for x in a[::-1]]; pts = out + inn; me = bpy.data.meshes.new("moon"); nn = len(pts); vs = [(x, d, z) for d in (-0.035, 0.035) for x, z in pts]; fs = [tuple(range(nn)), tuple(range(2 * nn - 1, nn - 1, -1))] + [(i, (i + 1) % nn, nn + (i + 1) % nn, nn + i) for i in range(nn)]; me.from_pydata(vs, [], fs); me.update(); s.moon = bpy.data.objects.new("moon", me); bpy.context.scene.collection.objects.link(s.moon); me.materials.append(st.plain("moon", (0.9, 0.92, 1), 0.4, 0, (0.80, 0.90, 1.0), 1.1)); s.moon.location = D["hp"](np.array([0.36, k[1] + 0.52, D["top"] + 0.40])); s.moon.rotation_euler = (math.radians(-8), math.radians(-24), math.radians(18))
        gold = st.plain("gold", (0.95, 0.60, 0.16), 0.22, 1.0); ears = []
        for sx in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=0.19, minor_radius=0.042, location=D["hp"](np.array([sx * 0.845, k[1] + 1.12, k[2] - 1.06])), rotation=(0, math.radians(90), 0)); ears.append(bpy.context.object); bpy.context.object.data.materials.append(gold); bpy.ops.object.shade_smooth()
        bpy.context.view_layer.update(); s.M0 = H0 and sh.Matrix(H.M["head"]) if hasattr(sh, "Matrix") else Matrix(H.M["head"]); s.tops = [(o, o.matrix_world.copy()) for o in [ob["brows"], ob["jata"], D["eye_l"], D["eye_r"], s.moon] + ears]
        # trident behind his right shoulder
        steel = st.plain("steel", (0.62, 0.50, 0.30), 0.28, 1.0); tx, ty = -4.3, 1.1
        def tube(p, r, mat): c = bpy.data.curves.new("t", "CURVE"); c.dimensions = "3D"; c.bevel_depth = 1.0; c.bevel_resolution = 6; sp = c.splines.new("POLY"); P = sh.spline(p, 50); sp.points.add(len(P) - 1); R = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(r)), r); [(setattr(sp.points[i], "co", (*q_, 1)), setattr(sp.points[i], "radius", R[i])) for i, q_ in enumerate(P)]; o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); c.materials.append(mat)
        tube([(tx, ty, -9), (tx, ty, 3), (tx, ty, 10.2)], [0.13, 0.13], steel); tube([(tx, ty, 10.2), (tx, ty, 11.6), (tx, ty, 12.9)], [0.13, 0.20, 0.16, 0.01], steel)
        for sx in (-1, 1): tube([(tx, ty, 10.25), (tx + sx * 0.75, ty, 10.35), (tx + sx * 0.98, ty, 11.1), (tx + sx * 0.80, ty, 11.7), (tx + sx * 0.92, ty, 12.35)], [0.12, 0.15, 0.17, 0.15, 0.01], steel)
        X = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1))); s.X = X; N = D["skin"].node_tree.nodes; s.v = {k: N[k].outputs[0] for k in ("blue", "glowz", "glowp")}
        if orb: s.make_orb()
    def make_orb(s):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=5, radius=1.0); o = bpy.context.object; bpy.ops.object.shade_smooth(); s.orb = o; m, N, L, b = st.nodes("orb"); g = st.G(N, L); t = N.new("ShaderNodeTexCoord"); s.ot = N.new("ShaderNodeValue"); c = N.new("ShaderNodeVectorMath"); c.operation = "ADD"; L.new(t.outputs["Object"], c.inputs[0]); L.new(s.ot.outputs[0], c.inputs[1]); n = g.noise(c.outputs[0], 2.6, 6, 0.6); vein = g.m("SUBTRACT", 1.0, g.ramp(g.m("ABSOLUTE", g.m("SUBTRACT", n, 0.5)), 0.0, 0.07)); fr = N.new("ShaderNodeLayerWeight"); fr.inputs[0].default_value = 0.35
        b.inputs["Base Color"].default_value = (0.01, 0.006, 0.05, 1); b.inputs["Roughness"].default_value = 0.05; b.inputs["Coat Weight"].default_value = 1.0; L.new(g.mix(g.ramp(n, 0.38, 0.62), (0.10, 0.05, 1.0), (0.02, 0.75, 0.85)), b.inputs["Emission Color"]); L.new(g.m("ADD", g.m("MULTIPLY", vein, 2.4), g.m("MULTIPLY", fr.outputs[1], 0.9)), b.inputs["Emission Strength"]); o.data.materials.append(m); s.ol = st.point((0, 0, 0), 0, 0.35, (0.16, 0.42, 1.0))
        base = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", base); s.ob = base.reshape(-1, 3)
        # threads of poison drawn into the palm
        rng = np.random.default_rng(8); s.th = [(rng.random() * 6.28, rng.uniform(0.15, 1.0), rng.uniform(0.7, 1.4), rng.random()) for _ in range(64)]; hc = bpy.data.hair_curves.new("threads"); hc.add_curves([40] * len(s.th)); a = hc.attributes.new("radius", "FLOAT", "POINT"); a.data.foreach_set("value", np.tile(0.009 * np.sin(np.linspace(0.02, 3.1, 40)), len(s.th)).astype(np.float32)); s.thc = bpy.data.objects.new("threads", hc); bpy.context.scene.collection.objects.link(s.thc); hc.materials.append(st.plain("thread", (0, 0, 0), 0.5, 0, (0.03, 0.12, 1.0), 1.5))
    def pose(s, k, tilt):
        H, m = s.H0, s.mouth; P = {"neck01": [((1, 0, 0), -tilt * 0.3)], "neck03": [((1, 0, 0), -tilt * 0.3)], "head": [((1, 0, 0), -tilt * 0.4)]}
        P.update(hero.arm(H, "R", mix((-2.3, 3.3, 4.1), (-0.80, m[1] - 0.62, m[2] + 0.98), k), (-1, -0.75, 0.1), mix((0.1, 1, 0.1), (0.25, 1, -0.45), k), mix((0.75, 0.05, 0.5), (0.85, 0.16, -0.18), k), curl=27, thumb=10)) if not s.bless else P.update(hero.arm(H, "R", (-2.75, 5.35, 3.3), (-1, -0.9, -0.1), (0.12, 0.05, 1), (0.02, 1, 0.06), curl=5, thumb=6)); P.update(hero.arm(H, "L", (3.0, 1.2, 1.7), (1, -0.4, -0.5), (-0.4, 0.2, -1), (-0.2, -1, 0.35), curl=20, lift=-5)); return P
    def at(s, t, k=0.0, tilt=0.0, face={}, orb=0.0, flow=0.0):
        H = s.H; H.v0 = s.base + sum((s.deltas[q] * w for q, w in face.items()), np.zeros_like(s.base)); V = conv(H.pose(s.pose(k, tilt)))
        for o, used in s.uses: o.data.vertices.foreach_set("co", V[used].astype(np.float32).ravel()); o.data.update()
        M = s.X @ H.M["head"] @ s.M0.inverted() @ s.X.inverted()
        for o, w0 in s.tops: o.matrix_world = M @ w0
        p = (H.point("finger2-1.R") + H.point("finger5-1.R") + H.point("wrist.R")) / 3; up = Vector((0, 0, 1)); s.palm = Vector(p) + up * (0.30 + 0.30 * orb)
        if hasattr(s, "orb"):
            s.orb.hide_render = orb < 0.03; r = 0.46 * max(orb, 0.01); n = s.ob; w = 1 + 0.07 * np.sin(4 * n[:, 0] + 5 * t) * np.cos(5 * n[:, 2] - 4 * t) + 0.05 * np.sin(7 * n[:, 1] + 6 * t); s.orb.data.vertices.foreach_set("co", (n * w[:, None] * np.array([1.15, 1.0, 0.72])).astype(np.float32).ravel()); s.orb.data.update(); s.orb.scale = (r,) * 3; s.orb.location = s.palm; s.ot.outputs[0].default_value = t * 0.35; s.ol.location = s.palm + Vector((0.15, -0.35, 0.75)); s.ol.data.energy = 190 * orb * (1 + 0.12 * math.sin(t * 17)); s.thc.hide_render = flow < 0.02
            if flow >= 0.02:
                L = []; u = np.linspace(0, 1, 40)[:, None]; src = np.array([-7.5, -9.0, -3.5]); dst = np.array(s.palm)
                for a, rr, sp, ph in s.th: base = src + (dst - src) * u; base[:, 2] += (1.6 * np.sin(np.pi * u) * 0.9)[:, 0]; w = a + 10.0 * u[:, 0] + t * 2.6 * sp; rad = rr * 1.0 * flow * np.sin(np.pi * np.clip(u[:, 0] * 0.9 + 0.1, 0, 1)) ** 0.8; L.append(base + np.stack([np.cos(w) * rad, 0.35 * np.sin(w * 1.3) * rad, np.sin(w) * rad], 1))
                s.thc.data.position_data.foreach_set("vector", np.concatenate(L).astype(np.float32).ravel()); s.thc.data.update_tag()

def shiva_set(orb):
    st.sky((0.20, 0.17, 0.34), (0.055, 0.075, 0.20), (0.008, 0.014, 0.05), (0.16, 0.17, 0.32), 0.42, 0.9, 0.75); himalaya(); S = Shiva(orb); c = (0, 0, 7.5)
    S.key = st.area((-7.5, -9, 13), 1500, 3.5, (1.0, 0.82, 0.64), c); S.rim = st.area((8, 5, 11), 3800, 3, (0.34, 0.52, 1.0), c); S.r2 = st.area((-6.5, 7, 11), 3300, 3, (1.0, 0.55, 0.25), c); st.sun((-0.5, 0.75, -0.45), 2.2, (1.0, 0.72, 0.55), 1)
    rng = np.random.default_rng(5); pts = rng.uniform([-16, -14, -4], [16, 26, 24], (420, 3)); me = bpy.data.meshes.new("fl"); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.032); q = bpy.context.object; q.data.materials.append(st.plain("snow", (0.9, 0.93, 1), 0.8, 0, (0.7, 0.8, 1), 0.35)); fl = []
    for p in pts: o = bpy.data.objects.new("f", q.data); bpy.context.scene.collection.objects.link(o); fl.append((o, p))
    bpy.data.objects.remove(q)
    def snow(t):
        for i, (o, p) in enumerate(fl): z = (p[2] + 4 - t * (1.1 + (i % 7) * 0.16)) % 28 - 4; o.location = (p[0] + 0.7 * math.sin(t * 0.9 + i), p[1], z)
    S.snow = snow; return S

def lensing(cam, mm, focus, stop): cam.data.lens = mm; cam.data.dof.use_dof = True; cam.data.dof.focus_distance = (Vector(focus) - cam.location).length; cam.data.dof.aperture_fstop = stop

def shot_d(cam):  # he takes the poison into his palm
    S = shiva_set(True)
    def f(t):
        s = t - 11.0; k = seg(s, 1.9, 3.3) * 0.72; S.snow(t); S.at(t, k, 0, {"open": 0.0}, orb=seg(s, 0.5, 2.2), flow=seg(s, 0.1, 0.7) * (1 - seg(s, 2.0, 2.7))); cam.location = mix((3.4, -19, 4.6), (-2.2, -14.0, 7.4), ease(s / 3.3)); st.look(cam, mix((-0.5, 0, 7.1), (-0.25, 0, 7.3), ease(s / 3.3))); lensing(cam, 45, (0, -1.5, 7.5), 0.32)
    return f

def shot_e(cam):  # he drinks it
    S = shiva_set(True)
    def f(t):
        s = t - 14.3; k = 0.72 + 0.28 * seg(s, 0, 0.45); S.snow(t); S.at(t, k, 11 * seg(s, 0.25, 0.8), {"open": seg(s, 0.1, 0.4) * (1 - seg(s, 0.95, 1.25)), "shut": seg(s, 0.2, 0.6)}, orb=1 - 0.97 * seg(s, 0.35, 1.05)); S.v["glowz"].default_value = 7.45; S.v["glowp"].default_value = 1.6 * seg(s, 0.6, 1.1); cam.location = mix((-5.4, -8.6, 7.1), (-4.4, -8.2, 7.3), ease(s / 1.32)); st.look(cam, (-0.1, -1.0, 7.75)); lensing(cam, 50, (-0.3, -1.5, 7.7), 0.4)
    return f

def shot_f(cam):  # it stops in the throat, and the throat turns blue
    S = shiva_set(True); pl = st.point((0, -2.2, 7.0), 0, 0.5, (0.12, 0.38, 1.0))
    def f(t):
        s = t - 15.62; down = seg(t, 15.7, 17.55); z = 7.42 - 0.70 * down; hit = math.exp(-max(0, t - 17.6) * 2.6) if t > 17.6 else 0.0; pulse = 1 + 0.16 * math.sin(t * 9); b = 0.13 * seg(t, 17.6, 18.3) + 0.87 * seg(t, 18.6, 21.1); S.snow(t)
        S.at(t, 1.0 - seg(s, -0.3, 1.1) * 1.55, 11 - 7 * seg(t, 17.4, 19.5), {"shut": 1.0}); S.v["glowz"].default_value = z; S.v["glowp"].default_value = (2.0 * pulse + 5 * hit) * (1 - 0.86 * seg(t, 18.8, 21.0)) * seg(s, -0.2, 0.3); S.v["blue"].default_value = b; pl.location = (0, -2.0, z); pl.data.energy = (26 * pulse + 130 * hit) * (1 - 0.7 * seg(t, 19, 21)); u = ease(s / 5.9)
        S.key.data.energy = 900 + 600 * u; cam.location = mix((-2.9, -8.4, 6.0), (1.9, -10.2, 7.0), u); st.look(cam, mix((0, -0.5, 6.95), (0, -0.4, 7.05), u)); lensing(cam, 52, (0, -0.9, 7.0), 0.55)
    return f

def shot_g(cam):  # Neelakantha
    S = shiva_set(False); S.bless = True; halo = st.area((0, 9, 9), 0, 6, (0.45, 0.62, 1.0), (0, 0, 9))
    def f(t):
        s = t - 21.5; S.snow(t); S.at(t, -0.55, 3 * (1 - seg(s, 0, 2)), {"shut": 1 - seg(s, 0.7, 1.8), "smile": seg(s, 1.5, 3.2)}); S.v["blue"].default_value = 1.0; S.v["glowz"].default_value = 6.72; S.v["glowp"].default_value = 0.9 + 0.35 * math.sin(t * 3); halo.data.energy = 5200 * seg(s, 0.8, 2.6); u = ease(s / 5.7); cam.location = mix((-2.4, -9.5, 7.2), (0.8, -19.0, 5.6), ease(u * 1.05)); st.look(cam, mix((0, 0, 7.5), (-0.75, 0, 7.9), u)); lensing(cam, 45 - 5 * u, (0, -1.3, 7.8), 0.4)
    return f

SHOTS = [shot_a, shot_b, shot_c, shot_d, shot_e, shot_f, shot_g]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--frames"); ap.add_argument("--at"); ap.add_argument("--stride"); ap.add_argument("--scale", type=int, default=80); ap.add_argument("--spp", type=int, default=24); A = ap.parse_args(); os.makedirs(A.out, exist_ok=True)
    if A.at: fr = [round(float(x) * FPS) for x in A.at.split(",")]
    elif A.stride: a, b = map(int, A.stride.split("/")); fr = range(a, round(TOTAL * FPS), b)
    else: a, b = map(int, A.frames.split("-")); fr = range(a, b + 1)
    cur = None
    for n in fr:
        t = n / FPS; i = max(k for k, c in enumerate(CUTS[:-1]) if c <= t + 1e-6)
        if i != cur: bpy.ops.wm.read_factory_settings(use_empty=True); S, cam = st.scene(A.spp); S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 1080, 1920, A.scale; f = SHOTS[i](cam); cur = i
        q = time.time(); f(t); S.render.image_settings.file_format = "JPEG"; S.render.image_settings.quality = 96; S.render.filepath = f"{A.out}/{n:04d}.jpg"; bpy.ops.render.render(write_still=True); print(f"DONE {n} {time.time() - q:.0f}s", flush=True)
main()
