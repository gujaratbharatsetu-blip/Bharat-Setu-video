# tighten pauses, save a time map; prepare photos
import json,subprocess,re,numpy as np,cv2
from jb import *
v=load("clean.wav");o=subprocess.run(["ffmpeg","-hide_banner","-i","voice.mp3","-af","silencedetect=noise=-38dB:d=0.28","-f","null","-"],capture_output=True,text=True).stderr
S=list(zip(map(float,re.findall(r"silence_start: ([\d.]+)",o)),map(float,re.findall(r"silence_end: ([\d.]+)",o))))
out=[];p=0;n=0.;mp=[(0,0)]
for a,b in S:
    a1,b1=a+.14,b-.12
    if b1<=a1: continue
    g=v[int(p*SR):int(a1*SR)].copy();k=200;g[-k:]*=np.linspace(1,0,k)[:,None]
    out.append(g);n+=len(g)/SR;mp+=[(a1,n),(b1,n)];p=b1
g=v[int(p*SR):].copy();out.append(g);n+=len(g)/SR;mp.append((len(v)/SR,n));o=np.concatenate(out);print("tight",n)
json.dump(mp,open("map.json","w"));subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","voice.wav"],input=o.tobytes())
U="/mnt/user-data/uploads/";rd=cv2.imread
for a,b in(("b56e45a8","sign1"),("85cff147","sign2"),("11fa70a0","chowki")): cv2.imwrite(f"src/{b}.png",rd(U+a+"-image.jpg"))
c=rd(U+"db276f9c-image.jpg");h,w=c.shape[:2];print(c.shape);k=w/1659;cv2.imwrite("src/check.png",(lambda q:(q.__setitem__((slice(615,690),slice(690,800)),cv2.GaussianBlur(q[615:690,690:800],(0,0),9)),q)[1])(c[int(1290*k):int(2150*k),:].copy()))
m=rd(U+"8a40928f-image.jpg");a=np.zeros(m.shape[:2],np.uint8);cv2.ellipse(a,(655,330),(235,325),0,0,360,255,-1)
sm=cv2.resize(cv2.resize(m,(m.shape[1]//58,m.shape[0]//58),interpolation=cv2.INTER_AREA),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC);sm=cv2.GaussianBlur(sm,(0,0),22);a=cv2.GaussianBlur(a,(0,0),8).astype(np.float32)[...,None]/255;m=(m*(1-a)+sm*a).astype(np.uint8);cv2.imwrite("src/man.png",m[:1500])
s=rd(U+"0811bc9b-image.jpg")
def mark(im,*R):
    for x0,y0,x1,y1 in R: q=im[y0:y1,x0:x1].astype(np.float32);im[y0:y1,x0:x1]=(q*np.array((.25,.92,1.))).astype(np.uint8)
s1=s.copy();mark(s1,(34,1140,374,1206),(690,1290,1050,1354),(34,1360,150,1424));cv2.imwrite("src/post1.png",s1[755:1435])
s2=s.copy();mark(s2,(34,1648,1060,1712),(34,1724,1060,1786));cv2.imwrite("src/post2.png",s2[1495:1940])
# officer seen from behind, cut out
p=rd(R+"assets/stock/unsplash/police_officer_back.jpg");p=cv2.resize(p,(800,1199),interpolation=cv2.INTER_AREA);g=np.full(p.shape[:2],cv2.GC_PR_BGD,np.uint8)
g[:]=cv2.GC_BGD;cv2.fillPoly(g,[np.array([[280,0],[560,0],[570,260],[720,330],[780,560],[760,900],[640,1198],[180,1198],[190,900],[160,560],[190,400],[300,330],[290,150]])],cv2.GC_PR_FGD);cv2.ellipse(g,(430,190),(75,110),0,0,360,cv2.GC_FGD,-1);cv2.rectangle(g,(290,430),(620,1190),cv2.GC_FGD,-1)
cv2.grabCut(p,g,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK);al=np.where((g==1)|(g==3),255,0).astype(np.uint8);nl,lb,st,_=cv2.connectedComponentsWithStats(al);al=np.where(lb==1+st[1:,4].argmax(),255,0).astype(np.uint8);al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),1.1)
cv2.imwrite("src/officer.png",np.dstack([p,al]))
W=lambda n,h=420:(lambda i:cv2.resize(i,(int(i.shape[1]*h/i.shape[0]),h)))(rd(n))
t=np.dstack([al]*3)/255.;cv2.imwrite("src/_o.png",(p*t+255*(1-t)).astype(np.uint8))
cv2.imwrite("pp.jpg",np.hstack([W("src/"+x+".png") for x in("_o","man","post1","post2","check")]))
