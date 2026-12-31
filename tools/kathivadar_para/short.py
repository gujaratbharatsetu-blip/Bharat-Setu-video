# Upleta KING 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",jb.R+"assets/brand/newyear_2027/logo_toli_both.webm","-t","18","-vf","fps=30,scale=510:308:flags=lanczos","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8)
    return list(q.reshape(-1,308,510,4))
jb.santa=logo0
from jb import *
def _wm(fr,G):
    w=T.wm.shape[1];P=[(W-w-40,1120),(40,1150),(W-w-40,1160),(40,1110)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T0=None
LO="1_YouTube_Long_Kathivadar_Para_16x9.mp4";T=Theme(1,"કથીવદર પરા, તા. રાજુલા");W,H=T.W,T.H;C=T.card;T.watermark=_wm;T.SX,T.SY=560,195
A,CA,CL=8.9,44.2,3.45;QE=A+CL;QV=(128.75,132.85);EL=7.6 if YT else 8.0;TOT=QE+EL
SG=[(82.0,0,2.9,.55,"c399",.55),(2.0,2.9,5.5,.45,"c401",.5),(0.3,5.5,A,.4,"c396",.5)]
CD=[(0,2.75,C("માથાં ફૂટ્યાં!",[("વંડી વિવાદમાં ",0),("હુમલાનો આક્ષેપ",1)])),(2.9,5.35,C("કેમેરા ચાલુ હતો!",[("સી.સી.ટી.વી. પણ ",0),("હતું",1)])),(5.5,A,C("ફરિયાદ કોની સામે?",[("જુઓ ",0),("પૂરો અહેવાલ",1)]))]
def head():
    a,b="કથીવદર પરા","તા. રાજુલા, જિ. અમરેલી";f,g=F(165),F(34,0);w,h=500,250;f=F(132)
    while tl(a,f)>w-50: f=F(f.size-2)
    im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"પોલીસ કોની સાથે?",112,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Kathivadar_Para_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=next(frames("c399.mp4",52,1));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def story(f,u,cy,cx=.5): return T.fit(f,cx,cy,1+.02*u)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,1118-r.shape[0]//2,ease((t-.25)/.25))
    c=4.45;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x-sc[1],sc[3],sc[5]);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);T.watermark(fr,x);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: sc=[s for s in SG if s[1]<=x<s[2]][0];o.append(sf(x,next(frames(sc[4]+".mp4",sc[0]+x-sc[1],1)),sc))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,8.9),0);put(load(LO,CA,CA+CL),A);put(vs(*QV),QE+.1);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+4.45,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+4.35,.6);put(S["ding"],QE+4.7,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Kathivadar_Para_9x16.mp4" if YT else "3_Instagram_Kathivadar_Para_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[2]*FPS))-i
    for f in frames(sc[4]+".mp4",sc[0],n): w(sf(max(i/FPS,sc[1]),f,sc) if i/FPS<A else sf(A-.01,f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
