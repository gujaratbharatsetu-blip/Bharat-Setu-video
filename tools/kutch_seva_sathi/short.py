# Amreli 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.88);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
from sc import *
LO="1_YouTube_Long_Kutch_Seva_Sathi_16x9.mp4";T=Theme(1,"કચ્છ જિલ્લો, ગુજરાત");W,H=T.W,T.H;C=T.card;PH={n:cv2.imread(n+".jpg") for n in("pa","gv")}
A,CL=7.72,2.12;V0=51.12;CA=9.3+4.3+V0-9.8;QE=A+CL;EL=6.35 if YT else 6.75;TOT=QE+EL;QV=(96.86,99.9)
SG=[("flag.mp4",3.0,0,1.7),("pa",0,1.7,3.55),("gv",0,3.55,5.22),("BL",0,5.22,A)]
CD=[(0,1.62,C("સફાઈ કરશે કોંગ્રેસ?",[("કચ્છમાં ",0),("મોટી ખાતરી",1)])),(1.75,3.45,C("ગરીબોની મદદ?",[("એ પણ ",0),("કોંગ્રેસ કરશે?",1)])),(3.65,5.15,C("તો સરકાર શું કરશે?",[("સવાલ ",0),("સીધો છે",1)])),(5.35,A,C("ખાતરી કોણે આપી?",[("કચ્છમાં ",0),("મોટો દાવો",1)]))]
def head():
    a,b="કચ્છ","જિલ્લા કોંગ્રેસ કાર્યાલય";f,g=F(140),F(46,0);w,h=610,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();_f=F(38,0);_l=Image.new('RGBA',(170,62));_d=ImageDraw.Draw(_l);_d.rounded_rectangle((0,0,169,61),10,fill=(20,20,26,205));_d.text((85,33),'ગ્રાફિક્સ',font=_f,fill='white',anchor='mm');LG_=np.array(_l);q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"તો સરકાર શું કરશે?",130,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Kutch_Seva_Sathi_Thumbnail.jpg"))
RP=boxc(900,84,40,492,"અહેવાલ: એન. વિશ્વકર્મા, કચ્છ જિલ્લા પત્રકાર",44,"white",RED,16)
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=PH['pa'][0:960,380:920]
BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
_b=next(frames("bite.mp4",46,1));_b=T.fit(_b,.62,.5,1.25);BLR=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(_b,(36,64),interpolation=cv2.INTER_AREA),(0,0),1.2),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.8);QM=lab("?",620,RED,16)
def story(f,u,sc):
    p=u/(sc[3]-sc[2]);k=sc[0]
    if k=="BL": fr=BLR.copy();z=max(.05,ease(u/.3)*(1+.03*np.sin(u*6)));q=cv2.resize(QM,None,fx=z,fy=z);T.blit(fr,q,540-q.shape[1]/2,860-q.shape[0]/2);return fr
    if k=="pa": return T.fit(PH[k],.51,.75,1.22+.12*p)
    if k=="gv": return T.fit(PH[k],.40+.1*p,.45,1.05)
    return T.fit(f,.55,.5,1.05+.05*p)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,RP,0,462);T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,560-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=3.25;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x-sc[2],sc);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);sc[0]=='gv' and T.watermark(fr,x);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: sc=[s for s in SG if s[2]<=x<s[3]][0];o.append(sf(x,next(frames(sc[0],sc[1]+x-sc[2],1)) if ".mp4" in sc[0] else None,sc))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,7.7),0);put(vs(V0,53.24),A+.03);put(vs(*QV),QE+.06);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+3.12,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+3.15,.6);put(S["ding"],QE+3.5,.8)
t_=np.arange(int(.16*SR))/SR;kk=st2(np.sin(2*np.pi*(50*t_+3*np.exp(-t_*40)))*np.exp(-t_*20)*.32)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Kutch_Seva_Sathi_9x16.mp4" if YT else "3_Instagram_Kutch_Seva_Sathi_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[3]*FPS))-i
    for f in (frames(sc[0],sc[1],n) if ".mp4" in sc[0] else [None]*n): w(sf(min(max(i/FPS,sc[2]),A-.01),f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
