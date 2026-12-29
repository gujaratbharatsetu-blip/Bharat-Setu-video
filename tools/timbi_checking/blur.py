# Timbi checking: blur citizens' faces and number plates (template tracking from a reference frame)
# python3 blur.py  -> b_<name>.mp4 (30 fps, source size) + chk_<name>.jpg
import cv2,numpy as np,subprocess,sys
def read(p,t0,t1):
    w,h=map(int,subprocess.run(["ffprobe","-v","error","-select_streams","v","-show_entries","stream=width,height","-of","csv=p=0",p],capture_output=True,text=True).stdout.strip().split(",")[:2])
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(t1-t0),"-i",p,"-vf","fps=30","-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(-1,h,w,3).copy()
def track(G,k,box,R=36):
    """follow box (x0,y0,x1,y1) given at frame k through all frames, both directions"""
    n=len(G);out=[None]*n;out[k]=box
    for d in (1,-1):
        x0,y0,x1,y1=box;tp=G[k][y0:y1,x0:x1].astype(np.float32);i=k+d
        while 0<=i<n:
            H,W=G[i].shape;a,b=max(0,x0-R),max(0,y0-R);c,e=min(W,x1+R),min(H,y1+R);win=G[i][b:e,a:c].astype(np.float32)
            if win.shape[0]>tp.shape[0] and win.shape[1]>tp.shape[1]:
                r=cv2.matchTemplate(win,tp,cv2.TM_CCOEFF_NORMED);_,mv,_,ml=cv2.minMaxLoc(r)
                if mv>.35: x0,y0=a+ml[0],b+ml[1];x1,y1=x0+tp.shape[1],y0+tp.shape[0];tp=.85*tp+.15*G[i][y0:y1,x0:x1].astype(np.float32)
            out[i]=(x0,y0,x1,y1);i+=d
    return out
def hide(f,b,face,pad):
    x0,y0,x1,y1=b;w,h=x1-x0,y1-y0;x0,y0,x1,y1=int(x0-w*pad),int(y0-h*pad),int(x1+w*pad),int(y1+h*pad);H,W=f.shape[:2];x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1-x0<4 or y1-y0<4: return
    q=f[y0:y1,x0:x1];s=cv2.resize(q,(max(2,(x1-x0)//9),max(2,(y1-y0)//9)),interpolation=cv2.INTER_AREA);s=cv2.GaussianBlur(cv2.resize(s,(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR),(0,0),4)
    if face:
        m=np.zeros(q.shape[:2],np.float32);cv2.ellipse(m,((x1-x0)//2,(y1-y0)//2),((x1-x0)//2,(y1-y0)//2),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),3)[...,None];q[:]=(q*(1-m)+s*m).astype(np.uint8)
    else: q[:]=s
# name: (clip, t0, t1, [(ref second, box in source px, is_face)])
J={
"bag":("c1.mp4",0,3.0,[(1,(20,0,150,70),1),(1,(415,125,510,215),1),(1,(440,20,540,105),1)]),
"venue":("c2.mp4",0,5.0,[(1,(262,160,302,208),1),(1,(396,306,476,336),0)]),
"boot":("c2.mp4",9.5,16.5,[(12,(398,340,470,372),0)]),
"breath":("c5.mp4",0,15.3,[(1,(258,95,362,218),1)]),
"wide":("c4.mp4",0,9.4,[]),
"road":("c6.mp4",0,11.0,[(5,(22,412,112,442),0)]),
"plate":("c7.mp4",0,5.2,[(1,(148,366,284,416),0),(1,(720,340,808,378),0)]),
}
for nm in (sys.argv[1:] or J):
    p,t0,t1,B=J[nm];Fr=read(p,t0,t1);G=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in Fr]
    for tr,box,face in B:
        k=min(len(Fr)-1,int(round((tr-t0)*30)))
        for f,b in zip(Fr,track(G,k,box)): hide(f,b,face,.35 if face else .18)
    h,w=Fr[0].shape[:2]
    subprocess.run(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r","30","-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p",f"b_{nm}.mp4"],input=Fr.tobytes())
    ix=np.linspace(0,len(Fr)-1,8).astype(int);r=[cv2.resize(Fr[i],(480,270)) for i in ix];cv2.imwrite(f"chk_{nm}.jpg",np.vstack([np.hstack(r[:4]),np.hstack(r[4:])]));print(nm,len(Fr))
