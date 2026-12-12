"""Synthesizes Whisked Away's original music loops and sound effects.

Run from the repo root:  python3 tools/make_audio.py   (needs numpy + ffmpeg)
Writes .ogg files into game/audio/ and game/audio/sfx/.
"""
import os, subprocess, tempfile, wave
import numpy as np

SR = 44100
ROOT = os.path.join(os.path.dirname(__file__), "..", "game", "audio")
SFX = os.path.join(ROOT, "sfx")
os.makedirs(SFX, exist_ok=True)
rng = np.random.default_rng(11)


def write(path, x, q=5):
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    peak = np.max(np.abs(x)) or 1.0
    x = x / peak * 0.89
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    with wave.open(tmp, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-c:a", "libvorbis", "-q:a", str(q), path], check=True)
    os.unlink(tmp)
    print("wrote", os.path.relpath(path, ROOT))


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def env(n, a=0.005, d=0.2, curve=4.0):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(a, 1e-4)) * np.exp(-curve * t / max(d, 1e-4))
    return e


def lowpass(x, cutoff):
    # one-pole low pass, applied twice
    a = np.exp(-2 * np.pi * cutoff / SR)
    for _ in range(2):
        y = np.empty_like(x)
        acc = 0.0
        for i in range(len(x)):
            acc = (1 - a) * x[i] + a * acc
            y[i] = acc
        x = y
    return x


def lp_fast(x, cutoff):
    # FFT brickwall-ish low pass (fast)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))


def hp_fast(x, cutoff):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (cutoff / np.maximum(f, 1)) ** 4)
    return np.fft.irfft(X, len(x))


def kick():
    t = t_(0.35)
    f = 50 + 90 * np.exp(-t * 30)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 9) * 1.0


def snare():
    t = t_(0.25)
    n = hp_fast(rng.standard_normal(len(t)), 1800) * np.exp(-t * 22)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30)
    return 0.45 * n + 0.35 * tone


def rim():
    t = t_(0.08)
    return (np.sin(2 * np.pi * 1700 * t) + 0.5 * np.sin(2 * np.pi * 820 * t)) * np.exp(-t * 70) * 0.5


def shaker(dec=40):
    t = t_(0.09)
    return hp_fast(rng.standard_normal(len(t)), 6000) * np.minimum(1, t / 0.01) * np.exp(-t * dec) * 0.35


def conga(f=220):
    t = t_(0.3)
    ff = f * (1 + 0.3 * np.exp(-t * 40))
    return np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.exp(-t * 12) * 0.5


def keys(freqs, dur, vel=0.5):
    t = t_(dur)
    out = np.zeros_like(t)
    for f in freqs:
        out += np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + 0.12 * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 6)
    trem = 1 + 0.15 * np.sin(2 * np.pi * 5 * t)
    e = np.minimum(1, t / 0.01) * np.exp(-t * 1.6)
    return out * e * trem * vel / len(freqs)


def bass(f, dur):
    t = t_(dur)
    x = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    e = np.minimum(1, t / 0.01) * np.exp(-t * 2.5)
    return x * e * 0.7


def place(buf, x, at):
    i = int(at * SR)
    j = min(len(buf), i + len(x))
    if i < len(buf):
        buf[i:j] += x[: j - i]


def midi(n):
    return 440 * 2 ** ((n - 69) / 12)


def groove(bpm=100, bars=8, muffled=False, swing=0.06):
    beat = 60 / bpm
    total = bars * 4 * beat
    L = np.zeros(int(total * SR)); R = np.zeros_like(L)
    # Fmaj7 - Em7 - Dm9 - Cmaj7 warm lofi afrobeat progression (two bars each)
    prog = [[65, 69, 72, 76], [64, 67, 71, 74], [62, 65, 69, 72, 76], [60, 64, 67, 71]]
    roots = [41, 40, 38, 36]
    for bar in range(bars):
        b0 = bar * 4 * beat
        ch = prog[(bar // 2) % 4]
        root = roots[(bar // 2) % 4]
        for s in range(16):  # 16th grid
            at = b0 + s * beat / 4 + (swing * beat / 4 if s % 2 else 0)
            # afrobeat kick: 1, 2&, 3, 4a
            if s in (0, 6, 8, 11):
                k = kick() * (1.0 if s in (0, 8) else 0.7)
                place(L, k, at); place(R, k, at)
            if s in (4, 12):
                sn = snare() * 0.8
                place(L, sn, at); place(R, sn, at)
            # 3-2 clave on the rim
            if s in (0, 3, 6, 10, 12):
                place(L, rim() * 0.6, at); place(R, rim() * 0.4, at)
            # shaker every 16th, accented off-beats
            sh = shaker(35 if s % 2 else 55) * (0.9 if s % 4 == 2 else 0.5)
            place(L, sh * 0.6, at); place(R, sh, at)
            # congas
            if s in (7, 14, 15):
                c = conga(260 if s != 15 else 200) * 0.6
                place(L, c, at); place(R, c * 0.7, at)
        # bass line
        for s, off, dur in ((0, 0, 0.75), (6, 7, 0.5), (8, 0, 0.5), (11, 12, 0.25), (14, 10, 0.4)):
            at = b0 + s * beat / 4
            bl = bass(midi(root + off), dur * beat * 2)
            place(L, bl, at); place(R, bl, at)
        # keys: stabs on 2& and 4
        for s in (2, 6, 14):
            at = b0 + s * beat / 4 + swing * beat / 4
            kx = keys([midi(n) for n in ch], beat * 1.5, 0.55)
            place(L, kx * 0.9, at); place(R, kx, at)
    # vinyl crackle + hiss
    hiss = lp_fast(rng.standard_normal(len(L)), 5000) * 0.008
    crackle = (rng.random(len(L)) > 0.9994) * rng.standard_normal(len(L)) * 0.25
    L += hiss + crackle; R += hiss + crackle
    if muffled:
        L = lp_fast(L, 380) * 1.0; R = lp_fast(R, 380)
    # gentle warm lowpass
    L = lp_fast(L, 9000); R = lp_fast(R, 9000)
    return np.stack([L, R], 1)


def city_night(dur=24.0):
    """Slow lofi pad for the taxi ride: warm chords, rain-like noise."""
    t = t_(dur)
    out = np.zeros((len(t), 2))
    prog = [[57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65], [52, 55, 59, 62]]
    seg = dur / 4
    for i, ch in enumerate(prog):
        st = int(i * seg * SR); n = int(seg * SR)
        tt = np.arange(n) / SR
        pad = np.zeros(n)
        for m in ch:
            f = midi(m)
            pad += np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) + 0.4 * np.sin(2 * np.pi * f * 1.003 * tt)
        e = np.minimum(1, tt / 1.2) * np.minimum(1, (seg - tt) / 1.2)
        pad = pad * e / len(ch) * 0.5
        out[st:st + n, 0] += pad; out[st:st + n, 1] += pad
        # gentle bass
        b = bass(midi(ch[0] - 12), seg) * 0.6
        out[st:st + len(b), 0] += b[:n]; out[st:st + len(b), 1] += b[:n]
    beat = 60 / 76
    for k in range(int(dur / beat)):
        at = k * beat
        if k % 2 == 0:
            place(out[:, 0], kick() * 0.5, at); place(out[:, 1], kick() * 0.5, at)
        else:
            s = snare() * 0.25
            place(out[:, 0], s, at); place(out[:, 1], s, at)
        place(out[:, 1], shaker() * 0.3, at + beat / 2)
    rain = lp_fast(rng.standard_normal(len(t)), 2500) * 0.05
    out[:, 0] += rain; out[:, 1] += np.roll(rain, 300)
    return out


def campus(dur=19.2):
    """Bright, warm daytime loop for campus and class: marimba + soft groove."""
    bpm = 100; beat = 60 / bpm
    L = np.zeros(int(dur * SR)); R = np.zeros_like(L)
    scale = [60, 62, 64, 67, 69, 72, 74, 76]
    pattern = [0, 2, 4, 5, 4, 2, 3, 1, 0, 2, 4, 6, 5, 4, 2, 3]
    for i in range(int(dur / (beat / 2))):
        at = i * beat / 2
        n = scale[pattern[i % 16]] + (0 if (i // 16) % 2 == 0 else -3 if pattern[i % 16] < 4 else 0)
        tt = t_(0.5)
        m = (np.sin(2 * np.pi * midi(n) * tt) + 0.2 * np.sin(2 * np.pi * 4 * midi(n) * tt) * np.exp(-tt * 30)) * np.exp(-tt * 7) * 0.35
        place(L, m * 0.8, at); place(R, m, at + 0.01)
        if i % 4 == 0:
            place(L, kick() * 0.6, at); place(R, kick() * 0.6, at)
        if i % 4 == 2:
            place(L, rim() * 0.4, at); place(R, rim() * 0.5, at)
        place(R, shaker() * 0.35, at)
    chords = [[48, 55, 64], [45, 52, 60], [41, 48, 57], [43, 50, 59]]
    seg = dur / 4
    for k, ch in enumerate(chords):
        kx = keys([midi(c) for c in ch], seg, 0.5)
        place(L, kx, k * seg); place(R, kx, k * seg)
    L = lp_fast(L, 8000); R = lp_fast(R, 8000)
    return np.stack([L, R], 1)


def tense(dur=16.0):
    """Exam / judging tension: low pulse + ticking."""
    t = t_(dur)
    beat = 60 / 120
    out = np.zeros(len(t))
    drone = (np.sin(2 * np.pi * midi(38) * t) + 0.5 * np.sin(2 * np.pi * midi(45) * t) + 0.3 * np.sin(2 * np.pi * midi(50) * t * 1.002)) * 0.25
    out += drone * (0.7 + 0.3 * np.sin(2 * np.pi * t / beat / 2))
    for k in range(int(dur / beat)):
        place(out, rim() * 0.5, k * beat)
        if k % 2 == 0:
            place(out, kick() * 0.6, k * beat)
    for k in range(int(dur / (beat / 2))):
        place(out, shaker(80) * 0.25, k * beat / 2)
    return lp_fast(out, 6000)


def sfx():
    # chop: woody thunk + blade tick
    t = t_(0.18)
    chop = np.sin(2 * np.pi * (180 + 300 * np.exp(-t * 60)) * t) * np.exp(-t * 35) + hp_fast(rng.standard_normal(len(t)), 3000) * np.exp(-t * 80) * 0.6
    write(os.path.join(SFX, "chop.ogg"), chop)
    t = t_(0.12)
    write(os.path.join(SFX, "pop.ogg"), np.sin(2 * np.pi * (400 + 900 * t / 0.12) * t) * np.exp(-t * 30))
    t = t_(0.2)
    write(os.path.join(SFX, "rustle.ogg"), hp_fast(rng.standard_normal(len(t)), 2500) * np.sin(np.pi * t / 0.2) * 0.5)
    t = t_(0.3)
    write(os.path.join(SFX, "miss.ogg"), np.sign(np.sin(2 * np.pi * (220 - 120 * t / 0.3) * t)) * np.exp(-t * 8) * 0.3)
    t = t_(0.9)
    ding = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((1318, 4), (1975, 6), (2637, 9)))
    write(os.path.join(SFX, "ding.ogg"), ding)
    out = np.zeros(int(1.6 * SR))
    for i, n in enumerate((72, 76, 79, 84)):
        place(out, keys([midi(n), midi(n + 12)], 1.2, 1.0), i * 0.11)
    place(out, keys([midi(72), midi(76), midi(79), midi(84)], 1.4, 1.0), 0.5)
    write(os.path.join(SFX, "fanfare.ogg"), out)
    write(os.path.join(SFX, "shaker_hit.ogg"), shaker(30) + 0.5 * np.pad(rim(), (0, len(shaker(30)) - len(rim()))))
    # sizzle loop (2s, seamless by crossfade)
    n = int(2.4 * SR)
    noise = hp_fast(rng.standard_normal(n), 2500)
    pops = (rng.random(n) > 0.9985) * rng.standard_normal(n) * 3
    s = lp_fast(noise * (0.6 + 0.4 * rng.random(n)) + pops, 9000)
    fade = int(0.4 * SR)
    loop = s[:n - fade].copy()
    loop[:fade] = loop[:fade] * np.linspace(0, 1, fade) + s[n - fade:] * np.linspace(1, 0, fade)
    write(os.path.join(SFX, "sizzle_loop.ogg"), loop * 0.5)
    # thwack (flying ladle)
    t = t_(0.4)
    th = np.sin(2 * np.pi * (900 * np.exp(-t * 20) + 300) * t) * np.exp(-t * 14) + hp_fast(rng.standard_normal(len(t)), 1500) * np.exp(-t * 50)
    write(os.path.join(SFX, "thwack.ogg"), th)
    # car horn and engine rumble
    t = t_(0.9)
    horn = (np.sign(np.sin(2 * np.pi * 415 * t)) + np.sign(np.sin(2 * np.pi * 523 * t))) * np.minimum(1, t / 0.02) * np.minimum(1, (0.9 - t) / 0.05)
    write(os.path.join(SFX, "horn.ogg"), lp_fast(horn, 2500) * 0.5)
    t = t_(3.0)
    f = 45 + 25 * np.minimum(1, t / 1.0) - 15 * np.maximum(0, t - 2) 
    rumble = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (0.5 + 0.5 * np.sin(2 * np.pi * 9 * t))
    rumble = lp_fast(rumble, 300) * np.minimum(1, t / 0.4) * np.minimum(1, (3 - t) / 0.6)
    write(os.path.join(SFX, "engine.ogg"), rumble)
    # knock knock
    out = np.zeros(int(0.9 * SR))
    tt = t_(0.15)
    k = np.sin(2 * np.pi * 120 * tt) * np.exp(-tt * 40) + lp_fast(rng.standard_normal(len(tt)), 800) * np.exp(-tt * 50)
    for at in (0.0, 0.22, 0.44):
        place(out, k, at)
    write(os.path.join(SFX, "knock.ogg"), out)
    # phone buzz/ring
    out = np.zeros(int(2.2 * SR))
    tt = t_(0.8)
    ring = (np.sin(2 * np.pi * 880 * tt) + np.sin(2 * np.pi * 1320 * tt)) * (np.sin(2 * np.pi * 20 * tt) > 0) * 0.4
    place(out, ring, 0.0); place(out, ring, 1.2)
    write(os.path.join(SFX, "phone.ogg"), out)
    # school bell
    t = t_(1.8)
    bell = sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, d in ((880, 1.5), (1760 * 1.01, 2.5), (2640, 4))) * (1 + 0.5 * np.sin(2 * np.pi * 14 * t))
    write(os.path.join(SFX, "bell.ogg"), bell)
    # bad-news sting
    out = np.zeros(int(2.0 * SR))
    for i, n in enumerate((67, 63, 60)):
        place(out, keys([midi(n), midi(n - 12)], 1.2, 1.0), i * 0.35)
    write(os.path.join(SFX, "sting_bad.ogg"), out)
    # camera shutter for the photo album
    t = t_(0.12)
    write(os.path.join(SFX, "shutter.ogg"), hp_fast(rng.standard_normal(len(t)), 3000) * (np.exp(-t * 60) + 0.6 * np.exp(-np.maximum(0, t - 0.05) * 80) * (t > 0.05)))


write(os.path.join(ROOT, "seasoning_groove.ogg"), groove())
write(os.path.join(ROOT, "hallway_muffled.ogg"), groove(muffled=True))
write(os.path.join(ROOT, "city_night.ogg"), city_night())
write(os.path.join(ROOT, "campus_day.ogg"), campus())
write(os.path.join(ROOT, "exam_tension.ogg"), tense())
sfx()
