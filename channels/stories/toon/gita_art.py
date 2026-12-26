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
SHOTS = {
    "hook": ((1.00, 470, 836), (1.09, 500, 836)),
    "sloka": ((1.20, 505, 818), (1.30, 505, 806)),
    "meaning": ((1.36, 450, 800), (1.28, 480, 810)),
    "lesson": ((1.32, 550, 804), (1.44, 560, 790)),
    "close": ((1.22, 505, 816), (1.00, 470, 836)),
}
FLAG = [(398, 48), (640, 78), (800, 148), (905, 238), (835, 262), (941, 455), (858, 458), (700, 372), (560, 362), (398, 312)]
SUN, HALO = (853, 548), (592, 705)
HORSES = 1318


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
        self.mane = np.clip((self.gy - HORSES) / 90, 0, 1).astype(np.float32)
        y, x = np.mgrid[0:h // 4, 0:w // 4].astype(np.float32) * 4

        def glow(at, radius):
            return np.exp(-(((x - at[0]) ** 2 + (y - at[1]) ** 2) / radius ** 2)).astype(np.float32)

        self.sun = glow(SUN, 120)
        dx, dy = x - HALO[0], y - HALO[1]
        self.angle = np.arctan2(dy, dx)
        dist = np.hypot(dx, dy)
        self.ring = np.exp(-((dist - 160) / 70) ** 2).astype(np.float32)  # around the Lord's head, never on His face
        rng = np.random.default_rng(27)
        self.dust = rng.uniform((0, 0, 14, 2.0, 0), (W, H, 60, 5.5, 6.28), (90, 5))

    def alive(self, t: float) -> np.ndarray:
        wave = self.flag * np.sin(self.gx * 0.030 - t * 4.6 + self.gy * 0.008)
        horse = self.mane * np.sin(t * 2.3 + (self.gx // 236) * 1.9)
        mx = self.gx + 3.0 * self.flag * np.sin(self.gy * 0.035 - t * 3.3) + 1.6 * self.mane * np.sin(self.gy * 0.05 - t * 3.1)
        my = self.gy + 11.0 * wave + 4.0 * horse
        image = cv2.remap(self.art, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        rays = np.clip(np.sin(self.angle * 14 + t * 0.55), 0, 1) ** 2
        light = self.sun * (0.30 + 0.14 * math.sin(t * 1.7)) + self.ring * rays * (0.20 + 0.06 * math.sin(t * 2.4))
        light = cv2.resize(light, (image.shape[1], image.shape[0]))
        glow = cv2.merge([(light * 90).astype(np.uint8), (light * 190).astype(np.uint8), (light * 255).astype(np.uint8)])
        return cv2.add(image, glow)

    def frame(self, key: str, t: float, part: float) -> np.ndarray:
        a, b = SHOTS.get(key, SHOTS["meaning"])
        p = part * part * (3 - 2 * part)
        zoom, cx, cy = (x + (y - x) * p for x, y in zip(a, b))
        image = self.alive(t)
        h, w = image.shape[:2]
        s = W / w * zoom
        left = min(max(cx - W / s / 2, 0), w - W / s)
        top = min(max(cy - H / s / 2, 0), max(0.0, h - H / s))
        out = cv2.warpAffine(image, np.float32([[s, 0, -left * s], [0, s, -top * s]]), (W, H), flags=cv2.INTER_CUBIC,
                             borderMode=cv2.BORDER_REPLICATE)
        out = cv2.addWeighted(out, 1.25, cv2.GaussianBlur(out, (0, 0), 1.4), -0.25, 0)  # crisp faces
        dust = np.zeros((H // 2, W // 2, 3), np.uint8)
        for x, y, speed, r, phase in self.dust:
            at = (int((x + 26 * math.sin(t * 0.8 + phase)) / 2), int(((y - speed * t) % H) / 2))
            k = 0.45 + 0.55 * math.sin(t * 2.0 + phase) ** 2
            cv2.circle(dust, at, max(1, int(r / 2)), (int(90 * k), int(190 * k), int(255 * k)), -1, cv2.LINE_AA)
        dust = cv2.resize(cv2.GaussianBlur(dust, (0, 0), 1.2), (W, H))
        return cv2.add(out, dust)
