"""Slowly turning planets for the background of the Shani Short and of the 2027 business Shorts (owner 2026-12-18: "show that planet, how it
rotates slowly"; then yes to each rashi's ruling planet behind the business card).

Everything is drawn here, nothing is a stock picture. One class, `Planet`, renders a lit sphere from an equirectangular texture that turns
slowly (with differential rotation where the real planet has it), a soft glow, and, for Saturn only, tilted rings with the Cassini and Encke gaps
and the shadows between globe and rings. Seven bodies are defined in KINDS: saturn, jupiter, mars, venus, mercury, moon, sun. Geometry is given in
canvas units (the 1080 x 1920 card) and scaled to the frame.

    p = Planet("venus", scale=720 / 1080, cx=880, cy=450, radius=225)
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


def _pal(val: np.ndarray, pal: np.ndarray) -> np.ndarray:
    """colour ramp: val in 0..1 -> float32 RGB, rows of pal are [position, r, g, b]"""
    return np.stack([np.interp(val, pal[:, 0], pal[:, c]) for c in (1, 2, 3)], -1).astype(np.float32)


def _grid() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """column, row and latitude (degrees, row 0 = north pole) of every texel"""
    yy, xx = np.mgrid[0:TEX_H, 0:TEX_W].astype(np.float32)
    return xx, yy, (90.0 - 180.0 * yy / (TEX_H - 1)).astype(np.float32)


def _rowshift(prof: np.ndarray, wob: np.ndarray, k: float) -> np.ndarray:
    """look a per-row profile up at a latitude shifted by noise, so band edges undulate along the longitude (what the eye follows when it turns)"""
    rows = np.clip(np.arange(TEX_H)[:, None] + wob * TEX_H * k, 0, TEX_H - 1)
    return np.interp(rows.ravel(), np.arange(TEX_H), prof).reshape(TEX_H, TEX_W).astype(np.float32)


def _oval(rgb: np.ndarray, xx, yy, lat_deg: float, lon_u: float, rx: float, ry: float, color, amp: float, rim: float = 0.0, rim_color=None) -> None:
    """a storm: soft oval at latitude lat_deg and longitude column lon_u (0..1), optionally with a thin contrasting rim"""
    cy, cx = (90.0 - lat_deg) / 180.0 * (TEX_H - 1), lon_u * TEX_W
    dx = (xx - cx + TEX_W / 2) % TEX_W - TEX_W / 2
    q = np.sqrt((dx / rx) ** 2 + ((yy - cy) / ry) ** 2)
    e = np.exp(-q ** 2)[..., None]
    rgb[...] = rgb * (1 - amp * e) + np.asarray(color, np.float32) * amp * e
    if rim > 0 and rim_color is not None:
        r_ = np.exp(-((q - 1.25) / 0.28) ** 2)[..., None]
        rgb[...] = rgb * (1 - rim * r_) + np.asarray(rim_color, np.float32) * rim * r_


def _craters(field: np.ndarray, rng: np.random.Generator, n: int, rmin: float, rmax: float, lat_max: float = 72.0, keep=None, depth: float = 0.30,
             rim: float = 0.30) -> list[tuple[float, float, float]]:
    """crater relief added to field (float, around 0): dark floor, bright rim, a lit/shaded side. Radii (px of latitude) follow a power law, many
    small and a few large. keep(cx, cy) -> probability to keep a crater there. Returns the larger ones (x, y, r) so rays can be drawn from them."""
    big = []
    for _ in range(n):
        r = rmin * (rmax / rmin) ** (rng.random() ** 2.2)
        lat = float(rng.uniform(-lat_max, lat_max))
        cy = (90.0 - lat) / 180.0 * (TEX_H - 1)
        cx = float(rng.uniform(0, TEX_W))
        if keep is not None and rng.random() > keep(cx, cy):
            continue
        cl = max(math.cos(math.radians(lat)), 0.35)
        ext = int(r * 2.4) + 2
        ys = np.arange(int(cy) - ext, int(cy) + ext + 1)
        xs = np.arange(int(cx) - int(ext / cl), int(cx) + int(ext / cl) + 1)
        ok = (ys >= 0) & (ys < TEX_H)
        ys = ys[ok]
        dy = (ys[:, None] - cy).astype(np.float32)
        dx = ((xs[None, :] - cx) * cl).astype(np.float32)
        d = np.sqrt(dx * dx + dy * dy) / r
        floor = _smooth(-d, -0.96, -0.78)                                    # inside: 1
        wall = np.exp(-((d - 1.0) / 0.13) ** 2)                              # the raised rim
        side = np.clip((-dx - dy) / (r * 1.6), -1, 1) * floor                # light from the upper left: lit and shaded halves of the floor
        ejecta = np.exp(-np.maximum(d - 1.0, 0) / 0.9) * (d > 1.0) * 0.5
        rel = -depth * floor + rim * wall + 0.45 * depth * side + 0.20 * rim * ejecta
        if r > 16:
            rel = rel + 0.7 * depth * np.exp(-(d / 0.14) ** 2)               # central peak of a large crater
        field[np.ix_(ys, xs % TEX_W)] += rel
        if r > 11:
            big.append((cx, cy, r))
    return big


def _rays(field: np.ndarray, rng: np.random.Generator, cx: float, cy: float, r: float, length: float, strength: float, n: int = 17) -> None:
    """bright ejecta rays from a fresh crater (Tycho, Copernicus ...)"""
    lat = 90.0 - cy / (TEX_H - 1) * 180.0
    cl = max(math.cos(math.radians(lat)), 0.35)
    ext = int(length)
    ys = np.arange(int(cy) - ext, int(cy) + ext + 1)
    xs = np.arange(int(cx) - int(ext / cl), int(cx) + int(ext / cl) + 1)
    ok = (ys >= 0) & (ys < TEX_H)
    ys = ys[ok]
    dy = (ys[:, None] - cy).astype(np.float32)
    dx = ((xs[None, :] - cx) * cl).astype(np.float32)
    d = np.sqrt(dx * dx + dy * dy)
    th = np.arctan2(dy, dx)
    ph = rng.uniform(0, 6.28, 3)
    s = 0.5 + 0.5 * np.cos(n * th + ph[0] + 3.0 * np.cos(2 * th + ph[1]))
    s = _smooth(s, 0.55, 0.95) * (0.5 + 0.5 * np.cos(2.3 * n * th + ph[2]) ** 2)
    field[np.ix_(ys, xs % TEX_W)] += strength * s * np.exp(-d / (length * 0.45)) * _smooth(d, r * 1.1, r * 1.7)
    field[np.ix_(ys, xs % TEX_W)] += strength * 0.8 * np.exp(-((d - r * 1.05) / (r * 0.35)) ** 2)


# ------------------------------------------------------------------------------------------------ textures (equirectangular, RGB 0..255)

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


JUPITER = np.array([[0.00, 134, 82, 56], [0.20, 176, 110, 72], [0.42, 208, 148, 100], [0.68, 233, 203, 158], [1.00, 251, 240, 212]], np.float32)


def jupiter_texture(seed: int = 11) -> np.ndarray:
    """Jupiter: cream zones and brown belts at their real latitudes, turbulent belt edges, the Great Red Spot in the southern hemisphere, white ovals"""
    rng = np.random.default_rng(seed)
    xx, yy, lat = _grid()
    la = lat[:, 0]
    prof = np.full(TEX_H, 0.86, np.float32)
    for c, w, d in ((-47, 3.5, 0.34), (-39, 2.6, 0.46), (-30, 3.2, 0.58), (-14.5, 7.2, 0.95), (-4.2, 1.6, 0.26), (4.6, 1.8, 0.22),
                    (14.5, 6.6, 1.00), (25.5, 3.6, 0.66), (34, 3.0, 0.50), (43, 3.4, 0.42)):      # belts: south and north temperate, the two equatorial belts
        prof -= d * np.exp(-((la - c) / w) ** 2)
    pole = _smooth(np.abs(la) / 90.0, 0.60, 0.95)
    prof = prof * (1 - 0.55 * pole) + 0.30 * pole
    wob = (_noise(rng, TEX_W, TEX_H, 70, 3.2) - 0.5) * 0.26                              # turbulent belt edges
    streak = (_noise(rng, TEX_W, TEX_H, 48, 2.6) - 0.5) * 0.11
    fine = (_noise(rng, TEX_W, TEX_H, 7, 1.0) - 0.5) * 0.10
    patch = (_noise(rng, TEX_W, TEX_H, 40, 8) - 0.5) * 0.20
    val = np.clip(_rowshift(prof, wob, 0.45) + streak + fine + patch, 0.0, 1.0)
    rgb = _pal(val, JUPITER)
    rgb = rgb * (1 - 0.40 * pole[:, None, None]) + np.array([128, 124, 128], np.float32) * 0.40 * pole[:, None, None]
    spot, pale, brown = (196, 82, 56), (252, 246, 228), (96, 58, 40)
    _oval(rgb, xx, yy, -22.0, 0.92, 84, 32, (240, 214, 176), 0.55)                         # the pale collar around the Red Spot
    _oval(rgb, xx, yy, -22.0, 0.92, 62, 24, spot, 0.97, rim=0.35, rim_color=(244, 200, 160))   # Great Red Spot
    for lat_, u, rx, ry, col, a in ((-33.0, 0.30, 26, 13, pale, 0.85), (-33.0, 0.37, 18, 10, pale, 0.80), (-40.0, 0.62, 24, 11, pale, 0.75),
                                    (15.5, 0.15, 30, 9, brown, 0.80), (13.0, 0.52, 36, 10, brown, 0.75), (16.0, 0.80, 28, 9, brown, 0.70),
                                    (-16.0, 0.47, 34, 9, brown, 0.70), (26.0, 0.70, 22, 8, pale, 0.70), (-27.0, 0.08, 24, 9, pale, 0.65)):
        _oval(rgb, xx, yy, lat_, u, rx, ry, col, a)
    return np.clip(rgb, 0, 255)


def mars_texture(seed: int = 7) -> np.ndarray:
    """Mars: rust desert with darker regions, white polar caps, the long scar of Valles Marineris and the bright disc of Olympus Mons"""
    rng = np.random.default_rng(seed)
    xx, yy, lat = _grid()
    base, bright, dark = (np.array(c, np.float32) for c in ((192, 104, 62), (230, 150, 96), (82, 50, 42)))
    big, mid = _noise(rng, TEX_W, TEX_H, 64, 28), _noise(rng, TEX_W, TEX_H, 20, 12)
    grain, coarse = _noise(rng, TEX_W, TEX_H, 2.2, 2.2), _noise(rng, TEX_W, TEX_H, 6, 5)
    south = 0.5 + 0.5 * np.tanh((-lat + 5) / 35.0)                                      # the dark regions are mostly southern and equatorial
    dk = _smooth(0.66 * big + 0.22 * mid + 0.20 * south - 0.06, 0.50, 0.62)
    bt = _smooth(0.6 * mid + 0.4 * coarse, 0.50, 0.74)
    rgb = base[None, None, :] * (1 - bt[..., None]) + bright[None, None, :] * bt[..., None]
    rgb = rgb * (1 - 0.88 * dk[..., None]) + dark[None, None, :] * 0.88 * dk[..., None]
    rgb *= (1.0 + (grain - 0.5) * 0.30 + (coarse - 0.5) * 0.22)[..., None]
    cap = _smooth(np.abs(lat) + (mid - 0.5) * 14.0, 76.0, 81.0)[..., None]               # polar caps, ragged at the edge
    rgb = rgb * (1 - 0.95 * cap) + np.array([240, 234, 228], np.float32) * 0.95 * cap
    pts = [(-92, -6), (-80, -8), (-66, -10), (-52, -11.5), (-44, -10.5)]                  # Valles Marineris: (east longitude, latitude)
    scar = np.zeros_like(lat)
    for (l0, b0), (l1, b1) in zip(pts, pts[1:]):
        for s in np.linspace(0, 1, 14):
            cx, cy = ((l0 + (l1 - l0) * s) % 360) / 360 * TEX_W, (90 - (b0 + (b1 - b0) * s)) / 180 * (TEX_H - 1)
            dx = (xx - cx + TEX_W / 2) % TEX_W - TEX_W / 2
            scar = np.maximum(scar, np.exp(-((dx / 9.0) ** 2 + ((yy - cy) / 3.2) ** 2)))
    rgb = rgb * (1 - 0.70 * scar[..., None]) + np.array([76, 40, 34], np.float32) * 0.70 * scar[..., None]
    _oval(rgb, xx, yy, 18.0, (-134 % 360) / 360, 15, 15, (232, 188, 152), 0.80, rim=0.45, rim_color=(110, 66, 52))        # Olympus Mons
    _oval(rgb, xx, yy, 38.0, (-110 % 360) / 360, 26, 11, (238, 226, 214), 0.55)                                          # a pale cloud
    field = np.zeros((TEX_H, TEX_W), np.float32)
    _craters(field, rng, 90, 3.0, 12.0, lat_max=70.0, depth=0.12, rim=0.10)
    rgb *= (1.0 + np.clip(field, -0.5, 0.5) * 0.55)[..., None]
    return np.clip(rgb, 0, 255)


VENUS = np.array([[0.00, 196, 154, 92], [0.30, 224, 190, 126], [0.55, 240, 220, 160], [0.80, 250, 238, 196], [1.00, 255, 250, 228]], np.float32)


def venus_texture(seed: int = 3) -> np.ndarray:
    """Venus: an unbroken layer of pale sulphur-yellow cloud, streaked along the flow, with soft swirls and a darker Y-shaped band at the equator"""
    rng = np.random.default_rng(seed)
    xx, yy, lat = _grid()
    flow = _noise(rng, TEX_W, TEX_H, 55, 5.0)
    swirl = _noise(rng, TEX_W, TEX_H, 30, 14)
    wx, wy = (_noise(rng, TEX_W, TEX_H, 40, 40) - 0.5) * 70.0, (_noise(rng, TEX_W, TEX_H, 40, 40) - 0.5) * 38.0
    flow = cv2.remap(np.tile(flow, (1, 3)), xx + TEX_W + wx, yy + wy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)       # swirled by a smooth warp
    swirl = cv2.remap(np.tile(swirl, (1, 3)), xx + TEX_W + wx * 0.6, yy + wy * 0.6, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    fine = _noise(rng, TEX_W, TEX_H, 9, 2.4)
    absl = np.abs(lat)
    chev = np.zeros_like(lat)
    for k in range(3):                                                                    # the chevrons: dark bands that bend towards the equator
        u = (xx / TEX_W + 0.33 * k) % 1.0
        centre = np.where(u < 0.5, 8 + 70 * np.abs(u - 0.25) * 4 / 1.0 * 0.5, 8 + 70 * np.abs(u - 0.75) * 4 / 1.0 * 0.5)
        chev = np.maximum(chev, np.exp(-((absl - centre) / 7.0) ** 2) * 0.7)
    big = _noise(rng, TEX_W, TEX_H, 90, 26)
    val = 0.55 + 0.80 * (flow - 0.5) + 0.62 * (swirl - 0.5) + 0.85 * (big - 0.5) + 0.12 * (fine - 0.5) - 0.34 * chev
    val = np.clip(val + 0.10 * _smooth(absl, 55, 90), 0, 1)                                # brighter towards the poles
    return np.clip(_pal(val, VENUS), 0, 255)


def _regolith(seed: int, base, tone: float, n_craters: int, rmax: float, rays: list[tuple[float, float, float]], maria=None, ray_len: float = 170.0,
              depth: float = 0.12, rim: float = 0.13, ray_k: float = 0.20):
    rng = np.random.default_rng(seed)
    xx, yy, lat = _grid()
    low, mid = _noise(rng, TEX_W, TEX_H, 70, 34), _noise(rng, TEX_W, TEX_H, 14, 10)
    fine, grain = _noise(rng, TEX_W, TEX_H, 4.5, 4.0), _noise(rng, TEX_W, TEX_H, 1.6, 1.6)
    mare = np.zeros((TEX_H, TEX_W), np.float32)
    if maria:
        for la_, lo_, rx_, ry_, w_ in maria:                                                # (lat, east longitude, radii in degrees, weight)
            cy, cx = (90 - la_) / 180 * (TEX_H - 1), (lo_ % 360) / 360 * TEX_W
            dx = ((xx - cx + TEX_W / 2) % TEX_W - TEX_W / 2) * (360.0 / TEX_W) * max(math.cos(math.radians(la_)), 0.4)
            dy = (yy - cy) * (180.0 / (TEX_H - 1))
            mare = np.maximum(mare, w_ * np.exp(-((dx / rx_) ** 2 + (dy / ry_) ** 2) ** 1.4))
        mare = _smooth(mare + 0.34 * (mid - 0.5) + 0.16 * (fine - 0.5) + 0.10 * (low - 0.5), 0.30, 0.56)       # ragged, soft shores
    field = np.zeros_like(mare)

    def keep(cx, cy):
        return 1.0 - 0.80 * float(mare[min(int(cy), TEX_H - 1), int(cx) % TEX_W])          # far fewer craters on the dark plains
    _craters(field, rng, n_craters, 1.8, rmax, lat_max=74.0, keep=keep, depth=depth, rim=rim)
    rayf = np.zeros_like(field)
    for cx_, cy_, r_ in rays:
        _rays(rayf, rng, cx_, cy_, r_, ray_len, ray_k)
    tonal = 1.0 + tone * (low - 0.5) + 0.55 * tone * (mid - 0.5) + 0.30 * tone * (fine - 0.5)
    rgb = np.array(base, np.float32)[None, None, :] * tonal[..., None]
    if maria:
        rgb = rgb * (1 - 0.70 * mare[..., None]) + np.array([62, 66, 74], np.float32) * 0.70 * mare[..., None] * (0.70 + 0.60 * fine + 0.30 * (mid - 0.5))[..., None]
    rgb *= (1.0 + np.clip(field, -0.5, 0.6) + rayf * (1 - 0.65 * mare) + 0.06 * (grain - 0.5))[..., None]
    return np.clip(rgb, 0, 255)


def mercury_texture(seed: int = 4) -> np.ndarray:
    """Mercury: dull brown-grey, thickly cratered, a few bright rayed craters, smooth darker plains"""
    rng = np.random.default_rng(seed)
    rays = [(rng.uniform(0, TEX_W), rng.uniform(150, 360), 9.0) for _ in range(3)]
    rgb = _regolith(seed, (150, 138, 126), 0.42, 520, 22.0, rays, depth=0.13, rim=0.14, ray_k=0.16)
    xx, yy, _lat = _grid()
    _oval(rgb, xx, yy, 30.0, 0.18, 70, 62, (178, 166, 152), 0.30, rim=0.20, rim_color=(118, 108, 98))                   # Caloris Basin: a big pale-floored basin
    return np.clip(rgb, 0, 255)


MARIA = [(20, -50, 36, 20, 0.95), (33, -17, 16, 12, 1.00), (28, 18, 9, 8, 0.95), (8, 31, 13, 9, 1.00), (17, 59, 8, 6, 1.00), (-4, 52, 9, 7, 0.90),
         (-21, -15, 12, 8, 0.90), (-24, -39, 6, 6, 0.95), (-15, 34, 5, 4, 0.85), (2, -62, 10, 8, 0.8), (13, -3, 7, 5, 0.7)]


def moon_texture(seed: int = 6) -> np.ndarray:
    """the Moon: light highlands, the dark maria in their real places (the near side is centred at the start), craters, rays from Tycho and Copernicus"""
    c = lambda lat, lon: ((lon % 360) / 360 * TEX_W, (90 - lat) / 180 * (TEX_H - 1))
    tx, ty = c(-43, -11)
    kx, ky = c(10, -20)
    ax, ay = c(23.7, -47.4)
    rays = [(tx, ty, 10.0), (kx, ky, 7.0), (ax, ay, 4.5)]
    rgb = _regolith(seed, (178, 175, 168), 0.22, 480, 22.0, rays, maria=MARIA, ray_len=175.0, depth=0.12, rim=0.13, ray_k=0.24)
    return np.clip(rgb, 0, 255)


SUN = np.array([[0.00, 168, 62, 14], [0.30, 232, 112, 26], [0.58, 255, 164, 48], [0.82, 255, 206, 98], [1.00, 255, 238, 170]], np.float32)


def sun_texture(seed: int = 9) -> np.ndarray:
    """the Sun's surface: boiling granulation, broader supergranules, a few sunspot groups with dark cores and softer edges, bright faculae"""
    rng = np.random.default_rng(seed)
    xx, yy, lat = _grid()
    g1, g2, g3 = _noise(rng, TEX_W, TEX_H, 2.0, 2.0), _noise(rng, TEX_W, TEX_H, 5.5, 5.5), _noise(rng, TEX_W, TEX_H, 18, 12)
    val = 0.52 + 0.40 * (g1 - 0.5) + 0.34 * (g2 - 0.5) + 0.34 * (g3 - 0.5)
    spots = np.zeros_like(val)
    pen = np.zeros_like(val)
    for lat_, u, r in ((14, 0.10, 17), (-11, 0.28, 12), (17, 0.52, 20), (-15, 0.73, 14), (9, 0.90, 10), (-6, 0.41, 8)):
        for j in range(5):
            la_ = lat_ + rng.normal(0, 3.2)
            cx, cy = (u + rng.normal(0, 0.017)) * TEX_W, (90 - la_) / 180 * (TEX_H - 1)
            rr = r * rng.uniform(0.35, 1.0)
            dx = (xx - cx + TEX_W / 2) % TEX_W - TEX_W / 2
            d = np.sqrt(dx ** 2 + ((yy - cy) * 1.15) ** 2)
            spots = np.maximum(spots, np.exp(-(d / (rr * 0.5)) ** 2.4))
            pen = np.maximum(pen, np.exp(-(d / (rr * 1.15)) ** 2.0))
    fac = _smooth(g3 + 0.5 * (g2 - 0.5), 0.62, 0.8) * 0.18
    val = np.clip(val + fac - 0.50 * pen - 0.60 * spots, 0.0, 1.0)
    return np.clip(_pal(val, SUN), 0, 255)


# ------------------------------------------------------------------------------------------------ bodies
# tex: texture maker; tilt: pole towards the viewer (deg); spin: deg/s; dirn: +1 turns left to right, -1 the other way (Venus turns backwards);
# diff: the equator turns this much faster than the poles; term: terminator hardness; limb: limb darkening; amb: light on the night side;
# atmo: (rgb, strength) bright haze at the limb; halo: (rgb, strength, width in globe radii) glow outside the limb; gain: globe brightness
KINDS: dict[str, dict] = {
    "saturn": dict(tex=make_texture, seed=5, rings=True, tilt=25.0, spin=6.5, dirn=1, diff=0.45, term=0.85, limb=0.38, amb=0.07, atmo=None,
                   halo=((255, 226, 160), 0.17, 0.34), gain=1.2, roll=(-17.0, -11.0)),
    "jupiter": dict(tex=jupiter_texture, seed=11, rings=False, tilt=7.0, spin=11.0, dirn=1, diff=0.32, term=0.85, limb=0.42, amb=0.07, atmo=None,
                    halo=((255, 214, 170), 0.15, 0.30), gain=1.25, roll=(-14.0, -9.0)),
    "mars": dict(tex=mars_texture, seed=7, rings=False, tilt=20.0, spin=9.0, dirn=1, diff=0.0, term=0.95, limb=0.30, amb=0.05, atmo=((255, 170, 130), 0.30),
                 halo=((255, 150, 110), 0.12, 0.22), gain=1.3, roll=(-14.0, -9.0)),
    "venus": dict(tex=venus_texture, seed=3, rings=False, tilt=8.0, spin=7.0, dirn=-1, diff=0.28, term=0.55, limb=0.14, amb=0.20, atmo=((255, 240, 190), 0.55),
                  halo=((255, 236, 170), 0.30, 0.42), gain=1.15, roll=(-14.0, -9.0)),
    "mercury": dict(tex=mercury_texture, seed=4, rings=False, tilt=6.0, spin=7.0, dirn=1, diff=0.0, term=1.15, limb=0.04, amb=0.04, atmo=None,
                    halo=((200, 190, 180), 0.05, 0.20), gain=1.35, roll=(-14.0, -9.0)),
    "moon": dict(tex=moon_texture, seed=6, rings=False, tilt=5.0, spin=6.0, dirn=1, diff=0.0, term=1.05, limb=0.05, amb=0.04, atmo=None,
                 halo=((210, 218, 235), 0.08, 0.26), gain=1.30, roll=(-14.0, -9.0)),
    "sun": dict(tex=sun_texture, seed=9, rings=False, tilt=10.0, spin=5.0, dirn=1, diff=0.36, term=0.0, limb=0.55, amb=1.0, atmo=None, sun=True,
                halo=((255, 168, 64), 0.0, 0.0), gain=1.0, roll=(-14.0, -9.0)),
}


class Planet:
    def __init__(self, kind: str, scale: float, cx: float, cy: float, radius: float = 230.0, tilt_deg: float | None = None, sun=(-0.55, -0.45, 0.70),
                 seed: int | None = None, frame_wh: tuple[int, int] = (720, 1280), brightness: float = 1.0, opacity: float = 1.0,
                 spin_deg_per_s: float | None = None, roll_from: float | None = None, roll_to: float | None = None, duration: float = 13.75,
                 globe_gain: float | None = None, moons: bool = True, tex_post=None):
        K = KINDS[kind]
        self.kind, self.K = kind, K
        self.S = scale
        self.R = radius * scale                                    # globe radius, frame px
        self.cx, self.cy = cx * scale, cy * scale                  # planet centre, frame px
        self.b = math.radians(K["tilt"] if tilt_deg is None else tilt_deg)
        self.sb, self.cb = math.sin(self.b), math.cos(self.b)
        self.brightness, self.opacity = brightness, opacity
        self.spin = math.radians(K["spin"] if spin_deg_per_s is None else spin_deg_per_s) * K["dirn"]
        self.gain = K["gain"] if globe_gain is None else globe_gain
        self.roll_from = K["roll"][0] if roll_from is None else roll_from
        self.roll_to = K["roll"][1] if roll_to is None else roll_to
        self.duration = duration
        L = np.asarray(sun, np.float32)
        self.L = L / np.linalg.norm(L)
        R = self.R
        self.rings = bool(K["rings"])
        if self.rings:
            self.Wd, self.Hd = 3.45 * R, 1.55 * R                  # half sizes of the working buffer (rings and moon orbits fit)
        else:
            self.Wd = self.Hd = (2.6 if K.get("sun") else 1.62) * R     # the globe and its glow
        self.Wl, self.Hl = int(2 * self.Wd) | 1, int(2 * self.Hd) | 1
        self.c0 = (self.Wl // 2, self.Hl // 2)                     # planet centre inside the working buffer
        self.tex = K["tex"](K["seed"] if seed is None else seed)
        if tex_post is not None:                                   # a card can paint its own visible markings on the texture (the love card: storms on Venus)
            self.tex = tex_post(self.tex)
        self._globe()
        self._rings()
        rb = math.hypot(self.Wd, self.Hd)                          # bounding radius, whatever the roll
        fw, fh = frame_wh
        self.box = (max(0, int(self.cx - rb)), max(0, int(self.cy - rb)), min(fw, int(self.cx + rb) + 1), min(fh, int(self.cy + rb) + 1))
        self.moons = [dict(a=1.1, r=2.78, w=0.52, size=5.0), dict(a=3.9, r=3.28, w=0.33, size=3.6)] if (moons and self.rings) else []   # phase, orbit radius (globe radii), rad/s, px size

    # ---------------------------------------------------------------- globe
    def _globe(self) -> None:
        R, K = self.R, self.K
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
        self.diff = (1.0 + K["diff"] * np.clip(np.cos(lat), 0, 1) ** 3).astype(np.float32)    # differential rotation: the equator turns faster than the poles
        lam = np.clip(x * self.L[0] + y * self.L[1] + z * self.L[2], 0, 1)
        if K.get("sun"):
            shade = 0.40 + 0.60 * np.clip(z, 0, 1) ** 0.55         # self-luminous: only limb darkening
            self.limb_tint = (np.clip(1.0 - z, 0, 1) ** 1.6)[..., None] * np.array([0.0, 0.34, 0.62], np.float32)[None, None, :]     # redder at the limb
        else:
            shade = K["amb"] + (1 - K["amb"]) * lam ** K["term"]
            shade *= (1 - K["limb"]) + K["limb"] * z               # limb darkening
            self.limb_tint = None
        if self.rings:
            # shadow of the rings on the globe: follow the ray from each surface point towards the sun to the ring plane
            npl = np.array([0.0, -self.cb, self.sb], np.float32)  # ring plane normal in the view frame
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
        atmo = K.get("atmo")
        if atmo is not None:                                       # haze at the limb, strongest on the lit side
            ac = np.asarray(atmo[0], np.float32)
            self.atmo = ((np.clip(1.0 - z, 0, 1) ** 2.6) * (0.25 + 0.75 * lam) * atmo[1])[..., None] * ac[None, None, :] * self.brightness
        else:
            self.atmo = None

    def _globe_rgba(self, rot: float) -> np.ndarray:
        shift = (-rot / (2 * math.pi) * TEX_W) * self.diff                # prograde bodies turn left to right with north up
        rgb = cv2.remap(self.tex, self.map_x0 + shift, self.map_y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
        if self.limb_tint is not None:
            rgb = rgb * (1.0 - self.limb_tint)
        rgb = rgb * self.shade
        if self.atmo is not None:
            rgb = rgb + self.atmo
        a = (self.disc * self.opacity)[..., None]
        return np.concatenate([np.clip(rgb, 0, 255) * a / 255.0, a], -1).astype(np.float32)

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
        rr = np.sqrt(X * X + Y * Y)
        halo_c, halo_k, halo_w = self.K["halo"]
        hc = np.array(halo_c, np.float32) / 255.0
        if self.K.get("sun"):                                                         # corona: a bright inner glow and a wide faint one, with streamers
            th = np.arctan2(Y, X)
            streak = 0.72 + 0.28 * np.sin(7 * th + 1.3) * np.sin(3 * th + 0.4) + 0.12 * np.sin(13 * th)
            g = (np.exp(-np.maximum(rr - 1.0, 0) / 0.20) * 0.62 + np.exp(-np.maximum(rr - 1.0, 0) / 0.75) * 0.20 * streak) * (rr > 0.985)
            a = np.clip(g * self.brightness, 0, 1).astype(np.float32)
            self.glow = np.concatenate([a[..., None] * np.array([1.0, 0.62, 0.22], np.float32)[None, None, :], a[..., None]], -1).astype(np.float32)
        else:
            halo = np.clip(1 - np.clip((rr - 1.0) / halo_w, 0, 1), 0, 1) ** 2 * (rr > 1.0) * halo_k
            self.glow = np.concatenate([halo[..., None] * hc[None, None, :] * 0.55, halo[..., None] * 0.55], -1).astype(np.float32)
        if not self.rings:
            self.ring_back = self.ring_front = None
            return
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
        if self.rings:
            buf = self._over(self.ring_back, buf)
            for m in self.moons:
                self._moon(buf, m, t, far=True)
        g = self._globe_rgba(self.spin * t)
        n = self.gn
        x0, y0 = self.c0[0] - self.g0, self.c0[1] - self.g0
        sl = (slice(y0, y0 + n), slice(x0, x0 + n))
        buf[sl] = self._over(g, buf[sl])
        if self.rings:
            buf = self._over(self.ring_front, buf)
            for m in self.moons:
                self._moon(buf, m, t, far=False)
        roll = self.roll_from + (self.roll_to - self.roll_from) * min(1.0, t / max(self.duration, 1e-6))
        M = cv2.getRotationMatrix2D((float(self.c0[0]), float(self.c0[1])), roll, 1.0)
        bx0, by0, bx1, by1 = self.box
        M[0, 2] += self.cx - self.c0[0] - bx0
        M[1, 2] += self.cy - self.c0[1] - by0
        return cv2.warpAffine(buf, M, (bx1 - bx0, by1 - by0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))


class Saturn(Planet):
    """the Shani Short's planet (kept under its old name): Planet('saturn', ...)"""

    def __init__(self, scale: float, cx: float, cy: float, radius: float = 230.0, **kw):
        super().__init__("saturn", scale, cx, cy, radius, **kw)
