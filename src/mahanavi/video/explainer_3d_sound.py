"""Sound for the 3D explainers: a calm original music bed and small sound effects, all synthesized here (no samples, so no copyright questions), mixed under the voice.

mix(voice_wav, cues, total, scenes, out_wav): cues = [(seconds, kind, strength)], scenes = [(start, end, energy 0..1)]."""
from __future__ import annotations

import wave
from collections.abc import Callable
from pathlib import Path
from typing import Any

import numpy as np

SR = 48000
_f = lambda m: 440.0 * 2 ** ((m - 69) / 12)  # noqa: E731


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        x = x.reshape(-1, w.getnchannels()).mean(1)
        sr = w.getframerate()
    if sr != SR:
        n = int(len(x) * SR / sr)
        x = np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x).astype(np.float32)
    return x


def write_wav(path: Path, x: np.ndarray) -> None:
    y = (np.clip(x, -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2 if y.ndim == 2 else 1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(y.tobytes())


def _fast(n: int) -> int:
    """the next length that is quick to transform (2, 3 and 5 only)"""
    while True:
        m = n
        for p in (2, 3, 5):
            while m % p == 0:
                m //= p
        if m == 1:
            return n
        n += 1


def _filt(x: np.ndarray, lo: float = 0, hi: float = 0, order: int = 4) -> np.ndarray:
    m = _fast(len(x))
    X, f = np.fft.rfft(x, m), np.fft.rfftfreq(m, 1 / SR)
    g = np.ones_like(f)
    if hi:
        g /= np.sqrt(1 + (f / hi) ** order)
    if lo:
        g *= np.sqrt((f / lo) ** order / (1 + (f / lo) ** order))
    return np.fft.irfft(X * g, m)[: len(x)].astype(np.float32)


def _reverb(x: np.ndarray, secs: float = 2.6, wet: float = .35, seed: int = 1) -> np.ndarray:
    """stereo hall: decaying, darkening noise as impulse response"""
    r, n = np.random.default_rng(seed), int(secs * SR)
    t = np.arange(n) / SR
    out = []
    for _ in range(2):
        ir = _filt(r.standard_normal(n).astype(np.float32), 180, 4200, 2) * np.exp(-t * 6.9 / secs) * np.minimum(1, t / .012)
        ir /= np.sqrt((ir ** 2).sum())
        m = _fast(len(x) + n)
        out.append(np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[: len(x)])
    y = np.stack(out, 1).astype(np.float32)
    return (1 - wet) * x[:, None] + wet * y


BPM = 84
CHORDS = [(53, (0, 4, 7, 11, 14)), (57, (0, 3, 7, 10, 14)), (50, (0, 3, 7, 10, 14)), (55, (0, 5, 7, 10, 14)), (53, (0, 4, 7, 11, 14)), (52, (0, 3, 7, 10, 15)), (50, (0, 3, 7, 10, 17)), (48, (0, 4, 7, 14, 16))]      # F maj9, A m9, D m9, G sus, F maj9, E m, D m11, C add9


def music(total: float, energy: Callable[[float], float], seed: int = 7, fade: tuple[float, float] = (2.2, 3.5)) -> np.ndarray:
    """energy(t) 0..1 opens the filter and brings in the soft pulse"""
    n, B = int(total * SR), 60 / BPM
    bar, r = 4 * B, np.random.default_rng(seed)
    pad, pluck, low, tick = (np.zeros(n + 6 * SR, np.float32) for _ in range(4))

    def put(buf: np.ndarray, x: np.ndarray, t0: float) -> None:
        i = max(0, int(t0 * SR))      # the arpeggio's timing jitter can fall a few ms before 0 on the first note
        if i < len(buf):
            k = min(len(x), len(buf) - i)
            buf[i:i + k] += x[:k]
    shift, nb = int(r.integers(-3, 3)), int(total / bar) + 1
    for b in range(nb):
        root, iv = CHORDS[(b // 2) % len(CHORDS)]
        root += shift
        t0, e = b * bar, float(energy(b * bar + bar / 2))
        if b % 2 == 0:      # pad holds two bars, notes swell and overlap
            d = 2 * bar + 2.4
            t = np.arange(int(d * SR)) / SR
            env = np.minimum(1, t / 1.6) ** 1.4 * np.minimum(1, (d - t) / 2.3)
            t, env = t.astype(np.float32), env.astype(np.float32)
            for j, q in enumerate(iv):
                f0, v, sway = _f(root + q + (12 if j in (0, 1) else 0)), np.zeros(len(t), np.float32), .35 * np.sin(2 * np.pi * (.11 + .03 * j) * t)
                for h in (1, 2, 3, 4):
                    for dt in (-.0016, .0016):
                        v += np.sin(2 * np.pi * f0 * h * (1 + dt) * t + r.random() * 6.28 + sway) / h ** 1.7
                put(pad, v * env * .055, t0)
            t = np.arange(int((2 * bar + .4) * SR)) / SR
            put(low, (np.sin(2 * np.pi * _f(root - 12) * t) * np.minimum(1, t / .25) * np.minimum(1, (t[-1] - t) / .5) * .14).astype(np.float32), t0)
        if e > .22:      # felt-piano style arpeggio
            pat = [0, 2, 4, 1, 3, 2, 4, 3]
            for k in range(8):
                if r.random() < .16:
                    continue
                q = iv[pat[(k + b) % 8] % len(iv)] + (12 if k % 3 else 24)
                f0, t = _f(root + q), np.arange(int(2.2 * SR)) / SR
                v = sum(np.sin(2 * np.pi * f0 * h * (1 + .0004 * h * h) * t) * np.exp(-t * (1.5 + 1.25 * h)) / h ** 1.5 for h in (1, 2, 3, 4, 5))
                hit = np.minimum(1, t / .006) * (0.7 + .3 * r.random()) * (.5 + .5 * e)
                put(pluck, (v * hit * .085).astype(np.float32), t0 + k * B / 2 + (r.random() - .5) * .012)
        if e > .55:      # quiet heartbeat
            for k in (0, 2):
                t = np.arange(int(.5 * SR)) / SR
                put(low, (np.sin(2 * np.pi * np.cumsum(43 + 62 * np.exp(-t * 30)) / SR) * np.exp(-t / .16) * .34 * e).astype(np.float32), t0 + k * B)
            for k in range(8):
                t = np.arange(int(.06 * SR)) / SR
                put(tick, (r.standard_normal(len(t)) * np.exp(-t / .013) * (.05 if k % 2 else .025) * e).astype(np.float32), t0 + k * B / 2)
    pad, tick = _filt(pad, 90, 1500, 2), _filt(tick, 5200, 11000, 2)
    x = _reverb(pad, 3.4, .5, 2) * 1.0 + _reverb(pluck, 2.8, .42, 3) * 1.05 + low[:, None] * .75 + _reverb(tick, .9, .25, 4)
    x = x[:n]
    f = min(n, int(fade[0] * SR))
    x[:f] *= np.linspace(0, 1, f)[:, None] ** 1.5
    g = min(n, int(fade[1] * SR))
    x[-g:] *= np.linspace(1, 0, g)[:, None]
    y: np.ndarray = x / (np.sqrt((x ** 2).mean()) + 1e-9) * .1
    return y


def _fx(kind: str, s: float, r: Any) -> np.ndarray:
    T = lambda d: np.arange(int(d * SR)) / SR  # noqa: E731
    if kind == "whoosh":
        t = T(1.15)
        u = t / t[-1]
        x, y = r.standard_normal(len(t)).astype(np.float32), np.zeros(len(t), np.float32)
        for lo, hi, c in ((160, 520, .30), (420, 1300, .5), (1100, 3200, .68)):
            y += _filt(x, lo, hi, 4) * np.exp(-((u - c) / .20) ** 2)
        return _reverb(y * .5, 1.2, .35, 5) * s
    if kind == "key":
        t = T(.09)
        x = _filt(r.standard_normal(len(t)).astype(np.float32), 900 + 500 * r.random(), 5200, 4) * np.exp(-t / .010) + np.sin(2 * np.pi * (175 + 50 * r.random()) * t) * np.exp(-t / .018) * .35
        return np.repeat((x * .42 * s)[:, None], 2, 1)
    if kind == "clack":      # a keycap landing in its case
        t = T(.22)
        x = _filt(r.standard_normal(len(t)).astype(np.float32), 500, 3600, 4) * np.exp(-t / .014) + np.sin(2 * np.pi * (240 + 60 * r.random()) * t) * np.exp(-t / .035) * .6 + np.sin(2 * np.pi * 1350 * t) * np.exp(-t / .02) * .12
        return _reverb((x * .5 * s).astype(np.float32), .7, .22, 6)
    if kind == "chime":      # the "now you know" moment: warm bells, a rising fifth and tenth
        t = T(3.4)
        x = np.zeros(len(t), np.float32)
        for k, (m, dl) in enumerate(((77, 0), (84, .11), (88, .22), (93, .36))):
            u = np.maximum(0, t - dl)
            x += (sum(np.sin(2 * np.pi * _f(m) * h * u) * np.exp(-u * (1.1 + .9 * h)) / h ** 1.6 for h in (1, 2.0, 3.01, 4.2)) * (t >= dl) * np.minimum(1, u / .004) * (.30 - .035 * k)).astype(np.float32)
        return _reverb(x * s, 3.0, .45, 7)
    if kind == "swipe":
        t = T(.5)
        u = t / t[-1]
        return _reverb((_filt(r.standard_normal(len(t)).astype(np.float32), 1700, 5200, 4) * np.sin(np.pi * u) ** 2 * .22 * s).astype(np.float32), .5, .2, 8)
    if kind == "blip":      # a message arriving
        t = T(.5)
        x = (np.sin(2 * np.pi * _f(81) * t) * np.exp(-t / .07) + (t > .07) * np.sin(2 * np.pi * _f(88) * np.maximum(0, t - .07)) * np.exp(-np.maximum(0, t - .07) / .11)) * np.minimum(1, t / .004)
        return _reverb((x * .24 * s).astype(np.float32), 1.0, .3, 9)
    if kind == "rise":      # many lights coming on
        t = T(2.8)
        x = np.zeros(len(t), np.float32)
        for _ in range(46):
            u0, m = r.random() ** .8 * 2.3, 72 + int(r.choice([0, 2, 4, 7, 9, 12, 14, 16, 19]))
            u = np.maximum(0, t - u0)
            x += (np.sin(2 * np.pi * _f(m + 12) * u) * np.exp(-u / .09) * (t >= u0) * np.minimum(1, u / .003) * .05).astype(np.float32)
        return _reverb(x * s, 2.2, .5, 10)
    if kind == "tick":      # countdown clock, soft wood
        t = T(.18)
        return _reverb(((np.sin(2 * np.pi * 920 * t) * np.exp(-t / .022) + .5 * np.sin(2 * np.pi * 1840 * t) * np.exp(-t / .012)) * .42 * s).astype(np.float32), .6, .22, 12)
    if kind == "click":
        t = T(.05)
        return np.repeat((_filt(r.standard_normal(len(t)).astype(np.float32), 1500, 6500) * np.exp(-t / .006) * .5 * s)[:, None], 2, 1)
    if kind == "ding":
        t = T(1.6)
        return _reverb(((np.sin(2 * np.pi * 1318.5 * t) + .5 * np.sin(2 * np.pi * 2637 * t) + .2 * np.sin(2 * np.pi * 3951 * t)) * np.exp(-t / .38) * np.minimum(1, t / .003) * .22 * s).astype(np.float32), 1.4, .3, 11)
    raise ValueError(kind)


def lufs(x: np.ndarray) -> float:
    """integrated loudness (ITU-R BS.1770, gated)"""
    y = x if x.ndim == 2 else np.stack([x, x], 1)
    m = _fast(len(y))
    f = np.fft.rfftfreq(m, 1 / SR)
    s = 1j * f / 1681.97
    shelf = (1.58489 * s ** 2 + 1.2585 * s / .7071 * 1.0 + 1) / (s ** 2 + s / .7071 + 1)
    s2 = 1j * f / 38.135
    hp = s2 ** 2 / (s2 ** 2 + s2 / .5003 + 1)
    p = sum(np.fft.irfft(np.fft.rfft(y[:, c], m) * shelf * hp, m)[: len(y)] ** 2 for c in range(y.shape[1]))
    w, h = int(.4 * SR), int(.1 * SR)
    cs = np.concatenate([[0], np.cumsum(p)])
    b = (cs[w::h] - cs[:-w:h][: len(cs[w::h])]) / w
    L = -.691 + 10 * np.log10(b + 1e-12)
    g = b[L > -70]
    if not len(g):
        return -99.0
    th = -.691 + 10 * np.log10(g.mean()) - 10
    g = b[(L > -70) & (L > th)]
    return float(-.691 + 10 * np.log10(g.mean()))


def mix(voice: Path, cues: list, total: float, scenes: list, out: Path, target: float = -14.0, seed: int = 7, bed: bool = True, fade: tuple[float, float] = (2.2, 3.5)) -> dict:
    n, r = int(total * SR), np.random.default_rng(seed)
    v = read_wav(voice)
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    v = _filt(v, 75, 0)
    v = v + .16 * _filt(v, 2600, 7000, 2)      # presence, so words stay clear on phone speakers
    vl = lufs(v)
    v = v * 10 ** ((-17 - vl) / 20) if vl > -60 else v
    a = np.abs(v)
    th = .20      # gentle compression, 2.5 to 1 above the threshold
    env = np.maximum.reduceat(a, np.arange(0, n, 240))
    k = np.exp(-1 / 14)
    for i in range(1, len(env)):
        env[i] = max(env[i], env[i - 1] * k)
    gain = np.where(env > th, (th * (env / th) ** .4) / np.maximum(env, 1e-6), 1)
    v = v * np.interp(np.arange(n), np.arange(len(gain)) * 240, gain).astype(np.float32)
    talk = np.interp(np.arange(n), np.arange(len(env)) * 240, np.convolve((env > .02).astype(float), np.hanning(81) / np.hanning(81).sum(), "same"))

    def energy(t: float) -> float:
        for s0, s1, e in scenes:
            if s0 <= t < s1:
                return float(e)
        return .4
    m = music(total, energy, seed, fade) if bed else np.random.default_rng(1).standard_normal((n, 2)).astype(np.float32) * 1e-3
    m = m * 10 ** ((-25 - lufs(m)) / 20)
    m *= (10 ** (-(8.5 * np.clip(talk, 0, 1)) / 20))[:, None]      # music steps back while someone speaks
    fx = np.zeros((n + 5 * SR, 2), np.float32)
    for t, kind, s in cues:
        x = _fx(kind, s, r)
        i = int(max(0, t) * SR)
        if i < n:
            fx[i:i + len(x)] += x[: len(fx) - i]
    y = np.stack([v, v], 1) + m + fx[:n] * .5
    y *= 10 ** ((target - lufs(y)) / 20)
    pk = np.abs(y).max()
    if pk > .84:      # soft limiter
        y = np.where(np.abs(y) > .70, np.sign(y) * (.70 + .22 * np.tanh((np.abs(y) - .70) / .22)), y)
    write_wav(out, y)
    return {"lufs": round(lufs(y), 1), "peak": round(float(np.abs(y).max()), 3), "voice_lufs_in": round(vl, 1), "seconds": round(total, 1)}
