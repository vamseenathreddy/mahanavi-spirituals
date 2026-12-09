"""Animated concept diagrams for the Reddy Linux tech Shorts.

A scene is a function draw(cv, t) for t in [0, PHASES * PHASE_S). It draws boxes, arrows with packets that keep moving (a loop), status chips
and tick / cross marks, so the viewer SEES what happens instead of reading it. The three phases match the card's three points; the caption
under the diagram changes with the phase (see tech_short.compose_diagram). Drawn at 2x and scaled down, so lines are smooth.

Region on the 1080x1920 frame: x 40..940, y 560..1300 (inside the Shorts safe area)."""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

SS = 2
RX, RY, RW, RH = 40, 560, 900, 740
PHASE_S, PHASES = 5.0, 3
ROOT = Path(__file__).resolve().parents[3]
BOLD = str(ROOT / "ramana/assets/fonts/Poppins-Bold.ttf")
MED = str(ROOT / "ramana/assets/fonts/Poppins-Medium.ttf")
MONOB = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

GREEN, RED, AMBER, BLUE, GREY = (60, 220, 130), (255, 90, 100), (255, 190, 60), (90, 150, 255), (110, 120, 145)
PANEL, PANEL2, WHITE, SOFT = (16, 24, 46), (24, 34, 64), (255, 255, 255), (190, 202, 225)

_FONTS: dict = {}


def F(path: str, size: float) -> ImageFont.FreeTypeFont:
    key = (path, size)
    if key not in _FONTS:
        _FONTS[key] = ImageFont.truetype(path, int(size * SS))
    return _FONTS[key]


def smooth(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def lerp(a, b, u):
    return a + (b - a) * u


def mix(c1, c2, u):
    return tuple(int(lerp(a, b, u)) for a, b in zip(c1, c2))


class Cv:
    """RGBA canvas in frame coordinates (1x units); everything is drawn at SS times the size."""

    def __init__(self):
        self.im = Image.new("RGBA", (RW * SS, RH * SS), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im, "RGBA")

    def p(self, x, y):
        return ((x - RX) * SS, (y - RY) * SS)

    def box(self, x, y, w, h, fill=PANEL, outline=BLUE, width=4, r=22, alpha=255):
        a, b = self.p(x, y), self.p(x + w, y + h)
        self.d.rounded_rectangle([a, b], radius=r * SS, fill=fill + (alpha,), outline=outline + (255,), width=width * SS)

    def text(self, x, y, s, font, fill=WHITE, alpha=255):
        self.d.text(self.p(x, y), s, font=font, fill=fill + (alpha,), anchor="mm")

    def line(self, a, b, color, width=6, alpha=255):
        self.d.line([self.p(*a), self.p(*b)], fill=color + (alpha,), width=int(width * SS))

    def circle(self, x, y, r, fill, alpha=255, outline=None, width=0):
        cx, cy = self.p(x, y)
        self.d.ellipse([cx - r * SS, cy - r * SS, cx + r * SS, cy + r * SS], fill=(fill + (alpha,)) if fill else None,
                       outline=(outline + (255,)) if outline else None, width=int(width * SS))

    def pill(self, x, y, s, color, font=None, pad=22, h=46, text_color=(8, 12, 24)):
        font = font or F(BOLD, 26)
        w = self.d.textlength(s, font=font) / SS + pad * 2
        a, b = self.p(x - w / 2, y - h / 2), self.p(x + w / 2, y + h / 2)
        self.d.rounded_rectangle([a, b], radius=h / 2 * SS, fill=color + (255,))
        self.text(x, y, s, font, text_color)


def pt(a, b, u):
    return (lerp(a[0], b[0], u), lerp(a[1], b[1], u))


def arrow(cv: Cv, a, b, color, t=0.0, active=True, width=6, head=22):
    """Line with an arrow head; when active its dashes run from a to b (a flow that keeps moving)."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    ln = math.hypot(dx, dy)
    ux, uy = dx / ln, dy / ln
    end = (b[0] - ux * head * 0.6, b[1] - uy * head * 0.6)
    if active:
        dash, gap, off = 26.0, 18.0, (t * 110.0) % 44.0
        s = -off
        while s < ln - head:
            s0, s1 = max(s, 0.0), min(s + dash, ln - head * 0.6)
            if s1 > s0:
                cv.line((a[0] + ux * s0, a[1] + uy * s0), (a[0] + ux * s1, a[1] + uy * s1), color, width)
            s += dash + gap
    else:
        cv.line(a, end, color, width, alpha=110)
    px, py = -uy, ux
    tip = b
    l, r = (b[0] - ux * head + px * head * 0.55, b[1] - uy * head + py * head * 0.55), (b[0] - ux * head - px * head * 0.55, b[1] - uy * head - py * head * 0.55)
    cv.d.polygon([cv.p(*tip), cv.p(*l), cv.p(*r)], fill=color + ((255 if active else 110),))


def packet(cv: Cv, a, b, u, color, r=11):
    """A glowing dot at fraction u along a to b (0..1)."""
    x, y = pt(a, b, u)
    cv.circle(x, y, r * 2.2, color, alpha=40)
    cv.circle(x, y, r * 1.5, color, alpha=90)
    cv.circle(x, y, r, color)


def packets(cv: Cv, a, b, t, color, period=0.9, t0=0.0, t1=1e9, travel=0.8, r=11):
    """Repeating packets from a to b, one every `period` seconds, only between t0 and t1."""
    k = int((t - t0) // period)
    for i in (k - 1, k):
        s = t0 + i * period
        if i < 0 or s < t0 or s > t1:
            continue
        u = (t - s) / travel
        if 0 <= u <= 1:
            packet(cv, a, b, u, color, r)


def cross(cv: Cv, x, y, s, color, width=9, alpha=255):
    cv.line((x - s, y - s), (x + s, y + s), color, width, alpha)
    cv.line((x - s, y + s), (x + s, y - s), color, width, alpha)


def tick(cv: Cv, x, y, s, color, width=10, alpha=255):
    cv.line((x - s, y), (x - s * 0.3, y + s * 0.8), color, width, alpha)
    cv.line((x - s * 0.3, y + s * 0.8), (x + s, y - s * 0.8), color, width, alpha)


def spinner(cv: Cv, x, y, r, t, color, width=10):
    a, b = cv.p(x - r, y - r), cv.p(x + r, y + r)
    st = (t * 420) % 360
    cv.d.arc([a, b], st, st + 250, fill=color + (255,), width=int(width * SS))


def bar(cv: Cv, x, y, w, h, frac, color):
    cv.box(x, y, w, h, fill=(10, 14, 28), outline=(70, 82, 112), width=3, r=h // 2)
    if frac > 0.02:
        cv.box(x + 4, y + 4, max(h - 8, (w - 8) * frac), h - 8, fill=color, outline=color, width=1, r=(h - 8) // 2)


# ---------------------------------------------------------------- scene: readiness vs liveness vs startup probes
def scene_probes(cv: Cv, t: float):
    ph, u = int(t // PHASE_S), t % PHASE_S
    USERS, SVC, POD, KUBE = (60, 650, 170, 110), (310, 650, 190, 110), (590, 580, 350, 340), (590, 1010, 350, 100)
    A_UP, A_SV = ((230, 705), (310, 705)), ((500, 705), (640, 705))
    APP = (620, 690, 290, 150)
    RDY, LIV = ((690, 1010), (690, 850)), ((840, 1010), (840, 850))

    # ---- state machine over the three phases
    if ph == 0:      # readiness: not ready -> ready, traffic only after ready
        ready = u >= 3.0
        status, scol = ("READY", GREEN) if ready else ("NOT READY", AMBER)
        probe_ok = {"ready": ready, "live": True}
        blocked = not ready
        liv_active, hung, restarting, progress = True, False, False, None
    elif ph == 1:    # liveness: healthy, then hangs, fails 3 times, container restarts
        hung = 1.4 <= u < 3.4
        restarting = 3.4 <= u < 4.5
        status, scol = ("READY", GREEN)
        if hung:
            status, scol = "UNHEALTHY", RED
        if restarting:
            status, scol = "RESTARTING", AMBER
        probe_ok = {"ready": not (hung or restarting), "live": not hung}
        blocked = hung or restarting
        liv_active, progress = True, None
    else:            # startup: slow app, liveness paused until startupProbe passes
        done = u >= 4.2
        status, scol = ("READY", GREEN) if done else ("STARTING", BLUE)
        probe_ok = {"ready": done, "live": True}
        blocked = not done
        liv_active = done
        hung = restarting = False
        progress = None if done else smooth(u / 4.2)

    # ---- static nodes
    cv.box(*USERS, outline=BLUE)
    cv.text(USERS[0] + 85, USERS[1] + 55, "Users", F(BOLD, 36))
    cv.box(*SVC, outline=BLUE)
    cv.text(SVC[0] + 95, SVC[1] + 55, "Service", F(BOLD, 36))
    cv.box(*POD, fill=PANEL2, outline=scol, width=5)
    cv.text(POD[0] + 62, POD[1] + 34, "POD", F(BOLD, 30), SOFT)
    cv.pill(POD[0] + POD[2] - 130, POD[1] + 34, status, scol, F(BOLD, 24), pad=18, h=42)
    app_col = RED if hung else (AMBER if restarting else (BLUE if ph == 2 and progress is not None else GREEN if probe_ok["ready"] else AMBER))
    cv.box(*APP, fill=(10, 16, 34), outline=app_col, width=4)
    cv.text(APP[0] + APP[2] / 2, APP[1] + 45, "App container", F(BOLD, 30))
    if restarting:
        spinner(cv, APP[0] + APP[2] / 2, APP[1] + 105, 24, u, AMBER)
    elif hung:
        cv.text(APP[0] + APP[2] / 2, APP[1] + 105, "stuck, no reply", F(MED, 28), RED)
    elif progress is not None:
        bar(cv, APP[0] + 30, APP[1] + 88, APP[2] - 60, 34, progress, BLUE)
    else:
        cv.text(APP[0] + APP[2] / 2, APP[1] + 105, "running", F(MED, 28), GREEN)
    cv.box(*KUBE, outline=GREY)
    cv.text(KUBE[0] + 175, KUBE[1] + 55, "kubelet (the checker)", F(BOLD, 28))

    # ---- traffic: users -> service -> pod, the last hop stops when the pod is not ready
    arrow(cv, *A_UP, BLUE, t, True)
    packets(cv, *A_UP, t, BLUE, period=0.7, travel=0.6)
    arrow(cv, *A_SV, GREEN if not blocked else RED, t, not blocked)
    if not blocked:
        packets(cv, *A_SV, t, GREEN, period=0.7, travel=0.9)
    else:
        mid = pt(*A_SV, 0.5)
        cross(cv, mid[0], mid[1], 22, RED)
        cv.text(SVC[0] + 95, SVC[1] + 150, "no traffic to the pod", F(BOLD, 26), RED)

    # ---- probes from the kubelet: /ready (left arrow) and /live (right arrow)
    arrow(cv, *RDY, AMBER if not probe_ok["ready"] else GREEN, t, True, width=5, head=18)
    cv.text(RDY[0][0], RDY[0][1] + 140, "/ready", F(MONOB, 30), AMBER if not probe_ok["ready"] else GREEN)
    if liv_active:
        col = RED if probe_ok["live"] is False else GREEN
        arrow(cv, *LIV, col, t, True, width=5, head=18)
        cv.text(LIV[0][0], LIV[0][1] + 140, "/live", F(MONOB, 30), col)
    else:
        arrow(cv, *LIV, GREY, t, False, width=5, head=18)
        cv.text(LIV[0][0], LIV[0][1] + 140, "/live", F(MONOB, 30), GREY)
    # probe packets going up, with the answer next to the arrow
    for (a, b), ok, c0, is_live in ((RDY, probe_ok["ready"], 0.0, False), (LIV, probe_ok["live"], 0.35, True)):
        if is_live and not liv_active:
            continue
        packets(cv, a, b, t, GREEN if ok else RED, period=1.0, t0=c0, travel=0.7, r=9)
        mx, my = a[0] + (-52 if not is_live else 52), 965
        if ok:
            tick(cv, mx, my, 15, GREEN, width=8)
        else:
            cross(cv, mx, my, 14, RED, width=8)

    # ---- fail counter for the liveness phase
    if ph == 1 and hung:
        n = min(3, 1 + int((u - 1.4) / 0.7))
        cv.pill(760, 1190, f"liveness fail {n} of 3", RED, F(BOLD, 28), pad=22, h=48)
    # ---- startup note
    if ph == 2 and not liv_active:
        cv.pill(735, 1190, "startupProbe: wait for it", BLUE, F(BOLD, 26), pad=22, h=48)


SCENES = {"Readiness vs liveness probes": scene_probes}
