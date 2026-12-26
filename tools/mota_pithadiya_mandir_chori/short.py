# 9:16 highlight: "yt" = question ending with the arrow to the linked video, "ig" = "see the full report" ending
import sys,os
from sc import *
VAR=sys.argv[1];ST=[float(x) for x in sys.argv[2:]];V=True;T=Theme(V,"બગસરા, જિલ્લો અમરેલી");W,H=T.W,T.H;C_=T.card
qE=9.5;EL=3.25 if VAR=="yt" else 2.3;TOT=qE+EL
SG=[("b",2.6,.75,0,1.63,1.0,1),("a",5.0,1.0,1.63,4.74,1.0,0),("a",1.5,1.0,4.74,5.97,1.0,1),("b",7.6,.8,5.97,7.9,1.0,1),("a",52.2,.9,7.9,qE,1.1,1)]
CD=[(0,1.6,C_("ભગવાનના ઘરમાં ચોર!",[("મંદિરમાં ",0),("કોણ ઘૂસ્યું?",1)])),(1.75,4.6,C_("આરામથી ફરતો રહ્યો!",[("ને કેમેરો ",0),("જોતો રહ્યો",1)])),(4.85,5.9,C_("રોકડ તો લીધી જ!",[("પણ ",0),("સાથે...",1)])),(6.1,qE+.3,C_("બીજું શું ઉઠાવ્યું?",[("આખું પંથક ",0),("ચોંક્યું",1)]))]
def one(cl,t): return list(frames(CL[cl],t,1))[-1]
Y0,BH=455,1190
def raw(cl,f,tc,t,s,part):
    u=t-s[3];x,y=pos(cl,tc);bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[:,250:600],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.55)
    q,P,sh=crop(f,W,BH,s[5]*(1+.06*u/(s[4]-s[3])),x+(-.06 if cl=="a" and tc<4 else 0),.5);q=sharp(q)
    if s[6] and u>.2: X,Y=P(x,y);ring(q,X,Y,.155*sh,.27*sh,u-.2)
    q=cv2.addWeighted(q,.8,cv2.cvtColor(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR),.2,0);bg[Y0:Y0+BH]=q;cv2.rectangle(bg,(-20,Y0-6),(W+20,Y0+BH+6),(255,255,255),10);T.blit(bg,CC,30,Y0+26);return bg
def plate():
    a,b="મોટા પીઠડિયા","તાલુકો બગસરા | જિલ્લો અમરેલી";w,h=715,240;f=F(150);g=F(60,0)
    while tl(a,f)>w-60: f=F(f.size-2)
    while tl(b,g)>w-60: g=F(g.size-2,0)
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+95),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+193),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate();RP=np.array(rep(.9))
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(62,75)]
def pill(t,h=118,z=66):
    f=F(z);w=int(tl(t,f))+100;im=shadowed(w,h,30,h//2,150,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),h//2,fill=RED);d.text((30+w/2,30+h/2+3),t,font=f,fill="white",anchor="mm");return np.array(im)
def board(t,z=100,h=170):
    f=F(z);w=min(1000,int(tl(t,f))+90)
    while tl(t,f)>w-60: f=F(f.size-2)
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+h/2+3),t,font=f,fill=RED,anchor="mm");return np.array(im)
def thumb(w,h):
    im=shadowed(w+16,h+16,40,24,190,18);d=ImageDraw.Draw(im);d.rounded_rectangle((40,40,40+w+16,40+h+16),24,fill="white");t=Image.open("1_YouTube_Long_Mota_Pithadiya_Mandir_Chori_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(48,48),m);return np.array(im)
TH=thumb(791,445);TB_=thumb(960,540)
if VAR=="yt": QB=board("ચોર શું ઉઠાવી ગયો?");PL=pill("નીચેના વિડિયોમાં જુઓ!")
else: QB=board("મોટા પીઠડિયાનો પૂરો વીડિયો જુઓ",80,150);PL=pill("YouTube પર: ભારત સેતુ ન્યૂઝ",124,60)
def bez(p,n=60): t=np.linspace(0,1,n)[:,None];a,b,c,d=[np.array(q,np.float32) for q in p];return (1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*d
PTS=bez([(905,1300),(1075,1375),(1030,1575),(690,1597)])
def arrow(fr,p,dx):
    n=max(2,int(len(PTS)*p));L=PTS[:n]+np.array([dx,0],np.float32);e=L[-1];v=L[-1]-L[-min(6,n)];v/=max(1e-3,np.linalg.norm(v));q=np.array([-v[1],v[0]]);tip=e+v*92
    for lw,g,c in((50,16,(255,255,255)),(28,0,(28,14,205))):
        cv2.polylines(fr,[(L*16).astype(np.int32)],False,c,lw,cv2.LINE_AA,4);tri=np.array([tip+v*g*1.6,e-v*8-v*g*.6+q*(58+g*1.3),e-v*8-v*g*.6-q*(58+g*1.3)]);cv2.fillPoly(fr,[(tri*16).astype(np.int32)],c,cv2.LINE_AA,4)
f0=one("a",3.2);k_=cv2.resize(f0[:,250:560],(135,240),interpolation=cv2.INTER_AREA);BG=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(k_,(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.45)
def endf(t):
    fr=BG.copy();yt=VAR=="yt";q=T.ov.copy()
    if yt: q[H-T.bh:]=0
    T.blit(fr,q,0,0);T.blit(fr,PT,-6,170);i=ease(t/.3)
    T.blit(fr,QB,(W-QB.shape[1])//2,(500 if yt else 470)-(1-i)*80,i);P=TH if yt else TB_;y=690 if yt else 660;T.blit(fr,P,(W-P.shape[1])//2,y+(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,y+P.shape[0]//2-r.shape[0]//2,ease((t-.2)/.25));j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,(1182 if yt else 1290)+(1-j)*60,j)
    if yt:
        if t>.75: arrow(fr,ease((t-.75)/.45),12*math.sin((t-1.2)*2*math.pi*1.5) if t>1.2 else 0)
    else: T.blit(fr,RP,(W-RP.shape[1])//2,1480,ease((t-.45)/.3))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov,0,0);T.blit(fr,PT,-6,170);T.watermark(fr,t);T.cards(fr,CD,t)
    if t>=6.4: T.blit(fr,RP,(W-RP.shape[1])//2,1640,ease((t-6.4)/.3))
if ST:
    o=[]
    for x in ST:
        if x>=qE: o.append(endf(x-qE));continue
        s=[s for s in SG if s[3]<=x<s[4]][0];tc=s[1]+(x-s[3])*s[2];fr=raw(s[0],one(s[0],tc),tc,x,s,"C");draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"sh_{VAR}.jpg",np.hstack([cv2.resize(x,(432,768),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32);S=sfx();VO=load("voice.wav")
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
put(fade(VO[:int(9.48*SR)]),0);a,b=(71.25,74.2) if VAR=="yt" else (9.72,10.85);put(fade(VO[int(a*SR):int(b*SR)]),qE+(.05 if VAR=="yt" else .3))
put(fade(bed(TOT,.05),.1,.3),0);put(S["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S["whoosh"],a,.7);put(S["ding"],a+.28,.7)
put(S["whoosh"],qE);put(S["stamp"],qE+.3,.7);put(S["ding"],qE+1.2,.9)
if VAR=="yt": put(S["ding"],qE+1.87,.7);put(S["ding"],qE+2.53,.7)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mix_{VAR}.wav"],input=M.tobytes())
out={"yt":"2_YouTube_Short_Mota_Pithadiya_Mandir_Chori_9x16.mp4","ig":"3_Instagram_Mota_Pithadiya_Mandir_Chori_9x16.mp4"}[VAR]
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mix_{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,draw,raw,w,"C")
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,TOT)
