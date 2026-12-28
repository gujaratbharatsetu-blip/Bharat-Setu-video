import cv2,numpy as np,json,subprocess
exec(open("trk.py").read().split('B=rd("b.mp4")')[0])
D=json.load(open("track.json"));D["a"]=sm(np.array(D["a"]),9).tolist();json.dump(D,open("track_s.json","w"))
def lut(g,l=1.): return np.clip(255*((np.arange(256)/255.)**g)*l,0,255).astype(np.uint8)
for n,L in(("a",lut(.72,1.12)),("b",lut(.86,1.1))):
    F=rd(n+".mp4");e=subprocess.Popen("ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 576x1280 -r 30 -i - -c:v libx264 -preset veryfast -crf 14 -g 15 -pix_fmt yuv420p".split()+[n+"b.mp4"],stdin=subprocess.PIPE)
    for i,f in enumerate(F):
        x,y,s=D[n][min(i,len(D[n])-1)][:3]
        if n=="b": c,a=(x-4*s,y+9*s),(112*s,50*s)
        else: c,a=(x+72,y+4),(122,44)
        m=np.zeros((1280,576),np.uint8);cv2.ellipse(m,(int(c[0]),int(c[1])),(int(a[0]),int(a[1])),0,0,360,255,-1);m=cv2.GaussianBlur(m,(0,0),6);x0,y0,x1,y1=[int(v) for v in(max(0,c[0]-a[0]-25),max(0,c[1]-a[1]-25),min(576,c[0]+a[0]+25),min(1280,c[1]+a[1]+25))]
        if x1>x0 and y1>y0:
            q=f[y0:y1,x0:x1];w=m[y0:y1,x0:x1,None]/255.;f=f.copy();f[y0:y1,x0:x1]=(cv2.GaussianBlur(q,(0,0),14)*w+q*(1-w)).astype(np.uint8)
        e.stdin.write(cv2.LUT(cv2.fastNlMeansDenoisingColored(f,None,3,3,3,7) if 0 else cv2.bilateralFilter(f,5,14,4),L).tobytes())
    e.stdin.close();e.wait()
