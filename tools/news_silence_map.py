import subprocess,re,json
o=subprocess.run("ffmpeg -hide_banner -i work/voice.wav -af silencedetect=noise=-36dB:d=0.16 -f null -".split(),capture_output=True,text=True).stderr
s=[float(x) for x in re.findall(r"silence_start: ([\d.]+)",o)]; e=[float(x) for x in re.findall(r"silence_end: ([\d.]+)",o)]
KEEP=.17; segs=[]; p=0
for a,b in zip(s,e):
    if b-a>KEEP+.03: segs.append((p,a+KEEP/2)); p=b-KEEP/2
segs.append((p,65.5))
def f(v):
    t=0
    for a,b in segs:
        if v<=a: return t
        if v<=b: return t+v-a
        t+=b-a
    return t
if __name__=="__main__": print(segs,f(65.5),f(9.9))
