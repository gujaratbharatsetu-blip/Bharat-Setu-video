import subprocess,numpy as np,json,re
def fr(p,t0=0,t=30,fps=10):
    o=subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-t',str(t),'-i',p,'-vf',f'fps={fps},scale=64:36','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(o,np.uint8).reshape(-1,36,64,3).astype(np.float32)
R=fr('/home/claude/repo/assets/brand/BharatSetu_RedIntro_16x9.mp4');n=len(R);out={}
for k in 'water zoo chhata vahan dungar ig cub cub2'.split():
    p=f'src/{k}.mp4';D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p]))
    v=fr(p);s=[np.abs(v[i:i+n]-R).mean() for i in range(len(v)-n)];i=int(np.argmin(s))
    e=fr(p,D-9,9);last=e[-3];d=np.abs(e-last).mean((1,2,3));j=len(d)-1
    while j>0 and d[j-1]<12:j-=1
    sil=subprocess.run(['ffmpeg','-hide_banner','-i',p,'-af','silencedetect=noise=-30dB:d=0.18','-f','null','-'],capture_output=True,text=True).stderr
    a=[(float(x),float(y)) for x,y in zip(re.findall(r'silence_start: ([\d.]+)',sil),re.findall(r'silence_end: ([\d.]+)',sil))]
    out[k]=dict(D=D,i0=i/10,i1=(i+n)/10,m=float(s[i]),end=D-9+j/10,sil=a)
    print(k,out[k]['i0'],out[k]['i1'],round(s[i],1),round(out[k]['end'],2),[x for x in a if x[0]<16 or x[0]>D-14])
json.dump(out,open('cut.json','w'))
