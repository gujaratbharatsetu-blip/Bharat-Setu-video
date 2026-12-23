# shorten long pauses; writes voice2.wav and map.json (original time -> new time)
import json,subprocess,re,numpy as np
from jb import *
v=load("voice.wav");o=subprocess.run(["ffmpeg","-hide_banner","-i","voice.wav","-af","silencedetect=noise=-36dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
S=list(zip(map(float,re.findall(r"silence_start: ([\d.]+)",o)),map(float,re.findall(r"silence_end: ([\d.]+)",o))))
G=.25;pts=[(0,0)];out=[];p=0;n=0
for a,b in S:
    if b>73.3 or b-a<=G+.03 or (7<a<7.5) or (43<a<43.6): continue
    a1=a+.16;b1=b-(G-.16);seg=v[int(p*SR):int(a1*SR)].copy();k=300
    if out: x=np.linspace(0,1,k)[:,None];out[-1][-k:]=out[-1][-k:]*(1-x)+seg[:k]*x*0+0;seg[:k]*=x
    out.append(seg);n+=a1-p;pts.append((a1,n));p=b1;pts.append((b1,n))
seg=v[int(p*SR):].copy();out.append(seg);n+=len(seg)/SR;pts.append((len(v)/SR,n))
o=np.concatenate(out);json.dump(pts,open("map.json","w"))
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","voice2.wav"],input=o.astype(np.float32).tobytes());print(n)
