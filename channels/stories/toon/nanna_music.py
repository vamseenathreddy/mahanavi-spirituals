"""The score of the Nanna film: an original tune in the five notes of Shivaranjani (the raga of longing), turned
to Mohanam's brighter third for the childhood nights, played on sampled violin, cello, flute, strings, harp and
piano by FluidSynth with the free FluidR3 GM sound font (MIT licence).

Times are in seconds. score() returns stereo samples at 48 kHz.
"""

from __future__ import annotations

import struct
import subprocess
import tempfile
import wave
from pathlib import Path

import numpy as np

RATE = 48_000
FONT = Path("/usr/share/sounds/sf2/FluidR3_GM.sf2")
TICKS = 480  # per beat; the file runs at 60 beats a minute, so one beat is one second

PIANO, BOX, VIOLIN, CELLO, STRINGS, HARP, FLUTE, SHANAI, DRUMS = 0, 1, 2, 3, 4, 5, 6, 7, 9
PROGRAM = {PIANO: 0, BOX: 10, VIOLIN: 40, CELLO: 42, STRINGS: 49, HARP: 46, FLUTE: 73, SHANAI: 111}
VOLUME = {PIANO: 92, BOX: 84, VIOLIN: 100, CELLO: 96, STRINGS: 82, HARP: 90, FLUTE: 88, SHANAI: 74, DRUMS: 84}
PAN = {PIANO: 52, BOX: 80, VIOLIN: 44, CELLO: 84, STRINGS: 64, HARP: 36, FLUTE: 78, SHANAI: 60, DRUMS: 64}
BEND = 4  # semitones of pitch-wheel travel, for slides between notes

NAMES = {"C": 0, "C#": 1, "D": 2, "Eb": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "Bb": 10, "B": 11}


def key(name: str) -> int:
    """'A4' -> 69"""
    return NAMES[name[:-1]] + 12 * (int(name[-1]) + 1)


# the tunes: (note, beats). All written for this film.
LONGING = (("A4", 2), ("B4", 1), ("A4", 1), ("F4", 2), ("E4", 1), ("D4", 1), ("E4", 1.5), ("F4", 0.5), ("E4", 2), ("D4", 4))
RISING = (("D5", 2), ("B4", 1), ("A4", 1), ("B4", 1), ("D5", 1), ("E5", 2), ("F5", 2), ("E5", 1), ("D5", 1), ("A4", 4))
HEART = (("A5", 2), ("F5", 1), ("E5", 1), ("D5", 1.5), ("E5", 0.5), ("F5", 2), ("E5", 1), ("D5", 1), ("B4", 2), ("D5", 4))
CHILDHOOD = (("F#5", 1), ("A5", 1), ("B5", 1), ("A5", 1), ("F#5", 1), ("E5", 1), ("D5", 2))
HOME = (("A4", 1), ("B4", 1), ("D5", 2), ("E5", 1), ("F#5", 1), ("E5", 2), ("B4", 1), ("A4", 1), ("D5", 4))
PIPE = (("E5", 1), ("G5", 1), ("A5", 2), ("G5", 1), ("A5", 1), ("C6", 2), ("A5", 1), ("G5", 1), ("E5", 2))

CHORDS = {
    "Dm": ("D3", "A3", "D4", "F4"), "Bb": ("Bb2", "F3", "D4", "F4"), "F": ("F3", "C4", "F4", "A4"), "C": ("C3", "G3", "E4", "G4"),
    "Am": ("A2", "E3", "C4", "E4"), "Gm": ("G2", "D3", "Bb3", "D4"), "D": ("D3", "A3", "D4", "F#4"), "Bm": ("B2", "F#3", "D4", "F#4"),
    "G": ("G2", "D3", "B3", "D4"), "A": ("A2", "E3", "C#4", "E4"),
}


class Band:
    """collects what every instrument plays, then writes one MIDI file"""

    def __init__(self):
        self.events: list[tuple[float, int, bytes]] = []  # (seconds, order, message)
        for ch, program in PROGRAM.items():
            self.send(0.0, bytes([0xC0 | ch, program]), order=0)
        for ch, level in VOLUME.items():
            self.control(0.0, ch, 7, level)
            self.control(0.0, ch, 10, PAN[ch])
            self.control(0.0, ch, 91, 76)  # how much goes to the reverb
        for ch in PROGRAM:
            for number, value in ((101, 0), (100, 0), (6, BEND), (38, 0)):  # wheel range
                self.control(0.0, ch, number, value)

    def send(self, t: float, message: bytes, order: int = 2) -> None:
        self.events.append((max(0.0, t), order, message))

    def control(self, t: float, ch: int, number: int, value: float) -> None:
        self.send(t, bytes([0xB0 | ch, number, int(max(0, min(127, value)))]), order=1)

    def bend(self, t: float, ch: int, semitones: float) -> None:
        value = int(max(0, min(16383, 8192 + semitones / BEND * 8191)))
        self.send(t, bytes([0xE0 | ch, value & 0x7F, value >> 7]), order=1)

    def note(self, ch: int, t: float, seconds: float, pitch: int, vel: float) -> None:
        self.send(t, bytes([0x90 | ch, pitch, int(max(1, min(127, vel)))]), order=3)
        self.send(t + max(0.05, seconds), bytes([0x80 | ch, pitch, 0]), order=1)

    def swell(self, ch: int, a: float, b: float, points) -> None:
        """expression through (fraction, value) points between a and b"""
        xs, ys = zip(*points, strict=True)
        for t in np.arange(a, b, 0.05):
            self.control(float(t), ch, 11, float(np.interp((t - a) / max(0.05, b - a), xs, ys)))

    def line(self, ch: int, a: float, b: float, tune, *, vel: float = 84, beat: float | None = None,
             loud: tuple = ((0, 84), (0.55, 112), (1, 82)), slide: bool = True, octave: int = 0, vibrato: int = 46) -> None:
        """a melody from a to b: the last note that fits is held to the end; bowed notes slide into each other"""
        total = sum(beats for _, beats in tune)
        step = beat or min(0.92, max(0.5, (b - a) / total))
        t, previous, i = a, None, 0
        while t < b - 0.18:
            name, beats = tune[i % len(tune)]
            pitch = key(name) + 12 * octave
            seconds = beats * step
            if t + seconds > b - 0.45:
                seconds = b - t
            if ch in (VIOLIN, CELLO, FLUTE, SHANAI):
                if slide and previous is not None and 0 < abs(previous - pitch) <= BEND:
                    for k in range(7):  # glide into the note
                        self.bend(t + 0.016 * k, ch, (previous - pitch) * (1 - k / 6))
                else:
                    self.bend(t, ch, 0.0)
                self.control(t, ch, 1, 8)
                if seconds > 0.55:  # vibrato once the note is held
                    self.control(t + 0.28, ch, 1, vibrato * 0.6)
                    self.control(t + 0.50, ch, 1, vibrato)
                self.note(ch, t, seconds * 1.03, pitch, vel)
            else:
                self.note(ch, t, seconds * 1.4, pitch, vel)
            previous, t, i = pitch, t + seconds, i + 1
        if ch in (VIOLIN, CELLO, FLUTE):
            self.swell(ch, a, b, loud)

    def pad(self, a: float, b: float, chords, *, vel: float = 62, loud: tuple = ((0, 50), (0.35, 92), (0.85, 92), (1, 60)),
            each: float | None = None) -> None:
        """held string chords sharing the time between a and b"""
        n = len(chords)
        span = each or (b - a) / n
        t, i = a, 0
        while t < b - 0.3:
            until = b if t + span > b - 0.8 else t + span
            for name in CHORDS[chords[i % n]][1:]:
                self.note(STRINGS, t, until - t + 0.25, key(name), vel)
            self.note(STRINGS, t, until - t + 0.25, key(CHORDS[chords[i % n]][0]), vel - 6)
            t, i = until, i + 1
        self.swell(STRINGS, a, b, loud)

    def arpeggio(self, a: float, b: float, chords, *, step: float = 0.42, vel: float = 58, ch: int = PIANO, per: int = 8) -> None:
        """a broken chord under the voice: low, fifth, octave, third, again"""
        order = (0, 1, 2, 3, 2, 1, 2, 3)
        t, i = a, 0
        while t < b - 0.25:
            notes = CHORDS[chords[(i // per) % len(chords)]]
            self.note(ch, t, 1.6, key(notes[order[i % len(order)]]), vel + (10 if i % per == 0 else 0))
            t, i = t + step, i + 1

    def roll(self, t: float, chord: str, *, ch: int = HARP, vel: float = 70, gap: float = 0.07, octaves: int = 2) -> None:
        """a harp sweeping up a chord"""
        k = 0
        for up in range(octaves):
            for name in CHORDS[chord]:
                self.note(ch, t + gap * k, 2.8, key(name) + 12 * up, vel + k)
                k += 1

    def midi(self) -> bytes:
        track, last = bytearray(), 0
        for t, _, message in sorted(self.events, key=lambda e: (e[0], e[1])):
            tick = round(t * TICKS)
            delta, last = tick - last, tick
            stack = [delta & 0x7F]
            while delta > 0x7F:
                delta >>= 7
                stack.append(0x80 | (delta & 0x7F))
            track += bytes(reversed(stack)) + message
        track += b"\x00\xff\x2f\x00"
        tempo = b"\x00\xff\x51\x03" + (1_000_000).to_bytes(3, "big")  # one beat a second
        body = tempo + bytes(track)
        return b"MThd" + struct.pack(">IHHH", 6, 0, 1, TICKS) + b"MTrk" + struct.pack(">I", len(body)) + body

    def play(self, seconds: float) -> np.ndarray:
        """stereo float samples, exactly `seconds` long"""
        if not FONT.exists():
            raise SystemExit("the score needs FluidSynth and the fluid-soundfont-gm package")
        with tempfile.TemporaryDirectory(prefix="score_") as folder:
            mid, out = Path(folder) / "score.mid", Path(folder) / "score.wav"
            mid.write_bytes(self.midi())
            subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.55", "-r", str(RATE), "-C", "0", "-R", "1",
                            "-o", "synth.reverb.room-size=0.72", "-o", "synth.reverb.damp=0.25",
                            "-o", "synth.reverb.level=0.62", "-o", "synth.reverb.width=0.9",
                            "-F", str(out), str(FONT), str(mid)], check=True, stdout=subprocess.DEVNULL)
            with wave.open(str(out)) as w:
                data = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, w.getnchannels())
        audio = data.astype(np.float32) / 32768.0
        n = round(seconds * RATE)
        full = np.zeros((n, 2), np.float32)
        full[: min(n, len(audio))] = audio[:n, :2]
        return full


def score(at, end: float) -> np.ndarray:
    """at(name) gives (start, end) of a scene, at(name, word, part) the second a word is said in it and
    at(name, "$end") the second its words are over"""
    band = Band()
    hook, morning, pain, calls = at("hook"), at("morning"), at("pain"), at("calls")
    ask, lie, truth, lunch = at("ask"), at("lie"), at("truth"), at("lunch")
    function, health, rare, degree, turn, why = at("function"), at("health"), at("rare"), at("degree"), at("turn"), at("why")
    wedding, plea, brave, alone = at("wedding"), at("plea"), at("brave"), at("alone")
    call, answer, door, seen, feed, full = at("call"), at("answer"), at("door"), at("seen"), at("feed"), at("full")
    meal, bed, gone, final, phone, cry, want = (at("meal"), at("bed"), at("gone"), at("final"), at("phone"), at("cry"), at("want"))
    # her father, remembered
    band.pad(hook[0], hook[1] + 0.3, ("Dm",), vel=54, loud=((0, 30), (0.5, 78), (1, 70)))
    band.line(PIANO, hook[0] + 0.1, hook[1], (("A4", 1), ("D5", 1), ("F5", 1.5), ("E5", 0.5), ("D5", 2)), vel=62, beat=0.6)
    band.line(VIOLIN, hook[0] + 1.4, hook[1] + 0.2, (("A4", 4),), vel=58, loud=((0, 30), (0.6, 86), (1, 60)))
    # the working days: a restless piano, the cello sinking as his back gives way
    band.arpeggio(morning[0], pain[0], ("Dm", "Bb", "F", "C"), step=0.36, vel=52)
    band.pad(morning[0], pain[0], ("Dm", "Bb", "F", "C"), vel=40, loud=((0, 46), (0.5, 70), (1, 60)))
    band.arpeggio(pain[0], calls[0], ("Gm", "Am"), step=0.52, vel=46)
    band.line(CELLO, pain[0] + 0.2, calls[0], (("A3", 2), ("F3", 2), ("E3", 1.5), ("F3", 0.5), ("D3", 3)), vel=72)
    band.arpeggio(calls[0], ask[0], ("Dm", "Am"), step=0.55, vel=42)
    band.pad(calls[0], ask[0], ("Dm", "Am"), vel=38, loud=((0, 40), (1, 62)))
    # the little girl and the lie: her music box, then a warm flute as he smiles
    band.line(BOX, ask[0] + 0.1, lie[0], CHILDHOOD, vel=70, beat=0.38)
    band.pad(ask[0], truth[0], ("D", "Bm", "G"), vel=40, loud=((0, 40), (0.5, 70), (1, 56)))
    band.line(FLUTE, lie[0] + 0.5, truth[0], HOME, vel=62, loud=((0, 62), (0.5, 92), (1, 60)))
    # the truth behind it
    band.line(VIOLIN, truth[0] + 0.2, lunch[0], LONGING[:7], vel=74)
    band.pad(truth[0], lunch[0], ("Dm", "F", "Gm", "Am"), vel=50)
    # the lunch box: almost nothing, then the cello as she sees the rice, then her own tune turned sad
    rice, sweet = at("lunch", "అన్నం", 0.34), at("lunch", "కానీ", 0.62)
    band.arpeggio(lunch[0], rice - 0.2, ("Dm",), step=0.75, vel=40)
    band.line(CELLO, rice, sweet, (("D3", 3), ("F3", 1), ("E3", 3)), vel=82, loud=((0, 60), (0.35, 116), (1, 70)))
    band.pad(rice, sweet, ("Bb",), vel=52)
    band.line(BOX, sweet + 0.2, function[0], (("F5", 1), ("A5", 1), ("B5", 1), ("A5", 1), ("F5", 1), ("E5", 1), ("D5", 2)), vel=74, beat=0.46)
    band.pad(sweet, function[0], ("Dm", "Gm"), vel=46)
    # he carries it all: the piano moves again, the flute lifts
    band.arpeggio(function[0], rare[0], ("D", "Bm", "G", "A"), step=0.34, vel=54)
    band.line(FLUTE, function[0] + 0.3, health[0], HOME, vel=72)
    band.line(CELLO, health[0], rare[0], (("D3", 2), ("B2", 2), ("G2", 2), ("A2", 2)), vel=76, beat=0.8)
    band.pad(health[0], rare[0], ("Bm", "G", "A"), vel=48, loud=((0, 44), (1, 90)))
    # a man like no other: one violin, high and slow, over a hush
    band.pad(rare[0], degree[0], ("Gm", "A"), vel=52, loud=((0, 50), (0.6, 100), (1, 80)))
    band.line(VIOLIN, rare[0] + 0.1, degree[0], (("D5", 2), ("F5", 1), ("E5", 1), ("D5", 1), ("B4", 1), ("A4", 4)), vel=90,
              loud=((0, 80), (0.6, 118), (1, 90)))
    # the degree and the job: everything opens
    band.roll(degree[0] + 0.1, "D", vel=66)
    band.pad(degree[0], turn[0], ("D", "G", "Bm", "A"), vel=66, loud=((0, 70), (0.6, 112), (1, 90)))
    band.line(VIOLIN, degree[0] + 0.2, turn[0], HOME, vel=82)
    band.line(FLUTE, degree[0] + 0.2, turn[0], HOME, vel=54, octave=1)
    band.arpeggio(turn[0], wedding[0], ("G", "D", "A", "D"), step=0.45, vel=52)
    band.line(CELLO, turn[0] + 0.3, why[0], (("B3", 2), ("A3", 2), ("F#3", 2), ("E3", 2)), vel=74)
    band.line(FLUTE, why[0], wedding[0], (("D5", 1), ("E5", 1), ("F#5", 2), ("E5", 1), ("D5", 4)), vel=70)
    band.pad(turn[0], wedding[0], ("G", "D"), vel=46)
    # the wedding: pipe and drum while he blesses the couple
    send = at("wedding", "కానీ", 0.38) - 0.10
    band.line(SHANAI, wedding[0] + 0.05, send, PIPE, vel=74, beat=0.19, loud=((0, 100), (1, 100)), slide=True, vibrato=64)
    t, i = wedding[0] + 0.05, 0
    while t < send - 0.15:
        if i % 4 in (0, 3):
            band.note(DRUMS, t, 0.2, 41, 92)
            band.note(DRUMS, t, 0.2, 64, 70)
        else:
            band.note(DRUMS, t, 0.1, 60 if i % 2 else 63, 58)
        t, i = t + 0.19, i + 1
    # the send-off: the longing tune in full, rising as she clings to him
    band.roll(send, "Dm", vel=60, gap=0.10)
    band.pad(send, brave[0], ("Dm", "Bb", "Gm", "A", "Dm", "F"), vel=60, loud=((0, 56), (0.6, 104), (1, 92)))
    band.line(VIOLIN, send + 0.15, plea[0], LONGING[:6], vel=84)
    band.line(VIOLIN, plea[0], brave[0], RISING, vel=94, loud=((0, 92), (0.6, 120), (1, 100)))
    band.line(CELLO, plea[0], brave[0], (("D3", 4), ("Bb2", 4), ("G2", 4), ("A2", 4)), vel=78)
    band.line(CELLO, brave[0] + 0.1, alone[0], (("F3", 2), ("E3", 1), ("D3", 1), ("E3", 4)), vel=78)
    band.pad(brave[0], alone[0], ("Dm", "Am"), vel=48)
    # alone: one violin, a few piano notes, and at night the bear
    bear = at("alone", "బొమ్మని", 0.78)
    band.line(VIOLIN, alone[0] + 0.2, call[0], LONGING, vel=80, beat=(call[0] - alone[0] - 0.2) / 16, loud=((0, 70), (0.7, 112), (1, 60)))
    band.arpeggio(alone[0], bear, ("Dm", "Gm"), step=0.9, vel=40)
    band.pad(bear - 0.3, call[0], ("Bb", "A"), vel=50, loud=((0, 40), (0.6, 96), (1, 50)))
    # every night the call
    band.arpeggio(call[0], answer[0], ("F", "C", "Bb", "F"), step=0.46, vel=50)
    band.line(FLUTE, call[0] + 0.4, answer[0], (("A4", 1), ("D5", 1), ("E5", 2), ("F5", 1), ("E5", 1), ("D5", 3)), vel=60)
    # the lie at the table: a low drone, single notes, nothing else
    band.line(CELLO, answer[0], door[0], (("D2", 16),), vel=60, loud=((0, 50), (0.6, 84), (1, 66)), slide=False)
    for k, name in enumerate(("F4", "E4", "D4")):
        band.note(PIANO, answer[0] + 0.5 + 1.5 * k, 2.4, key(name), 46)
    # the doorway: tremble, then the tune bursts as we see the plate
    plate = at("door", "పళ్ళెంలో", 0.58)
    band.pad(door[0], plate, ("Gm", "A"), vel=46, loud=((0, 36), (1, 86)))
    band.line(VIOLIN, door[0] + 0.8, plate, (("A4", 2), ("B4", 1), ("D5", 1), ("E5", 4)), vel=66, loud=((0, 40), (1, 104)))
    band.roll(plate - 0.05, "Dm", vel=80, gap=0.06)
    band.line(VIOLIN, plate, seen[0], (("F5", 2), ("E5", 1), ("D5", 1), ("E5", 4)), vel=98, loud=((0, 104), (0.5, 120), (1, 96)))
    band.pad(plate, seen[0], ("Dm", "Bb"), vel=64, loud=((0, 84), (1, 100)))
    band.roll(seen[0] + 0.05, "Bb", vel=74)
    band.pad(seen[0], feed[0], ("Bb", "C"), vel=68, loud=((0, 70), (0.7, 118), (1, 100)))
    band.line(VIOLIN, seen[0] + 0.1, feed[0], (("D5", 1), ("E5", 1), ("F5", 2), ("A5", 4)), vel=92)
    # she feeds him: the heart of the film, violin and flute together
    today = at("feed", "ఈ రోజు", 0.55) - 0.2
    band.line(BOX, feed[0] + 0.1, today, CHILDHOOD, vel=78, beat=(today - feed[0] - 0.1) / 8)
    band.pad(feed[0], today, ("D", "G"), vel=50)
    band.roll(today, "Dm", vel=78)
    band.pad(today, full[0], ("Dm", "F", "Gm", "A"), vel=70, loud=((0, 80), (0.7, 118), (1, 106)))
    band.line(VIOLIN, today, full[0], HEART[:7], vel=96, loud=((0, 96), (0.6, 122), (1, 108)))
    band.line(FLUTE, today, full[0], HEART[:7], vel=62, octave=0)
    band.arpeggio(today, full[0], ("Dm", "F", "Gm", "A"), step=0.33, vel=56, ch=HARP)
    # he is full at last: the minor opens into the major
    band.roll(full[0] + 0.1, "D", vel=82, gap=0.09)
    band.pad(full[0], meal[0], ("G", "D"), vel=68, loud=((0, 106), (0.6, 116), (1, 76)))
    band.line(VIOLIN, full[0], meal[0], (("E5", 2), ("F#5", 2), ("D5", 6)), vel=92, loud=((0, 100), (0.5, 120), (1, 70)))
    band.line(CELLO, full[0], meal[0], (("G2", 4), ("D3", 6)), vel=80)
    # their last meal: the warmth drains away to a few piano notes
    final_meal = at("meal", "చివరి", 0.65)
    band.pad(meal[0], meal[1], ("Bb", "Dm"), vel=42, loud=((0, 68), (0.5, 56), (1, 50)))
    for i, name in enumerate(("F5", "E5", "D5")):
        band.note(PIANO, meal[0] + 0.5 + 1.2 * i, 2.4, key(name), 58)
    band.note(PIANO, final_meal - 0.05, 3.0, key("D3"), 68)
    band.line(CELLO, final_meal, meal[1], (("A3", 2), ("F3", 2), ("D3", 4)), vel=72, loud=((0, 60), (0.5, 96), (1, 68)))
    # the hospital: hushed, his promise under a soft flute
    band.arpeggio(bed[0] + 0.4, bed[1] - 0.8, ("Dm", "Bb", "F", "C"), step=0.74, vel=48)
    band.pad(bed[0], bed[1], ("Dm", "Bb", "F", "A"), vel=46, loud=((0, 56), (0.7, 86), (1, 40)))
    band.line(FLUTE, at("bed", "రేపే", 0.35), bed[1] - 0.4, (("A4", 1), ("B4", 1), ("D5", 2), ("E5", 1), ("D5", 4)), vel=60,
              loud=((0, 60), (0.6, 88), (1, 34)))
    # that tomorrow never came: one violin over a low note
    band.roll(gone[0] + 0.3, "Dm", vel=54, gap=0.14)
    band.pad(gone[0], gone[1], ("Gm", "Dm"), vel=46, loud=((0, 30), (0.6, 92), (1, 60)))
    band.line(VIOLIN, gone[0] + 0.6, gone[1], LONGING[:5], vel=86, loud=((0, 50), (0.6, 114), (1, 74)))
    band.line(CELLO, at("gone", "ఎప్పటికీ", 0.6), gone[1], (("D3", 4),), vel=70, loud=((0, 70), (0.4, 100), (1, 50)))
    # Nanna never does wrong: the major returns, gently
    last = at("final", "తప్పు", 0.62)
    band.pad(final[0], final[1], ("G", "D"), vel=52, each=max(1.0, last - final[0]))
    band.line(FLUTE, final[0] + 0.1, last, (("B4", 1), ("D5", 1), ("E5", 2)), vel=72)
    band.roll(last - 0.05, "D", vel=68, gap=0.10, octaves=3)
    band.line(VIOLIN, last, final[1], (("F#5", 4),), vel=78, loud=((0, 94), (1, 48)))
    # every night she still rings him: her music box, in the minor now
    asks = at("phone", "తిన్నావా", 0.72) - 0.2
    band.line(BOX, phone[0] + 0.3, at("phone", "నీ నంబర్", 0.25) + 1.1,
              (("F5", 1), ("A5", 1), ("B5", 1), ("A5", 1), ("F5", 1), ("E5", 1), ("D5", 2)), vel=70, beat=0.52)
    band.pad(phone[0], asks, ("Dm", "Gm", "Dm"), vel=40, loud=((0, 40), (0.5, 70), (1, 40)))
    band.arpeggio(asks, phone[1] - 0.4, ("Dm",), step=0.8, vel=40)
    band.line(CELLO, asks, phone[1], (("D3", 2), ("E3", 1), ("F3", 1), ("E3", 4)), vel=70)
    # no one left to tell: the longing tune in full, crying with her
    span = cry[1] - cry[0]
    band.pad(cry[0], cry[1], ("Dm", "Bb", "Gm", "A"), vel=62, loud=((0, 56), (0.6, 100), (1, 90)))
    band.line(VIOLIN, cry[0] + 0.1, cry[1], LONGING, vel=96, beat=(span - 0.1) / 16, loud=((0, 78), (0.6, 120), (1, 100)))
    band.line(CELLO, cry[0], cry[1], (("D3", 4), ("Bb2", 4), ("G2", 4), ("A2", 4)), vel=78, beat=span / 16)
    # "I want my Nanna": it rises as far as it goes, then the memory, then only his lamp
    once, after = at("want", "ఒక్కసారి", 0.35) - 0.3, at("want", "$end") + 0.3
    band.roll(want[0] + 0.05, "Dm", vel=72)
    band.pad(want[0], once, ("Dm", "Gm", "A"), vel=70, loud=((0, 86), (0.7, 116), (1, 96)))
    band.line(VIOLIN, want[0] + 0.1, once, RISING, vel=98, loud=((0, 96), (0.65, 124), (1, 100)))
    band.line(FLUTE, want[0] + 0.1, once, RISING, vel=52)
    band.roll(once, "Bb", vel=76)
    band.pad(once, after, ("Bb", "F", "Gm", "A"), vel=68, loud=((0, 80), (0.6, 110), (1, 84)))
    band.line(VIOLIN, once, after, HEART[:7], vel=92, loud=((0, 90), (0.55, 118), (1, 80)))
    band.arpeggio(once, after, ("Bb", "F", "Gm", "A"), step=0.36, vel=52, ch=HARP)
    band.line(BOX, after + 0.3, end - 1.6, CHILDHOOD, vel=72, beat=0.46)
    band.pad(after, end, ("G", "D"), vel=48, loud=((0, 82), (0.6, 74), (1, 34)))
    band.roll(end - 1.7, "D", vel=64, gap=0.14)
    return band.play(end)
