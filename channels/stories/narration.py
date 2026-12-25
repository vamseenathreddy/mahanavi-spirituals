"""Turns one narrated story clip into timed scenes: finds where each scene ends, and shortens dead air.

The voice reads the whole story in one go (one request on the free tier), with a long pause between scenes.
"""

from __future__ import annotations

import re
import wave

import numpy as np

HOP = 0.01  # seconds per loudness step


def read(path: str) -> tuple[np.ndarray, int]:
    with wave.open(path) as w:
        rate = w.getframerate()
        data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
    return data.astype(np.float32) / 32768.0, rate


def loudness(x: np.ndarray, rate: int) -> np.ndarray:
    """dBFS of each HOP"""
    n = int(rate * HOP)
    usable = x[: len(x) // n * n].reshape(-1, n)
    return 20 * np.log10(np.sqrt((usable**2).mean(axis=1)) + 1e-9)


def quiet_runs(x: np.ndarray, rate: int, below: float, at_least: float) -> list[tuple[float, float]]:
    mask = np.concatenate([[False], loudness(x, rate) < below, [False]])
    edges = np.flatnonzero(mask[1:] != mask[:-1])
    return [(a * HOP, b * HOP) for a, b in zip(edges[::2], edges[1::2], strict=True) if (b - a) * HOP >= at_least]


def words_only(say: str) -> str:
    """the spoken words, without sound tags such as <breath>"""
    return re.sub(r"<[^>]*>", "", say).strip()


def scene_spans(x: np.ndarray, rate: int, says: list[str]) -> list[tuple[float, float]]:
    """(start, end) of each scene's speech. The pauses chosen as scene ends are those that give every
    scene a speaking time close to its share of the words, longer pauses preferred."""
    total = len(x) / rate
    pauses: list[list[float]] = []
    for a, b in quiet_runs(x, rate, -38, 0.3):
        if pauses and a - pauses[-1][1] < 0.15:
            pauses[-1][1] = b
        else:
            pauses.append([a, b])
    first = pauses[0][1] if pauses and pauses[0][0] < 0.05 else 0.0
    inner = [p for p in pauses if p[0] > 1.5 and p[1] < total - 0.5]
    end = pauses[-1][0] if pauses and pauses[-1][1] > total - 0.05 else total
    weights = np.array([len(words_only(s)) for s in says], float)
    weights /= weights.sum()

    def speech(a: float, b: float) -> float:
        return (b - a) - sum(max(0.0, min(b, q) - max(a, p)) for p, q in pauses)

    spoken = speech(first, end)  # the same for every choice of scene ends

    def off(k: int, a: float, b: float) -> float:
        return 30 * (speech(a, b) / spoken - weights[k]) ** 2

    count, last = len(inner), len(says) - 1
    if count < last:
        raise ValueError(f"not enough pauses to find {len(says)} scenes")
    if not last:
        return [(first, end)]
    # best[j]: (cost, chosen pauses) when the scene just finished ends at pause j (kept scene by scene,
    # so a long story with many pauses is cut at once)
    best = [(off(0, first, a) - 0.15 * (b - a), [j]) for j, (a, b) in enumerate(inner)]
    for k in range(1, last):
        best = [min(((best[i][0] + off(k, inner[i][1], a) - 0.15 * (b - a), [*best[i][1], j])
                     for i in range(k - 1, j)), default=(float("inf"), []), key=lambda t: t[0])
                for j, (a, b) in enumerate(inner)]
    chosen = min(((cost + off(last, inner[j][1], end), path) for j, (cost, path) in enumerate(best) if path),
                 key=lambda t: t[0])[1]
    starts = [first] + [inner[i][1] for i in chosen]
    ends = [inner[i][0] for i in chosen] + [end]
    return list(zip(starts, ends, strict=True))


def shorten_silence(x: np.ndarray, rate: int, keep: float = 0.28) -> np.ndarray:
    """cuts the middle out of truly silent stretches; breaths and sighs are louder than this and stay"""
    out, last = [], 0
    for a, b in quiet_runs(x, rate, -50, keep + 0.02):
        cut_a, cut_b = int((a + keep / 2) * rate), int((b - keep / 2) * rate)
        out.append(x[last:cut_a])
        last = cut_b
    out.append(x[last:])
    return np.concatenate(out)


def assemble(x: np.ndarray, rate: int, spans: list[tuple[float, float]], gap: float = 0.4,
             lead: float = 0.25, tail: float = 1.6) -> tuple[np.ndarray, list[float]]:
    """the scenes back to back with even gaps; returns the clip and the second each scene starts"""
    pieces, starts, at = [np.zeros(int(lead * rate), np.float32)], [], lead
    fade = int(0.015 * rate)
    for i, (a, b) in enumerate(spans):
        piece = shorten_silence(x[max(0, int((a - 0.06) * rate)): int((b + 0.12) * rate)], rate).copy()
        piece[:fade] *= np.linspace(0, 1, fade)
        piece[-fade:] *= np.linspace(1, 0, fade)
        starts.append(at)
        silence = np.zeros(int((gap if i < len(spans) - 1 else tail) * rate), np.float32)
        pieces += [piece, silence]
        at += (len(piece) + len(silence)) / rate
    return np.concatenate(pieces), starts


def write(path: str, x: np.ndarray, rate: int) -> None:
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
