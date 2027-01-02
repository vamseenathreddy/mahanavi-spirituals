"""Shared pieces of the sets: sky, sea, mountain, serpent, people, smoke."""
import bpy, math, random
import numpy as np
from mathutils import Vector, Matrix, noise
import hero
from hero import conv, mesh_from
from shiva import nodes, plain, G, spline, F

def scene(samples):
    S = bpy.context.scene; S.render.engine = "CYCLES"; S.cycles.samples = samples; S.cycles.use_denoising = True
    S.cycles.max_bounces = 6; S.cycles.diffuse_bounces = 2; S.cycles.glossy_bounces = 3; S.cycles.transmission_bounces = 4; S.cycles.volume_bounces = 0
    S.cycles.transparent_max_bounces = 8; S.cycles.sample_clamp_indirect = 4; S.cycles.caustics_reflective = False; S.cycles.caustics_refractive = False
    S.cycles.use_adaptive_sampling = True; S.cycles.adaptive_threshold = 0.03
    S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    c = bpy.data.cameras.new("cam"); o = bpy.data.objects.new("cam", c); S.collection.objects.link(o); S.camera = o; c.clip_end = 20000; return S, o

def look(o, at, roll=0.0):
    q = (Vector(at) - o.location).to_track_quat("-Z", "Y"); o.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, "Z")).to_euler()

def area(loc, p, size, col, at):
    l = bpy.data.lights.new("a", "AREA"); l.energy = p; l.size = size; l.color = col; o = bpy.data.objects.new("a", l); o.location = loc; bpy.context.scene.collection.objects.link(o); look(o, at); return o

def point(loc, p, size, col):
    l = bpy.data.lights.new("p", "POINT"); l.energy = p; l.shadow_soft_size = size; l.color = col; o = bpy.data.objects.new("p", l); o.location = loc; bpy.context.scene.collection.objects.link(o); return o

def sun(direction, p, col, angle=2.0):
    l = bpy.data.lights.new("s", "SUN"); l.energy = p; l.angle = math.radians(angle); l.color = col; o = bpy.data.objects.new("s", l)
    o.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler(); bpy.context.scene.collection.objects.link(o); return o

def sky(low, mid, high, cloud, cover=0.5, stars=0.0, power=1.0):
    w = bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; g = G(N, L)
    t = N.new("ShaderNodeTexCoord"); s = N.new("ShaderNodeSeparateXYZ"); L.new(t.outputs["Generated"], s.inputs[0]); z = s.outputs[2]
    col = g.mix(g.ramp(z, 0.0, 0.16), low, mid); col = g.mix(g.ramp(z, 0.12, 0.6), col, high)
    if stars:
        v = N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 170; L.new(t.outputs["Generated"], v.inputs["Vector"])
        st = g.m("MULTIPLY", g.m("SUBTRACT", 1.0, g.ramp(v.outputs["Distance"], 0.02, 0.075)), g.ramp(z, 0.05, 0.3)); col = g.mix(g.m("MULTIPLY", st, stars, clamp=True), col, (3.0, 3.2, 4.0))
    c = N.new("ShaderNodeCombineXYZ"); zz = g.m("ADD", g.m("MAXIMUM", z, 0.0), 0.13); L.new(g.m("DIVIDE", s.outputs[0], zz), c.inputs[0]); L.new(g.m("DIVIDE", s.outputs[1], zz), c.inputs[1])
    drift = N.new("ShaderNodeValue"); drift.name = "drift"; L.new(drift.outputs[0], c.inputs[2])
    n = g.noise(c.outputs[0], 0.55, 9, 0.6); m = g.m("MULTIPLY", g.ramp(n, 1 - cover - 0.12, 1 - cover + 0.16), g.ramp(z, 0.0, 0.05)); n2 = g.noise(c.outputs[0], 1.3, 8, 0.6)
    col = g.mix(m, col, g.mix(g.ramp(n2, 0.35, 0.68), tuple(x * 0.28 for x in cloud), cloud))
    b = N["Background"]; L.new(col, b.inputs[0]); b.inputs[1].default_value = power; return w

def fbm(P, scale, octaves=6, ridged=False):
    f = noise.ridged_multi_fractal if ridged else None
    if ridged: return np.array([f(Vector(p * scale), 0.9, 2.1, octaves, 1.0, 2.0) for p in P])
    return np.array([noise.fractal(Vector(p * scale), 1.0, 2.0, octaves) for p in P])

def rock_mat(name, a, b_, snow=None, scale=0.12, slope=0.62):
    m, N, L, b = nodes(name); g = G(N, L); t = N.new("ShaderNodeTexCoord"); P = t.outputs["Object"]
    n = g.noise(P, scale, 12, 0.65); n2 = g.noise(P, scale * 7, 10, 0.7); col = g.mix(g.ramp(n, 0.35, 0.65), a, b_); col = g.mix(g.m("MULTIPLY", g.ramp(n2, 0.5, 0.8), 0.6), col, tuple(x * 2.0 for x in b_))
    if snow:
        ge = N.new("ShaderNodeNewGeometry"); s = N.new("ShaderNodeSeparateXYZ"); L.new(ge.outputs["Normal"], s.inputs[0])
        col = g.mix(g.ramp(g.m("ADD", s.outputs[2], g.m("MULTIPLY", g.m("SUBTRACT", n2, 0.5), 0.5)), slope - 0.1, slope + 0.1), col, snow)
    L.new(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.9; bp.inputs["Distance"].default_value = 0.6 / scale * 0.12
    L.new(g.m("ADD", n, g.m("MULTIPLY", n2, 0.45)), bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"]); return m

def grid_mesh(name, P, nu, nv, mat, close=False, uv=None):
    f = []
    for i in range(nv - 1):
        for j in range(nu if close else nu - 1): k = (j + 1) % nu; f.append((i * nu + j, i * nu + k, (i + 1) * nu + k, (i + 1) * nu + j))
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in P], [], f); me.polygons.foreach_set("use_smooth", [True] * len(f)); me.update()
    if uv is not None:
        a = me.attributes.new("uvp", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", uv.astype(np.float32).ravel())
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o

def mandara():
    nu, nv = 300, 220; th = np.linspace(0, 2 * np.pi, nu, endpoint=False); h = np.linspace(-14, 178, nv)
    T, Z = np.meshgrid(th, h); u = np.clip(Z / 178, 0, 1); R = 41 * (1 - u) ** 0.62 * (1 - 0.14 * np.sin(u * 3.1)) + 1.0; D = np.stack([np.cos(T), np.sin(T), Z / 60], -1).reshape(-1, 3)
    n = fbm(D * np.array([1, 1, 1.0]), 2.1, 7, True).reshape(R.shape); n = (n - n.mean()) / n.std(); n2 = fbm(D, 7.0, 5).reshape(R.shape)
    flat = np.exp(-((Z - 20) / 15) ** 4) * 0.72
    R2 = R * (1 + (0.13 * n + 0.07 * n2) * (1 - flat)); P = np.stack([R2 * np.cos(T), R2 * np.sin(T), Z + 3.5 * n2], -1).reshape(-1, 3)
    return grid_mesh("mandara", P, nu, nv, rock_mat("mand", (0.045, 0.034, 0.03), (0.13, 0.095, 0.07), (0.055, 0.085, 0.03), 0.05, 0.66), True)

def serpent(path, rad, n=900, k=28, head=False):
    p = spline(path, n); t = np.gradient(p, axis=0); ds = np.linalg.norm(t, axis=1); t /= ds[:, None]; L = np.cumsum(ds)
    up = np.array([0, 0, 1.0]); sd = np.cross(t, up); sd /= np.linalg.norm(sd, axis=1, keepdims=True); nn = np.cross(sd, t); a = np.linspace(0, 2 * np.pi, k, endpoint=False)
    r = rad if np.ndim(rad) else np.full(n, rad)
    P = (p[:, None] + (np.cos(a)[None, :, None] * sd[:, None] + np.sin(a)[None, :, None] * nn[:, None]) * r[:, None, None]).reshape(-1, 3)
    uv = np.stack([np.repeat(L, k) / np.mean(r), np.tile(a, n), np.zeros(n * k)], 1)
    m, N, K, b = nodes("snake"); g = G(N, K); at = N.new("ShaderNodeAttribute"); at.attribute_name = "uvp"; s = N.new("ShaderNodeSeparateXYZ"); K.new(at.outputs["Vector"], s.inputs[0])
    sl = N.new("ShaderNodeValue"); sl.name = "slide"; U = g.m("ADD", s.outputs[0], sl.outputs[0]); A = s.outputs[1]
    cy = g.m("MULTIPLY", U, 3.2); cx = g.m("MULTIPLY", A, 20 / (2 * math.pi)); w = lambda q: g.m("ABSOLUTE", g.m("SUBTRACT", g.m("FRACT", q), 0.5))
    d1 = w(g.m("ADD", cx, cy)); d2 = w(g.m("SUBTRACT", cx, cy)); scale = g.m("MINIMUM", g.ramp(d1, 0.5, 0.30), g.ramp(d2, 0.5, 0.30)) # diamond scales
    belly = g.ramp(g.m("SINE", A), -0.35, -0.75); c = N.new("ShaderNodeCombineXYZ"); K.new(g.m("MULTIPLY", U, 0.30), c.inputs[0]); K.new(g.m("SINE", A), c.inputs[1]); pat = g.noise(c.outputs[0], 2.2, 3)
    col = g.mix(g.ramp(pat, 0.45, 0.58), (0.035, 0.075, 0.028), (0.24, 0.17, 0.035)); col = g.mix(belly, col, (0.42, 0.34, 0.17)); col = g.mix(g.m("MULTIPLY", g.m("SUBTRACT", 1.0, scale), 0.8), col, (0.008, 0.010, 0.006))
    K.new(col, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.30; b.inputs["Coat Weight"].default_value = 0.4
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.8; bp.inputs["Distance"].default_value = float(np.mean(r)) * 0.10; K.new(scale, bp.inputs["Height"]); K.new(bp.outputs["Normal"], b.inputs["Normal"])
    return grid_mesh("serpent", P, k, n, m, True, uv), sl

class Sea:
    def __init__(s, size=620, n=420, z0=-7.0, centre=(0, -60)):
        q = np.sign(np.linspace(-1, 1, n)) * np.abs(np.linspace(-1, 1, n)) ** 1.7 * size; X, Y = np.meshgrid(q + centre[0], q + centre[1]); s.X, s.Y, s.z0, s.n = X, Y, z0, n
        m, N, L, b = nodes("sea"); g = G(N, L); s.v = {}
        for k in ("time", "poison", "churn"): v = N.new("ShaderNodeValue"); v.name = k; s.v[k] = v.outputs[0]
        ge = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(ge.outputs["Position"], sp.inputs[0]); x, y, z = sp.outputs; T = s.v["time"]
        r = g.m("SQRT", g.m("ADD", g.m("POWER", x, 2.0), g.m("POWER", y, 2.0))); th = g.m("ARCTAN2", y, x)
        sw = g.m("ADD", g.m("MULTIPLY", g.m("LOGARITHM", g.m("MAXIMUM", r, 1.0), 2.718), 2.6), g.m("MULTIPLY", T, 0.55)) # swirl the foam round the mountain
        a2 = g.m("ADD", th, sw); c = N.new("ShaderNodeCombineXYZ"); L.new(g.m("MULTIPLY", g.m("COSINE", a2), 1.0), c.inputs[0]); L.new(g.m("SINE", a2), c.inputs[1]); L.new(g.m("MULTIPLY", r, 0.055), c.inputs[2])
        f1 = g.noise(c.outputs[0], 2.3, 10, 0.68); c2 = N.new("ShaderNodeCombineXYZ"); L.new(g.m("MULTIPLY", x, 0.05), c2.inputs[0]); L.new(g.m("MULTIPLY", y, 0.05), c2.inputs[1]); L.new(g.m("MULTIPLY", T, 0.25), c2.inputs[2]); f2 = g.noise(c2.outputs[0], 1.6, 11, 0.7)
        near = g.ramp(r, 150.0, 45.0); foam = g.ramp(g.m("ADD", f1, g.m("MULTIPLY", near, 0.16)), 0.57, 0.70); foam = g.m("MULTIPLY", foam, g.ramp(f2, 0.36, 0.56)); foam = g.m("MAXIMUM", foam, g.m("MULTIPLY", g.ramp(z, z0 + 2.6, z0 + 4.6), g.ramp(f2, 0.42, 0.6)))
        col = g.mix(foam, (0.012, 0.075, 0.085), (0.62, 0.66, 0.66))
        # the poison runs outwards over the water
        edge = g.m("MULTIPLY", s.v["poison"], 260.0); pn = g.m("ADD", r, g.m("MULTIPLY", g.m("SUBTRACT", f1, 0.5), 95.0)); inside = g.ramp(pn, edge, g.m("SUBTRACT", edge, 55.0))
        vein = g.m("SUBTRACT", 1.0, g.ramp(g.m("ABSOLUTE", g.m("SUBTRACT", f1, 0.52)), 0.0, 0.055)); vein = g.m("ADD", g.m("MULTIPLY", vein, 1.0), 0.10)
        rim = g.m("MULTIPLY", g.band(pn, g.m("SUBTRACT", edge, 20.0), 4.0, 24.0), g.ramp(s.v["poison"], 0.0, 0.06))
        em = g.m("MULTIPLY", g.m("ADD", g.m("MULTIPLY", inside, vein), g.m("MULTIPLY", rim, 0.5)), g.m("ADD", 0.5, f2)); ecol = g.mix(g.ramp(f2, 0.38, 0.62), (0.16, 0.03, 1.0), (0.02, 0.85, 0.62))
        L.new(g.mix(g.m("MULTIPLY", inside, 0.9), col, (0.012, 0.006, 0.035)), b.inputs["Base Color"]); L.new(ecol, b.inputs["Emission Color"]); L.new(g.m("MULTIPLY", em, 2.1), b.inputs["Emission Strength"])
        L.new(g.m("ADD", 0.07, g.m("MULTIPLY", foam, 0.6)), b.inputs["Roughness"]); b.inputs["IOR"].default_value = 1.33
        bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.55; bp.inputs["Distance"].default_value = 2.2; L.new(g.m("ADD", f2, g.m("MULTIPLY", f1, 0.7)), bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
        s.o = grid_mesh("sea", np.stack([X, Y, X * 0 + z0], -1).reshape(-1, 3), n, n, m)
    def at(s, t, poison=0.0):
        X, Y = s.X, s.Y; r = np.hypot(X, Y) + 1e-3; th = np.arctan2(Y, X); Z = np.zeros_like(X); rng = np.random.default_rng(3)
        for _ in range(22):
            a = rng.normal(0.9, 0.8); l = rng.uniform(9, 70); k = 2 * np.pi / l; w = math.sqrt(98.0 * k) * 0.55; ph = rng.random() * 6.28
            q = np.sin(k * (X * math.cos(a) + Y * math.sin(a)) - w * t + ph); Z += (l ** 0.70) * 0.040 * (1 - np.abs(q) ** 1.5) * 1.1
        near = np.exp(-((r - 42) / 62).clip(0) ** 2); Z += near * (2.6 * np.sin(3 * th + 7.5 * np.log(r) + 2.0 * t) + 1.5 * np.sin(5 * th + 11 * np.log(r) + 3.1 * t)); Z -= 5.0 * np.exp(-((r - 46) / 30) ** 2)
        P = np.stack([X, Y, s.z0 + Z - Z.mean()], -1).astype(np.float32); s.o.data.vertices.foreach_set("co", P.ravel()); s.o.data.update()
        s.v["time"].default_value = t; s.v["poison"].default_value = poison

def smoke(size, loc, shape="plume"):
    """a lit cloud of poison; values: time, grow, power"""
    bpy.ops.mesh.primitive_cube_add(size=2, location=loc); o = bpy.context.object; o.scale = size; m = bpy.data.materials.new("smoke"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.remove(N["Principled BSDF"]); g = G(N, L)
    v = {}
    for k in ("time", "grow", "power"): q = N.new("ShaderNodeValue"); q.name = k; v[k] = q.outputs[0]
    t = N.new("ShaderNodeTexCoord"); s = N.new("ShaderNodeSeparateXYZ"); L.new(t.outputs["Object"], s.inputs[0]); x, y, z = s.outputs; h = g.m("MULTIPLY", g.m("ADD", z, 1.0), 0.5)
    k = max(size); c = N.new("ShaderNodeCombineXYZ")
    for i, (a, q) in enumerate(((x, size[0] / k), (y, size[1] / k))): L.new(g.m("MULTIPLY", a, q), c.inputs[i])
    L.new(g.m("SUBTRACT", g.m("MULTIPLY", z, size[2] / k), g.m("MULTIPLY", v["time"], 0.16)), c.inputs[2])
    n = N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 3.4; n.inputs["Detail"].default_value = 6; n.inputs["Roughness"].default_value = 0.58; n.inputs["Distortion"].default_value = 0.7; L.new(c.outputs[0], n.inputs["Vector"]); n = n.outputs[0]
    r = g.m("SQRT", g.m("ADD", g.m("POWER", x, 2.0), g.m("POWER", y, 2.0)))
    if shape == "plume": # a mushroom that widens and rises with grow
        top = g.m("MULTIPLY", v["grow"], 0.95); wide = g.m("ADD", 0.40, g.m("MULTIPLY", g.m("POWER", g.m("DIVIDE", h, g.m("MAXIMUM", top, 0.05)), 2.0), g.m("MULTIPLY", v["grow"], 0.62)))
        env = g.m("MINIMUM", g.m("SUBTRACT", 1.0, g.m("DIVIDE", r, wide)), g.m("MULTIPLY", g.m("SUBTRACT", top, h), 4.0)); roll = g.m("SUBTRACT", g.m("MULTIPLY", v["grow"], 0.95), r); env = g.m("MAXIMUM", env, g.m("MINIMUM", g.m("MULTIPLY", roll, 2.2), g.m("MULTIPLY", g.m("SUBTRACT", 0.16, h), 7.0)))
    else: # a bank of fog rolling in from the front
        env = g.m("SUBTRACT", g.m("MULTIPLY", v["grow"], 1.6), g.m("ADD", h, g.m("MULTIPLY", g.m("ADD", y, 1.0), 0.45)))
    edge = g.m("MULTIPLY", g.ramp(g.m("MAXIMUM", g.m("ABSOLUTE", x), g.m("ABSOLUTE", y)), 1.0, 0.8), g.ramp(h, 0.0, 0.01)); d = g.m("ADD", g.m("MULTIPLY", env, 1.5), g.m("MULTIPLY", g.m("SUBTRACT", n, 0.50), 2.2)); d = g.m("MULTIPLY", g.m("MULTIPLY", g.ramp(d, 0.0, 0.45), edge), g.ramp(env, -0.10, 0.06))
    p = N.new("ShaderNodeVolumePrincipled"); p.inputs["Color"].default_value = (0.16, 0.10, 0.36, 1); p.inputs["Anisotropy"].default_value = 0.3; L.new(g.m("MULTIPLY", d, 9.0 / k), p.inputs["Density"])
    hot = g.m("MULTIPLY", d, g.ramp(n, 0.50, 0.70)); L.new(g.m("MULTIPLY", g.m("MULTIPLY", hot, v["power"]), 1.0 / k), p.inputs["Emission Strength"]); L.new(g.mix(g.ramp(h, 0.0, 0.55), (0.02, 0.80, 0.62), (0.20, 0.05, 1.0)), p.inputs["Emission Color"])
    L.new(p.outputs[0], N["Material Output"].inputs["Volume"]); o.data.materials.append(m); return o, v

def cloth(name, col, trim):
    m, N, L, b = nodes(name); g = G(N, L); a = N.new("ShaderNodeAttribute"); a.attribute_name = "rest"; s = N.new("ShaderNodeSeparateXYZ"); L.new(a.outputs["Vector"], s.inputs[0]); th = g.m("ARCTAN2", s.outputs[1], s.outputs[0])
    w = g.m("SINE", g.m("ADD", g.m("MULTIPLY", th, 44.0), g.m("MULTIPLY", g.noise(a.outputs["Vector"], 0.7), 9.0))); L.new(g.mix(g.ramp(w, -1.0, 0.6), tuple(x * 0.62 for x in col), col), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.75; b.inputs["Sheen Weight"].default_value = 0.3
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 1.0; bp.inputs["Distance"].default_value = 0.08; L.new(w, bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"]); return m

def man_skin(name, a, c):
    m, N, L, b = nodes(name); g = G(N, L); t = N.new("ShaderNodeAttribute"); t.attribute_name = "rest"; P = t.outputs["Vector"]; L.new(g.mix(g.noise(P, 1.5), a, c), b.inputs["Base Color"]); L.new(g.m("ADD", 0.33, g.m("MULTIPLY", g.noise(P, 12.0), 0.3)), b.inputs["Roughness"])
    b.inputs["Subsurface Weight"].default_value = 0.12; b.inputs["Subsurface Radius"].default_value = (0.12, 0.05, 0.03); b.inputs["Subsurface Scale"].default_value = 1.0
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.12; bp.inputs["Distance"].default_value = 0.01; L.new(g.noise(P, 34.0, 3), bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"]); return m

class Man:
    """one body shape with skin, dhoti and hair; pose() redraws every copy of it"""
    def __init__(s, targets, skin, dhoti, hair, sub=0):
        s.H = hero.Hero(targets); H = s.H; s.parts = []; R = conv(H.v0); V = conv(H.pose({})); s.col = bpy.data.collections.new("man"); s.R = R
        for g, mat, lv in (("body", skin, sub), ("helper-skirt", dhoti, 1), ("helper-hair", hair, 1)) + ((("lashes", hair, 0),) if sub else ()):
            f = [a for a, q in zip(H.faces, H.groups) if (q == g or (g == "lashes" and "eyelashes" in q)) and (g != "helper-hair" or (R[a].mean(0)[1] > -0.62 and R[a].mean(0)[2] > 5.9))]; o, used = mesh_from(g, V, f); me = o.data; a = me.attributes.new("rest", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", R[used].astype(np.float32).ravel()); me.materials.append(mat)
            if lv: md = o.modifiers.new("s", "SUBSURF"); md.levels = md.render_levels = lv
            if g == "helper-skirt": dm = o.modifiers.new("d", "DISPLACE"); dm.strength = 0.22; dm.mid_level = 0
            bpy.context.scene.collection.objects.unlink(o); s.col.objects.link(o); s.parts.append((o, used))
        s.foot = R[:13380, 2].min()
    def pose(s, rot):
        V = conv(s.H.pose(rot))
        for o, used in s.parts: o.data.vertices.foreach_set("co", V[used].astype(np.float32).ravel()); o.data.update()
        s.V = V; return V
    def place(s, loc, rz=0.0, scale=1.0):
        e = bpy.data.objects.new("inst", None); e.instance_type = "COLLECTION"; e.instance_collection = s.col; e.location = loc; e.rotation_euler = (0, 0, rz); e.scale = (scale,) * 3; bpy.context.scene.collection.objects.link(e); return e

MEN = {F + "universal-male-young-maxmuscle-averageweight": 0.7, F + "universal-male-young-averagemuscle-averageweight": 0.3, F + "proportions/male-young-maxmuscle-averageweight-idealproportions": 0.8, "expression/units/caucasian/eyebrows-left-down": 0.5, "expression/units/caucasian/eyebrows-right-down": 0.5}
def face(c, a, f): return {**MEN, F + "caucasian-male-young": c, F + "asian-male-young": a, F + "african-male-young": f}
