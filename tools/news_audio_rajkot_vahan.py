#!/usr/bin/env python3
import json, subprocess, numpy as np
SR = 44100
K = "/home/claude/w/"; R = "/home/claude/w/repo/assets/brand/"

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


import sys; sys.path.insert(0,K); from tm import segs,f as F
def vcut(v0,v1):
    out=[]
    for a,b in segs:
        a2,b2=max(a,v0),min(b,v1)
        if b2>a2: out.append(fade(voice[int(a2*SR):int(b2*SR)].copy(),.006,.012))
    return np.concatenate(out)
b1=fade(load(K+"src/305407.mp4",215.3,226.42,"highpass=f=100,afftdn=nf=-28,loudnorm=I=-16:TP=-1.5"),.08,.12)
b2=fade(load(K+"src/305419.mp4",222.2,227.45,"highpass=f=100,afftdn=nf=-28,loudnorm=I=-16:TP=-1.5"),.08,.12)
p1,p2,p3=vcut(9.95,38.13),vcut(38.13,45.24),vcut(45.24,65.5); g=.05
B1=len(p1)/SR; E1=B1+len(b1)/SR+g; B2=E1+len(p2)/SR; E2=B2+len(b2)/SR+g; END=E2+len(p3)/SR+.08; DUR=END+5.3
json.dump(dict(B1=B1,E1=E1,B2=B2,E2=E2,END=END),open(K+"work/cues.json","w")); print(B1,E1,B2,E2,END,DUR,"A",F(9.9),"total",DUR+F(9.9)+4.3)
if len(sys.argv)>1: sys.exit()
DA=F(9.9); A=np.zeros((int(DA*SR),2),np.float32); place(A,vcut(0,9.88),0); A+=bed(DA)[:len(A)]
for t,k in json.load(open(K+"work/sfx_A_916.json")): place(A,sfx(k),t)
C=np.zeros((int(DUR*SR),2),np.float32)
for x,t in ((p1,0),(b1,B1),(p2,E1),(b2,B2),(p3,E2)): place(C,x,t)
place(C,load(R+"closing_voice.wav")*1.9,END); C+=bed(DUR)[:len(C)]
for t,k in json.load(open(K+"work/sfx_C_916.json")): place(C,sfx(k),t)
for n,x in (("A",A),("C",C)):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-",K+f"work/aud_{n}.wav"],input=np.clip(x,-.98,.98).tobytes())
