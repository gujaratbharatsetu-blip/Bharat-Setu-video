# Gir Gadhada liquor car 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
# Run k.py and thumb.py first (needs the long video and its thumbnail).
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess,math
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.88);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
NM="GirGadhada_Daru";LO=f"1_YouTube_Long_{NM}_16x9.mp4";T=Theme(1,"ગીરગઢડા, જિ. ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
_a=sys.argv;sys.argv=[_a[0]]
import k as L_;sys.argv=_a;QM=L_.QM;TM=L_.TM
WV=cv2.addWeighted(cv2.GaussianBlur(cv2.resize(TM[430:1100,300:680],(W,H)),(0,0),16),.2,np.full((H,W,3),255,np.uint8),.8,0)
A=7.95;V1,V2=53.90,57.74;CL=V2-V1;CA=L_.AL+L_.IN+L_.B(V1);QE=A+CL;QV=(4.62,5.76);CT=1.5;EL=CT+(3.1 if YT else 3.55)+.7;TOT=QE+EL
# kind,a,b
SG=[("V",0,3.65),("B",3.65,5.9),("M",5.9,A)]
CD=[(0,3.6,C("₹1.36 લાખનો મુદ્દામાલ!",[("ગીરગઢડા પોલીસે ",0),("પકડ્યો",1)])),(3.8,5.85,C("એમાં દારૂ કેટલાનો?",[("પણ ",0),("ઊભા રહો...",1)])),(6.05,A+1,C("સૌથી મોંઘી ચીજ કઈ?",[("જવાબ ",0),("ચોંકાવશે!",1)]))]
def head():
    a,b="ગીરગઢડા","તા. ગીરગઢડા, જિ. ગીર સોમનાથ";f,g=F(138),F(40,0);w,h=640,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8
    while tl(a,f)>w-70: f=F(f.size-4)
    d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"એમાં દારૂ કેટલાનો?",104,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg",f"1_YouTube_Long_{NM}_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(TM[430:1100,300:680],(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
M3=[cv2.resize(m,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA) for m in L_.M3]
def pop(fr,a,cx,cy,u):
    if u<=0:return
    z=ease(u/.3)*(1+.12*math.sin(min(1,u/.3)*math.pi));q=cv2.resize(a,None,fx=max(.05,z),fy=max(.05,z),interpolation=cv2.INTER_AREA) if u<.32 else a;T.blit(fr,q,cx-q.shape[1]/2,cy-q.shape[0]/2,min(1,u/.15))
def story(f,x,sc):
    k,a,b=sc;u=(x-a)/(b-a)
    if k=="V": return T.fit(f,.5,.44,1.0+.08*u,1)
    if k=="B":
        fr=T.fit(TM,.345,.765,2.1+.4*u,1);z=1+.05*math.sin(x*9);m=cv2.resize(QM,None,fx=z*1.25,fy=z*1.25);T.blit(fr,m,540-m.shape[1]/2,620-m.shape[0]/2,ease((x-a)/.25));return fr
    fr=WV.copy()
    for i,(m,xx) in enumerate(zip(M3,(190,540,890))): pop(fr,m,xx,860+10*math.sin(x*5+i),x-a-.05-i*.25)
    return fr
def src(sc,n): return frames("a.mp4",1.0,n,.8) if sc[0]=="V" else (None for _ in range(n))
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,957-r.shape[0]//2,ease((t-.25)/.25))
    c=CT;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x,sc);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: sc=[s for s in SG if s[1]<=x<s[2]][0];o.append(sf(x,next(frames("a.mp4",1.0+(x-sc[1])*.8,1)) if sc[0]=="V" else None,sc))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,7.9),0);put(vs(V1,V2),A);put(vs(*QV),QE+.1);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+CT,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+CT-.05,.6);put(S["ding"],QE+CT+.3,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out=f"2_YouTube_Short_{NM}_9x16.mp4" if YT else f"3_Instagram_{NM}_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[2]*FPS))-i
    for f in src(sc,n): w(sf(max(i/FPS,sc[1]),f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
