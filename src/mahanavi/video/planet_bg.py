"""A slowly rotating Saturn for the background of the Shani Short (owner 2026-12-18: "show that planet, how it rotates slowly").

Everything is drawn here, nothing is a stock picture: a banded globe whose cloud bands, streaks and storms drift slowly across the disc (the planet's
rotation), tilted rings with the Cassini and Encke gaps, the shadow of the globe on the rings and of the rings on the globe, a soft atmosphere glow, optional
small moons on slow orbits, differential rotation (the equator turns faster than the poles) and a very slow roll of the whole system. Geometry is given in canvas units (the 1080 x 1920 card) and scaled to the frame.

    p = Saturn(scale=720 / 1080, cx=860, cy=330, radius=230)
    layer = p.render(t)        # float32 premultiplied RGBA (h, w, 4) for p.box = (x0, y0, x1, y1) in frame px
"""
from __future__ import annotations

import math

import cv2
import numpy as np

TEX_W, TEX_H = 1024, 512
PALETTE = np.array([[0.00, 112, 86, 62], [0.22, 158, 124, 88], [0.48, 203, 171, 118], [0.74, 231, 206, 152], [1.00, 247, 230, 186]], np.float32)
# ring system in globe radii: (inner, outer, opacity, shade)
RINGS = [(1.24, 1.53, 0.28, 0.62), (1.53, 1.95, 0.92, 1.0), (1.95, 2.03, 0.06, 0.5), (2.03, 2.27, 0.66, 0.86)]
ENCKE = (2.205, 2.235)


def _smooth(x: np.ndarray, a: float, b: float) -> np.ndarray:
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def _noise(rng: np.random.Generator, w: int, h: int, sx: float, sy: float) -> np.ndarray:
    """smooth noise in 0..1, periodic left to right (so the texture wraps around the globe without a seam)"""
    n = rng.random((h, w)).astype(np.float32)
    n = cv2.GaussianBlur(np.tile(n, (1, 3)), (0, 0), sigmaX=sx, sigmaY=sy)[:, w:2 * w]      # blur three copies side by side, keep the middle one
    n -= n.min()
    return n / max(float(n.max()), 1e-6)


def make_texture(seed: int = 5) -> np.ndarray:
    """equirectangular Saturn: float32 (TEX_H, TEX_W, 3) RGB 0..255. Bands by latitude, wobbled and streaked by noise, plus a few storms."""
    rng = np.random.default_rng(seed)
    v = np.linspace(-1.0, 1.0, TEX_H, dtype=np.float32)                              # -1 south pole .. +1 north pole
    k = rng.random(TEX_H).astype(np.float32)
    k = cv2.GaussianBlur(k.reshape(-1, 1), (0, 0), sigmaX=0.1, sigmaY=5.5).ravel()    # narrow bands
    k = (k - k.min()) / (k.max() - k.min())
    broad = 0.5 + 0.5 * np.sin(v * 7.3 + 0.8) * np.cos(v * 2.1)                       # a few wide zones on top of the narrow bands
    band = 0.55 * k + 0.45 * broad
    wob = (_noise(rng, TEX_W, TEX_H, 90, 4) - 0.5) * 0.20                             # band edges undulate along the longitude (this is what the eye follows)
    streak = (_noise(rng, TEX_W, TEX_H, 70, 1.6) - 0.5) * 0.20                        # long streaks along the flow
    fine = (_noise(rng, TEX_W, TEX_H, 9, 1.2) - 0.5) * 0.10
    patch = (_noise(rng, TEX_W, TEX_H, 55, 14) - 0.5) * 0.34                          # broad light and dark patches, so a turn of the globe shows
    rows = np.clip(np.arange(TEX_H)[:, None] + (wob * TEX_H * 0.6), 0, TEX_H - 1)      # wobble: look the band profile up at a shifted latitude
    prof = np.interp(rows.ravel(), np.arange(TEX_H), band).reshape(TEX_H, TEX_W).astype(np.float32)
    val = np.clip(prof + streak + fine + patch, 0.0, 1.0)
    rgb = np.stack([np.interp(val, PALETTE[:, 0], PALETTE[:, c]) for c in (1, 2, 3)], -1).astype(np.float32)
    pole = _smooth(np.abs(v), 0.78, 1.0)[:, None, None]                              # polar regions: cooler and darker
    rgb = rgb * (1 - 0.35 * pole) + np.array([96, 108, 118], np.float32) * 0.35 * pole
    yy, xx = np.mgrid[0:TEX_H, 0:TEX_W].astype(np.float32)
    for lat, lon, rx, ry, amp in ((-0.24, 0.88, 150, 30, 1.00), (0.30, 0.05, 130, 24, -1.00), (0.34, 0.66, 120, 25, 1.00), (-0.40, 0.22, 110, 21, -1.00),
                                  (0.08, 0.40, 90, 17, 0.80), (-0.10, 0.58, 120, 17, -0.70), (0.52, 0.30, 100, 15, 0.75), (-0.58, 0.74, 95, 15, 0.75),
                                  (0.16, 0.93, 80, 13, 0.75), (-0.02, 0.15, 84, 13, -0.70)):     # storms: pale and dark ovals that ride the rotation
        cy, cx = (lat + 1) / 2 * TEX_H, lon * TEX_W
        dx = (xx - cx + TEX_W / 2) % TEX_W - TEX_W / 2
        e = np.exp(-((dx / rx) ** 2 + ((yy - cy) / ry) ** 2))[..., None]
        rim = np.exp(-((np.sqrt((dx / rx) ** 2 + ((yy - cy) / ry) ** 2) - 1.25) / 0.28) ** 2)[..., None]       # a thin contrasting rim round each storm
        pale, dark = np.array([252, 243, 212], np.float32), np.array([84, 60, 42], np.float32)
        rgb = rgb * (1 - 0.88 * abs(amp) * e) + (pale if amp > 0 else dark) * 0.88 * abs(amp) * e
        rgb = rgb * (1 - 0.30 * abs(amp) * rim) + (dark if amp > 0 else pale) * 0.30 * abs(amp) * rim
    return np.clip(rgb, 0, 255)


class Saturn:
    def __init__(self, scale: float, cx: float, cy: float, radius: float = 230.0, tilt_deg: float = 25.0, sun=(-0.55, -0.45, 0.70), seed: int = 5,
                 frame_wh: tuple[int, int] = (720, 1280), brightness: float = 1.0, opacity: float = 1.0, spin_deg_per_s: float = 6.5,
                 roll_from: float = -17.0, roll_to: float = -11.0, duration: float = 13.75, globe_gain: float = 1.2, moons: bool = True):
        self.S = scale
        self.R = radius * scale                                    # globe radius, frame px
        self.cx, self.cy = cx * scale, cy * scale                  # planet centre, frame px
        self.b = math.radians(tilt_deg)
        self.sb, self.cb = math.sin(self.b), math.cos(self.b)
        self.brightness, self.opacity, self.spin, self.gain = brightness, opacity, math.radians(spin_deg_per_s), globe_gain
        self.roll_from, self.roll_to, self.duration = roll_from, roll_to, duration
        L = np.asarray(sun, np.float32)
        self.L = L / np.linalg.norm(L)
        R = self.R
        self.Wd, self.Hd = 3.45 * R, 1.55 * R                      # half sizes of the working buffer (rings and moon orbits fit)
        self.Wl, self.Hl = int(2 * self.Wd) | 1, int(2 * self.Hd) | 1
        self.c0 = (self.Wl // 2, self.Hl // 2)                     # planet centre inside the working buffer
        self.tex = make_texture(seed)
        self._globe()
        self._rings()
        rb = math.hypot(self.Wd, self.Hd)                          # bounding radius, whatever the roll
        fw, fh = frame_wh
        self.box = (max(0, int(self.cx - rb)), max(0, int(self.cy - rb)), min(fw, int(self.cx + rb) + 1), min(fh, int(self.cy + rb) + 1))
        self.moons = [dict(a=1.1, r=2.78, w=0.52, size=5.0), dict(a=3.9, r=3.28, w=0.33, size=3.6)] if moons else []   # phase, orbit radius (globe radii), rad/s, px size

    # ---------------------------------------------------------------- globe
    def _globe(self) -> None:
        R = self.R
        n = int(math.ceil(R)) * 2 + 3
        self.gn, self.g0 = n, n // 2
        yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
        x, y = (xx - self.g0) / R, (yy - self.g0) / R
        rr = np.sqrt(x * x + y * y)
        z = np.sqrt(np.clip(1 - rr * rr, 0, 1))
        self.disc = np.clip((1 - rr) * R + 0.5, 0, 1)             # anti-aliased edge (1 px)
        # sphere point -> planet-fixed frame: tilt the pole towards the viewer by b
        X, Y, Z = x, y * self.cb + z * self.sb, -y * self.sb + z * self.cb
        lat = np.arcsin(np.clip(-Y, -1, 1))                       # +north up on screen
        lon = np.arctan2(X, Z)
        self.map_x0 = ((lon / (2 * math.pi)) % 1.0 * TEX_W).astype(np.float32)
        self.map_y = ((1 - (lat / (math.pi / 2) + 1) / 2) * (TEX_H - 1)).astype(np.float32)
        self.diff = (1.0 + 0.45 * np.clip(np.cos(lat), 0, 1) ** 3).astype(np.float32)    # differential rotation: the equator turns up to 45% faster than the poles
        lam = np.clip(x * self.L[0] + y * self.L[1] + z * self.L[2], 0, 1)
        shade = 0.07 + 0.93 * lam ** 0.85
        shade *= 0.62 + 0.38 * z                                  # limb darkening
        # shadow of the rings on the globe: follow the ray from each surface point towards the sun to the ring plane
        npl = np.array([0.0, -self.cb, self.sb], np.float32)      # ring plane normal in the view frame
        ld = float(self.L @ npl)
        s = -(x * npl[0] + y * npl[1] + z * npl[2]) / (ld if abs(ld) > 1e-4 else 1e-4)
        hx, hy, hz = x + s * self.L[0], y + s * self.L[1], z + s * self.L[2]
        rho = np.sqrt(hx * hx + hy * hy + hz * hz)
        sh = np.zeros_like(rho)
        for a, b_, op, _c in RINGS:
            sh = np.maximum(sh, op * _smooth(rho, a - 0.01, a + 0.01) * (1 - _smooth(rho, b_ - 0.01, b_ + 0.01)))
        sh = np.where(s > 0, sh, 0.0)
        shade *= 1 - 0.78 * sh
        self.shade = (shade * self.brightness * self.gain)[..., None].astype(np.float32)
        self.halo = np.clip(1 - np.clip((rr - 1.0) / 0.32, 0, 1), 0, 1) ** 2 * (rr > 1.0) * 0.16

    def _globe_rgba(self, rot: float) -> np.ndarray:
        shift = (-rot / (2 * math.pi) * TEX_W) * self.diff                # the surface moves left to right, like a prograde planet seen with north up
        rgb = cv2.remap(self.tex, self.map_x0 + shift, self.map_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        rgb = rgb * self.shade
        a = (self.disc * self.opacity)[..., None]
        return np.concatenate([rgb * a / 255.0, a], -1).astype(np.float32)

    # ---------------------------------------------------------------- rings (static) and layers
    def _ring_profile(self, rho: np.ndarray):
        op = np.zeros_like(rho)
        sh = np.zeros_like(rho)
        for a, b_, o, c in RINGS:
            m = _smooth(rho, a - 0.006, a + 0.006) * (1 - _smooth(rho, b_ - 0.006, b_ + 0.006))
            op = np.maximum(op, m * o)
            sh = np.where(m > 0.01, c, sh)
        op *= 1 - 0.9 * _smooth(rho, ENCKE[0] - 0.004, ENCKE[0] + 0.004) * (1 - _smooth(rho, ENCKE[1] - 0.004, ENCKE[1] + 0.004))
        f = np.exp(-(((rho - 2.32) / 0.012) ** 2)) * 0.3                              # thin F ring
        op = np.maximum(op, f)
        ripple = 1 + 0.10 * np.sin(rho * 140) + 0.06 * np.sin(rho * 331 + 1.3)        # fine radial structure
        return op, np.where(f > op * 0.99, 0.8, sh) * ripple

    def _rings(self) -> None:
        Wl, Hl = self.Wl, self.Hl
        yy, xx = np.mgrid[0:Hl, 0:Wl].astype(np.float32)
        X, Y = (xx - self.c0[0]) / self.R, (yy - self.c0[1]) / self.R                # screen offsets in globe radii (before roll)
        Zr = Y / self.sb                                                             # ring plane coordinate along the depth axis
        rho = np.sqrt(X * X + Zr * Zr)
        op, shd = self._ring_profile(rho)
        # the globe's shadow on the rings: is the ray from the ring point towards the sun blocked by the sphere?
        Q = np.stack([X, Zr * self.sb, Zr * self.cb], -1)                            # 3D point in the view frame
        qd = Q @ self.L
        d2 = np.sum(Q * Q, -1) - qd * qd
        shadow = (qd < 0) * (1 - _smooth(np.sqrt(np.maximum(d2, 0)), 0.97, 1.03))
        lit = 1 - 0.80 * shadow
        col = np.array([236, 212, 168], np.float32)
        rgb = col[None, None, :] * (shd * lit * self.brightness)[..., None]
        a = (op * self.opacity).astype(np.float32)
        ring = np.concatenate([rgb * a[..., None] / 255.0, a[..., None]], -1).astype(np.float32)
        near = (Y > 0)[..., None]
        self.ring_back = np.where(near, 0.0, ring).astype(np.float32)               # far half: passes behind the globe
        self.ring_front = np.where(near, ring, 0.0).astype(np.float32)              # near half: passes in front of it
        # soft glow around the globe, behind everything
        rr = np.sqrt(X * X + Y * Y)
        halo = np.clip(1 - np.clip((rr - 1.0) / 0.34, 0, 1), 0, 1) ** 2 * (rr > 1.0) * 0.17
        hc = np.array([255, 226, 160], np.float32) / 255.0
        self.glow = np.concatenate([halo[..., None] * hc[None, None, :] * 0.55, halo[..., None] * 0.55], -1).astype(np.float32)

    @staticmethod
    def _over(top: np.ndarray, bottom: np.ndarray) -> np.ndarray:
        return top + bottom * (1 - top[..., 3:4])

    # ---------------------------------------------------------------- one frame
    def _moon(self, buf: np.ndarray, m: dict, t: float, far: bool) -> None:
        ang = m["a"] + m["w"] * t
        X, Zr = m["r"] * math.cos(ang), m["r"] * math.sin(ang)
        y_scr = Zr * self.sb
        if (Zr < 0) != far:
            return
        px, py = self.c0[0] + X * self.R, self.c0[1] + y_scr * self.R
        if far and math.hypot(X, y_scr) < 1.0:                                       # behind the globe
            return
        r = max(1.6, m["size"] * self.S / 0.667)
        glow = np.zeros(buf.shape[:2], np.float32)
        cv2.circle(glow, (int(px * 16), int(py * 16)), int(r * 3.2 * 16), 0.10, -1, cv2.LINE_AA, 4)
        glow = cv2.GaussianBlur(glow, (0, 0), r * 1.4)
        disc = np.zeros_like(glow)
        cv2.circle(disc, (int(px * 16), int(py * 16)), int(r * 16), 1.0, -1, cv2.LINE_AA, 4)
        a = np.clip(glow + disc, 0, 1)[..., None] * self.opacity
        c = np.array([255, 240, 205], np.float32) / 255.0 * self.brightness
        add = np.concatenate([a * c[None, None, :], a], -1)
        buf[...] = self._over(add, buf)

    def render(self, t: float) -> np.ndarray:
        """float32 premultiplied RGBA for self.box (frame px), planet turned to time t"""
        buf = self.glow.copy()
        buf = self._over(self.ring_back, buf)
        for m in self.moons:
            self._moon(buf, m, t, far=True)
        g = self._globe_rgba(self.spin * t)
        n = self.gn
        x0, y0 = self.c0[0] - self.g0, self.c0[1] - self.g0
        sl = (slice(y0, y0 + n), slice(x0, x0 + n))
        buf[sl] = self._over(g, buf[sl])
        buf = self._over(self.ring_front, buf)
        for m in self.moons:
            self._moon(buf, m, t, far=False)
        roll = self.roll_from + (self.roll_to - self.roll_from) * min(1.0, t / max(self.duration, 1e-6))
        M = cv2.getRotationMatrix2D((float(self.c0[0]), float(self.c0[1])), roll, 1.0)
        bx0, by0, bx1, by1 = self.box
        M[0, 2] += self.cx - self.c0[0] - bx0
        M[1, 2] += self.cy - self.c0[1] - by0
        return cv2.warpAffine(buf, M, (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
