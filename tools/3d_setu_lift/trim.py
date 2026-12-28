import subprocess,numpy as np,json,wave
R=48000
v=np.frombuffer(subprocess.run('ffmpeg -v error -i voice/bhavesh_raw.mp3 -ac 1 -ar 48000 -f s16le -'.split(),capture_output=True,check=True).stdout,np.int16).astype('f4')/32768
W=[w for w in json.load(open('voice/words.json')) if not(w['text'].startswith('[') or w['text'] in('energetic,','suspenseful','storyteller]'))]
h=480;e=np.sqrt(np.array([ (v[i:i+h]**2).mean() for i in range(0,len(v)-h,h)]));q=20*np.log10(e/np.percentile(e,95)+1e-9)<-34
cuts=[];i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]:j+=1
        d=(j-i)*.01;keep=.10 if i==0 else (.20 if d<.55 else .28)
        if d>keep+.04:cuts.append((i*.01+keep/2,j*.01-keep/2))
        i=j
    else:i+=1
seg=[];p=0;F=int(.006*R)
for a,b in cuts+[(len(v)/R,len(v)/R)]:
    s=v[int(p*R):int(a*R)].copy()
    if len(s)>2*F:s[:F]*=np.linspace(0,1,F);s[-F:]*=np.linspace(1,0,F)
    seg.append(s);p=b
o=np.concatenate(seg);m=lambda t:t-sum(max(0,min(t,b)-a) for a,b in cuts if t>a)
w=wave.open('voice/cut.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(o,-1,1)*32767).astype('i2').tobytes())
WW=[[x['text'],round(m(x['start']),3),round(m(x['end']),3)] for x in W];json.dump(WW,open('pub/words.json','w'),ensure_ascii=False)
print(len(v)/R,len(o)/R,len(cuts));print(' '.join(f'{i}:{a}@{s:.2f}' for i,(a,s,_) in enumerate(WW)))
