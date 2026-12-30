import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def toli(w):
    q=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-c:v","libvpx-vp9","-i",jb.R+"assets/brand/newyear_2027/logo_toli_both.webm","-vf","fps=30,scale=510:308","-f","rawvideo","-pix_fmt","rgba","-"],capture_output=True).stdout,np.uint8).reshape(-1,308,510,4);return list(q)
from jb import *
def _wm(fr,G):
    w=T.wm.shape[1];P=[(W-w-40,1120),(40,1150),(W-w-40,1160),(40,1110)];k=G%5;x,y=P[int(G//5)%4];T.blit(fr,T.wm,x,y,.8*min(1,k/.4,(5-k)/.4))
T=Theme(1,"ઝાલોદ • દાહોદ");W,H=T.W,T.H;C=T.card;T.watermark=_wm;T.sant=toli(510);T.SX,T.SY=560,195
LO="1_YouTube_Long_Jhalod_Ration_16x9.mp4";SEG=[(0,1.05),(1.22,3.12),(3.52,5.93),(6.32,8.77),(9.29,10.86)];AT=[];_t=.05
for a_,b_ in SEG: AT.append(_t);_t+=b_-a_+.12
A,CA,CL=_t+.1,0,0;QE=A+CL;V0,V1,QV=57.3,62.5,(99.95,103.45)
CTA=.15;EL=CTA+len(load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav"))/SR+.4;TOT=QE+EL
CD=[(AT[0],AT[1]-.06,C("પહેલી તારીખ...",[("યાદ ",0),("રાખજો",1)])),
(AT[1],AT[2]-.06,C("દુકાન બંધ?",[("ગરીબના રેશનનું ",0),("શું?",1)])),
(AT[2],AT[3]-.06,C("વાત તૂટી ગઈ!",[("સરકાર સાથેની ",0),("બેઠક નિષ્ફળ",1)])),
(AT[3],AT[4]-.06,C("હવે શું કર્યું?",[("ઝાલોદના ",0),("દુકાનદારોએ",1)])),
(AT[4],A,C("જુઓ પૂરો અહેવાલ",[("ઝાલોદ-લીમડી, ",0),("દાહોદ",1)]))]
def head():
    a,b="ઝાલોદ","લીમડી, જિ. દાહોદ";w,h=500,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.36),a,font=F(125),fill=RED,anchor="mm");d.text((x,30+h*.8),b,font=F(60),fill=DK,anchor="mm");return np.array(im)
HD=head();q=open(R+"tools/upleta_king/short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"પહેલી તારીખે રેશન કોણ આપશે?",100,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Jhalod_Ration_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=next(frames("give.mp4",4,1));BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,175);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,175);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,640-r.shape[1]//2,1110-r.shape[0]//2,ease((t-.25)/.25))
    c=CTA-.1;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f):
    fr=T.fit(f,.52,.5,1+.02*x);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,175);T.watermark(fr,x);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: o.append(sf(x,next(frames("give.mp4",1+x,1))))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
hk=load("hook.wav");r=lambda x:np.sqrt((x**2).mean());V=[fade(hk[int(a*SR):int(b*SR)],.01,.05) for a,b in SEG]
for x,t in zip(V,AT): put(x,t)
lv=r(np.concatenate(V));cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");put(cta,QE+CTA,lv/r(cta))
mu=load(jb.R+"assets/audio/googly_suspense_elevenlabs.mp3")[:int(TOT*SR)];mu=fade(mu,.05,.6);put(mu,0,.2*lv/r(mu))
for t in AT[1:4]: put(S["whoosh"],t-.12,.45)
put(S["stamp"],AT[1],.7);put(S["stamp"],AT[2],.7);put(S["stamp"],QE,.8);put(S["ding"],QE+CTA+.3,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Jhalod_Ration_9x16.mp4" if YT else "3_Instagram_Jhalod_Ration_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for f in frames("give.mp4",1,int(round(A*30))): w(sf(i/30,f));i+=1
for j in range(int(TOT*30)-i): w(endf(j/30))
e.stdin.close();e.wait();print(out,round(TOT,2))
