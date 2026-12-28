# Bordi Samadhiyala 9:16: python3 short.py yt|ig [preview seconds]. story, clip of the long video cut before the answer, question card
import sys;MODE=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];YT=MODE=="yt"
import jb,logo0;logo0.mk(.88)
from jb import *
import gs
from PIL import Image,ImageDraw,ImageFilter
LO="1_YouTube_Long_Bordi_Samadhiyala_CC_Road_16x9.mp4";T=Theme(1,"બોરડી સમઢિયાળા");W,H=T.W,T.H;C=T.card;G=gs.make(1)
A,CL=9.75,2.4;V0,V1=91.62,93.75;QE=A+CL;EL=6.6 if YT else 7.0;TOT=QE+EL;QV=(110.12,113.52)
CA=11.65+4.3+(51.3-11.95+.15)+(66.56-50.72+.15)+V0-51.55-.05
SG=[("GH",0,0,4.25),("v916.mp4",1.0,4.25,7.62),("GH",1,7.62,A)]
CD=[(0,4.1,C("સાવધાન!",[("આ રોડ નીચે ",0),("કંઈક છુપાયું છે",1)])),(4.4,7.5,C("ઉપવાસ પર બેઠા!",[("પંચાયત કચેરીના ",0),("આંગણે",1)])),(7.75,A+1,C("ભૂત કે ભ્રષ્ટાચાર?",[("રોડમાં ",0),("છે શું?",1)]))]
def head():
    a,b="બોરડી સમઢિયાળા","તા. જેતપુર, જિ. રાજકોટ";f,g=F(82),F(46,0);w,h=690,230;im=shadowed(w,h,30);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),22,fill="white");d.rounded_rectangle((30,30,50,30+h),9,fill=RED);x=30+w/2+8;d.text((x,30+h*.38),a,font=f,fill=RED,anchor="mm");d.text((x,30+h*.83),b,font=g,fill=DK,anchor="mm");return np.array(im)
HD=head();_f=F(38,0);_l=Image.new('RGBA',(170,62));_d=ImageDraw.Draw(_l);_d.rounded_rectangle((0,0,169,61),10,fill=(20,20,26,205));_d.text((85,33),'ગ્રાફિક્સ',font=_f,fill='white',anchor='mm');LG_=np.array(_l);q=open("short_base.py").read();exec(q[q.index("def shape("):q.index("if YT: QC=")])
QC=boxc(1000,170,40,530,"રોડ ખોદાશે, કે ફરિયાદ દટાશે?",130,RED,"white",24)
if YT: PL=boxc(860,118,60,1212,"નીચેની લિંક પર ક્લિક કરો",66,"white",RED,59)
else: PL=boxc(860,124,110,1225,"લિંક બાયોમાં છે",80,"white",RED,59);BIO=boxc(860,100,110,1390,"ક્લિક કરો અને જુઓ પૂરો અહેવાલ",50,DK,"white",20)
exec(q[q.index("def tn():"):q.index("LG=T.ov")].replace("1_YouTube_Long_Thumbnail_Dhoraji_Kachro.jpg","1_YouTube_Long_Bordi_Samadhiyala_CC_Road_Thumbnail.jpg"))
LB=boxc(620,92,230,1226,"પૂરા વિડિયોની ઝલક",50,DK,"white",20)
f0=T.fit(cv2.imread("bgt.png"),.5,.5)
BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f0,(135,240),interpolation=cv2.INTER_AREA),(0,0),4),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.42)
def gh(u,m):
    if m: return G.road(u,.3+.5*ease((u-.1)/.8),900,1+.09*ease(u/3),14*np.exp(-u*4))
    r=.33*ease((u-1.0)/.6) if u>1 else 0
    if u>3.05: r+=.4*ease((u-3.05)/.6)
    return G.road(u,r,80+u*300,1+.02*u,12*np.exp(-(u-3.05)*5) if u>3.05 else 5*np.exp(-u*4))
def story(f,u,sc):
    if sc[0]=="GH": return gh(u,sc[1])
    p=u/(sc[3]-sc[2]);q=T.fit(f,.485,.45,1.02+.05*p);return cv2.warpAffine(q,np.float32([[1,0,0],[0,1,235]]),(W,H),borderMode=cv2.BORDER_REFLECT)
def clipf(c,t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);b=cv2.resize(c,(W,608),interpolation=cv2.INTER_AREA)[:572];fr[604:1192]=255;fr[612:1184]=b;T.blit(fr,LB,0,1196,ease(t/.25));T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);return fr
def endf(t):
    fr=BG.copy();T.logo(fr,t);T.blit(fr,HD,0,170);T.blit(fr,QC,0,500)
    i=ease(t/.35);T.blit(fr,TN,0,680+(1-i)*140,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,290-r.shape[1]//2,1108-r.shape[0]//2,ease((t-.25)/.25))
    c=3.45;j=ease((t-c+.1)/.3);T.blit(fr,PL,0,(1182 if YT else 1195)+(1-j)*50,j)
    if YT and t>c+.2: arrow(fr,ease((t-c-.2)/.5),0 if t<c+.7 else 13*np.sin((t-c-.7)*2*np.pi*1.5))
    if not YT: T.blit(fr,BIO,0,1360,ease((t-c-.4)/.3))
    return fr
def sf(x,f,sc):
    fr=story(f,x-sc[2],sc);T.blit(fr,T.ov,0,0);T.logo(fr,x);T.blit(fr,HD,0,170);(T.blit(fr,T.wm,40,1010,.8) if True else 0) if sc[0]!='GH' else T.blit(fr,LG_,30,1690);T.cards(fr,CD,x);return fr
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
vo=load("voice.wav");qv=fade(vo[int(QV[0]*SR):int(QV[1]*SR)]);vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
put(vs(0,9.98),0);put(vs(V0,V1),A+.02);put(qv,QE+.06);cta=load(jb.R+"assets/brand/"+("cta_youtube" if YT else "cta_instagram")+".wav");r=lambda x:np.sqrt((x**2).mean());put(cta,QE+3.45,r(qv)/r(cta))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9);put(S["whoosh"],A,.8);put(S["stamp"],QE,.9);put(S["whoosh"],QE+3.4,.6);put(S["ding"],QE+3.75,.8)
t_=np.arange(int(.16*SR))/SR;kk=st2(np.sin(2*np.pi*(50*t_+3*np.exp(-t_*40)))*np.exp(-t_*20)*.32)
SP=load("spook.wav");put(fade(SP[:int(4.25*SR)],.01,.3),0,.55);put(fade(SP[:int(4.5*SR)],.01,.5),7.62,.6)
for x in(1.0,3.05,7.65): put(S["stamp"],x,1.5)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.8);put(S["ding"],a+.28,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{MODE}.wav"],input=M.tobytes())
out="2_YouTube_Short_Bordi_Samadhiyala_CC_Road_9x16.mp4" if YT else "3_Instagram_Bordi_Samadhiyala_CC_Road_9x16.mp4"
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{MODE}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","8M","-bufsize","16M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for sc in SG:
    n=int(round(sc[3]*FPS))-i
    for f in (frames(sc[0],sc[1],n) if ".mp4" in sc[0] else [None]*n): w(sf(min(max(i/FPS,sc[2]),A-.01),f,sc));i+=1
for j,f in enumerate(frames(LO,CA,round(CL*FPS))): w(clipf(f,j/FPS));i+=1
for j in range(int(TOT*FPS)-i): w(endf(j/FPS))
e.stdin.close();e.wait();print(out,round(TOT,2),r(cta))
