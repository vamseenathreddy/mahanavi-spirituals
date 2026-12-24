"""Shapes, placing, the camera and the call into raster.c (compiled on first use)."""

from __future__ import annotations

import ctypes
import functools
import itertools
import math
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np

HERE = Path(__file__).parent
W, H = 1080, 1920
F32 = np.float32


def v3(*p) -> np.ndarray:
    return np.array(p, F32)


def unit(v):
    return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)


def rx(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], F32)


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]], F32)


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], F32)


def basis(axis) -> np.ndarray:
    """3x3 whose middle column points along axis"""
    up = unit(np.asarray(axis, F32))
    helper = v3(0, 0, 1) if abs(up[2]) < 0.9 else v3(1, 0, 0)
    side = unit(np.cross(up, helper))
    front = np.cross(side, up)
    return np.stack([side, up, front], axis=1)


def place(pos=(0, 0, 0), yaw=0.0, scale=1.0, pitch=0.0, roll=0.0) -> np.ndarray:
    m = np.eye(4, dtype=F32)
    m[:3, :3] = ry(yaw) @ rx(pitch) @ rz(roll) * scale
    m[:3, 3] = pos
    return m


# ---------------------------------------------------------------- shapes, each (vertices, normals, faces)
def _bands(rows: int, cols: int) -> np.ndarray:
    i = np.arange(rows - 1)[:, None] * cols + np.arange(cols)
    j = np.arange(rows - 1)[:, None] * cols + (np.arange(cols) + 1) % cols
    return np.concatenate([np.stack([i, i + cols, j + cols], -1), np.stack([i, j + cols, j], -1)]).reshape(-1, 3)


@functools.cache
def _unit_sphere(cols: int, rows: int):
    u = np.linspace(0, 2 * math.pi, cols, endpoint=False)
    v = np.linspace(0, math.pi, rows + 1)
    pts = np.stack([np.outer(np.sin(v), np.cos(u)), np.outer(np.cos(v), np.ones_like(u)),
                    np.outer(np.sin(v), np.sin(u))], -1).reshape(-1, 3).astype(F32)
    return pts, _bands(rows + 1, cols)


def ball(c, radii, m=None, detail=(20, 14)):
    pts, faces = _unit_sphere(*detail)
    radii = np.broadcast_to(np.asarray(radii, F32), (3,))
    p, n = pts * radii, unit(pts / radii)
    if m is not None:
        p, n = p @ m.T, n @ m.T
    return p + np.asarray(c, F32), n, faces


def bead(c, r):
    return ball(c, r, detail=(8, 6))


def frustum(a, b, r1, r2, sides=14):
    a, b = np.asarray(a, F32), np.asarray(b, F32)
    frame = basis(b - a)
    ang = np.linspace(0, 2 * math.pi, sides, endpoint=False, dtype=F32)
    ring = np.cos(ang)[:, None] * frame[:, 0] + np.sin(ang)[:, None] * frame[:, 2]
    pts = np.concatenate([a + ring * r1, b + ring * r2])
    return pts, np.concatenate([ring, ring]), _bands(2, sides)


def merge(*meshes):
    offsets = np.cumsum([0] + [len(m[0]) for m in meshes[:-1]])
    return (np.concatenate([m[0] for m in meshes]), np.concatenate([m[1] for m in meshes]),
            np.concatenate([m[2] + o for m, o in zip(meshes, offsets, strict=True)]))


def capsule(a, b, r1, r2=None, sides=14):
    r2 = r1 if r2 is None else r2
    return merge(frustum(a, b, r1, r2, sides), ball(a, r1, detail=(sides, 8)), ball(b, r2, detail=(sides, 8)))


def bezier(p0, p1, p2, p3, n=16) -> np.ndarray:
    u = np.linspace(0, 1, n, dtype=F32)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, F32) for p in (p0, p1, p2, p3))
    return (1 - u) ** 3 * p0 + 3 * (1 - u) ** 2 * u * p1 + 3 * (1 - u) * u**2 * p2 + u**3 * p3


def tube(points, radii, sides=10, flat_axis=None, flat=1.0):
    """sweep a circle (or a flattened one) along a path, with rounded ends"""
    pts = np.asarray(points, F32)
    radii = np.broadcast_to(np.asarray(radii, F32), (len(pts),))
    tangents = unit(np.gradient(pts, axis=0))
    side = basis(tangents[0])[:, 0] if flat_axis is None else unit(np.cross(tangents[0], np.asarray(flat_axis, F32)))
    ang = np.linspace(0, 2 * math.pi, sides, endpoint=False, dtype=F32)
    rings, normals = [], []
    for p, t, r in zip(pts, tangents, radii, strict=True):
        side = unit(side - t * np.dot(side, t))
        other = np.cross(t, side)
        ring = np.cos(ang)[:, None] * side + np.sin(ang)[:, None] * other * flat
        rings.append(p + ring * r)
        normals.append(unit(np.cos(ang)[:, None] * side * flat + np.sin(ang)[:, None] * other))
    body = (np.concatenate(rings), np.concatenate(normals), _bands(len(pts), sides))
    if flat < 0.9:
        return body
    return merge(body, ball(pts[0], radii[0], detail=(sides, 6)), ball(pts[-1], radii[-1], detail=(sides, 6)))


def lathe(profile, c=(0, 0, 0), sides=28, scale=(1, 1, 1), m=None, smooth=False):
    """turn a list of (radius, height) points about the y axis"""
    prof = np.asarray(profile, F32)
    ang = np.linspace(0, 2 * math.pi, sides, endpoint=False, dtype=F32)
    cos, sin = np.cos(ang), np.sin(ang)
    seg = np.diff(prof, axis=0)
    seg_n = unit(np.stack([seg[:, 1], -seg[:, 0]], -1))
    if smooth:
        n2 = np.concatenate([seg_n[:1], unit(seg_n[:-1] + seg_n[1:]), seg_n[-1:]])
        rows = [(prof[i], n2[i]) for i in range(len(prof))]
        faces = _bands(len(prof), sides)
    else:
        rows = [(prof[i + k], seg_n[i]) for i in range(len(seg)) for k in (0, 1)]
        faces = np.concatenate([_bands(2, sides) + i * 2 * sides for i in range(len(seg))])
    pts = np.concatenate([np.stack([p[0] * cos, np.full(sides, p[1]), p[0] * sin], -1) for p, _ in rows])
    nrm = np.concatenate([np.stack([n[0] * cos, np.full(sides, n[1]), n[0] * sin], -1) for _, n in rows])
    scale = np.asarray(scale, F32)
    pts, nrm = (pts * scale).astype(F32), unit(nrm / scale).astype(F32)
    if m is not None:
        pts, nrm = pts @ m.T, nrm @ m.T
    return pts + np.asarray(c, F32), nrm, faces


def torus(c, big, small, m=None, arc=2 * math.pi, start=0.0, n=40, k=8, squash=(1, 1)):
    """lies in the xz plane unless turned by m"""
    closed = arc >= 2 * math.pi - 1e-3
    a = start + np.linspace(0, arc, n, endpoint=not closed, dtype=F32)
    centre = np.stack([np.cos(a) * big * squash[0], np.zeros_like(a), np.sin(a) * big * squash[1]], -1)
    out = np.stack([np.cos(a), np.zeros_like(a), np.sin(a)], -1)
    b = np.linspace(0, 2 * math.pi, k, endpoint=False, dtype=F32)
    nrm = out[:, None, :] * np.cos(b)[None, :, None] + v3(0, 1, 0) * np.sin(b)[None, :, None]
    pts = (centre[:, None, :] + nrm * small).reshape(-1, 3)
    faces = _bands(len(a), k)
    if closed:  # join the last ring to the first
        last, j = (len(a) - 1) * k, np.arange(k)
        jn = (j + 1) % k
        faces = np.concatenate([faces, np.stack([last + j, j, jn], -1), np.stack([last + j, jn, last + jn], -1)])
    nrm = nrm.reshape(-1, 3)
    if m is not None:
        pts, nrm = pts @ m.T, nrm @ m.T
    return (pts + np.asarray(c, F32)).astype(F32), nrm.astype(F32), faces


def box(c, size, m=None):
    sx, sy, sz = np.asarray(size, F32) / 2
    faces_pts, normals = [], []
    for axis, sign in itertools.product(range(3), (-1, 1)):
        n = np.zeros(3, F32)
        n[axis] = sign
        a, b = (axis + 1) % 3, (axis + 2) % 3
        quad = []
        for da, db in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            p = np.zeros(3, F32)
            p[axis], p[a], p[b] = sign, da, db
            quad.append(p * (sx, sy, sz))
        faces_pts.extend(quad)
        normals.extend([n] * 4)
    pts, nrm = np.array(faces_pts, F32), np.array(normals, F32)
    faces = np.array([(i, i + 1, i + 2) for i in range(0, 24, 4)] + [(i, i + 2, i + 3) for i in range(0, 24, 4)])
    if m is not None:
        pts, nrm = pts @ m.T, nrm @ m.T
    return pts + np.asarray(c, F32), nrm, faces


def disc(c, rx_, ry_, m=None, n=20):
    """a flat oval facing +z"""
    a = np.linspace(0, 2 * math.pi, n, endpoint=False, dtype=F32)
    pts = np.concatenate([[(0, 0, 0)], np.stack([np.cos(a) * rx_, np.sin(a) * ry_, np.zeros(n)], -1)]).astype(F32)
    nrm = np.tile(v3(0, 0, 1), (n + 1, 1))
    faces = np.array([(0, 1 + i, 1 + (i + 1) % n) for i in range(n)])
    if m is not None:
        pts, nrm = pts @ m.T, nrm @ m.T
    return pts + np.asarray(c, F32), nrm, faces


@functools.cache
def _icosphere(levels: int):
    t = (1 + 5**0.5) / 2
    verts = [unit(v3(*p)) for p in ((-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t),
                                     (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1))]
    faces = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2),
             (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11),
             (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    for _ in range(levels):
        cache: dict = {}

        def mid(a, b, cache=cache):
            key = (min(a, b), max(a, b))
            if key not in cache:
                cache[key] = len(verts)
                verts.append(unit(verts[a] + verts[b]))
            return cache[key]

        nxt = []
        for a, b, c in faces:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            nxt += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        faces = nxt
    return np.array(verts, F32), np.array(faces)


def rock(c, radii, rng, rough=0.22, levels=1):
    pts, faces = _icosphere(levels)
    jitter = 1 + rng.uniform(-rough, rough, (len(pts), 1)).astype(F32)
    return pts * jitter * np.asarray(radii, F32) + np.asarray(c, F32), None, faces


# ---------------------------------------------------------------- a bag of coloured triangles
_ids = itertools.count(1)


class Soup:
    def __init__(self):
        self.items: list = []

    def add(self, mesh, colour, mat: int = 0, oid: int | None = None) -> int:
        pts, nrm, faces = mesh
        p = pts[faces].astype(F32)
        if nrm is None:  # faceted
            face_n = unit(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]))
            n = np.repeat(face_n[:, None, :], 3, axis=1)
        else:
            n = nrm[faces].astype(F32)
        colour = np.asarray(colour, F32)
        if colour.ndim == 2 and len(colour) == len(pts):
            c = colour[faces]
        elif colour.ndim == 2 and len(colour) == len(faces):
            c = np.repeat(colour[:, None, :], 3, axis=1)
        else:
            c = np.broadcast_to(colour, p.shape).astype(F32)
        oid = next(_ids) if oid is None else oid
        self.items.append((p, n, c, np.full(len(faces), oid, np.int32), np.full(len(faces), mat, np.uint8)))
        return oid

    def extend(self, other: Soup) -> None:
        self.items.extend(other.items)

    def moved(self, m: np.ndarray) -> Soup:
        out = Soup()
        r, t = m[:3, :3], m[:3, 3]
        nm = np.linalg.inv(r).T.astype(F32)
        out.items = [((p @ r.T + t).astype(F32), (n @ nm.T).astype(F32), c, i, k) for p, n, c, i, k in self.items]
        return out

    def arrays(self):
        parts = list(zip(*self.items, strict=True))
        return tuple(np.ascontiguousarray(np.concatenate(x)) for x in parts)


# ---------------------------------------------------------------- camera and renderer
def camera(eye, target, fov: float) -> np.ndarray:
    eye, target = np.asarray(eye, F32), np.asarray(target, F32)
    f = unit(target - eye)
    r = unit(np.cross(f, v3(0, 1, 0)))
    u = np.cross(r, f)
    view = np.eye(4, dtype=F32)
    view[0, :3], view[1, :3], view[2, :3] = r, u, -f
    view[:3, 3] = -view[:3, :3] @ eye
    t = 1 / math.tan(math.radians(fov) / 2)
    near, far = 0.05, 500.0
    proj = np.array([[t * H / W, 0, 0, 0], [0, t, 0, 0],
                     [0, 0, (far + near) / (near - far), 2 * far * near / (near - far)], [0, 0, -1, 0]], F32)
    return (proj @ view).astype(F32)


def project(vp, p) -> tuple[float, float, float]:
    """pixel position and distance of a world point"""
    x, y, _, w = vp @ np.array([*p, 1], F32)
    return float((x / w * 0.5 + 0.5) * W), float((0.5 - y / w * 0.5) * H), float(w)


def rgb(*c):
    return np.array(c, F32) / 255


LOOK = {
    "to_sun": unit(v3(-0.42, 0.78, 0.47)),
    "sun": v3(0.56, 0.50, 0.40),
    "sky_light": v3(0.60, 0.66, 0.78),
    "ground_light": v3(0.56, 0.47, 0.42),
    "top": rgb(128, 190, 232),
    "low": rgb(226, 240, 240),
    "fog": rgb(188, 215, 228),
    "fog_start": 9.0,
    "fog_scale": 30.0,
    "fog_most": 0.82,
    "bias": 0.035,
}


@functools.lru_cache(maxsize=1)
def _library():
    out = Path(tempfile.mkdtemp(prefix="raster_")) / "raster.so"
    subprocess.run(["gcc", "-O3", "-march=native", "-ffast-math", "-fopenmp", "-shared", "-fPIC",
                    str(HERE / "raster.c"), "-o", str(out), "-lm"], check=True)
    lib = ctypes.CDLL(str(out))
    lib.setup.restype = ctypes.c_int
    lib.tri_size.restype = ctypes.c_int
    return lib


def _ptr(a: np.ndarray):
    return a.ctypes.data_as(ctypes.c_void_p)


class Renderer:
    def __init__(self, ss: float = 1.5, shadow: int = 2048, capacity: int = 1_500_000):
        self.lib = _library()
        self.w, self.h = int(W * ss), int(H * ss)
        self.line = max(1, round(2.2 * ss))
        self.depth = np.empty((self.h, self.w), F32)
        self.world = np.empty((self.h, self.w, 3), F32)
        self.normal = np.empty((self.h, self.w, 3), F32)
        self.colour = np.empty((self.h, self.w, 3), F32)
        self.ids = np.empty((self.h, self.w), np.int32)
        self.mats = np.empty((self.h, self.w), np.uint8)
        self.smap = np.empty((shadow, shadow), F32)
        self.out = np.empty((self.h, self.w, 3), np.uint8)
        self.capacity = capacity
        self.tris = ctypes.create_string_buffer(capacity * self.lib.tri_size())
        self.still_maps: dict = {}  # shadows of what never moves, kept per viewpoint of the sun

    def render(self, batches, vp: np.ndarray, eye, focus=(0, 0, 0), reach: float = 7.0, look=None,
               still=None) -> np.ndarray:
        """still: a batch that is the same in every frame, so its shadows are worked out only once"""
        look = {**LOOK, **(look or {})}
        sun = look["to_sun"]
        right = unit(np.cross(v3(0, 1, 0), sun))
        up = np.cross(sun, right)
        focus = np.asarray(focus, F32)
        lm = np.array([[*(right / reach), -np.dot(right, focus) / reach],
                       [*(up / reach), -np.dot(up, focus) / reach],
                       [*(-sun), np.dot(sun, focus)]], F32)
        size = ctypes.c_int(self.smap.shape[0])
        self.smap.fill(1e9)
        if still is not None:
            key = (id(still[0]), *np.round(focus, 4).tolist(), round(reach, 4), *np.round(sun, 4).tolist())  # per set
            if key not in self.still_maps:
                if len(self.still_maps) >= 4:  # a moving camera makes a new one every frame, 16 MB each
                    del self.still_maps[next(iter(self.still_maps))]
                self.lib.shadow_map(len(still[3]), _ptr(still[0]), _ptr(still[4]), _ptr(lm), _ptr(self.smap), size)
                self.still_maps[key] = self.smap.copy()
            np.copyto(self.smap, self.still_maps[key])
        count = 0
        for batch in ([] if still is None else [still]) + list(batches):
            p, n, c, ids, mats = batch
            if count + 2 * len(ids) > self.capacity:
                raise ValueError("too many triangles")
            count = self.lib.setup(self.tris, count, len(ids), _ptr(p), _ptr(n), _ptr(c), _ptr(ids), _ptr(mats),
                                   _ptr(vp), self.w, self.h)
            if batch is not still:
                self.lib.shadow_map(len(ids), _ptr(p), _ptr(mats), _ptr(lm), _ptr(self.smap), size)
        self.lib.fill(self.tris, count, self.w, self.h, _ptr(self.depth), _ptr(self.world), _ptr(self.normal),
                      _ptr(self.colour), _ptr(self.ids), _ptr(self.mats))
        par = np.concatenate([np.asarray(eye, F32), sun, look["sun"], look["sky_light"], look["ground_light"],
                              look["top"], look["low"], look["fog"],
                              v3(look["fog_start"], look["fog_scale"], look["fog_most"]), v3(look["bias"])]).astype(F32)
        self.lib.shade(self.w, self.h, _ptr(self.depth), _ptr(self.world), _ptr(self.normal), _ptr(self.colour),
                       _ptr(self.ids), _ptr(self.mats), _ptr(self.smap), size, _ptr(lm), _ptr(par), self.line,
                       _ptr(self.out))
        return cv2.resize(self.out, (W, H), interpolation=cv2.INTER_AREA)
