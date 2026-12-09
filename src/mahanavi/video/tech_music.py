"""Original synthesized background music for the Reddy Linux tech Shorts (numpy only, no samples, so no copyright issues).
128 bpm, A minor: saw sub bass, square-wave arpeggio, kick, snare, hats. Loops every 8 bars of 4 beats (exactly 15 s)."""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 44100
BPM = 128   # 8 bars x 4 beats = exactly 15.0 s, the length of one diagram loop, so the music repeats with no seam
BARS = 8


def _lp(x: np.ndarray, fc: float) -> np.ndarray:
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(X / np.sqrt(1 + (f / fc) ** 4), len(x))


def make(path: Path, seconds: float = 14.0, seamless: bool = False) -> Path:
    B = 60 / BPM
    n = int(BARS * 4 * B * SR)
    L = np.zeros(n + 2 * SR)
    mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    rng = np.random.default_rng(7)

    def put(x, tb):
        i = int(tb * B * SR)
        if i < len(L):
            L[i:i + len(x)] += x[:len(L) - i]

    def bass(f, dur):
        t = np.arange(int(dur * SR)) / SR
        saw = 2 * ((f * t) % 1) - 1
        return _lp(saw, 420) * np.minimum(t / 0.01, 1) * np.exp(-t / (dur * 0.9)) * 0.55

    def arp(f):
        t = np.arange(int(0.32 * SR)) / SR
        sq = np.sign(np.sin(2 * np.pi * f * t)) * 0.6 + 0.4 * np.sin(2 * np.pi * f * 2 * t)
        return _lp(sq, 3200) * np.exp(-t / 0.11) * np.minimum(t / 0.003, 1) * 0.16

    def kick():
        t = np.arange(int(0.35 * SR)) / SR
        return np.sin(2 * np.pi * np.cumsum(45 + 110 * np.exp(-t * 32)) / SR) * np.exp(-t / 0.13) * 0.9

    def snare():
        t = np.arange(int(0.25 * SR)) / SR
        x = rng.standard_normal(len(t))
        return (x - _lp(x, 1800)) * np.exp(-t / 0.07) * 0.22

    def hat(v):
        t = np.arange(int(0.05 * SR)) / SR
        x = rng.standard_normal(len(t))
        return v * (x - _lp(x, 7500)) * np.exp(-t / 0.012) * 0.12

    chords = [(57, [0, 3, 7]), (53, [0, 4, 7]), (48, [0, 4, 7]), (55, [0, 4, 7])] * 2   # Am F C G
    for bar, (root, iv) in enumerate(chords):
        b0 = bar * 4
        for k in range(4):
            put(bass(mid(root - 12), 0.9 * B), b0 + k)
        for k in range(16):
            put(arp(mid(root + 12 + [iv[0], iv[1], iv[2], iv[1] + 12][k % 4])), b0 + k * 0.25)
        for k in (0, 1, 2, 3):
            put(kick(), b0 + k)
        for k in (1, 3):
            put(snare(), b0 + k)
        for k in range(8):
            put(hat(1.0 if k % 2 else 0.6), b0 + k * 0.5)
    x = L[:n].copy()
    x[:2 * SR] += L[n:n + 2 * SR]
    reps = int(np.ceil(seconds * SR / n))
    x = np.tile(x, reps)[:int(seconds * SR)]
    x = np.tanh(x * 1.1)
    x = x / np.abs(x).max() * 0.8
    if not seamless:
        fade = int(0.04 * SR)
        x[:fade] *= np.linspace(0, 1, fade)
        x[-int(1.2 * SR):] *= np.linspace(1, 0, int(1.2 * SR))
    pcm = (np.stack([x, x], 1) * 32767).astype(np.int16)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    return path
