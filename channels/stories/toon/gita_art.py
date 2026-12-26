"""The Gita picture (owner, 26 Dec 2026: better images and faces): the painted Krishna and Arjuna on the chariot,
brought to life. The banner waves, the horses breathe, the sun glows, golden dust rises and the camera moves in."""

from __future__ import annotations

import math
from pathlib import Path

import cv2
import numpy as np

W, H = 1080, 1920
ART = Path(__file__).resolve().parents[3] / "assets" / "images" / "gita_krishna_arjuna_bg.png"
# where the camera looks in the painting, from and to: (zoom, middle x, middle y); faces stay under the words
WIDE = ((1.00, 470, 836), (1.14, 500, 840))
KRISHNA = ((1.58, 560, 765), (1.78, 592, 748))
ARJUNA = ((1.78, 385, 940), (1.58, 450, 915))
BOTH = ((1.40, 440, 848), (1.34, 560, 830))
PULL = ((1.45, 520, 830), (1.00, 470, 836))
TOUR = (BOTH, KRISHNA, ARJUNA, WIDE)
FLAG = [(398, 48), (640, 78), (800, 148), (905, 238), (835, 262), (941, 455), (858, 458), (700, 372), (560, 362), (398, 312)]
# what stays still while the clouds drift: the pole, the canopy and the spears
FIXED = [[(355, 0), (425, 0), (425, 300), (560, 390), (700, 520), (720, 700), (90, 700), (100, 520), (250, 400), (355, 300)],
         [(195, 340), (275, 340), (260, 700), (190, 700)], [(495, 340), (545, 340), (600, 700), (520, 700)],
         [(645, 460), (700, 460), (760, 700), (690, 700)], [(0, 470), (90, 470), (90, 700), (0, 700)]]
# parts that turn: middle, half widths, pivot, angle, speed, phase
TURNS = [((385, 915), (80, 85), (385, 972), 0.060, 1.5, 0.0),    # Arjuna looks up and nods
         ((590, 712), (90, 105), (592, 782), 0.045, 1.1, 1.3),   # the Lord inclines His head
         ((482, 785), (52, 78), (498, 832), 0.150, 2.0, 0.4),    # His teaching hand
         ((448, 985), (48, 55), (425, 1035), 0.050, 1.8, 2.0),   # Arjuna's joined palms
         ((90, 1450), (150, 215), (100, 1660), 0.045, 2.1, 0.0), ((345, 1455), (150, 220), (340, 1660), 0.040, 1.8, 1.9),
         ((630, 1470), (150, 215), (630, 1672), 0.045, 2.3, 3.6), ((870, 1450), (140, 215), (870, 1660), 0.040, 1.9, 5.0)]
# cloth in the wind: middle, half widths, push, speed
CLOTHS = [((682, 950), (66, 200), 7.0, 3.4), ((272, 1125), (95, 160), 6.0, 2.9), ((112, 990), (48, 140), 7.0, 3.8),
          ((345, 848), (90, 45), 4.0, 3.1)]
SUN, HALO = (853, 548), (592, 705)


def soft(x, y, at, radii):
    d = np.sqrt(((x - at[0]) / radii[0]) ** 2 + ((y - at[1]) / radii[1]) ** 2)
    return np.clip(1.6 - 1.6 * d, 0, 1).astype(np.float32)


class Painting:
    def __init__(self):
        self.art = cv2.imread(str(ART))
        if self.art is None:
            raise FileNotFoundError(ART)
        h, w = self.art.shape[:2]
        self.gx, self.gy = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
        flag = np.zeros((h, w), np.float32)
        cv2.fillPoly(flag, [np.array(FLAG, np.int32)], 1.0)
        flag = cv2.GaussianBlur(cv2.dilate(flag, np.ones((15, 15), np.uint8)), (0, 0), 7)
        self.flag = flag * np.clip((self.gx - 400) / 300, 0, 1)  # still at the pole, free at the tip
        still = (cv2.dilate(flag, np.ones((9, 9), np.uint8)) > 0.05).astype(np.uint8)
        for shape in FIXED:
            cv2.fillPoly(still, [np.array(shape, np.int32)], 1)
        sky = np.clip((600 - self.gy) / 90, 0, 1)
        free = cv2.distanceTransform(1 - still, cv2.DIST_L2, 3)
        self.sky = (sky * np.clip(free / 40, 0, 1)).astype(np.float32)

        def box(at, radii):
            x0, x1 = max(0, int(at[0] - radii[0])), min(w, int(at[0] + radii[0]) + 1)
            y0, y1 = max(0, int(at[1] - radii[1])), min(h, int(at[1] + radii[1]) + 1)
            here = (slice(y0, y1), slice(x0, x1))
            return here, self.gx[here], self.gy[here]

        self.turns, self.cloths = [], []
        for at, radii, pivot, angle, speed, phase in TURNS:
            here, x, y = box(at, radii)
            k = soft(x, y, at, radii)
            self.turns.append((here, k * (y - pivot[1]), k * (x - pivot[0]), angle, speed, phase))
        for at, radii, push, speed in CLOTHS:
            here, x, y = box(at, radii)
            self.cloths.append((here, soft(x, y, at, radii), y, push, speed))
        y, x = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32) * 4

        def glow(at, radius):
            return np.exp(-(((x - at[0]) ** 2 + (y - at[1]) ** 2) / radius ** 2)).astype(np.float32)

        self.sun = glow(SUN, 130)
        dx, dy = x - HALO[0], y - HALO[1]
        self.angle = np.arctan2(dy, dx)
        dist = np.hypot(dx, dy)
        self.ring = np.exp(-((dist - 170) / 80) ** 2).astype(np.float32)  # around the Lord's head, never on His face
        rng = np.random.default_rng(27)
        self.dust = rng.uniform((0, 0, 30, 2.5, 0), (W, H, 110, 6.5, 6.28), (130, 5))
        self.petals = rng.uniform((0, 0, 90, 8, 0), (W, H, 170, 15, 6.28), (26, 5))
        u, v = np.meshgrid(np.arange(W // 4, dtype=np.float32), np.arange(H // 4, dtype=np.float32))
        self.slant = (u + v * 0.55) * 4

    def alive(self, t: float) -> np.ndarray:
        wave = self.flag * np.sin(self.gx * 0.030 - t * 5.4 + self.gy * 0.008)
        mx = self.gx + 5.0 * self.flag * np.sin(self.gy * 0.035 - t * 3.9) + 22.0 * self.sky * np.sin(t * 0.42 + self.gy * 0.011)
        my = self.gy + 17.0 * wave + 5.0 * self.sky * np.sin(t * 0.6 + self.gx * 0.012)
        for here, across, down, angle, speed, phase in self.turns:
            a = angle * math.sin(t * speed + phase)
            mx[here] += a * across
            my[here] -= a * down
        for here, k, y, push, speed in self.cloths:
            mx[here] += push * k * np.sin(y * 0.045 - t * speed)
        image = cv2.remap(self.art, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        rays = np.clip(np.sin(self.angle * 14 + t * 0.9), 0, 1) ** 2
        light = self.sun * (0.38 + 0.22 * math.sin(t * 1.7)) + self.ring * rays * (0.30 + 0.10 * math.sin(t * 2.4))
        light = cv2.resize(light, (image.shape[1], image.shape[0]))
        image = cv2.add(image, cv2.merge([(light * 90).astype(np.uint8), (light * 190).astype(np.uint8),
                                          (light * 255).astype(np.uint8)]))
        for i in range(7):  # a flight of birds crosses the evening sky
            x = (t * (52 + 4 * i) + 137 * i) % 1150 - 100
            y = 505 + 38 * math.sin(i * 2.3) - 0.10 * x + 9 * math.sin(t * 1.3 + i)
            size, flap = 13 - i % 3 * 2, math.sin(t * 9 + i * 1.7)
            wing = np.array([(x - size, y - size * 0.7 * flap), (x - size * 0.4, y - size * 0.25 * flap), (x, y + 2),
                             (x + size * 0.4, y - size * 0.25 * flap), (x + size, y - size * 0.7 * flap)], np.int32)
            cv2.polylines(image, [wing], False, (30, 34, 70), 3, cv2.LINE_AA)
        return image

    def view(self, image: np.ndarray, shot, part: float) -> np.ndarray:
        a, b = shot
        p = 0.35 * part + 0.65 * part * part * (3 - 2 * part)
        zoom, cx, cy = (x + (y - x) * p for x, y in zip(a, b))
        h, w = image.shape[:2]
        s = W / w * zoom
        left = min(max(cx - W / s / 2, 0), w - W / s)
        top = min(max(cy - H / s / 2, 0), max(0.0, h - H / s))
        return cv2.warpAffine(image, np.float32([[s, 0, -left * s], [0, s, -top * s]]), (W, H), flags=cv2.INTER_CUBIC,
                              borderMode=cv2.BORDER_REPLICATE)

    def frame(self, t: float, shots: list) -> np.ndarray:
        """shots: (start, end, framing), in order"""
        k = max([i for i, s in enumerate(shots) if t >= s[0]] or [0])
        start, end, shot = shots[k]
        image = self.alive(t)
        out = self.view(image, shot, min(1.0, max(0.0, (t - start) / max(end - start, 0.1))))
        if k and t - start < 0.4:  # one framing melts into the next
            q = (t - start) / 0.4
            out = cv2.addWeighted(out, q, self.view(image, shots[k - 1][2], 1.0), 1 - q, 0)
        out = cv2.addWeighted(out, 1.25, cv2.GaussianBlur(out, (0, 0), 1.4), -0.25, 0)  # crisp faces
        at = (t % 4.5) / 4.5 * 3400 - 500  # a sheen passes over the gold
        band = (np.exp(-((self.slant - at) / 150) ** 2) * 34).astype(np.uint8)
        out = cv2.add(out, cv2.resize(cv2.merge([band // 2, band, band]), (W, H)))
        dust = np.zeros((H // 2, W // 2, 3), np.uint8)
        for x, y, speed, r, phase in self.dust:
            at_ = (int((x + 40 * math.sin(t * 0.9 + phase)) / 2), int(((y - speed * t) % H) / 2))
            k2 = 0.45 + 0.55 * math.sin(t * 2.6 + phase) ** 2
            cv2.circle(dust, at_, max(1, int(r / 2)), (int(90 * k2), int(190 * k2), int(255 * k2)), -1, cv2.LINE_AA)
        out = cv2.add(out, cv2.resize(cv2.GaussianBlur(dust, (0, 0), 1.2), (W, H)))
        for x, y, speed, r, phase in self.petals:  # marigold petals drift down
            px = (x + 90 * math.sin(t * 0.8 + phase)) % W
            py = (y + speed * t) % (H + 60) - 30
            turn = math.degrees(t * 2.2 + phase)
            cv2.ellipse(out, (int(px), int(py)), (int(r), max(2, int(r * 0.55 * abs(math.sin(t * 3 + phase))) + 2)), turn, 0, 360,
                        (20, 150 + int(phase * 14), 250), -1, cv2.LINE_AA)
        return out
