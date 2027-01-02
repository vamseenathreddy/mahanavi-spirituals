"""Shiva: figure, skin, hair, ornaments. build(pose) -> dict of handles."""
import bpy, math, random, sys, os
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hero import *

F = "macrodetails/"
TARGETS = {F+"caucasian-male-young": 0.55, F+"asian-male-young": 0.2, F+"african-male-young": 0.25,
  F+"universal-male-young-maxmuscle-averageweight": 0.55, F+"universal-male-young-averagemuscle-averageweight": 0.45,
  F+"proportions/male-young-maxmuscle-averageweight-idealproportions": 0.55, F+"proportions/male-young-averagemuscle-averageweight-idealproportions": 0.45,
  "head/head-oval": 0.25, "head/head-rectangular": 0.25, "chin/chin-width-incr": 0.35, "chin/chin-prominent-incr": 0.2, "chin/chin-bones-incr": 0.4, "neck/neck-scale-horiz-incr": 0.45, "neck/neck-scale-depth-incr": 0.3, "eyebrows/eyebrows-trans-down": 0.15, "mouth/mouth-angles-up": 0.35, "mouth/mouth-lowerlip-volume-incr": 0.2, "expression/units/caucasian/eye-left-closure": 0.22, "expression/units/caucasian/eye-right-closure": 0.22, "torso/torso-vshape-incr": 0.5, "torso/torso-muscle-pectoral-incr": 0.7, "torso/torso-muscle-dorsi-incr": 0.5, "nose/nose-scale-horiz-decr": 0.35, "nose/nose-width2-decr": 0.3, "chin/chin-jaw-drop-decr": 0.1,
  "mouth/mouth-scale-horiz-decr": 0.15, "eyes/l-eye-scale-incr": 0.35, "eyes/r-eye-scale-incr": 0.35}

def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m, m.node_tree.nodes, m.node_tree.links, m.node_tree.nodes["Principled BSDF"]

def plain(name, col, rough=0.5, metal=0.0, emit=None, power=0.0):
    m, N, L, b = nodes(name)
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = power
    return m

class G:  # tiny helper to write shader maths
    def __init__(s, N, L): s.N, s.L = N, L
    def val(s, v):
        n = s.N.new("ShaderNodeValue"); n.outputs[0].default_value = v; return n.outputs[0]
    def m(s, op, a, b=None, c=None, clamp=False):
        n = s.N.new("ShaderNodeMath"); n.operation = op; n.use_clamp = clamp
        for i, x in enumerate((a, b, c)):
            if x is None: continue
            if isinstance(x, (int, float)): n.inputs[i].default_value = x
            else: s.L.new(x, n.inputs[i])
        return n.outputs[0]
    def ramp(s, x, lo, hi):  # smooth 0..1
        n = s.N.new("ShaderNodeMapRange"); n.interpolation_type = "SMOOTHSTEP"
        s.L.new(x, n.inputs["Value"])
        for k, v in (("From Min", lo), ("From Max", hi)):
            if isinstance(v, (int, float)): n.inputs[k].default_value = v
            else: s.L.new(v, n.inputs[k])
        return n.outputs["Result"]
    def band(s, x, c, half, soft):
        d = s.m("ABSOLUTE", s.m("SUBTRACT", x, c)); return s.m("SUBTRACT", 1.0, s.ramp(d, half, half + soft))
    def mix(s, f, a, b):
        n = s.N.new("ShaderNodeMix"); n.data_type = "RGBA"
        s.L.new(f, n.inputs[0]) if not isinstance(f, (int, float)) else setattr(n.inputs[0], "default_value", f)
        for sock, x in ((n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(x, tuple): sock.default_value = (*x, 1)
            else: s.L.new(x, sock)
        return n.outputs[2]
    def noise(s, vec, scale, detail=6, rough=0.55):
        n = s.N.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough
        if vec is not None: s.L.new(vec, n.inputs["Vector"])
        return n.outputs[0]

def skin_material(H):
    m, N, L, b = nodes("skin"); g = G(N, L)
    a = N.new("ShaderNodeAttribute"); a.attribute_name = "rest"; sep = N.new("ShaderNodeSeparateXYZ"); L.new(a.outputs["Vector"], sep.inputs[0])
    x, y, z = sep.outputs; P = a.outputs["Vector"]
    n1 = g.noise(P, 1.2); n2 = g.noise(P, 9.0); n3 = g.noise(P, 42.0, 4)
    col = g.mix(g.ramp(n1, 0.3, 0.7), (0.105, 0.115, 0.165), (0.165, 0.165, 0.21))           # ash over skin
    col = g.mix(g.m("MULTIPLY", g.ramp(n2, 0.52, 0.75), 0.38), col, (0.34, 0.34, 0.37))      # patches of vibhuti
    red = N.new("ShaderNodeAttribute"); red.attribute_name = "warm"
    col = g.mix(g.m("MULTIPLY", red.outputs["Fac"], 0.75), col, (0.20, 0.075, 0.09))
    # three ash lines on the forehead and the tilak
    fz = conv(H.v0[BROW_MID][None])[0][2]; front = g.ramp(y, conv(H.v0[BROW_MID][None])[0][1] + 0.62, conv(H.v0[BROW_MID][None])[0][1] + 0.30)
    curve = g.m("ADD", z, g.m("MULTIPLY", g.m("MULTIPLY", x, x), 0.16)); edge = g.m("MULTIPLY", g.m("SUBTRACT", n3, 0.5), 0.05)
    zz = g.m("ADD", curve, edge); lines = None
    for c in (0.27, 0.40, 0.53):
        q = g.band(zz, fz + c, 0.022, 0.022); lines = q if lines is None else g.m("MAXIMUM", lines, q)
    lines = g.m("MULTIPLY", g.m("MULTIPLY", lines, front), g.m("SUBTRACT", 1.0, g.ramp(g.m("ABSOLUTE", x), 0.42, 0.56)))
    col = g.mix(g.m("MULTIPLY", lines, 0.85), col, (0.80, 0.78, 0.74))
    ex = g.m("DIVIDE", x, 0.042); ez = g.m("DIVIDE", g.m("SUBTRACT", z, fz + 0.40), 0.16)
    til = g.m("MULTIPLY", front, g.m("SUBTRACT", 1.0, g.ramp(g.m("ADD", g.m("MULTIPLY", ex, ex), g.m("MULTIPLY", ez, ez)), 0.75, 1.1)))
    col = g.mix(til, col, (0.42, 0.02, 0.012))
    # the throat: blue spreads from the centre, a glow travels down and stops
    blue = g.val(0.0); blue.node.name = "blue"; glowz = g.val(99.0); glowz.node.name = "glowz"; power = g.val(0.0); power.node.name = "glowp"
    nk0 = conv(np.array([H.head["neck01"]]))[0]; nk1 = conv(np.array([H.head["head"]]))[0]; mid = 6.70
    d = g.m("SQRT", g.m("ADD", g.m("POWER", g.m("SUBTRACT", z, mid), 2.0), g.m("MULTIPLY", g.m("POWER", x, 2.0), 0.12)))
    d = g.m("ADD", d, g.m("MULTIPLY", g.m("SUBTRACT", g.noise(P, 3.0), 0.5), 0.35))
    reach = g.m("MULTIPLY", blue, 0.78)
    nb = g.m("MULTIPLY", g.ramp(d, reach, g.m("SUBTRACT", reach, 0.30)), g.ramp(blue, 0.0, 0.12))
    headw = N.new("ShaderNodeAttribute"); headw.attribute_name = "neckmask"; nb = g.m("MULTIPLY", nb, headw.outputs["Fac"])
    vein = g.m("SUBTRACT", 1.0, g.ramp(g.m("ABSOLUTE", g.m("SUBTRACT", g.noise(P, 2.6, 3), 0.5)), 0.0, 0.035))
    bcol = g.mix(g.m("MULTIPLY", vein, 0.5), (0.010, 0.050, 0.34), (0.03, 0.22, 0.62)); col = g.mix(g.m("MULTIPLY", nb, 0.93), col, bcol)
    L.new(col, b.inputs["Base Color"])
    gd = g.m("ADD", g.m("POWER", g.m("DIVIDE", g.m("SUBTRACT", z, glowz), 0.24), 2.0), g.m("POWER", g.m("DIVIDE", x, 0.20), 2.0))
    ghot = g.m("MULTIPLY", g.m("EXPONENT", g.m("MULTIPLY", gd, -1.0)), 1.0); frontn = g.ramp(y, nk0[1] + 0.2, nk0[1] - 0.5)
    L.new(g.m("MULTIPLY", g.m("MULTIPLY", ghot, power), frontn), b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = (0.01, 0.16, 1.0, 1)
    L.new(g.m("ADD", 0.36, g.m("MULTIPLY", n2, 0.28)), b.inputs["Roughness"])
    b.inputs["Subsurface Weight"].default_value = 0.16; b.inputs["Subsurface Radius"].default_value = (0.10, 0.05, 0.035); b.inputs["Subsurface Scale"].default_value = 1.0
    b.inputs["Specular IOR Level"].default_value = 0.45
    vo = N.new("ShaderNodeTexVoronoi"); vo.inputs["Scale"].default_value = 30; L.new(P, vo.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.14; bp.inputs["Distance"].default_value = 0.010
    L.new(g.m("ADD", vo.outputs["Distance"], g.m("MULTIPLY", n3, 0.9)), bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m

BROW_MID = None
def find_marks(H):
    """front of the face at brow height, from the rig's eye centres"""
    global BROW_MID
    e = (H.head["eye.L"] + H.head["eye.R"]) / 2
    body = sorted({i for f, g in zip(H.faces, H.groups) if g == "body" for i in f}); v = H.v0[body]
    ok = np.abs(v[:, 0]) < 0.03; c = np.array(body)[ok]; t = e[1] + 0.22
    near = c[np.abs(H.v0[c][:, 1] - t) < 0.10]; BROW_MID = near[np.argmax(H.v0[near][:, 2])]
    return e

def eyeball(c, rad):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=48, radius=rad * 0.985, location=c); e = bpy.context.object; bpy.ops.object.shade_smooth()
    m, N, L, b = nodes("eye"); g = G(N, L); tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    d = g.m("DIVIDE", g.m("SQRT", g.m("ADD", g.m("POWER", sp.outputs[0], 2.0), g.m("POWER", sp.outputs[2], 2.0))), rad)
    iris = g.mix(g.ramp(d, 0.18, 0.44), (0.16, 0.065, 0.02), (0.03, 0.012, 0.006)); colr = g.mix(g.ramp(d, 0.43, 0.49), iris, (0.62, 0.58, 0.55)); colr = g.mix(g.ramp(d, 0.185, 0.165), colr, (0.002, 0.002, 0.002))
    L.new(colr, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.06; b.inputs["Coat Weight"].default_value = 1.0; e.data.materials.append(m); return e

def brows(bvh, B, rng, hp=lambda p: p):
    lines = []
    for sx in (-1, 1):
        for _ in range(420):
            u = rng.random(); xx = sx * (0.15 + 0.46 * u); zz = B[2] + 0.045 + 0.085 * math.sin(min(1, u * 1.15 + 0.12) * math.pi * 0.58) - 0.055 * max(0, u - 0.62) * 3 + 0.02 + rng.normal(0, 0.0135 * (1.15 - 0.8 * u))
            hit = bvh.ray_cast(Vector((xx, B[1] - 2, zz)), Vector((0, 1, 0)))
            if hit[0] is None: continue
            p0 = np.array(hit[0]); nn = np.array(hit[1]); dr = np.array([sx * (0.5 + 0.7 * u), 0, 0.75 * (1 - u) - 0.15]) + rng.normal(0, 0.12, 3); dr -= nn * dr.dot(nn); dr /= np.linalg.norm(dr); ln = 0.060 * rng.uniform(0.7, 1.15)
            lines.append(np.array([hp(p0 + dr * ln * s + nn * (0.016 * math.sin(s * 2.2) + 0.002)) for s in np.linspace(0, 1, 5)]))
    return lines

def strands(name, lines, radius, mat):
    n = [len(l) for l in lines]; hc = bpy.data.hair_curves.new(name); hc.add_curves(n)
    hc.position_data.foreach_set("vector", np.concatenate(lines).astype(np.float32).ravel())
    at = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT")
    at.data.foreach_set("value", np.concatenate([radius * np.linspace(1.0, 0.35, k) for k in n]).astype(np.float32))
    o = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(o); hc.materials.append(mat); return o

def hair_material(name, melanin=0.96, rough=0.34, red=0.35):
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links
    h = N.new("ShaderNodeBsdfHairPrincipled"); h.parametrization = "MELANIN"
    h.inputs["Melanin"].default_value = melanin; h.inputs["Melanin Redness"].default_value = red; h.inputs["Roughness"].default_value = rough
    h.inputs["Random Color"].default_value = 0.4
    L.new(h.outputs[0], N["Material Output"].inputs["Surface"]); return m

def spline(pts, n):
    p = np.array(pts, float); p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); out = []
    k = len(p) - 3
    for t in np.linspace(0, k - 1e-6, n):
        i = int(t); u = t - i; a, b, c, d = p[i:i + 4]
        out.append(0.5 * ((2 * b) + (-a + c) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (-a + 3 * b - 3 * c + d) * u ** 3))
    return np.array(out)

def rope(guide, count, thick, rng, turns=3.0, n=46, flare=0.5):
    """strands twisting around a guide line: one matted lock"""
    g = spline(guide, n); t = np.gradient(g, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)
    up = np.cross(t, [0.3, 0.2, 1.0]); up /= np.maximum(np.linalg.norm(up, axis=1, keepdims=True), 1e-6); sd = np.cross(t, up); s = np.linspace(0, 1, n)[:, None]
    lines = []
    for _ in range(count):
        r = thick * math.sqrt(rng.random()); a = rng.random() * 6.283; w = a + turns * 6.283 * s[:, 0] * (0.8 + 0.3 * rng.random())
        prof = (0.55 + 0.65 * np.sin(np.pi * np.clip(s[:, 0] * 1.1 + 0.15, 0, 1))) * (1 - flare * s[:, 0] ** 3) * (1 + 0.12 * np.sin(s[:, 0] * 25 + a))
        off = (np.cos(w)[:, None] * up + np.sin(w)[:, None] * sd) * (r * prof)[:, None]
        lines.append(g + off + rng.normal(0, 0.004, g.shape).cumsum(0) * 0.35)
    return lines

def build(rot, hair=1.0, expr=None):
    T = dict(TARGETS); T.update(expr or {}); H = Hero(T); eye_mid = find_marks(H)
    V = conv(H.pose(rot)); R = conv(H.v0); rng = np.random.default_rng(4); S = bpy.context.scene; out = {"H": H, "V": V, "R": R}
    # body without the parts that exist only for fitting clothes
    sel = [(f, u) for f, u, g in zip(H.faces, H.fuv, H.groups) if g == "body"]
    body, used = mesh_from("body", V, [a for a, _ in sel], H.uv, [b for _, b in sel]); me = body.data
    r = me.attributes.new("rest", "FLOAT_VECTOR", "POINT"); r.data.foreach_set("vector", R[used].astype(np.float32).ravel())
    nk = [H.names.index(b) for b in ("neck01", "neck02", "neck03")]; w = H.W[used]
    chin = conv(np.array([H.head["jaw"]]))[0]
    zc = conv(np.array([H.head["head"]]))[0][2]; mask = np.clip((7.13 + 0.30 * np.clip((R[used][:, 1] + 1.35) / 0.9, 0, 1) - R[used][:, 2]) / 0.16, 0, 1)
    a = me.attributes.new("neckmask", "FLOAT", "POINT"); a.data.foreach_set("value", mask.astype(np.float32))
    # warmer lips, lids, ears, finger tips
    lipc = conv(np.array([(H.tail["oris05"] + H.tail["oris01"]) / 2]))[0]; p = R[used]
    lips = np.exp(-(((p[:, 0] - lipc[0]) / 0.27) ** 4 + ((p[:, 2] - lipc[2]) / 0.085) ** 4)) * (p[:, 1] < lipc[1] + 0.22)
    a = me.attributes.new("warm", "FLOAT", "POINT"); a.data.foreach_set("value", lips.astype(np.float32))
    skin = skin_material(H); me.materials.append(skin); md = body.modifiers.new("s", "SUBSURF"); md.levels = 1; md.render_levels = 2
    out["body"], out["skin"] = body, skin
    # eyes
    for s in "lr":
        ids = sorted({i for f, g in zip(H.faces, H.groups) if g == f"helper-{s}-eye" for i in f}); q = V[ids]; c = (q.max(0) + q.min(0)) / 2; rad = (q.max(0) - q.min(0)).max() / 2
        out["eye_" + s] = eyeball(c, rad)
    dark = plain("lash", (0.01, 0.008, 0.008), 0.6)
    lf = [f for f, g in zip(H.faces, H.groups) if "eyelashes" in g]; lash, _ = mesh_from("lash", V, lf); lash.data.materials.append(dark)
    hm = hair_material("hair")
    # move points given in rest space rigidly with the head
    HM = H.M["head"]
    def hp(p):  # rest z-up -> posed z-up
        q = Vector((p[0], p[2], -p[1])); q = HM @ q; return np.array([q.x, -q.z, q.y])
    B = R[BROW_MID]; em = conv(np.array([eye_mid]))[0]; out["hp"] = hp; out["brow"] = B
    # surface lookup on the resting body
    from mathutils.bvhtree import BVHTree
    bvh = BVHTree.FromPolygons([tuple(q) for q in R], [f for f, _ in sel])
    # brows
    lines = brows(bvh, B, rng, hp)
    strands("brows", lines, 0.0026, hm)
    # jata: combed up to a knot, coiled, with loose locks over the shoulders
    sk = R[used]; hw = H.W[used][:, H.names.index("head")]; top = R[used][:, 2].max(); ctr = np.array([0, em[1] + 0.95, B[2] + 0.28])
    knot = np.array([0, ctr[1] - 0.05, top + 0.10]); lines = []; N_ = int(26000 * hair); tries = 0
    while len(lines) < N_ and tries < N_ * 12:
        tries += 1; d = rng.normal(size=3); d /= np.linalg.norm(d)
        hit = bvh.ray_cast(Vector(ctr + d * 4), Vector(-d)); 
        if hit[0] is None: continue
        p0 = np.array(hit[0]); back = (p0[1] - B[1]) / 1.9
        line = B[2] + 0.70 - 1.05 * np.clip((back - 0.12) / 0.33, 0, 1) - 0.55 * np.clip((back - 0.55) / 0.35, 0, 1)  # hairline
        if abs(p0[0]) > 0.3: line -= 0.0
        if p0[2] < line + rng.normal(0, 0.035) + 0.06 * math.sin(p0[0] * 9) or (abs(p0[0]) > 0.72 and p0[2] < B[2] + 0.1 and back < 0.62): continue
        v0 = p0 - ctr; v1 = knot - ctr; r0 = np.linalg.norm(v0); r1 = np.linalg.norm(v1); pts = []
        a0 = v0 / r0; a1 = v1 / r1; om = math.acos(np.clip(a0.dot(a1), -1, 1)); lift = 0.02 + 0.10 * rng.random(); wob = rng.random() * 6.28
        for s in np.linspace(0, 1, 14):
            di = (math.sin((1 - s) * om) * a0 + math.sin(s * om) * a1) / max(math.sin(om), 1e-4); h2 = bvh.ray_cast(Vector(ctr + di * 4), Vector(-di)); base = np.linalg.norm(np.array(h2[0]) - ctr) if h2[0] else r0
            pts.append(ctr + di * (base + lift * min(1, s * 5) * (1 + 0.25 * math.sin(s * 9 + wob)) + 0.02 * s))
        lines.append(np.array([hp(q) for q in pts]))
    # the coil
    coil = []
    for k in range(5):
        rr = 0.50 - 0.075 * k; z0 = top + 0.10 + 0.20 * k; ph = k * 2.1
        coil += rope([(rr * math.cos(ph + a), knot[1] + rr * math.sin(ph + a) * 0.95, z0 + 0.20 * a / 7.6) for a in np.linspace(0, 7.6, 14)], int(1300 * hair), 0.145, rng, 5.0, 70, 0.1)
    coil += rope([(0.1, knot[1], top + 1.0), (0.05, knot[1], top + 1.18), (-0.1, knot[1] + 0.05, top + 1.33), (-0.28, knot[1] + 0.1, top + 1.27)], int(900 * hair), 0.15, rng, 2.0, 30, 0.8)
    lines += [np.array([hp(q) for q in l]) for l in coil]
    strands("jata", lines, 0.0048, hm)
    nb = np.array(V[used]); locks = []
    calm = {k: q for k, q in rot.items() if not any(w_ in k for w_ in ("arm", "wrist", "finger", "clavicle"))}; V2 = conv(H.pose(calm)); H.pose(rot)
    bv2 = BVHTree.FromPolygons([tuple(q) for q in V2], [f for f, _ in sel])
    def rest_on(x, z, side, gap):  # front (-1) or back (+1) of the posed body
        h = bv2.ray_cast(Vector((x, -6.0 * (1 if side < 0 else -1), z)), Vector((0, 1 if side < 0 else -1, 0)))
        return np.array([x, (h[0].y if h[0] else 0.3) + side * gap, z])
    sh = H.point("upperarm01.L"); ne = H.point("neck01")
    for sx in (-1, 1):
        for k in range(7):
            st = hp(np.array([sx * (0.66 - 0.05 * k), ctr[1] + 0.05 + 0.10 * k, B[2] - 0.08 - 0.10 * (k % 3)])); x1 = sx * (0.98 + 0.125 * k); z1 = sh[2] + 0.35 - 0.05 * k
            if k < 4:
                g = [st, st + np.array([sx * 0.12, 0.05, -0.55]), np.array([sx * (0.82 + 0.1 * k), ne[1] - 0.05, z1 + 0.28])]
                for j in range(6): g.append(rest_on(x1 + sx * (0.05 * math.sin(j * 1.3 + k * 2.1) - 0.02 * j), z1 - 0.15 - (0.36 + 0.07 * ((k * 5) % 3)) * j, -1, 0.10 + 0.035 * (k % 2)))
            else:
                g = [st, st + np.array([sx * 0.16, 0.18, -0.6]), np.array([sx * (0.55 + 0.12 * k), ne[1] + 0.35, z1 + 0.2])]
                for j in range(4): g.append(rest_on(x1, z1 - 0.3 - 0.5 * j, 1, 0.12))
            locks += rope(g, int(1000 * hair), 0.125 + 0.03 * rng.random(), rng, 1.6 + rng.random() * 1.6, 60, 0.75)
    strands("locks", locks, 0.0046, hm)
    out.update(knot=hp(knot), top=top, rest_on=rest_on, hm=hm, bvh=bv2)
    return out

def beads(points, rad, mat, name="bead"):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=rad); b = bpy.context.object; bpy.ops.object.shade_smooth(); me = b.data; me.materials.append(mat)
    bpy.data.objects.remove(b)
    for i, p in enumerate(points):
        o = bpy.data.objects.new(name, me); o.location = p; o.rotation_euler = (i * 1.3, i * 2.1, i); bpy.context.scene.collection.objects.link(o)

def rudraksha():
    m, N, L, b = nodes("rud"); g = G(N, L); tc = N.new("ShaderNodeTexCoord"); n = g.noise(tc.outputs["Object"], 24, 5, 0.7)
    L.new(g.mix(g.ramp(n, 0.35, 0.65), (0.045, 0.014, 0.007), (0.20, 0.075, 0.03)), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.5
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 1.0; bp.inputs["Distance"].default_value = 0.03; L.new(n, bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"]); return m

def necklace(D, drop, width, rad, mat, count):
    H = D["H"]; ne = H.point("neck01"); pts = []
    for a in np.linspace(-math.pi * 0.5, math.pi * 0.5, count):
        x = width * math.sin(a); z = ne[2] + 0.30 - drop * math.cos(a) ** 0.8 if abs(a) < math.pi / 2 - 1e-6 else ne[2] + 0.30
        pts.append(D["rest_on"](x, z, -1, rad * 0.8))
    beads(pts, rad, mat); return pts
