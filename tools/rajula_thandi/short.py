# Rajula cold wave 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.88);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
LO="1_YouTube_Long_Rajula_Thandi_16x9.mp4";T=Theme(1,"રાજુલા, જિ. અમરેલી");W,H=T.W,T.H;C=T.card
from kmyst import myst,QM
A,CL=7.05,2.55;V1=15.0;CA=8.95+4.3+(V1-9.40);QE=A+CL;EL=5.6 if YT else 6.0;TOT=QE+EL;QV=(99.25,101.6)
# clip,a,b,name,start,speed,z0,z1,cx,cy,question
SG=[("b.mp4",0,2.75,"b",.1,.7,1.75,1.45,400,400,0),("a.mp4",2.75,4.5,"a",3.2,.8,1.25,1.4,470,330,0),("b.mp4",4.5,6.45,"b",2.2,.8,1.15,1.3,440,330,1),("a.mp4",6.45,A,"a",5.3,.8,1.4,1.5,470,340,1)]
CD=[(0,2.6,C("રાતે તાપણું સળગ્યું!",[("રાજુલાના ",0),("રસ્તા પર",1)])),(2.85,4.4,C("તાપવા માણસ નહીં!",[("તો પછી ",0),("કોણ?",1)])),(4.6,A+1,C("કોઈ બીજું જ આવ્યું!",[("તાપણે ",0),("ઊભું રહી ગયું",1)]))]
def src(sc,off,n): return frames(sc[0],sc[4]+off*sc[5],n,sc[5])
def head():
    a,b="રાજુલા","તા. રાજુલા, જિ. અમરેલી";f,g=F(150),F(44,0);w,h=610,250;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"તાપણે કોણ આવ્યું?",100,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Rajula_Thandi_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=myst(next(frames("b.mp4",1,1)),"b")[:,240:564];BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def story(f,u,sc):
    f=myst(f,sc[3]);z=sc[6]+(sc[7]-sc[6])*min(1,u/(sc[2]-sc[1]));ch=576/z;cw=ch*W/H;ox=np.clip(sc[8]-cw/2,0,1024-cw);oy=np.clip(sc[9]-ch*.42,0,576-ch);k=W/cw
    q=cv2.warpAffine(f,np.float32([[k,0,-ox*k],[0,k,-oy*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.5,cv2.GaussianBlur(q,(0,0),3),-.5,0)
    if sc[10]: j=ease(u/.3);T.blit(q,QM,540-QM.shape[1]/2,560+10*np.sin(u*6),j)
    return q
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,400-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=2.3;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x-sc[1],sc);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);T.watermark(fr,x);T.cards(fr,CD,x);return fr
if ST:
    o=[]
    for x in ST:
        if x>=QE: o.append(endf(x-QE))
        elif x>=A: o.append(clipf(next(frames(LO,CA+x-A,1)),x-A))
        else: sc=[s for s in SG if s[1]<=x<s[2]][0];o.append(sf(x,next(src(sc,x-sc[1],1)),sc))
    cv2.imwrite(f"st_{MODE}.jpg",np.hstack([cv2.resize(x,(405,720),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
S=sfx();M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,7.02),0);put(vs(V1,V1+2.52),A);put(vs(*QV),QE+.06);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+2.3,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+2.2,.6);put(S["ding"],QE+2.55,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Rajula_Thandi_9x16.mp4" if YT else "3_Instagram_Rajula_Thandi_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[2]*FPS))-i
    for f in src(sc,0,n): w(sf(max(i/FPS,sc[1]),f,sc) if i/FPS<A else sf(A-.01,f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
