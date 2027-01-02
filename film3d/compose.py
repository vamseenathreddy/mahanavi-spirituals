"""frames + captions + sound -> mp4"""
import json, math, subprocess, sys
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = "/tmp/nk/"; FR = sys.argv[1]; OUT = sys.argv[2]; ONLY = [int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else None
FPS, N = 24, 653; W = json.load(open(D + "words.json"))["1"]
def font(size, w=800):
    f = ImageFont.truetype(D + "repo/assets/fonts/NotoSansTelugu-Variable.ttf", size, layout_engine=ImageFont.Layout.RAQM)
    try: f.set_variation_by_axes([w, 100] if len(f.get_variation_axes()) > 1 and "eight" in str(f.get_variation_axes()[0]["name"]) else [100, w])
    except Exception as e: print(e)
    return f
CAP, HOOK, BIG = font(70), font(74, 900), font(150, 900)
GROUPS = [(0, 2), (2, 4), (4, 6), (6, 8), (8, 9), (9, 11), (11, 13), (13, 15), (15, 17), (17, 19), (19, 21), (21, 22), (22, 24), (24, 26), (26, 28), (28, 29), (29, 31), (31, 33)]
def put(img, xy, s, f, fill, anchor="lm", glow=10, stroke=7):
    l = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(l).text(xy, s, font=f, fill=(0, 0, 0, 210), anchor=anchor, stroke_width=stroke + 3, stroke_fill=(0, 0, 0, 210))
    img.alpha_composite(l.filter(ImageFilter.GaussianBlur(glow))); ImageDraw.Draw(img).text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=(10, 8, 20, 255))
yy, xx = np.mgrid[0:1920, 0:1080]; VIG = (1 - 0.34 * np.clip(np.hypot((xx - 540) / 760, (yy - 960) / 1250) - 0.45, 0, 1) ** 1.4)[..., None]
def frame(n):
    t = n / FPS; im = Image.open(f"{FR}/{n:04d}.jpg").convert("RGB").resize((1080, 1920), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 55, 2))
    im = Image.fromarray(np.clip(np.asarray(im, np.float32) * VIG, 0, 255).astype(np.uint8)).convert("RGBA")
    if t < 4.45:
        put(im, (500, 330), "సముద్రాన్ని చిలికితే", HOOK, (255, 255, 255, 255), "mm"); put(im, (500, 440), "ముందు ఏం వచ్చింది?", HOOK, (255, 212, 70, 255), "mm")
    live = None
    for a, b in GROUPS:
        if W[a][1] <= t + 0.06 and t < W[b - 1][2] + 0.40: live = (a, b)
    if live:
        ws = W[live[0]:live[1]]; sp = 26; wd = [CAP.getlength(w[0]) for w in ws]; x = 500 - (sum(wd) + sp * (len(ws) - 1)) / 2
        for i, (w, s, e) in enumerate(ws):
            now = s <= t + 0.06 and (i + 1 == len(ws) or t + 0.06 < ws[i + 1][1]); put(im, (x, 1440), w, CAP, (255, 212, 70, 255) if now else (255, 255, 255, 255)); x += wd[i] + sp
    if t >= 23.10:
        k = min(1, (t - 23.10) / 0.35); k = 1 - (1 - k) ** 3; l = Image.new("RGBA", im.size, (0, 0, 0, 0)); put(l, (540, 330), "నీలకంఠుడు", BIG, (120, 190, 255, 255), "mm", 22, 9); s = 0.86 + 0.14 * k
        l = l.resize((int(1080 * s), int(1920 * s))); q = Image.new("RGBA", im.size, (0, 0, 0, 0)); q.paste(l, (int(540 - 540 * s), int(330 - 330 * s))); q.putalpha(q.getchannel("A").point(lambda v: int(v * k))); im.alpha_composite(q)
    return im.convert("RGB")
def sound():
    R = 48000; T = N / FPS; n = int(T * R); t = np.arange(n) / R; rng = np.random.default_rng(1); v, r = sf.read(D + "v.wav", dtype="float32"); v = np.interp(np.arange(n) / R, np.arange(len(v)) / r, v, right=0)
    def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); F *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); y = np.fft.irfft(F, len(x)); return y / np.abs(y).max()
    env = lambda *p: np.interp(t, [a for a, _ in p], [b for _, b in p])
    sea = band(rng.normal(size=n), 60, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 2.3)) * env((0, .16), (4.4, .20), (9, .16), (11, .05), (11.4, 0)); wind = band(rng.normal(size=n), 200, 1400) * (0.6 + 0.4 * np.sin(t * 0.9)) * env((10.9, 0), (11.4, .05), (27, .05))
    dr = sum(np.sin(2 * np.pi * f * t + 0.6 * np.sin(t * (0.3 + i * .07))) * a for i, (f, a) in enumerate(((73.4, 1), (110, .6), (146.8, .5), (147.5, .4), (220.3, .22), (293.7, .12)))); dr = dr / 3 * env((0, .10), (4.5, .13), (11, .09), (15.6, .12), (17.5, .15), (21.5, .10), (23.1, .15), (26.5, .12), (27.2, .0))
    def hit(at, f0, f1, dec, amp): u = np.maximum(t - at, 0); ph = 2 * np.pi * (f1 * u + (f0 - f1) * (1 - np.exp(-u * 9)) / 9); return np.sin(ph) * np.exp(-u * dec) * (t >= at) * amp
    nz = band(rng.normal(size=n), 40, 2200); boom = hit(4.52, 110, 34, 1.8, .75) + nz * np.exp(-np.maximum(t - 4.52, 0) * 2.6) * (t >= 4.52) * .40; rise = band(rng.normal(size=n), 400, 5000) * np.clip((t - 3.2) / 1.3, 0, 1) ** 3 * (t < 4.52) * .22
    drum = sum(hit(a, 95, 52, 7, .32) for a in np.arange(0.0, 4.4, 1.15)) + sum(hit(a, 78, 44, 9, .42) + hit(a + .22, 70, 42, 10, .28) for a in (15.7, 16.35, 16.95)); stop = hit(17.62, 130, 38, 2.0, .8) + nz * np.exp(-np.maximum(t - 17.62, 0) * 6) * (t >= 17.62) * .18
    bell = lambda at, a: sum(np.sin(2 * np.pi * f * t) * np.exp(-np.maximum(t - at, 0) * d) * (t >= at) * g for f, d, g in ((587.3, 1.1, 1), (1177, 1.6, .5), (1762, 2.3, .33), (2420, 3.2, .2))) * a
    m = sea + wind + dr + boom + rise + drum + stop + bell(11.02, .10) + bell(18.85, .07) + bell(23.12, .14) + hit(23.12, 90, 40, 1.6, .5); lv = np.abs(v); k = int(.12 * R); e = np.sqrt(np.convolve(v ** 2, np.ones(k) / k, "same")); duck = 1 - 0.45 * np.clip(e / 0.08, 0, 1)
    x = v / np.abs(v).max() * 0.9 + m * duck * 0.62; sf.write(D + "mix.wav", np.stack([x, x], 1) / max(1, np.abs(x).max()) * .95, R)
if ONLY:
    for n in ONLY: frame(n).save(f"{D}c{n}.jpg", quality=90)
else:
    sound(); p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", D + "mix.wav", "-af", "loudnorm=I=-14:TP=-1.5", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{N / FPS:.3f}", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for n in range(N): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); print("ffmpeg", p.wait())
