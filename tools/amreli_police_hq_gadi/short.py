import sys
from sc import *
from repcard import rep
VAR="s";ST_T=[float(x) for x in sys.argv[1:]]
V=True;T=Theme(V,"અમરેલી, ગુજરાત");W,H=T.W,T.H
S_=sfx();VO=load("voice.wav");qE=7.75;EL=2.5;TOT=qE+EL;C_=T.card
SG=[("POL",0,1,0,2.05,0),("in",.3,.8,2.05,5.45,0),("dr",50.0,1,5.45,6.75,0),("Q",0,1,6.75,qE,0)]
CL={"in":"raw/in.mp4","dr":"raw/dr.mp4"}
CD=[(0,1.95,C_("પોલીસ પાસે જઈએ?",[("ચોરથી ",0),("બચવા",1)])),(2.15,3.7,C_("પોલીસનું જ ગ્રાઉન્ડ!",[("ગાડી ત્યાં ",0),("જમા હતી",1)])),(3.8,5.35,C_("સામાન ગાયબ?",[("ડ્રાઈવરનો ",0),("આક્ષેપ",1)])),(5.55,qE+.3,C_("જવાબ શું મળ્યો?",[("ફરિયાદ ",0),("કરવા ગયા, તો...",1)]))]
PO=cv2.imread("../repo/assets/stock/unsplash/police_officer_back.jpg")
f_=F(34,0);t_="પ્રતીકાત્મક ફોટો";l_=Image.new("RGBA",(int(tl(t_,f_))+44,56));ImageDraw.Draw(l_).rounded_rectangle((0,0,l_.width-1,55),10,fill=(30,30,36,215));ImageDraw.Draw(l_).text((l_.width/2,30),t_,font=f_,fill="white",anchor="mm");LB=np.array(l_)
def fill(im,z,cx,cy):
    h,w=im.shape[:2];ch=h/z;cw=ch*W/H
    if cw>w/z: cw=w/z;ch=cw*H/W
    x=np.clip(cx*w-cw/2,0,w-cw);y=np.clip(cy*h-ch/2,0,h-ch);k=W/cw;q=cv2.warpAffine(im,np.float32([[k,0,-x*k],[0,k,-y*k]]),(W,H),flags=cv2.INTER_AREA if k<.9 else cv2.INTER_CUBIC)
    return cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0) if k>1.2 else q
def bubble():
    im=shadowed(560,330,30,50);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,590,360),50,fill="white",outline=RED,width=8);d.text((310,205),"???",font=F(220),fill=RED,anchor="mm");return np.array(im)
BU=bubble()
def raw(cl,f,tc,t,s,mute):
    u=t-s[3]
    if cl in("POL","Q"):
        fr=fill(PO,1.12+.05*u,.52,.36);T.blit(fr,LB,36,545)
        if cl=="Q": T.blit(fr,BU,470,800,ease((u-.05)/.2))
        return fr
    if cl=="in": return cv2.convertScaleAbs(fill(f,1.12+.03*u,.55,.95),alpha=1.15,beta=6)
    y0,h=500,790;z=1.0+.03*u;h0,w0=f.shape[:2];ch=h0/z;cw=ch*1080/h;x=np.clip(.59*w0-cw/2,0,w0-cw);k=1080/cw
    fr=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(f[:,int(w0*.3):int(w0*.62)],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC),alpha=.6);q=cv2.warpAffine(f,np.float32([[k,0,-x*k],[0,k,0]]),(1080,h),flags=cv2.INTER_CUBIC);fr[y0:y0+h]=cv2.addWeighted(q,1.4,cv2.GaussianBlur(q,(0,0),3),-.4,0);cv2.rectangle(fr,(-20,y0-6),(1100,y0+h+6),(255,255,255),10);return fr
def play(S,part,sink):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1,_=s;n=int(round(t1*FPS))-i;it=frames(CL[cl],ss,n,sp) if cl in CL else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(cl,f,0,t,s,0)
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            keep=fr.copy() if j>=n-1 else None;draw(fr,part,t);sink(fr);i+=1
            if keep is not None: last=keep
        prev=last
def plate():
    f=F(150);g=F(44,0);a,b="અમરેલી","પોલીસ હેડક્વાર્ટર | જિલ્લો અમરેલી";w=int(max(tl(a,f),tl(b,g)))+70;h=290
    im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED)
    d.text((30+w/2+6,30+118),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+242),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate()
from repcard import rep
RP=np.array(rep(.95))
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im)
    f=F(100);d.text((W/2,565),"પૂરો વીડિયો જુઓ",font=F(112),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;p=30;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white")
    t=Image.open("1_YouTube_Long_Amreli_Police_HQ_Gadi_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m)
    return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="YouTube પર: ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
PL=pill()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
def pb(r): return shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)]
CH=shape(150,80,lambda d,k:d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve") or d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve"))
BG=None
def endf(t):
    global BG
    if BG is None:
        f=list(frames("raw/in.mp4",1.5,1))[0];q=fill(f,1.1,.5,.5);k=cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(k,(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.45,np.full((H,W,3),255,np.uint8),.55,0)
    fr=BG.copy();T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,10,195);i=ease(t/.35);T.blit(fr,EN,0,70+(1-i)*160,i)
    r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,980-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1305+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,CH,(W-150)//2,1475+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    T.blit(fr,RP,(W-RP.shape[1])//2,1610,ease((t-.45)/.3))
    return fr
def draw(fr,part,t):
    T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,10,195);T.watermark(fr,t);T.cards(fr,CD,t)
if ST_T:
    o=[]
    for x in ST_T:
        if x>=qE: o.append(endf(x-qE));continue
        for s in SG:
            if s[3]<=x<s[4]: break
        tc=s[1]+(x-s[3])*s[2];f=list(frames(CL[s[0]],tc,1))[-1] if s[0] in CL else None;fr=raw(s[0],f,tc,x,s,False);draw(fr,"C",x);o.append(fr)
    cv2.imwrite(f"st10{VAR}.jpg",np.hstack([cv2.resize(x,(W//3,H//3),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
def put(x,t,g=1): i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
put(fade(VO[0:int(7.72*SR)]),0);put(fade(VO[int(7.85*SR):int(9.02*SR)]),qE+.3)
put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9);None
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.5,.9);put(S_["ding"],qE+2.1,.6)
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",f"mixS{VAR}.wav"],input=M.tobytes())
e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",f"mixS{VAR}.wav","-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","2_YouTube_Short_Amreli_Police_HQ_Gadi_9x16.mp4"],stdin=subprocess.PIPE)
w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,"C",w)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();print(TOT,qE)
