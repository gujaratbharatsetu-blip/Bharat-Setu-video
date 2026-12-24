import json,subprocess,re,numpy as np
from jb import *
v=load("voice0.wav");o=subprocess.run(["ffmpeg","-hide_banner","-i","voice0.wav","-af","silencedetect=noise=-36dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
S=list(zip(map(float,re.findall(r"silence_start: ([\d.]+)",o)),map(float,re.findall(r"silence_end: ([\d.]+)",o))))
G=.26;out=[];p=0;n=0
for a,b in S:
    if b-a<=G+.03: continue
    a1=a+.16;b1=b-(G-.16);seg=v[int(p*SR):int(a1*SR)].copy();k=300
    seg[-k:]*=np.linspace(1,0,k)[:,None]
    if out: seg[:k]*=np.linspace(0,1,k)[:,None]
    out.append(seg);p=b1
seg=v[int(p*SR):].copy();out.append(seg);o=np.concatenate(out);print('tight',len(o)/SR)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","voice.wav"],input=o.astype(np.float32).tobytes())
