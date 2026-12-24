"""Emotional trance for the story films, all synthesised here: wide supersaw pads that open and close,
plucked arpeggios with echoes, a rolling bass, a soft kick, off-beat hats, risers, impacts, soft keys and a
lead for the theme. D minor at 128 beats a minute. An original theme.

A film describes its music as parts (a stretch of time and what plays in it), hits (single sounds at a
moment) and hushes (where everything goes quiet). render() returns stereo float32 at 48 kHz.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

RATE = 48_000
BEAT = 60 / 128
BAR = 4 * BEAT
NAMES = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "Bb": 10, "B": 11}
CHORDS = {
    "Dm": ("D3", "A3", "D4", "F4"), "Bb": ("Bb2", "F3", "D4", "F4"), "F": ("F3", "C4", "F4", "A4"), "C": ("C3", "G3", "E4", "G4"),
    "Gm": ("G2", "D3", "Bb3", "D4"), "Am": ("A2", "E3", "C4", "E4"), "D": ("D3", "A3", "D4", "F#4"), "G": ("G2", "D3", "B3", "D4"),
    "A": ("A2", "E3", "C#4", "E4"),
}
# (note, beats); each tune lasts four bars
THEME = (("A4", 1.5), ("F4", 0.5), ("A4", 1), ("D5", 1), ("C5", 2), ("Bb4", 1), ("A4", 1),
         ("A4", 1.5), ("G4", 0.5), ("F4", 2), ("G4", 2), ("E4", 1), ("G4", 1))
LIFT = (("D5", 1.5), ("E5", 0.5), ("F5", 2), ("F5", 1), ("E5", 1), ("D5", 2),
        ("C5", 1.5), ("D5", 0.5), ("F5", 2), ("E5", 2), ("C5", 1), ("E5", 1))
ARP_STEPS = (0, 2, 1, 3, 2, 4, 3, 1, 0, 2, 1, 3, 4, 2, 3, 1)
DETUNE = (-0.110, -0.063, -0.020, 0.0, 0.020, 0.062, 0.107)  # the classic seven saws
SPREAD = (-0.8, 0.55, -0.3, 0.0, 0.3, -0.55, 0.8)


@dataclass
class Part:
    start: float
    end: float
    chords: tuple[str, ...]
    pad: float = 0.0
    bright: tuple[float, float] = (0.3, 0.3)  # how open the pad and arpeggio are, from shut (0) to open (1)
    arp: float = 0.0
    step: int = 4  # arpeggio notes in a beat
    bass: float = 0.0
    kick: float = 0.0
    beat: str = "four"  # "four", "half" (beats one and three) or "build" (closer and closer)
    hats: float = 0.0
    clap: float = 0.0
    tune: tuple = ()
    lead: float = 0.0
    keys: float = 0.0
    tune_from: float = 0.0  # seconds into the part


def midi(name: str) -> int:
    return NAMES[name[:-1]] + 12 * (int(name[-1]) + 1)


def hz(note: float) -> float:
    return 440.0 * 2 ** ((note - 69) / 12)


def times(n: int) -> np.ndarray:
    return np.arange(n, dtype=np.float64) / RATE


def saw(freq: float, n: int, phase: float = 0.0) -> np.ndarray:
    """a sawtooth without the harsh aliasing (polyBLEP at each jump)"""
    step = freq / RATE
    p = (phase + step * np.arange(n, dtype=np.float64)) % 1.0
    out = 2.0 * p - 1.0
    low = p < step
    x = p[low] / step
    out[low] -= x + x - x * x - 1.0
    high = p > 1.0 - step
    x = (p[high] - 1.0) / step
    out[high] -= x * x + x + x + 1.0
    return out.astype(np.float32)


def envelope(n: int, attack: float, hold: float, release: float) -> np.ndarray:
    """rises over `attack`, stays until `hold`, then dies away"""
    t = times(n)
    env = np.minimum(1.0, t / max(attack, 1e-4))
    env *= np.where(t > hold, np.exp(-(t - hold) / max(release / 4.0, 1e-4)), 1.0)
    return env.astype(np.float32)


def supersaw(note: float, seconds: float, attack: float, release: float, rng, voices: int = 7) -> np.ndarray:
    n = int((seconds + release) * RATE)
    out = np.zeros((n, 2), np.float32)
    use = range(7) if voices == 7 else (1, 2, 3, 4, 5)
    for i in use:
        wave = saw(hz(note) * (1 + DETUNE[i] * 0.11), n, rng.uniform())
        angle = (SPREAD[i] + 1) * np.pi / 4
        level = 1.0 if i == 3 else 0.72
        out[:, 0] += wave * float(np.cos(angle)) * level
        out[:, 1] += wave * float(np.sin(angle)) * level
    return out * (envelope(n, attack, seconds, release) / 4.0)[:, None]


def pluck(note: float, rng) -> np.ndarray:
    n = int(0.45 * RATE)
    f = hz(note)
    square = saw(f, n) - saw(f, n, 0.5)
    wave = 0.55 * saw(f * 1.006, n, rng.uniform()) + 0.55 * saw(f * 0.994, n, rng.uniform()) + 0.30 * square
    t = times(n)
    return (wave * (np.minimum(1.0, t / 0.002) * np.exp(-t / 0.11))).astype(np.float32)


def bass_note(note: float, seconds: float) -> np.ndarray:
    n = int((seconds + 0.05) * RATE)
    t = times(n)
    wave = 0.6 * saw(hz(note), n) + 0.8 * np.sin(2 * np.pi * hz(note) * t)
    return (wave * envelope(n, 0.004, seconds, 0.05)).astype(np.float32)


def keys_note(note: float, seconds: float) -> np.ndarray:
    """a soft electric piano (two sines, one bending the other)"""
    n = int((seconds + 0.9) * RATE)
    t = times(n)
    f = hz(note)
    bend = np.sin(2 * np.pi * f * t) * (1.5 * np.exp(-t / 0.22) + 0.25)
    wave = np.sin(2 * np.pi * f * t + bend) + 0.22 * np.sin(4 * np.pi * f * t) * np.exp(-t / 0.3)
    env = np.minimum(1.0, t / 0.004) * np.exp(-t / 1.1) * np.where(t > seconds, np.exp(-(t - seconds) / 0.22), 1.0)
    return (wave * env).astype(np.float32)


def filtered(x: np.ndarray, kind: str, cutoff, order: int = 2) -> np.ndarray:
    return sosfilt(butter(order, cutoff, kind, fs=RATE, output="sos"), x, axis=0).astype(np.float32)


def kick() -> np.ndarray:
    n = int(0.42 * RATE)
    t = times(n)
    phase = 2 * np.pi * np.cumsum(47 + 105 * np.exp(-t / 0.032)) / RATE
    body = np.sin(phase) * np.exp(-t / 0.15)
    click = np.random.default_rng(3).normal(0, 1, n) * np.exp(-t / 0.0015) * 0.22
    return (np.tanh((body + click) * 1.5) / np.tanh(1.5)).astype(np.float32)


def hat(rng, open_: bool) -> np.ndarray:
    n = int((0.22 if open_ else 0.08) * RATE)
    noise = filtered(rng.normal(0, 1, n).astype(np.float32), "highpass", 7500, 4)
    return noise * np.exp(-times(n) / (0.070 if open_ else 0.022)).astype(np.float32)


def clap(rng) -> np.ndarray:
    n = int(0.35 * RATE)
    t = times(n)
    env = sum(np.where(t >= at, np.exp(-(t - at) / 0.006), 0.0) for at in (0.0, 0.011, 0.022))
    env = env + np.where(t >= 0.030, np.exp(-(t - 0.030) / 0.085), 0.0)
    return filtered(rng.normal(0, 1, n).astype(np.float32), "bandpass", (900, 2600)) * env.astype(np.float32)


def riser(seconds: float, rng) -> np.ndarray:
    """noise whose pitch climbs, louder and louder, up to the moment"""
    n = int(seconds * RATE)
    noise = rng.normal(0, 1, n).astype(np.float32)
    out = np.zeros(n, np.float32)
    zi = None
    for i in range(0, n, 2048):
        centre = 260.0 * (30.0 ** (i / max(1, n)))
        sos = butter(2, (centre * 0.75, centre * 1.30), "bandpass", fs=RATE, output="sos")
        zi = np.zeros((sos.shape[0], 2)) if zi is None else zi
        out[i:i + 2048], zi = sosfilt(sos, noise[i:i + 2048], zi=zi)
    ramp = (np.linspace(0, 1, n) ** 2).astype(np.float32)
    end = min(n, int(0.03 * RATE))
    ramp[-end:] *= np.linspace(1, 0, end, dtype=np.float32)
    return out * ramp


def swell(seconds: float, rng) -> np.ndarray:
    """a cymbal played backwards"""
    n = int(seconds * RATE)
    noise = filtered(rng.normal(0, 1, n).astype(np.float32), "highpass", 4500, 2)
    ramp = (np.linspace(0, 1, n) ** 3).astype(np.float32)
    end = min(n, int(0.015 * RATE))
    ramp[-end:] *= np.linspace(1, 0, end, dtype=np.float32)
    return noise * ramp


def crash(rng) -> np.ndarray:
    n = int(2.4 * RATE)
    return filtered(rng.normal(0, 1, n).astype(np.float32), "highpass", 3800, 2) * np.exp(-times(n) / 0.55).astype(np.float32)


def impact(rng) -> np.ndarray:
    n = int(3.0 * RATE)
    t = times(n)
    phase = 2 * np.pi * (34 * t + 30 * 0.16 * (1 - np.exp(-t / 0.16)))
    boom = np.sin(phase) * np.exp(-t / 0.75)
    burst = filtered(rng.normal(0, 1, n).astype(np.float32), "lowpass", 700) * np.exp(-t / 0.30) * 0.9
    return np.tanh((boom + burst) * 1.4).astype(np.float32)


def lay(bus: np.ndarray, at: float, sound: np.ndarray, gain: float = 1.0, pan: float = 0.0) -> None:
    i = max(0, int(at * RATE))
    piece = sound[: max(0, len(bus) - i)]
    if not len(piece):
        return
    if piece.ndim == 1:
        angle = (pan + 1) * np.pi / 4
        bus[i:i + len(piece), 0] += piece * float(gain * np.cos(angle) * 1.4142)
        bus[i:i + len(piece), 1] += piece * float(gain * np.sin(angle) * 1.4142)
    else:
        bus[i:i + len(piece)] += piece * gain


def echoes(x: np.ndarray, delay: float, feedback: float, taps: int = 4) -> np.ndarray:
    """repeats that jump from ear to ear"""
    out = np.zeros_like(x)
    mono = x.mean(axis=1)
    step = int(delay * RATE)
    for k in range(1, taps + 1):
        if k * step >= len(x):
            break
        out[k * step:, k % 2] += mono[: len(x) - k * step] * (feedback**k)
    return out


def hall(x: np.ndarray, seconds: float = 2.8) -> np.ndarray:
    n = int(seconds * RATE)
    out = np.zeros_like(x)
    for side in (0, 1):
        tail = np.random.default_rng(90 + side).normal(0, 1, n).astype(np.float32) * np.exp(-times(n) * 6.9 / seconds).astype(np.float32)
        tail[: int(0.025 * RATE)] = 0
        tail = filtered(filtered(tail, "lowpass", 6500), "highpass", 180)
        tail /= float(np.sqrt(np.sum(tail**2)))
        out[:, side] = fftconvolve(x[:, side], tail)[: len(x)]
    return out


def opened(x: np.ndarray, amount: np.ndarray, shut: float, half: float, wide: float) -> np.ndarray:
    """a low-pass filter whose cutoff follows `amount` (0 to 1), blended from three fixed ones"""
    low = np.clip(1 - amount * 2, 0, 1)[:, None]
    high = np.clip(amount * 2 - 1, 0, 1)[:, None]
    return (filtered(x, "lowpass", shut) * low + filtered(x, "lowpass", half) * (1 - low - high)
            + filtered(x, "lowpass", wide) * high).astype(np.float32)


def kicks_of(part: Part) -> list[float]:
    if not part.kick:
        return []
    out, t = [], part.start
    while t < part.end - 0.05:
        out.append(t)
        if part.beat == "build":
            far = (t - part.start) / max(0.1, part.end - part.start)
            t += BEAT * (1.0 - 0.75 * far)
        else:
            t += BEAT * (2 if part.beat == "half" else 1)
    return out


def pump(n: int, kicks: list[float], depth: float) -> np.ndarray:
    """the breathing of trance: everything ducks for a moment at each kick"""
    gain = np.ones(n, np.float32)
    length = int(0.36 * RATE)
    dip = (1 - depth * np.exp(-times(length) / 0.11)).astype(np.float32)
    dip[: int(0.004 * RATE)] = np.linspace(1, dip[int(0.004 * RATE)], int(0.004 * RATE))
    for at in kicks:
        i = int(at * RATE)
        if i < n:
            gain[i:i + length] = np.minimum(gain[i:i + length], dip[: n - i])
    return gain[:, None]


def render(seconds: float, parts: list[Part], hits: list[tuple], hushes: list[tuple[float, float]] = ()) -> np.ndarray:
    n = int(seconds * RATE)
    rng = np.random.default_rng(7)
    pad, arp, bass, drums, lead, keys, fx = (np.zeros((n, 2), np.float32) for _ in range(7))
    open_ = np.full(n, 0.3, np.float32)
    thump, all_kicks = kick(), []
    hats = [hat(rng, False), hat(rng, True)]
    claps = clap(rng)
    for part in parts:
        a, b = max(0.0, part.start), min(seconds, part.end)
        if b - a < 0.05:
            continue
        i, j = int(a * RATE), min(n, int(b * RATE))
        open_[i:j] = np.linspace(part.bright[0], part.bright[1], j - i, dtype=np.float32)
        bars = int(np.ceil((b - a) / BAR - 1e-6))
        for bar in range(bars):
            at = a + bar * BAR
            chord = [midi(x) for x in CHORDS[part.chords[bar % len(part.chords)]]]
            long = min(BAR, b - at)
            if part.pad:
                for note in chord:
                    lay(pad, at, supersaw(note, long, 0.32, 0.7, rng), 0.20 * part.pad)
                lay(pad, at, supersaw(chord[2] + 12, long, 0.6, 0.9, rng), 0.07 * part.pad)
            if part.arp:
                tones = (chord[2], chord[3], chord[1] + 12, chord[2] + 12, chord[3] + 12)
                for k in range(4 * part.step):
                    when = at + k * BEAT / part.step
                    if when >= b - 0.02:
                        break
                    note = tones[ARP_STEPS[(k * (4 // part.step)) % 16]] + 12
                    accent = 1.0 if k % part.step == 0 else 0.72
                    lay(arp, when, pluck(note, rng), 0.17 * part.arp * accent, 0.45 if k % 2 else -0.45)
            if part.bass:
                root = chord[0]
                while root > 45:
                    root -= 12
                while root < 33:
                    root += 12
                for k in range(16):
                    when = at + k * BEAT / 4
                    if when >= b - 0.02 or k % 4 == 0:
                        continue
                    lay(bass, when, bass_note(root + (12 if k % 4 == 2 else 0), BEAT / 4 * 0.75), 0.24 * part.bass)
            for k in range(8):
                when = at + k * BEAT / 2
                if when >= b - 0.02:
                    break
                if part.hats:
                    if k % 2:
                        lay(drums, when, hats[1], 0.055 * part.hats, 0.25)
                    else:
                        lay(drums, when + BEAT / 4, hats[0], 0.030 * part.hats, -0.3)
                if part.clap and k in (2, 6):
                    lay(drums, when, claps, 0.085 * part.clap)
        for at in kicks_of(part):
            lay(drums, at, thump, 0.52 * part.kick)
            all_kicks.append(at)
        if part.tune and (part.lead or part.keys):
            at, k = a + part.tune_from, 0
            while at < b - 0.2:
                name, beats = part.tune[k % len(part.tune)]
                long = min(beats * BEAT, b - at)
                if part.lead:
                    lay(lead, at, supersaw(midi(name), long * 0.95, 0.015, 0.22, rng, voices=5), 0.17 * part.lead)
                if part.keys:
                    lay(keys, at, keys_note(midi(name), long), 0.20 * part.keys)
                    if k % 4 == 0:
                        lay(keys, at, keys_note(midi(name) - 12, long), 0.08 * part.keys)
                at += beats * BEAT
                k += 1
    for kind, at, value in hits:
        if kind == "riser":
            lay(fx, at, riser(value, rng), 0.20)
        elif kind == "swell":
            lay(fx, at - value, swell(value, rng), 0.11)
        elif kind == "crash":
            lay(fx, at, crash(rng), 0.09 * value)
        elif kind == "impact":
            lay(fx, at, impact(rng), 0.62 * value)

    pad = opened(pad, open_, 450, 1700, 7500)
    arp = opened(arp, open_, 800, 2600, 9000)
    lead = opened(lead, np.clip(open_ + 0.25, 0, 1), 1400, 3600, 9000)
    bass = filtered(bass, "lowpass", 420)
    pad *= pump(n, all_kicks, 0.50)
    bass *= pump(n, all_kicks, 0.65)
    arp *= pump(n, all_kicks, 0.30)
    wet = echoes(arp, 0.75 * BEAT, 0.46) + echoes(lead, 0.75 * BEAT, 0.34) + echoes(keys, BEAT, 0.26)
    space = hall(0.45 * pad + 0.55 * arp + 0.60 * lead + 0.60 * keys + 0.80 * fx + 0.45 * wet)
    mix = filtered(pad, "highpass", 110) + bass + drums + arp + lead + keys + fx + wet * 0.75 + space * 0.55
    if hushes:
        quiet = np.ones(n, np.float32)
        for a, b in hushes:
            i, j = max(0, int(a * RATE)), min(n, int(b * RATE))
            if j <= i:
                continue
            down, up = min(j - i, int(0.06 * RATE)), min(n - j, int(0.5 * RATE))
            quiet[i:i + down] = np.minimum(quiet[i:i + down], np.linspace(1, 0, down))
            quiet[i + down:j] = 0
            quiet[j:j + up] = np.minimum(quiet[j:j + up], np.linspace(0, 1, up))
        # what strikes inside a hush (an impact) still sounds
        mix = mix * quiet[:, None] + (fx + hall(fx) * 0.55) * (1 - quiet[:, None])
    return (np.tanh(mix * 0.9) / 0.9).astype(np.float32)
