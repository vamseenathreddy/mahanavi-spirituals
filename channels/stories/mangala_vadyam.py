"""A short, original mangala vadyam (nadaswaram, thavil, talam), made in code so nothing is borrowed."""
from __future__ import annotations

import numpy as np

from mahanavi.video.rashi_business_anim import SR

SA = 293.66  # D
NOTES = {"P.": -5, "D.": -3, "S": 0, "R": 2, "G": 4, "P": 7, "D": 9, "S'": 12, "R'": 14, "G'": 16}
# (note, beats): a bright pentatonic phrase of our own
PHRASE = [("S", 1), ("G", .5), ("P", .5), ("D", 1), ("S'", 1), ("R'", .5), ("S'", .5), ("D", .5), ("P", .5), ("D", 1), ("S'", 1),
          ("G'", 1), ("R'", .5), ("S'", .5), ("R'", 1), ("S'", .5), ("D", .5), ("P", .5), ("G", .5), ("P", .5), ("D", .5), ("S'", 3)]
BEAT = 0.34


def reed(seconds: float) -> np.ndarray:
    n = int(SR * seconds)
    freq = np.zeros(n)
    amp = np.zeros(n)
    at, prev, k = 0, NOTES["P."], 0
    while at < n:
        name, beats = PHRASE[k % len(PHRASE)]
        m = min(n - at, int(SR * BEAT * beats))
        t = np.arange(m) / SR
        note = NOTES[name]
        glide = note + (prev - note) * np.exp(-t / 0.035)  # gamaka: slide in from the last note
        shake = 0.32 * np.sin(2 * np.pi * 6.2 * t) * np.clip((t - 0.12) / 0.2, 0, 1)
        freq[at:at + m] = SA * 2 ** ((glide + shake) / 12)
        amp[at:at + m] = (0.82 + 0.18 * np.minimum(1, t / 0.08)) * (1 - 0.25 * np.exp(-t / 0.02))
        at, prev, k = at + m, note, k + 1
    phase = 2 * np.pi * np.cumsum(freq) / SR
    x = np.zeros(n)
    for h in range(1, 13):
        body = 0.35 + np.exp(-((h * freq - 1500) / 700) ** 2) + 0.6 * np.exp(-((h * freq - 2900) / 600) ** 2)
        x += body / h ** 0.75 * np.sin(h * phase + 0.4 * h) * (h * freq < SR / 2.2)
    return x * amp / np.abs(x).max()


def hit(kind: str) -> np.ndarray:
    t = np.arange(int(SR * 0.28)) / SR
    if kind == "low":
        f = 82 + 60 * np.exp(-t / 0.025)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.11)
    if kind == "slap":
        noise = np.random.default_rng(3).normal(0, 1, len(t))
        noise = noise - np.concatenate([[0], noise[:-1]]) * 0.6
        return (0.35 * noise + np.sin(2 * np.pi * 410 * t)) * np.exp(-t / 0.035) * 0.7
    return sum(np.sin(2 * np.pi * f * t) for f in (3150, 4730, 6320)) / 3 * np.exp(-t / 0.09)  # talam


def vadyam(seconds: float) -> np.ndarray:
    n = int(SR * seconds)
    t = np.arange(n) / SR
    out = 0.55 * reed(seconds)
    out += 0.07 * (np.sin(2 * np.pi * SA / 2 * t) + 0.6 * np.sin(2 * np.pi * SA * 0.75 * t))  # drone
    pattern = [("low", 0.0, .55), ("slap", .5, .3), ("slap", .75, .25), ("low", 1.0, .45), ("slap", 1.5, .4), ("talam", 0.0, .16), ("talam", 1.0, .12)]
    bar = 0
    while bar * 2 * BEAT < seconds:
        for kind, beat, gain in pattern:
            i = int((bar * 2 + beat) * BEAT * SR)
            if i < n:
                x = hit(kind)[: n - i]
                out[i:i + len(x)] += gain * x
        bar += 1
    fade = np.minimum(1, t / 0.25) * np.clip((seconds - t) / 0.7, 0, 1)
    return (out * fade / np.abs(out).max()).astype(np.float32)
