"""sound_v2.py — original sound design for Blacksail reels (numpy, no samples). W49, 30 Nov 2026.
All sounds are synthesised here: free to use commercially. Write with wav(path, buf)."""
import numpy as np, wave

SR = 48000

def buf(dur):
    return np.zeros(int(dur * SR) + 1, dtype=np.float32)

def add(b, s, t, g=1.0):
    i = int(t * SR); j = min(len(b), i + len(s))
    if i < len(b): b[i:j] += g * s[:j - i]

def env(n, a=0.005, d=0.2):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)

def kick(d=0.35):
    n = int(d * SR); t = np.arange(n) / SR
    f = 50 + 120 * np.exp(-t * 30)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.12)).astype(np.float32)

def hat(d=0.06):
    n = int(d * SR); s = np.random.default_rng(1).standard_normal(n)
    s = np.diff(np.concatenate([[0], s]))
    return (0.3 * s * env(n, 0.001, 0.015)).astype(np.float32)

def clap(d=0.2):
    n = int(d * SR); s = np.random.default_rng(2).standard_normal(n)
    return (0.5 * s * env(n, 0.001, 0.05)).astype(np.float32)

def tone(f, d, a=0.005, dec=0.3, harm=(1, .5, .25)):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(h * np.sin(2 * np.pi * f * (k + 1) * t) for k, h in enumerate(harm))
    return (s / sum(harm) * env(n, a, dec)).astype(np.float32)

def chime(f=1318.5, d=1.2):
    return tone(f, d, 0.002, 0.45, (1, .3, .15, .08))

def tick(d=0.03, f=3200):
    n = int(d * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) * env(n, 0.0005, 0.004)).astype(np.float32)

def whoosh(d=0.6, up=True):
    n = int(d * SR); r = np.random.default_rng(3).standard_normal(n)
    # crude band sweep via moving average of varying width
    out = np.zeros(n); w0, w1 = (40, 4) if up else (4, 40)
    for i in range(0, n, 256):
        w = int(w0 + (w1 - w0) * i / n)
        seg = r[i:i + 256 + w]
        out[i:i + 256] = np.convolve(seg, np.ones(w) / w, 'same')[:len(out[i:i + 256])]
    shape = np.sin(np.pi * np.arange(n) / n) ** 2
    return (0.6 * out * shape / (np.abs(out).max() + 1e-9)).astype(np.float32)

def pad(freqs, d, g=0.15):
    n = int(d * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t + 0.3 * np.sin(2 * np.pi * 0.2 * t)) for f in freqs)
    fade = np.minimum(1, np.minimum(t / 0.4, (d - t) / 0.4))
    return (g * s / len(freqs) * fade).astype(np.float32)

def bass(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    s = np.tanh(2 * np.sin(2 * np.pi * f * t)) * env(n, 0.005, d * 0.6)
    return (0.5 * s).astype(np.float32)

def wav(path, b):
    b = b / (np.abs(b).max() + 1e-9) * 0.89
    st = np.stack([b, b], 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
