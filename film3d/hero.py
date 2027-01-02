"""Human figure from the CC0 MakeHuman base mesh: morphs, rig, pose. Works with bpy 5."""
import bpy, json, math, os
import numpy as np
from mathutils import Vector, Matrix, Quaternion
MH = os.environ.get("MH", "/tmp/nk/src/mh/makehuman/data/")

def conv(a):  # decimetres, y up -> metres-ish units (x10 = 1 unit per dm), z up
    return np.stack([a[:, 0], -a[:, 2], a[:, 1]], 1)

def read_obj():
    v, faces, groups, uv, fuv, g = [], [], [], [], [], None
    for line in open(MH + "3dobjs/base.obj"):
        p = line.split()
        if not p: continue
        if p[0] == "v": v.append([float(x) for x in p[1:4]])
        elif p[0] == "vt": uv.append([float(x) for x in p[1:3]])
        elif p[0] == "g": g = p[1]
        elif p[0] == "f":
            faces.append([int(x.split("/")[0]) - 1 for x in p[1:]]); fuv.append([int(x.split("/")[1]) - 1 for x in p[1:]]); groups.append(g)
    return np.array(v), faces, groups, np.array(uv), fuv

def morph(v, targets):
    v = v.copy()
    for name, w in targets.items():
        for line in open(MH + "targets/" + name + ".target"):
            if line[0] in "#\n": continue
            i, x, y, z = line.split(); v[int(i)] += np.array([float(x), float(y), float(z)]) * w
    return v

class Hero:
    def __init__(self, targets):
        v, self.faces, self.groups, self.uv, self.fuv = read_obj()
        self.v0 = morph(v, targets)
        rig = json.load(open(MH + "rigs/default.mhskel")); self.bones = rig["bones"]
        J = {k: self.v0[idx].mean(0) for k, idx in rig["joints"].items()}
        self.head = {b: J[d["head"]] for b, d in self.bones.items()}; self.tail = {b: J[d["tail"]] for b, d in self.bones.items()}
        W = json.load(open(MH + "rigs/default_weights.mhw"))["weights"]
        self.names = list(self.bones); self.W = np.zeros((len(v), len(self.names)))
        for k, b in enumerate(self.names):
            for i, w in W.get(b, []): self.W[i, k] = w
        s = self.W.sum(1, keepdims=True); self.W = np.where(s > 0, self.W / np.maximum(s, 1e-9), 0)
        self.W[s[:, 0] == 0, self.names.index("head")] = 1
        self.order = []
        def visit(b):
            self.order.append(b)
            for c, d in self.bones.items():
                if d["parent"] == b: visit(c)
        for b, d in self.bones.items():
            if d["parent"] is None: visit(b)

    def pose(self, rot):
        """rot: bone -> list of (axis xyz in MH space, degrees) about the bone head, in world axes before the parents move"""
        M = {}
        for b in self.order:
            p = self.bones[b]["parent"]; base = M[p] if p else Matrix.Identity(4)
            L = Matrix.Identity(4)
            r = rot.get(b, [])
            if isinstance(r, Matrix): L = r.to_4x4()
            else:
                for axis, deg in r: L = Matrix.Rotation(math.radians(deg), 4, Vector(axis)) @ L
            h = Vector(self.head[b]); M[b] = base @ Matrix.Translation(h) @ L @ Matrix.Translation(-h)
        self.M = M
        A = np.array([np.array(M[b]) for b in self.names])
        hv = np.concatenate([self.v0, np.ones((len(self.v0), 1))], 1)
        out = np.einsum("vb,bij,vj->vi", self.W, A, hv)
        return out[:, :3]

    def point(self, bone, at="head"):
        p = Vector(self.head[bone] if at == "head" else self.tail[bone]); return conv(np.array([self.M[bone] @ p]))[0]

def frame(x, hint):
    x = Vector(x).normalized(); z = x.cross(Vector(hint)).normalized(); return Matrix((x, z.cross(x), z)).transposed()

def arm(H, side, wrist, pole, palm, fingers, curl=25, spread=0.0, lift=6, thumb=0):
    """rotations that bring one wrist to a point. All in MH axes (x = his left, y up, z to the front).
    pole: where the elbow points; palm: way the palm faces; fingers: way the fingers point; curl: degrees per joint"""
    s = "." + side; h = {k: Vector(H.head[k + s]) for k in ("clavicle", "upperarm01", "lowerarm01", "wrist", "finger2-1", "finger5-1", "finger3-1")}
    sg = 1 if side == "L" else -1; out = {"clavicle" + s: [((0, 0, 1), sg * lift)]}
    C = Matrix.Rotation(math.radians(sg * lift), 3, "Z"); sh = h["clavicle"] + C @ (h["upperarm01"] - h["clavicle"])
    a, b = h["lowerarm01"] - h["upperarm01"], h["wrist"] - h["lowerarm01"]; la, lb = a.length, b.length
    d = Vector(wrist) - sh; L = min(d.length, (la + lb) * 0.995); d.normalize()
    ca = (la * la + L * L - lb * lb) / (2 * la * L); n = Vector(pole) - d * Vector(pole).dot(d); n.normalize()
    el = sh + (d * ca + n * math.sqrt(max(0, 1 - ca * ca))) * la; wr = sh + d * L
    r0 = (-b).cross(a); hinge = lambda u, v: u.cross(v)
    n_rest = a.cross(b); n_rest = n_rest if n_rest.length > 1e-3 else Vector((0, 1, 0)); n_new = (el - sh).cross(wr - el)
    U = frame(el - sh, n_new) @ frame(a, n_rest).transposed(); Lw = frame(wr - el, n_new) @ frame(b, n_rest).transposed()
    fd = h["finger3-1"] - h["wrist"]; across = h["finger5-1"] - h["finger2-1"]; pn = fd.cross(across).normalized()
    if pn.y > 0: pn = -pn  # the palm faces down in the rest pose
    W = frame(fingers, palm) @ frame(fd, pn).transposed()
    out["upperarm01" + s] = C.inverted() @ U
    # half of the forearm twist goes to the lower forearm
    rel = (Lw.inverted() @ W).to_quaternion(); ax = b.normalized(); tw = 2 * math.atan2(Vector((rel.x, rel.y, rel.z)).dot(ax), rel.w); tw = (tw + math.pi) % (2 * math.pi) - math.pi
    T = Matrix.Rotation(tw * 0.55, 3, ax)
    out["lowerarm01" + s] = U.inverted() @ Lw; out["lowerarm02" + s] = T; out["wrist" + s] = T.inverted() @ Lw.inverted() @ W
    for f in range(2, 6):
        for j in (1, 2, 3):
            k = f"finger{f}-{j}" + s; fdj = Vector(H.tail[k]) - Vector(H.head[k]); axis = fdj.cross(pn).normalized()
            out[k] = [(axis, curl * (0.75 if j == 1 else 1.0))] + ([(pn, sg * spread * (3.5 - f))] if j == 1 else [])
    for j in (1, 2, 3):
        k = f"finger1-{j}" + s; fdj = Vector(H.tail[k]) - Vector(H.head[k]); out[k] = [(fdj.cross(pn).normalized(), thumb)]
    return out

def mesh_from(name, V, faces, uv=None, fuv=None, smooth=True):
    used = sorted({i for f in faces for i in f}); ix = {a: b for b, a in enumerate(used)}
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in V[used]], [], [[ix[i] for i in f] for f in faces])
    if uv is not None:
        l = me.uv_layers.new(name="UVMap"); l.data.foreach_set("uv", np.array([uv[i] for f in fuv for i in f]).ravel())
    me.update()
    for p in me.polygons: p.use_smooth = smooth
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o["used"] = 0
    return o, used
