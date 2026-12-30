# Dudhala 9:16: python3 short.py yt|ig [preview seconds]
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFilter
import jb
jb.santa=lambda w:[np.zeros((10,10,4),np.uint8)]
from gfx import *
T=Theme(1,"ધારી, જિલ્લો અમરેલી");W,H=T.W,T.H;C=T.card
import cv2
def _lg(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS);p=14
    c=Image.new("RGBA",(w+2*p,l.height+2*p));a=Image.new("L",c.size);a.paste(l.getchannel("A"),(p,p));g=a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4));c.paste((255,255,255,255),mask=g);c.alpha_composite(l,(p,p));return np.array(c)
LG0=_lg(330);T.logo=lambda fr,t:T.blit(fr,LG0,W-LG0.shape[1]-30,180)
def _wm(fr,G):
    w=T.wm.shape[1];P=[(W-w-40,1120),(40,1150),(W-w-40,1160),(40,1110)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
def head():
    w,h=500,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8
    f=F(110)
    while tl("દુધાળા",f)>w-60: f=F(f.size-2)
    d.text((x,30+h*.38),"દુધાળા",font=f,fill=RED,anchor="mm");d.text((x,30+h*.8),"તા. ધારી, જિ. અમરેલી",font=F(40,0),fill=DK,anchor="mm");return np.array(im)
HD=head()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def boxc(w,h,x,y,t,z,fg,bg,rad):
    im=Image.new("RGBA",(W,H));s=shadowed(w,h,30,rad,150,12);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),rad,fill=bg);f=F(z)
    while tl(t,f)>w-70: f=F(f.size-2)
    d.text((x+w/2,y+h/2+4),t,font=f,fill=fg,anchor="mm");return np.array(im)[y-30:y+h+40]
B=open(jb.R+"tools/upleta_king/short_base.py").read();exec(B[B.index("PB=["):B.index("def boxc(")]);exec(B[B.index("P0,P1,P2,P3"):B.index("LG=T.ov")])
QC=boxc(1000,170,40,530,"પહેલાં પાંજરું કેમ નહીં?",100,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
def tn():
    w,h=790,445;x,y=145,735;im=Image.new("RGBA",(W,H));im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));ImageDraw.Draw(im).rounded_rectangle((x-8,y-8,x+w+8,y+h+8),22,fill="white")
    t=Image.open("1_YouTube_Long_Dudhala_Dipdo_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),16,fill=255);im.paste(t,(x,y),m);return np.array(im)[680:1240]
TN=tn()
RPc=boxc(760,92,40,480,"અહેવાલ: પત્રકાર રસીદ સુમરા",48,DK,"white",20);FF=boxc(230,64,40,450,"ફાઇલ ફોટો",36,"white",DK,14)
vo=load("voice.wav")
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
A=6.55;J=A;QE=A+.2;QS,QEv=83.75,85.94;EL=(QEv-QS)+(3.1 if YT else 3.55)+.6;TOT=QE+EL
# (clip,offset,a,b,cx,zoom,cy)
SG=[("d1",10.0,0,1.7,.5,1.0,.4),("@lp1",0,1.7,2.6,.5,1.08,.5),("d1",6.2,2.6,4.9,.62,1.0,.4),("d2",2.0,4.9,QE,.42,1.0,.4)]
CD=[(0,2.35,C("ઊંઘ પણ જોખમી!",[("ધારી પંથકમાં ",0),("શું બન્યું?",1)])),(2.5,4.9,C("અડધી રાતે બૂમો!",[("ઘરના લોકો ",0),("કેમ જાગ્યા?",1)])),(5.05,QE+.3,C("જુઓ પૂરો અહેવાલ",[("અસલી વાત ",0),("અંદર છે",1)]))]
f0=cv2.imread("q6.png");BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,175);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,400-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=QEv-QS+.1;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,s):
    z=s[5]*(1+.025*(x-s[2]));fr=T.fit(f,s[4],s[6],z);T.blit(fr,FF,0,420) if s[0]=="@lp1" else None;T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,175);T.cards(fr,CD,x);T.blit(fr,RPc,0,450,ease((x-4.9)/.3)) if x>=4.9 else None;return fr
def src(s,off,n):
    if s[0]=="@lp1": im=cv2.imread(jb.R+"assets/stock/rajkot_zoo_dipdo/leopard_gir_kmh4321.jpg");return (im for _ in range(n))
    return frames(s[0]+".mp4",off,n)
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        else: s=[s for s in SG if s[2]<=x<s[3]][0];o.append(sf(x,next(iter(src(s,s[1]+x-s[2],1))),s))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
put(vs(0,A),0);put(vs(QS,QEv),QE+.1)
cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+(QEv-QS)+.25,r(vs(QS,QEv))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["stamp"],QE,.9);put(S["whoosh"],QE+QEv-QS,.6);put(S["ding"],QE+QEv-QS+.4,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out=("2_YouTube_Short_" if YT else "3_Instagram_")+"Dudhala_Dipdo_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for s in SG:
    n=int(round(s[3]*FPS))-i
    for f in src(s,s[1],n): w(sf(i/FPS,f,s));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2))
