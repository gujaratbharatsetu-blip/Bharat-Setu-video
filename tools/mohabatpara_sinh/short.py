# Bhachau truck fire 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,cv2,subprocess
def logo0(w):
    l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*.88);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
    im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
jb.santa=logo0
from jb import *
LO="1_YouTube_Long_Mohabatpara_Sinh_16x9.mp4";T=Theme(1,"મોહબતપરા, ગીર સોમનાથ");W,H=T.W,T.H;C=T.card
import json
TR={k:np.array(v) for k,v in json.load(open("track.json")).items()}
A,CL=6.25,2.1;CA=11.9+32.74-8.39;QE=A+CL;EL=6.9 if YT else 7.35;TOT=QE+EL;QV=(92.18,95.6)
SG=[("a.mp4",0,1.62,"a",.35,1.0),("a.mp4",1.62,3.32,"a",2.6,1.45),("b.mp4",3.32,4.98,"b",3.4,1.0),("b.mp4",4.98,A,"b",11.4,1.9)]
CD=[(0,1.55,C("આ કોણ નીકળ્યું?",[("મોર્નિંગ વૉક, ",0),("સવારે 8:30",1)])),(1.75,3.28,C("જંગલનો રાજા!",[("કેનાલ પાસે ",0),("લટાર",1)])),(3.45,4.92,C("સામે માણસ ઊભા!",[("વચ્ચે ખાલી ",0),("ધૂળિયો રસ્તો",1)])),(5.1,A+.3,C("સિંહે શું કર્યું?",[("મોહબતપરા, ",0),("ગીર સોમનાથ",1)]))]
def src(sc,off,n): return frames(sc[0],sc[4]+off,n)
def head():
    a,b="મોહબતપરા","જિ. ગીર સોમનાથ";f,g=F(118),F(50,0);w,h=690,235;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"માણસ ભાગ્યા, કે સિંહ વળ્યો?",112,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Mohabatpara_Sinh_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
_c=cv2.VideoCapture('a.mp4');_c.set(0,2000);f0=_c.read()[1];BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def story(f,u,sc):
    c,ts,z=sc[3],sc[4]+u,sc[5]*(1+.03*u);x,y=TR[c][int(np.clip(ts*30,0,len(TR[c])-1))];ch=850/z;cw=ch*W/H
    if cw>478: cw=478;ch=cw*H/W
    ox=np.clip(x-cw/2,0,478-cw);oy=np.clip(y-ch*(.42 if z>1.2 else .3),0,850-ch);k_=W/cw
    q=cv2.warpAffine(f,np.float32([[k_,0,-ox*k_],[0,k_,-oy*k_]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),2.5),-.45,0)
    if c=="b":
        k=np.interp(ts,[0,6,10,13,14.6],[15,20,30,42,62]);p=(int((x-ox)*k_),int((y-oy)*k_));g=ease(u/.35);a=(int(k*k_*(1.4-.4*g)),int(1.25*k*k_*(1.4-.4*g)));cv2.ellipse(q,p,a,0,-90,-90+360*g,(255,255,255),18,cv2.LINE_AA);cv2.ellipse(q,p,a,0,-90,-90+360*g,(28,14,200),10,cv2.LINE_AA)
    return q
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,400-r.shape[1]//2,1085-r.shape[0]//2,ease((t-.25)/.25))
    c=3.55;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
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
put(vs(0,6.15),0);put(vs(32.76,34.82),A);put(vs(*QV),QE+.06);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+3.58,r(vs(*QV))/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+3.45,.6);put(S["ding"],QE+3.8,.8)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Mohabatpara_Sinh_9x16.mp4" if YT else "3_Instagram_Mohabatpara_Sinh_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[2]*FPS))-i
    for f in src(sc,0,n): w(sf(max(i/FPS,sc[1]),f,sc) if i/FPS<A else sf(A-.01,f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
