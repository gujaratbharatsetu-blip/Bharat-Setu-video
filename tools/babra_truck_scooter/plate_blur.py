import cv2,numpy as np,subprocess
c=cv2.VideoCapture("raw/trk0.mp4");fps=c.get(5);F=[]
while 1:
    ok,f=c.read()
    if not ok:break
    F.append(f)
B=[];last=None
for f in F:
    h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);m=cv2.inRange(h,(18,120,110),(36,255,255));m[:300]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)));n,l,s,_=cv2.connectedComponentsWithStats(m)
    best=None
    for x,y,w,hh,a in s[1:]:
        if 22<w<70 and 18<hh<60 and .8<w/hh<2.2 and a>.6*w*hh:
            sc=a-(0 if last is None else 25*(abs(x-last[0])+abs(y-last[1])))
            if best is None or sc>best[0]: best=(sc,(x,y,w,hh))
    b=best[1] if best else None
    if b: last=b
    B.append(b)
print(len(F),fps,"miss",[i for i,b in enumerate(B) if b is None])
idx=[i for i,b in enumerate(B) if b];A=np.array([np.interp(range(len(F)),idx,[B[i][k] for i in idx]) for k in range(4)]).T
p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 848x478 -r {fps} -i - -i raw/trk0.mp4 -map 0:v -map 1:a -c:v libx264 -crf 14 -pix_fmt yuv420p -c:a copy raw/trk.mp4".split(),stdin=subprocess.PIPE);S=[]
for i,f in enumerate(F):
    x,y,w,h=A[i];x0,y0,x1,y1=int(max(0,x-6)),int(max(0,y-6)),int(min(848,x+w+6)),int(min(478,y+h+6));r=f[y0:y1,x0:x1]
    if r.size: f[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(cv2.resize(r,(4,3),interpolation=cv2.INTER_AREA),(r.shape[1],r.shape[0])),(5,5),0)
    p.stdin.write(f.tobytes())
    if i%24==0:S.append(cv2.resize(f,(600,338)))
p.stdin.close();p.wait();
while len(S)%4:S.append(S[0]*0)
cv2.imwrite("pl.jpg",np.vstack([np.hstack(S[i:i+4]) for i in range(0,len(S),4)]))
