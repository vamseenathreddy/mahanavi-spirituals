"""The twelve rashi symbols drawn as bold silhouettes in the traditional style (ram, bull, twins, crab, lion, maiden with wheat, scales, scorpion, archer centaur,
sea-goat, water bearer, two fish). Drawn here with shapes, nothing copied from any picture. `mask(r, size)` returns a float 0..1 array (size x size), 1 = shape."""
from __future__ import annotations

import math

import numpy as np
from PIL import Image, ImageDraw

S = 800
SS = 2                                                                                                # drawn at 1600 px and reduced


def _bez(p0, p1, p2, p3, n=60):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0], u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return out


class Pen:
    def __init__(self):
        self.im = Image.new("L", (S * SS, S * SS), 0)
        self.d = ImageDraw.Draw(self.im)

    def P(self, pts):
        return [(x * SS, y * SS) for x, y in pts]

    def poly(self, pts, v=255):
        self.d.polygon(self.P(pts), fill=v)

    def ell(self, cx, cy, rx, ry, v=255, rot=0.0):
        if rot:
            pts = [(cx + rx * math.cos(a) * math.cos(rot) - ry * math.sin(a) * math.sin(rot), cy + rx * math.cos(a) * math.sin(rot) + ry * math.sin(a) * math.cos(rot)) for a in np.linspace(0, 2 * math.pi, 60)]
            self.poly(pts, v)
        else:
            self.d.ellipse([(cx - rx) * SS, (cy - ry) * SS, (cx + rx) * SS, (cy + ry) * SS], fill=v)

    def line(self, pts, w, v=255):
        pts = list(pts)
        self.d.line(self.P(pts), fill=v, width=int(w * SS), joint="curve")
        for x, y in (pts[0], pts[-1]):
            self.ell(x, y, w / 2, w / 2, v)

    def taper(self, pts, w0, w1, v=255):
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            w = w0 + (w1 - w0) * i / max(1, n - 1)
            self.ell(x, y, w / 2, w / 2, v)

    def spiral(self, cx, cy, r0, r1, a0, a1, w0, w1, v=255):
        pts = [(cx + (r0 + (r1 - r0) * t) * math.cos(math.radians(a0 + (a1 - a0) * t)), cy + (r0 + (r1 - r0) * t) * math.sin(math.radians(a0 + (a1 - a0) * t))) for t in np.linspace(0, 1, 90)]
        self.taper(pts, w0, w1, v)

    def mirror(self):
        src = self.im.copy()
        self.im.paste(255, mask=Image.eval(src.transpose(Image.FLIP_LEFT_RIGHT), lambda p: p))


def _mirror_do(p: Pen, fn):
    """draw fn on a fresh layer, add it and its mirror"""
    a = Pen()
    fn(a)
    m = np.maximum(np.asarray(a.im), np.asarray(a.im.transpose(Image.FLIP_LEFT_RIGHT)))
    p.im = Image.fromarray(np.maximum(np.asarray(p.im), m))
    p.d = ImageDraw.Draw(p.im)


def ram(p):
    p.ell(400, 340, 108, 118)
    p.poly([(300, 380), (500, 380), (470, 560), (430, 660), (370, 660), (330, 560)])
    _mirror_do(p, lambda a: (a.spiral(205, 365, 125, 34, -15, -405, 56, 16), a.poly([(296, 430), (215, 420), (205, 480), (290, 500)])))
    p.ell(362, 400, 22, 11, 0, -0.3); p.ell(438, 400, 22, 11, 0, 0.3)
    p.line([(400, 450), (400, 580)], 9, 0)
    p.ell(377, 635, 9, 12, 0); p.ell(423, 635, 9, 12, 0)


def bull(p):
    p.poly([(305, 310), (495, 310), (525, 430), (470, 590), (440, 690), (360, 690), (330, 590), (275, 430)])
    _mirror_do(p, lambda a: (a.taper(_bez((300, 330), (170, 340), (150, 230), (200, 110)), 46, 8), a.poly([(285, 380), (200, 360), (180, 420), (270, 450)])))
    p.ell(355, 440, 20, 10, 0, -0.35); p.ell(445, 440, 20, 10, 0, 0.35)
    p.ell(372, 650, 12, 16, 0); p.ell(428, 650, 12, 16, 0)
    p.line([(400, 330), (400, 400)], 10, 0)


def twins(p):
    p.ell(290, 150, 38, 44)                                                                           # left figure, trousers
    p.poly([(240, 205), (340, 205), (330, 420), (250, 420)])
    p.line([(275, 410), (268, 700)], 38); p.line([(318, 410), (326, 700)], 38)
    p.ell(510, 150, 38, 44)                                                                           # right figure, long hair and a dress
    p.poly([(470, 110), (560, 130), (575, 330), (445, 330)])
    p.ell(510, 160, 30, 38, 0)
    p.ell(510, 150, 38, 44)
    p.poly([(470, 205), (550, 205), (610, 640), (410, 640)])
    p.line([(450, 640), (445, 720)], 30); p.line([(570, 640), (575, 720)], 30)
    p.line([(335, 235), (400, 330), (470, 235)], 26)                                                  # arms joined in the middle
    p.line([(245, 230), (215, 400)], 26); p.line([(560, 230), (595, 400)], 26)


def crab(p):
    p.ell(400, 450, 175, 125)
    p.line([(345, 335), (335, 250)], 14); p.line([(455, 335), (465, 250)], 14)
    p.ell(335, 240, 22, 22); p.ell(465, 240, 22, 22)
    _mirror_do(p, lambda a: (a.taper(_bez((250, 400), (170, 380), (150, 300), (170, 230)), 34, 26), a.ell(160, 190, 64, 58, 255, -0.4), a.poly([(170, 210), (210, 100), (250, 170)], 0), a.ell(185, 200, 18, 14, 0)))
    for i in range(3):
        _mirror_do(p, lambda a, i=i: a.line([(255, 440 + i * 42), (150, 470 + i * 50), (105, 585 + i * 40)], 22))


def lion(p):
    p.ell(400, 400, 270, 270)
    _mirror_do(p, lambda a: [a.poly([(400 + 270 * math.cos(math.radians(an)), 400 + 270 * math.sin(math.radians(an))), (400 + 345 * math.cos(math.radians(an + 6)), 400 + 345 * math.sin(math.radians(an + 6))),
                                   (400 + 270 * math.cos(math.radians(an + 12)), 400 + 270 * math.sin(math.radians(an + 12)))]) for an in range(100, 281, 12)])
    p.ell(400, 440, 150, 185, 0)
    p.ell(300, 235, 46, 46, 255); p.ell(500, 235, 46, 46, 255)
    p.ell(340, 400, 30, 16, 255, -0.4); p.ell(460, 400, 30, 16, 255, 0.4)
    p.poly([(365, 460), (435, 460), (400, 510)], 255)
    p.line([(400, 505), (400, 540)], 10, 255)
    p.line(_bez((400, 540), (370, 590), (340, 580), (320, 560)), 10, 255); p.line(_bez((400, 540), (430, 590), (460, 580), (480, 560)), 10, 255)


def maiden(p):
    for theta, ln in ((75, 230), (45, 270), (15, 270), (-15, 220)):                                   # wings, four feathers each side
        for sgn in (-1, 1):
            dx, dy = sgn * math.cos(math.radians(theta)), -math.sin(math.radians(theta))
            p.ell(400 + sgn * 50 + dx * ln / 2, 330 + dy * ln / 2, ln / 2, 30, 255, math.atan2(dy, dx))
    p.poly([(355, 250), (445, 250), (560, 710), (240, 710)])                                          # gown
    p.ell(400, 170, 42, 48)
    p.ell(400, 122, 20, 20)
    p.line([(445, 300), (560, 270), (600, 150)], 14)
    for i in range(5):
        p.ell(590 + (i % 2) * 24 - 10, 175 + i * 26, 11, 22, 255, 0.5 if i % 2 else -0.5)
    p.ell(400, 180, 24, 32, 0)
    p.ell(400, 175, 30, 38)


def scales(p):
    p.line([(400, 200), (400, 640)], 24)
    p.ell(400, 165, 36, 36)
    p.poly([(290, 710), (510, 710), (470, 640), (330, 640)])
    p.line(_bez((170, 285), (300, 235), (500, 235), (630, 285)), 22)
    for cx in (170, 630):
        p.line([(cx, 285), (cx - 90, 470)], 7); p.line([(cx, 285), (cx + 90, 470)], 7)
        p.d.pieslice([(cx - 120) * SS, (400) * SS, (cx + 120) * SS, (540) * SS], 0, 180, fill=255)
    p.line([(250, 590), (550, 590)], 0)


def scorpion(p):
    p.ell(400, 330, 62, 52)
    for i, (cy, rx, ry) in enumerate(((405, 64, 42), (480, 56, 40), (550, 46, 36), (610, 36, 32))):
        p.ell(400, cy, rx, ry)
    p.taper(_bez((400, 640), (620, 730), (760, 380), (590, 230)), 44, 20)
    p.poly([(560, 205), (640, 250), (585, 320)])
    p.poly([(600, 215), (630, 190), (640, 255)])
    _mirror_do(p, lambda a: (a.taper(_bez((355, 310), (300, 250), (255, 240), (240, 190)), 30, 24), a.ell(232, 160, 58, 52, 255, -0.5), a.poly([(238, 168), (225, 70), (180, 140)], 0)))
    for i in range(4):
        _mirror_do(p, lambda a, i=i: a.line([(345, 400 + i * 52), (250, 410 + i * 52), (195, 480 + i * 52)], 16))


def archer(p):
    p.ell(300, 510, 170, 82, 255, 0.05)
    for lx in (170, 215, 380, 425):
        p.line([(lx, 560), (lx - 10, 660), (lx - 15, 735)], 28)
    p.taper(_bez((140, 480), (60, 470), (40, 600), (70, 690)), 24, 8)
    p.poly([(400, 480), (470, 480), (480, 300), (400, 300)])
    p.ell(440, 235, 42, 48)
    p.line([(450, 330), (600, 300)], 24)
    p.line([(420, 330), (350, 360)], 24)
    p.d.arc([380 * SS, 110 * SS, 780 * SS, 500 * SS], 300, 60, fill=255, width=16 * SS)
    p.line([(661, 150), (661, 460)], 5)
    p.line([(450, 305), (740, 300)], 8)
    p.poly([(740, 285), (780, 300), (740, 316)])


def sea_goat(p):
    p.ell(235, 210, 62, 42, 255, 0.35)
    p.poly([(190, 230), (230, 260), (215, 340)])
    p.taper(_bez((255, 175), (340, 95), (450, 100), (470, 190)), 34, 8)
    p.taper(_bez((290, 240), (330, 300), (360, 330), (390, 350)), 72, 96)
    p.ell(420, 410, 120, 80, 255, 0.45)
    p.line([(350, 460), (300, 540), (230, 520)], 28); p.line([(400, 480), (360, 580), (290, 575)], 28)
    p.taper(_bez((490, 460), (650, 440), (710, 600), (590, 650)), 90, 44)
    p.taper(_bez((590, 650), (470, 690), (440, 770), (540, 760)), 44, 14)
    p.poly([(500, 640), (440, 590), (500, 560)])
    p.poly([(520, 760), (640, 770), (610, 700), (680, 680), (560, 720)])
    p.ell(228, 200, 10, 8, 0)


def water_bearer(p):
    p.ell(330, 165, 42, 48)
    p.poly([(290, 225), (380, 225), (420, 640), (260, 640)])
    p.line([(380, 270), (480, 210)], 26)
    p.ell(520, 235, 85, 70, 255, 0.35)
    p.poly([(470, 195), (560, 160), (590, 215), (520, 250)], 0)
    p.ell(535, 170, 40, 12, 255, -0.3)
    p.ell(550, 190, 22, 6, 0, -0.3)
    p.line([(290, 640), (270, 740)], 34); p.line([(390, 640), (400, 740)], 34)
    for k, x0 in enumerate((560, 620, 680)):
        pts = [(x0 + 18 * math.sin(i / 1.6), 290 + i * 28) for i in range(14)]
        p.line(pts, 14)
        pts = [(x0 - 15 + 18 * math.sin(i / 1.6 + 1), 330 + i * 28) for i in range(12)]
        p.line(pts, 10)


def fishes(p):
    def fish(a, cx, cy):
        a.ell(cx, cy, 150, 70)
        a.poly([(cx - 110, cy), (cx - 230, cy - 90), (cx - 200, cy), (cx - 230, cy + 90)])
        a.poly([(cx - 20, cy - 60), (cx + 40, cy - 130), (cx + 80, cy - 50)])
        a.ell(cx + 90, cy - 15, 12, 12, 0)
        a.line([(cx + 20, cy - 40), (cx + 20, cy + 40)], 6, 0)
    fish(p, 460, 230)
    b = Pen(); fish(b, 460, 230)
    rot = b.im.rotate(180, resample=Image.BICUBIC, center=(400 * SS, 400 * SS))
    p.im = Image.fromarray(np.maximum(np.asarray(p.im), np.asarray(rot)))
    p.d = ImageDraw.Draw(p.im)
    p.taper(_bez((620, 215), (700, 230), (700, 320), (640, 395)), 14, 14)
    p.taper(_bez((180, 585), (100, 570), (100, 480), (160, 405)), 14, 14)


DRAW = (ram, bull, twins, crab, lion, maiden, scales, scorpion, archer, sea_goat, water_bearer, fishes)


SHIFT = {8: (-60, 10), 9: (-10, -20)}
SCALE = {8: 0.78, 9: 0.85, 4: 0.95}                                                                  # centre the ones that sit to a side


def mask(r: int, size: int = 400) -> np.ndarray:
    p = Pen()
    DRAW[r](p)
    if r in SCALE:
        k = SCALE[r]
        small = p.im.resize((int(S * SS * k), int(S * SS * k)), Image.LANCZOS)
        canvas = Image.new("L", p.im.size, 0)
        canvas.paste(small, ((p.im.width - small.width) // 2, (p.im.height - small.height) // 2))
        p.im = canvas
    if r in SHIFT:
        from PIL import ImageChops
        p.im = ImageChops.offset(p.im, SHIFT[r][0] * SS, SHIFT[r][1] * SS)
    im = p.im.resize((size, size), Image.LANCZOS)
    return np.asarray(im, np.float32) / 255.0


def medallion_sheet(out: str) -> None:
    from mahanavi.content import rashi_percent as rp
    from mahanavi.video.rashi_month_short import tf
    sh = Image.new("RGB", (1440, 1500), (6, 6, 20))
    d = ImageDraw.Draw(sh)
    for i in range(12):
        x, y = (i % 4) * 360, (i // 4) * 500
        cx, cy = x + 180, y + 190
        d.ellipse([cx - 165, cy - 165, cx + 165, cy + 165], fill=(255, 214, 92))
        d.ellipse([cx - 150, cy - 150, cx + 150, cy + 150], fill=(140, 20, 24))
        m = np.asarray(Image.fromarray((mask(i, 300) * 255).astype(np.uint8)).resize((270, 270), Image.LANCZOS))
        gold = Image.new("RGB", (300, 300), (255, 214, 92))
        sh.paste(gold.resize((270, 270)), (cx - 135, cy - 135), Image.fromarray(m))
        d.text((cx, y + 420), f"{i + 1}. {rp.build(i)['disp']}", font=tf(46, "Black"), fill=(255, 255, 255), anchor="mm")
    sh.save(out, quality=92)


if __name__ == "__main__":
    import sys
    medallion_sheet(sys.argv[1] if len(sys.argv) > 1 else "out/luck/symbols_drawn.jpg")
