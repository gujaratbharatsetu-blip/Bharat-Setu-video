import subprocess,numpy as np,sys,json
sys.path.insert(0,'.')
from items import NEW,OLD,R
def fr(p,ss=0,t=None,fps=10):
    a=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vf',f'fps={fps},scale=64:36','-pix_fmt','rgb24','-f','rawvideo','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.uint8).reshape(-1,36,64,3).astype(np.float32)
intro=fr(R+'assets/brand/BharatSetu_RedIntro_16x9.mp4')
print('intro',len(intro)/10)
res={}
for x in NEW+OLD:
    k,p=x[0],x[1]
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    f=fr(p,0,30)
    n=len(intro)
    sc=[np.abs(f[i:i+n]-intro).mean() for i in range(0,max(1,len(f)-n))]
    i=int(np.argmin(sc))
    e=fr(p,max(0,D-9))
    last=e[-8]; d=np.abs(e-last).mean((1,2,3)); j=len(e)-8
    while j>0 and d[j-1]<14: j-=1
    white=(last.min(2)>225).mean()
    res[k]=dict(D=D,i0=i/10,i1=i/10+n/10,sc=float(sc[i]),end=round(D-9+j/10,2) if D>9 else D,white=float(white))
    print(k,{a:round(b,2) for a,b in res[k].items()})
json.dump(res,open('cuts.json','w'))
