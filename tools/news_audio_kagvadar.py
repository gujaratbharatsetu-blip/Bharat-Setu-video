#!/usr/bin/env python3
import json, subprocess, numpy as np
SR = 44100
K = "/home/claude/kagvadar/"; R = "/home/claude/bharat-setu-video/assets/brand/"

def load(p, ss=None, to=None, af=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(ss)] if ss is not None else []) + (["-to", str(to)] if to is not None else []) + ["-i", p]
    if af: cmd += ["-af", af]
    cmd += ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).reshape(-1, 2).copy()

def fade(a, fi=0.03, fo=0.05):
    n = len(a); i = int(fi * SR); o = int(fo * SR)
    a[:i] *= np.linspace(0, 1, i)[:, None]; a[n - o:] *= np.linspace(1, 0, o)[:, None]; return a

def place(buf, a, t):
    s = int(t * SR); e = min(len(buf), s + len(a)); buf[s:e] += a[:e - s]

rng = np.random.default_rng(7)
def sfx(kind):
    if kind == "whoosh":
        n = int(0.5 * SR); x = rng.standard_normal(n)
        out = np.zeros(n); y = 0.0; cut = np.linspace(0.02, 0.35, n) ** 1.0
        cut = np.concatenate([cut[: n // 2], cut[: n - n // 2][::-1]])
        for i in range(n): y += cut[i] * (x[i] - y); out[i] = y
        env = np.sin(np.linspace(0, np.pi, n)) ** 2; s = out * env; s /= np.abs(s).max(); s *= 0.22
    elif kind == "ding":
        t = np.arange(int(0.7 * SR)) / SR; s = (np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 2640 * t)) * np.exp(-t * 7) * 0.16
    elif kind == "pop":
        t = np.arange(int(0.12 * SR)) / SR; f = 700 - 4000 * t; s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 35) * 0.22
    else:  # stamp
        t = np.arange(int(0.4 * SR)) / SR; s = np.sin(2 * np.pi * 65 * t) * np.exp(-t * 14) * 0.5
        s[: int(0.04 * SR)] += rng.standard_normal(int(0.04 * SR)) * 0.25 * np.linspace(1, 0, int(0.04 * SR))
    return np.stack([s, s], 1).astype(np.float32)

def bed(dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for f, a in [(55, 0.5), (110, 0.35), (130.81, 0.2), (164.81, 0.2), (220, 0.08)]:
        s += a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6))
    s *= 0.75 + 0.25 * np.sin(2 * np.pi * t / 6.0)
    beat = 60 / 96; ph = (t % beat); s += 0.6 * np.sin(2 * np.pi * 50 * ph) * np.exp(-ph * 18)  # soft low pulse
    s /= np.abs(s).max(); s *= 0.07
    fi = int(1.0 * SR); s[:fi] *= np.linspace(0, 1, fi)
    return np.stack([s, s], 1).astype(np.float32)

voice = load(K + "work/voice.wav")
BITE_AF = "loudnorm=I=-16:TP=-1.5,volume=-6.5dB"

# Part A
A = np.zeros((int(10.55 * SR), 2), np.float32)
place(A, fade(voice[: int(10.55 * SR)].copy(), 0.005, 0.15), 0)
A += bed(10.55)[: len(A)]
for t, k in json.load(open(K + "work/sfx_A.json")): place(A, sfx(k), t)

# Part C
END = 92.80; DUR = END + 5.3
C = np.zeros((int(DUR * SR), 2), np.float32)
seg = lambda a, b: fade(voice[int(a * SR):int(b * SR)].copy())
place(C, seg(11.0, 32.6), 0.0)
place(C, fade(load(K + "src/c2.mp4", 53.14, 70.42, BITE_AF)), 21.85)
place(C, seg(32.95, 59.95), 39.38)
place(C, fade(load(K + "src/c3.mp4", 4.70, 19.22, BITE_AF)), 66.63)
place(C, seg(60.35, 71.70), 81.40)
place(C, load(R + "closing_voice.wav"), END)
b = bed(DUR); C += b[: len(C)]
for t, k in json.load(open(K + "work/sfx_C.json")): place(C, sfx(k), t)

for name, a in [("A", A), ("C", C)]:
    a = np.clip(a, -0.99, 0.99)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", str(SR), "-i", "-", K + f"work/aud_{name}.wav"], input=a.tobytes())
print("ok", len(A) / SR, len(C) / SR)
