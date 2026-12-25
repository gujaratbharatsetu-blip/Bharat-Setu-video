# BHARAT SETU: Rajkot Aji Dam Chokdi TRB viral video, 25 Dec 2026.  python3 k.py 169|short [still times]
import sys,os
from gfx import *
from repcard import rep
MODE=sys.argv[1];STILL=[float(x) for x in sys.argv[2:]];V=MODE=="short";T=Theme(V,"આજીડેમ, રાજકોટ" if V else "આજીડેમ ચોકડી, રાજકોટ");W,H=T.W,T.H;C=T.card
AL,IN,V0=7.72,4.3,8.05;B=lambda v:v-V0;END=B(98.8);TOT=AL+IN+END+5.3;O=AL+IN
def cimg(im,x,y,a): im.alpha_composite(a,(int(x),int(y)))
# ---------- footage
MX=[0,3,4.5,5.5,6.5,8,9,9.9,10.2,10.5,10.8,11.1,11.4,11.6,11.75,12.0,12.4]
MF=[.4,.4,.12,.33,.48,.5,.45,.45,.53,.51,.49,.42,.31,.2,.13,.1,.2]
def foot(f,tc,z,mute):
    if V: return T.fit(f,float(np.interp(tc,MX,MF)),.5 if z<=1 else 0,z,mute)
    return T.fit(f,.5 if z<1.03 else float(np.clip(np.interp(tc,MX,MF),.3,.6)),.5,z,mute)
def clip(ss,n,sp):
    if sp<.75 and 7.65<=ss and ss+n/30*sp<12.4: return frames("raw/slow.mp4",ss-7.6,n,sp)
    return frames("raw/t60.mp4",ss,n,sp)
GFX=("MAP","HERO","FEB","CP","HM","MLA","RULE")
SA=[("f",10.35,.6,0,1.38,1.06),("f",11.05,.35,1.38,2.62,1.06),("f",10.5,.42,2.62,5.35,1.12),("f",11.2,.28,5.35,6.42,1.2),("f",9.3,.6,6.42,AL,1)]
SC=[("MAP",0,1,0,B(10.6),1),("f",.3,1.1,B(10.6),B(13.8),1),("f",4.6,.95,B(13.8),B(18.25),1),("f",9.9,.6,B(18.25),B(19.6),1),("HERO",0,1,B(19.6),B(23.75),1),("f",10.3,.45,B(23.75),B(26.65),1.04),
("f",7.9,.62,B(26.65),B(29.45),1.0),("f",11.0,.28,B(29.45),B(33.2),1.04),("f",5.2,.9,B(33.2),B(35.4),1),("FEB",0,1,B(35.4),B(44.25),1),("f",9.0,.6,B(44.25),B(47.0),1),
("CP",0,1,B(47.0),B(54.6),1),("HM",0,1,B(54.6),B(64.25),1),("MLA",0,1,B(64.25),B(71.4),1),("f",6.2,.95,B(71.4),B(73.0),1),("RULE",0,1,B(73.0),B(84.6),1),
("f",10.2,.42,B(84.6),B(87.5),1.05),("f",11.0,.22,B(87.5),B(89.45),1.1),("f",8.0,.8,B(89.45),B(91.1),1),("f",9.6,.75,B(91.1),B(93.6),1),("f",4.3,.9,B(93.6),B(96.0),1),("f",10.4,.44,B(96.0),END,1)]
D=lambda a,b,*r:(B(a),B(b),C(*r))
LA=[(0,1.34,C("પગ પગથિયે!",[("આજીડેમ ચોકડી, ",1),("રાજકોટ",0)])),(1.42,2.58,C("હાથ બારી પર!",[("જુઓ ",0),("સાહેબનો અંદાજ",1)])),(2.72,5.3,C("સાહેબ છે કોણ?",[("પોલીસ, ",0),("કે પોલીસના મદદગાર?",1)])),(5.42,6.38,C("સત્તા કોની?",[("જવાબ ",0),("ચોંકાવશે",1)])),(6.48,AL+1,C("પૂરો અહેવાલ",[("જવાબ માટે ",0),("જુઓ",1)]))]
LC=[D(8.3,10.5,"આજીડેમ ચોકડી",[("પુલ પર, ",0),("રાજકોટ",1)]),D(10.8,13.7,"આજે વાયરલ!",[("જાગૃત નાગરિકે ",0),("ઉતાર્યો વિડિયો",1)]),D(14.0,18.15,"TRB જવાનનું ચેકિંગ?",[("વાયરલ કરનાર ",0),("નાગરિકનો દાવો",1)]),D(18.4,19.5,"અંદાજ તો જુઓ!",[("આજીડેમ ચોકડીના ",0),("પુલ પર",1)]),
D(26.9,29.35,"ખાખી પણ હાજર!",[("થોડે દૂર ",0),("ખાખી વર્દીમાં એક ભાઈ",1)]),D(29.65,33.0,"ચેકિંગ કોણ કરે છે?",[("ખાખી, ",0),("કે ખાખીના મદદગાર?",1)]),D(33.45,35.3,"આ નવું નથી!",[("આ જ ચોકડી, ",0),("જૂની ફરિયાદ",1)]),D(44.4,46.9,"ચોકડી એની એ જ!",[("ફક્ત ",0),("વિડિયો બદલાયો",1)]),
D(71.7,72.9,"હવે નિયમ સાંભળો",[("TRB જવાનની ",0),("સત્તા કેટલી?",1)]),D(84.8,87.4,"દાવો સાચો હોય તો?",[("સવાલ ",0),("સીધો છે",1)]),D(87.6,89.4,"જવાનને ખબર નથી?",[("નિયમ ",0),("કોઈએ શીખવ્યો નથી?",1)]),D(89.55,91.0,"સાહેબોને યાદ નથી?",[("નિયમ તો ",0),("પોલીસનો જ છે!",1)]),D(91.25,93.5,"તપાસ કરો!",[("અને જનતાને ",0),("જવાબ આપો",1)]),D(93.8,95.9,"કોમેન્ટમાં લખજો",[("તમને ",0),("શું લાગે છે?",1)])]
# satire "property paper"
def paper(k):
    w,h=1180,330;im,d,p=base(w,h);d.rounded_rectangle((p,p,p+w,p+90),22,fill=RED);d.rectangle((p,p+60,p+w,p+90),fill="white");d.text((p+w/2,p+34),"મિલકતનો ઉતારો (કટાક્ષ)",font=F(42),fill="white",anchor="mm")
    for i,(a,b) in enumerate((("મિલકત:","આજીડેમ ચોકડીનો આખો પુલ"),("માલિક:","કાળા ચશ્માંવાળા સાહેબ?"))[:k]):
        y=p+135+i*105;d.text((p+50,y+20),a,font=F(50,0),fill=GR,anchor="lm");d.text((p+250,y+20),b,font=F(62),fill=RED if i else DK,anchor="lm")
    return im
ST=[] if V else [States(T,[paper(k) for k in(0,1,2)],[B(23.85),B(24.3),B(25.2)],B(26.6))]
def chip(t):
    f=F(32,0);w=int(tl(t,f))+44;im=Image.new("RGBA",(w,54));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,53),13,fill=(20,20,26,205));d.text((w/2,29),t,font=f,fill="white",anchor="mm");return np.array(im)
CH=chip("વાયરલ વિડિયો, ભારત સેતુ પુષ્ટિ કરતું નથી")
# ---------- full-screen graphics (16:9)
def blurbg(p,white):
    f=cv2.imread(p);k=cv2.resize(f,(240,135),interpolation=cv2.INTER_AREA);k=cv2.cvtColor(cv2.cvtColor(k,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);b=cv2.resize(cv2.GaussianBlur(k,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC);return cv2.addWeighted(b,.25,np.full_like(b,255),.75,0) if white else cv2.addWeighted(b,.25,np.full_like(b,60),.28,0)
def layer(fn):
    im=Image.new("RGBA",(W,H));fn(im,ImageDraw.Draw(im));return np.array(im)
class Build:
    """background plus layers that arrive one by one: (time, array, mode)"""
    def __init__(s,bg,L): s.bg=bg;s.L=[]; s.pre={};s.set(L)
    def set(s,L):
        for t,a,m in L:
            ys,xs=np.where(a[...,3]>0);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;s.L.append((B(t),a[y0:y1,x0:x1],x0,y0,m))
    def frame(s,t):
        fr=s.bg.copy()
        for i,(a,im,x,y,m) in enumerate(s.L):
            if t<a: continue
            u=ease((t-a)/.38)
            if u>=1: 
                T.blit(fr,im,x,y);continue
            if m=="pop":
                z=1.5-.5*u;q=cv2.resize(im,None,fx=z,fy=z);T.blit(fr,q,x+im.shape[1]/2-q.shape[1]/2,y+im.shape[0]/2-q.shape[0]/2,u)
            else: T.blit(fr,im,x+{"L":-1,"R":1}.get(m,0)*(1-u)*400,y+(m=="U")*(1-u)*90,u)
        return fr
def fitf(s,z,mw,b=1):
    while tl(s,F(z,b))>mw: z-=2
    return F(z,b)
def box(d,im,x,y,w,h,red=1):
    s=shadowed(w,h,30,22);im.alpha_composite(s,(x-30,y-30));d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),22,fill="white")
    if red: d.rounded_rectangle((x,y,x+18,y+h),9,fill=RED)
    return d
def name(im,x,y,w,a,b,k="સીધો સવાલ"):
    d=box(None,im,x,y,w,190);d.rounded_rectangle((x+36,y-34,x+36+tl(k,F(36,0))+44,y+30),12,fill=RED);d.text((x+58,y),k,font=F(36,0),fill="white",anchor="lm");d.text((x+w/2+9,y+82),a,font=fitf(a,72,w-80),fill=DK,anchor="mm");d.text((x+w/2+9,y+152),b,font=fitf(b,44,w-80,0),fill=RED,anchor="mm")
if not V:
    WB,DB=blurbg("h341.png",1),blurbg("h341.png",0)
    ov=np.array(shadowed(10,10))
    def feb(i):
        def f(im,d):
            t=lambda y,s,z,c,b=1:d.text((W/2,y),s,font=F(z,b),fill=c,anchor="mm")
            [lambda:t(150,"ફેબ્રુઆરી 2026",84,(255,214,90)),lambda:t(290,"ટ્રાફિક વોર્ડનનો વિડિયો વાયરલ",76,"white"),lambda:(t(480,"ઉઘરાણાના આક્ષેપ!",150,(255,95,105)),t(590,"આક્ષેપ હતા, સાબિત થયા નથી",40,(190,190,198),0)),lambda:(d.line((W/2-420,665,W/2+420,665),fill=(150,150,158),width=3),t(760,"15 જેટલાં ગામના લોકો",92,"white"),t(870,"કમિશનર કચેરી સુધી ગયા હતા",66,(215,215,220),0)),lambda:t(970,"સ્ત્રોત: GSTV, 2 ફેબ્રુઆરી 2026",36,(170,170,178),0)][i]()
        return layer(f)
    FEB=Build(DB,[(35.5,feb(0),"pop"),(35.5,feb(4),""),(36.9,feb(1),"U"),(39.4,feb(2),"pop"),(41.3,feb(3),"U")])
    c_=Image.fromarray(cv2.cvtColor(cv2.imread("cp_cut.png",-1),cv2.COLOR_BGRA2RGBA));c_=c_.crop((60,0,1126,1010));a_=np.array(c_);al=np.clip((a_[...,3].astype(np.float32)-110)/110,0,1);yy,xx=np.mgrid[:al.shape[0],:al.shape[1]];al[(xx<130)&(yy<700)]*=0
    a_[...,3]=(al*255).astype(np.uint8);c_=Image.fromarray(a_).resize((int(1066*.92),int(1010*.92)),Image.LANCZOS)
    def cpman(im,d): cimg(im,20,H-T.bh-c_.height+8,c_)
    def cpname(im,d): name(im,960,300,900,"બ્રજેશકુમાર ઝા","પોલીસ કમિશનર, રાજકોટ શહેર")
    RX0,RX1,RY=1030,1790,770
    def road(im,d):
        d=box(d,im,960,570,900,400,0);d.line((RX0,RY,RX1,RY),fill=(75,75,82),width=46)
        for x in range(RX0+10,RX1-20,70): d.line((x,RY,x+36,RY),fill="white",width=5)
        d.text((RX0-30,RY+80),"આજીડેમ પુલ",font=F(42,0),fill=DK,anchor="lm");d.text((RX1+30,RY+80),"કમિશનર કચેરી",font=F(42,0),fill=DK,anchor="rm");e=emoji("🏢",104);im.alpha_composite(e,(RX1-52,RY-140));d.text((RX0-30,RY+158),"કટાક્ષ ગ્રાફિક",font=F(30,0),fill=GR,anchor="lm")
        d.text((1410,622),"વિડિયો ક્યાં પહોંચ્યો?",font=F(56),fill=RED,anchor="mm")
    def stop(im,d):
        e=emoji("🚧",120);im.alpha_composite(e,(1500,RY-105));d.rounded_rectangle((1370,RY+118,1370+380,RY+188),14,fill=RED);d.text((1560,RY+155),"ચેકિંગ માટે રોક્યો!",font=fitf("ચેકિંગ માટે રોક્યો!",46,345),fill="white",anchor="mm")
    CPB=Build(WB,[(47.0,layer(cpman),"L"),(47.4,layer(cpname),"R"),(49.6,layer(road),"U"),(52.9,layer(stop),"pop")]);PH=np.array(emoji("📱",92))
    def cpf(t):
        fr=CPB.frame(t);v=t+V0
        if v>50: u=ease((v-50)/3.0)*.0+min(1,max(0,(v-50)/2.8));u=u*u*(3-2*u);T.blit(fr,PH,RX0-20+(1395-RX0)*u,RY-78+(4*np.sin(v*14) if u<1 else 0),min(1,(v-50)/.3))
        return fr
    def hname(im,d): name(im,330,110,1000,"હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી અને ગૃહમંત્રી, ગુજરાત")
    def hq(im,d):
        d=box(d,im,110,390,820,330);e=emoji("🎖️",130);im.alpha_composite(e,(170,490));d.text((590,500),"“ખરા સૈનિક”",font=F(92),fill=RED,anchor="mm");d.text((590,620),"TRB જવાનો માટે કહ્યું હતું",font=F(46,0),fill=GR,anchor="mm")
    def hpay(im,d):
        d=box(d,im,990,390,820,330);d.text((1409,450),"દૈનિક માનદ વેતન",font=F(50,0),fill=GR,anchor="mm")
    def hnum(n):
        def f(im,d): d.text((1409,570),f"₹{n}",font=F(190),fill=RED,anchor="mm");d.text((1409,680),"પહેલાં ₹300, હવે ₹450",font=F(42,0),fill=DK,anchor="mm")
        return layer(f)
    def hask(im,d):
        d.rounded_rectangle((160,770,1760,925),26,fill=RED);s="પણ સૈનિકને એની સરહદ કોણ બતાવશે?";d.text((960,850),s,font=fitf(s,84,1520),fill="white",anchor="mm")
    def hsrc(im,d): d.text((960,975),"જાન્યુઆરી 2026ની જાહેરાત",font=F(34,0),fill=GR,anchor="mm")
    HMB=Build(WB,[(54.7,layer(hname),"L"),(54.7,layer(hsrc),""),(57.0,layer(hq),"L"),(59.2,layer(hpay),"R"),(61.95,layer(hask),"pop")]);HN={}
    def hmf(t):
        fr=HMB.frame(t);v=t+V0
        if v>59.45:
            n=300+int(150*ease((v-59.45)/1.1))//5*5
            if n not in HN: HN.clear();HN[n]=hnum(n)
            T.blit(fr,HN[n],0,0,min(1,(v-59.45)/.2))
        return fr
    def mname(im,d): name(im,330,110,1000,"ધારાસભ્ય સાહેબ","આજીડેમ ચોકડી વિસ્તાર, રાજકોટ")
    def mrow(y,e,a,b,col,ok):
        def f(im,d):
            d=box(d,im,230,y,1460,230);g=emoji(e,140);im.alpha_composite(g,(290,y+45));d.text((490,y+75),a,font=F(56,0),fill=GR,anchor="lm");d.text((490,y+158),b,font=F(80),fill=col,anchor="lm")
            if ok: d.line([(1500,y+120),(1545,y+165),(1630,y+65)],fill=(24,140,70),width=24,joint="curve")
            else: d.text((1565,y+118),"?",font=F(190),fill=RED,anchor="mm")
        return layer(f)
    MLB=Build(WB,[(64.4,layer(mname),"L"),(66.6,mrow(400,"🗳️","મત માગવા","આ ચોકડીએથી નીકળ્યા હશો!",DK,1),"L"),(69.35,mrow(690,"❓" if 0 else "🎤","જવાબ માગવા","ક્યારે નીકળશો?",RED,0),"R")])
    def rh(im,d): d.text((800,95),"TRB જવાનની સત્તા કેટલી?",font=F(84),fill=RED,anchor="mm");d.text((800,190),"ગુજરાત પોલીસે પોતે જ કહ્યું હતું",font=F(50,0),fill=GR,anchor="mm")
    def rr(i,e,a,ok=0):
        y=250+i*165+(20 if ok else 0)
        def f(im,d):
            d=box(d,im,200,y,1520,146,0);g=emoji(e,96);im.alpha_composite(g,(245,y+int(73-g.height/2)));d.text((385,y+76),a,font=fitf(a,68,1080),fill=(20,120,60) if ok else DK,anchor="lm");x,z=1610,y+73
            if ok: d.line([(x-48,z),(x-14,z+36),(x+50,z-40)],fill=(24,140,70),width=22,joint="curve")
            else: d.ellipse((x-56,z-56,x+56,z+56),fill=RED);d.line((x-26,z-26,x+26,z+26),fill="white",width=17);d.line((x+26,z-26,x-26,z+26),fill="white",width=17)
        return layer(f)
    def rs(im,d): d.text((960,982),"સ્ત્રોત: ગુજરાત પોલીસની પોસ્ટ, નવેમ્બર 2023 (TV9 ગુજરાતી)",font=F(34,0),fill=GR,anchor="mm")
    RUB=Build(WB,[(73.05,layer(rh),"U"),(73.05,layer(rs),""),(76.2,rr(0,"🚗","વાહન ચેક કરી શકે નહીં"),"R"),(78.1,rr(1,"📄","કાગળ તપાસી શકે નહીં"),"R"),(79.85,rr(2,"🧾","મેમો આપી શકે નહીં"),"R"),(81.75,rr(3,"🚦","ટ્રાફિકમાં પોલીસને મદદ",1),"U")])
    MapScene.PIN=(584,601);ms=MapScene(T)
    hero=cv2.imread("h341.png")
    HS=[(19.95,552,957,1080,800,"પગ ગાડીના પગથિયે",75),(21.3,510,454,1080,560,"હાથ બારી પર",62),(22.35,655,176,1080,320,"આંખે કાળા ચશ્માં",62)]
    LB=[]
    for *_,s,r in HS:
        f=F(64);w=int(tl(s,f))+80;im=shadowed(w,120,30,18);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,150),18,fill="white");d.rounded_rectangle((30,30,46,150),8,fill=RED);d.text((38+w/2,94),s,font=f,fill=RED,anchor="mm");LB.append(np.array(im))
    s_=1920/1113;hb=cv2.warpAffine(hero,np.float32([[s_,0,0],[0,s_,-94*s_]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);hb=cv2.addWeighted(hb,1.45,cv2.GaussianBlur(hb,(0,0),3),-.45,0)
    m_=np.clip((np.arange(W)-760)/300,0,1)[None,:,None].astype(np.float32);hb=(hb*(1-.45*m_)).astype(np.uint8)
    def herof(t):
        fr=hb.copy();v=t+V0
        for (a,x,y,lx,ly,_,r),L in zip(HS,LB):
            if v<a: continue
            i=ease((v-a)/.3);q=int(r*(2.2-1.2*i)*(1+.04*np.sin(v*8)));cv2.line(fr,(x+int(r*.9),y),(int(x+r+(lx-x-r)*i),int(y+(ly-y)*i)),(255,255,255),6,cv2.LINE_AA)
            for c,w in(((255,255,255),13),((30,16,215),8)): cv2.circle(fr,(x,y),q,c,w,cv2.LINE_AA)
            T.blit(fr,L,lx-30+(1-i)*300,ly-90,i)
        return fr
RP=np.array(rep(1.0));RT=B(96.1)
def endcard():
    e=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(e);L=Image.open(R+"assets/brand/BharatSetu_Logo_MerryChristmas_SantaHat.png").convert("RGBA");L=L.crop(L.getbbox());L.thumbnail((600,480),Image.LANCZOS)
    y=34;e.paste(L,((W-L.width)//2,y),L);y+=L.height+45;d.text((W/2,y),"તમારા વિસ્તારના સ્થાનિક સમાચાર માટે",font=F(52,0),fill=GR,anchor="mm");y+=105
    f=F(58,0);t="ફોલો કરો: ભારત સેતુ ન્યૂઝ";w=tl(t,f)/2+50;d.rounded_rectangle((W/2-w,y-62,W/2+w,y+62),24,fill=RED);d.text((W/2,y+4),t,font=f,fill="white",anchor="mm")
    y+=120;d.text((W/2,y),"જાહેરાત માટે સંપર્ક કરો",font=F(42,0),fill=GR,anchor="mm");y+=68;d.text((W/2,y),"9326358974",font=F(64,0),fill=RED,anchor="mm")
    d.rectangle((0,0,W,14),fill=RED);d.rectangle((0,H-14,W,H),fill=RED);return np.array(e)[...,::-1].copy()
KX=[7.9,8.2,8.5,8.8,9.1,9.4,9.65];KP=None
if os.path.exists("kh.npy"): KP=np.load("kh.npy")
def raw(s,f,tc,t,mute):
    g=s[0]
    if g=="MAP": return ms.frame(t,s[3],s[4])
    if g=="HERO": return herof(t)
    if g=="FEB": return FEB.frame(t)
    if g=="CP": return cpf(t)
    if g=="HM": return hmf(t)
    if g=="MLA": return MLB.frame(t)
    if g=="RULE": return RUB.frame(t)
    q=foot(f,tc,s[5],mute)
    if KP is not None and not V and s[1]==7.9:
        x=np.interp(tc,KP[:,0],KP[:,1])*W;y=np.interp(tc,KP[:,0],KP[:,2])*H;r=int(np.interp(tc,KP[:,0],KP[:,3])*H*(1+.05*np.sin(t*8)))
        for c,w in(((255,255,255),13),((30,16,215),8)): cv2.ellipse(q,(int(x),int(y)),(int(r*.62),r),0,0,360,c,w,cv2.LINE_AA)
    return q
def draw(fr,part,t,s):
    G=t if part=="A" else O+t;T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,G);foot_=s[0]=="f"
    if foot_: T.watermark(fr,G)
    if foot_ or s[0]=="HERO": T.blit(fr,CH,30,26)
    if part=="A" and not V and t<2.62: cardshift(fr,t)
    else: T.cards(fr,LA if part=="A" else LC,t)
    if part=="C":
        for q in ST: q.draw(fr,t)
        if t>=RT: i=ease((t-RT)/.35);T.blit(fr,RP,(W-RP.shape[1])//2-(1-i)*900,H-T.bh-RP.shape[0]-22,i)
def cardshift(fr,t):
    for a,b,im in LA[:2]:
        if a<=t<b: i=1 if a==0 else ease((t-a)/.3);T.blit(fr,im,1010+(1-i)*600,H-T.bh-im.shape[0]-22,i)
def play(S,part,sink,dr=None):
    prev=None;i=0
    for s in S:
        cl,ss,sp,t0,t1,_=s;n=int(round(t1*FPS))-i;it=clip(ss,n,sp) if cl not in GFX else (None for _ in range(n))
        for j,f in enumerate(it):
            t=i/FPS;fr=raw(s,f,ss+j/FPS*sp,t,part=="A" and not V)
            if prev is not None and j<5: fr=cv2.addWeighted(fr,(j+1)/6,prev,1-(j+1)/6,0)
            if j>=n-1: last=fr.copy()
            (dr or draw)(fr,part,t,s);sink(fr);i+=1
        prev=last
def still(s,x,mute=False):
    tc=s[1]+(x-s[3])*s[2];f=None if s[0] in GFX else list(frames("raw/t60.mp4",max(0,tc-.02),1))[-1];return raw(s,f,tc,x,mute)
def mixer(TOT):
    M=np.zeros((int(TOT*SR)+SR,2),np.float32)
    def put(x,t,g=1): i=int(max(0,t)*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
    return M,put
def fade(x,a=.01,b=.04):
    x=x.copy();i,j=int(a*SR),int(b*SR);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def enc(M,TOT,wav,out):
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0",wav],input=M[:int(TOT*SR)].tobytes())
    return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","30","-i","-","-i",wav,"-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","tmp_"+out],stdin=subprocess.PIPE)
if MODE=="169" and __name__=="__main__":
    EC=endcard()
    if STILL:
        o=[]
        for x in STILL:
            part,t=("A",x) if x<AL else ("C",x-V0)
            if part=="C" and t>=END: o.append(EC);continue
            s=[s for s in(SA if part=="A" else SC) if s[3]<=t<s[4]][0];fr=still(s,t,part=="A");draw(fr,part,t,s);o.append(cv2.resize(fr,(640,360),interpolation=cv2.INTER_AREA))
        o=[cv2.resize(q,(640,360)) for q in o]
        while len(o)%3: o.append(o[0]*0)
        cv2.imwrite("st.jpg",np.vstack([np.hstack(o[i:i+3]) for i in range(0,len(o),3)]));sys.exit()
    M,put=mixer(TOT);S=sfx();vo=load("voice.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)])
    put(vs(0,AL-.05),0);put(load(R+"assets/brand/BharatSetu_RedIntro_16x9.mp4"),AL);put(vs(V0-.03,98.75),O-.03);put(load(R+"assets/brand/closing_voice.wav"),O+END,1.9);put(S["ding"],O+END+1.2,.6)
    put(fade(bed(AL,.05),.3,.3),0);put(fade(bed(TOT-O,.05),.4,.6),O);put(S["stamp"],0,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for i,(a,_,_) in enumerate(LC): put(S["whoosh"],O+a);put(S["stamp" if i in(2,5,6,12) else "ding"],O+a+.28,.9)
    for bb in(FEB,CPB,HMB,MLB,RUB):
        for a,_,_,_,m in bb.L:
            if m: put(S["whoosh"],O+a,.8);put(S["stamp" if m in("pop","R") else "ding"],O+a+.2,.9)
    for h in HS: put(S["whoosh"],O+B(h[0]),.7);put(S["ding"],O+B(h[0])+.25,.8)
    for q in ST:
        put(S["whoosh"],O+q.times[0])
        for x in q.times[1:]: put(S["stamp"],O+x)
    for n in range(6): put(S["ding"],O+B(59.5)+n*.16,.35)
    put(S["whoosh"],O+RT);put(S["ding"],O+RT+.3)
    out="1_YouTube_Long_Ajidem_TRB_16x9.mp4";e=enc(M,TOT,"mix.wav",out);w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes())
    play(SA,"A",w);e.stdin.write(subprocess.run(["ffmpeg","-v","error","-i",R+"assets/brand/BharatSetu_RedIntro_16x9.mp4","-vf",f"fps=30,scale={W}:{H}","-frames:v","129","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE).stdout)
    play(SC,"C",w)
    for _ in range(int(5.3*FPS)): w(EC)
    e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,round(TOT,2))
