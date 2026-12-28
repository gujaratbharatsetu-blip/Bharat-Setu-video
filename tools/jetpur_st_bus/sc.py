# ST bus accident scenes: route map with moving bus, 14 passengers, fare rise, song, three earlier accidents, question to minister, brake check sheet
from gfx import *
import math
W,H=1920,1080
RA="/home/claude/repo/"
def lab(t,z,c,b=1,sw=6):
    f=F(z,b);im=Image.new("RGBA",(int(tl(t,f))+50,int(z*1.9)));ImageDraw.Draw(im).text((im.width/2,im.height/2),t,font=f,fill=c,anchor="mm",stroke_width=sw,stroke_fill="white");return np.array(im)
def pill(t,z=42):
    f=F(z,0);w=int(tl(t,f))+56;h=int(z*1.76);im=shadowed(w,h,14,12);d=ImageDraw.Draw(im);d.rounded_rectangle((14,14,14+w,14+h),12,fill="white");d.rounded_rectangle((14,14,26,14+h),6,fill=RED);d.text((20+w/2,14+h/2+2),t,font=f,fill=DK,anchor="mm");return np.array(im)
def rgba(p,h):
    i=Image.open(p).convert("RGBA");i=i.crop(i.getchannel("A").point(lambda v:255*(v>40)).getbbox());i=i.resize((int(i.width*h/i.height),h),Image.LANCZOS);A=i.getchannel("A");q=Image.new("L",(i.width+40,i.height+40));q.paste(A,(20,20));g=np.array(q.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(1.5)));o=Image.fromarray(np.dstack([np.full(g.shape+(3,),255,np.uint8),g]));o.alpha_composite(i,(20,20));return np.array(o)
def tile(w,h,hot=0):
    im=shadowed(w,h,30,26);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),26,fill=RED if hot else "white");return im,d
def panel(e,l1,l2,hot,w=760,h=560):
    im,d=tile(w,h,hot);c="white" if hot else DK;x=30+w/2-(len(e)-1)*120
    for q in e: g=emoji(q,230);im.alpha_composite(g,(int(x-g.width/2),70));x+=240
    d.text((30+w/2,400),l1,font=F(82),fill=c,anchor="mm");d.text((30+w/2,510),l2,font=F(92),fill="white" if hot else RED,anchor="mm");return np.array(im)
def person(c,b=0):
    im=Image.new("RGBA",(130,190));d=ImageDraw.Draw(im);d.ellipse((38,6,92,60),fill=c);d.rounded_rectangle((20,68,110,180),30,fill=c)
    if b: d.rounded_rectangle((44,100,86,142),8,fill="white");d.rectangle((60,105,70,137),fill=RED);d.rectangle((49,116,81,126),fill=RED)
    return np.array(im)
def event(m,l,sub,sad=0,w=540,h=520):
    im,d=tile(w,h);d.rounded_rectangle((30,30,30+w,170),26,fill=DK if sad else RED);d.rectangle((30,140,30+w,170),fill=DK if sad else RED);d.text((30+w/2,104),m,font=F(78),fill="white",anchor="mm")
    for i,(t,z,c) in enumerate(l):
        f=F(z);
        while tl(t,f)>w-50: f=F(f.size-2)
        d.text((30+w/2,245+i*92),t,font=f,fill=c,anchor="mm")
    d.text((30+w/2,500),sub,font=F(42,0),fill=GR,anchor="mm");return np.array(im)
def sheet():
    w,h=860,690;im=shadowed(w,h,30,8);d=ImageDraw.Draw(im);d.rectangle((30,30,30+w,30+h),fill=(255,254,248));d.rectangle((30,30,30+w,160),fill=(16,66,140));d.text((30+w/2,100),"બસનું બ્રેક ચેકિંગ",font=F(74),fill="white",anchor="mm")
    for i,t in enumerate(("છેલ્લી તારીખ","કોણે તપાસી?","રિપોર્ટ શું હતો?")): y=265+i*165;d.text((75,y),t,font=F(56,0),fill=DK,anchor="lm");d.line((470,y+34,840,y+34),fill=(190,192,200),width=4)
    return np.array(im)
PTS=[("દીવ",625,942,1),("ઉના",643,908,1),("કોડીનાર",567,928,-1),("સોમનાથ",503,905,-1),("કેશોદ",473,811,-1),("જૂનાગઢ",517,762,1),("જેતપુર",550,711,1),("રાજકોટ",588,589,1)]
class Sc:
    def __init__(s,T,ms):
        s.T=T;s.ms=ms;y=np.linspace(0,1,H)[:,None];s.bg=np.zeros((H,W,3),np.uint8);s.bg[:]=(np.array((250,240,228))*(1-y)+np.array((246,247,248))*y)[:,None]
        s.L=[(lab(n,64 if n in("દીવ","રાજકોટ") else 78 if n=="જેતપુર" else 40,RED if n in("દીવ","રાજકોટ","જેતપુર") else DK,1 if n in("દીવ","રાજકોટ","જેતપુર") else 0)) for n,*_ in PTS]
        s.bus=np.array(emoji("🚌",96));s.boom=np.array(emoji("💥",190));k=2.0/ms.K;s.k=k
        cx,cy=ms.P+ms.K*560,ms.P+ms.K*765;s.M=np.float32([[k,0,W/2-cx*k],[0,k,440-cy*k]]);s.mp=cv2.warpAffine(ms.map,s.M,(W,H),borderMode=cv2.BORDER_CONSTANT,borderValue=(250,249,248))
        s.q=[(W/2+(x-560)*2.0,440+(yy-765)*2.0) for _,x,yy,_ in PTS]
        for i in range(7): cv2.line(s.mp,tuple(map(int,s.q[i])),tuple(map(int,s.q[i+1])),(176,176,182),9,cv2.LINE_AA)
        s.pg,s.pr,s.pd=person((108,122,146)),person(RED,1),person((196,150,84));s.t14=lab("14 મુસાફર",120,DK);s.t3=lab("3 મુસાફરને ઈજા",84,RED);s.td=lab("ડ્રાઈવર",50,DK,0);s.t4=lab("કુલ 4 ઈજાગ્રસ્ત",116,RED)
        s.fr=panel("🎫","એસ.ટી.નું ભાડું","3% વધ્યું!",1,900,560);s.jn=pill("જાન્યુઆરી 2026",54);s.up=np.array(emoji("📈",230))
        s.p1=panel("🎫💨","ભાડું દોડે","સડસડાટ રે!",0);s.p2=panel("🚌🛑","બ્રેક મૂકે","અધવચ્ચે વાટ રે!",1);s.n=[np.array(emoji(c,110)) for c in "🎵🎶"]
        s.ev=[event("જૂન",[("બસ સ્ટેન્ડમાં",66,DK),("મહિલાને અડફેટે લીધી",54,RED)],"જેતપુર બસ સ્ટેન્ડ"),event("ઓગસ્ટ",[("કારને ટક્કર",74,RED),("એસ.ટી. બસ અને કાર",52,DK)],"નવાગઢ રોડ"),event("સપ્ટેમ્બર",[("બાઈકચાલકનું મોત",62,RED),("એસ.ટી. અને બાઈક",54,DK)],"થાણા ગાલોલ પાસે",1)]
        s.eh=lab("જેતપુર પંથકમાં એસ.ટી.ના અકસ્માત, 2026",68,DK);s.src=lab("સંદર્ભ: સંદેશ, GSTV",34,GR,0,3)
        s.hs=rgba(RA+"assets/people/harsh_sanghavi_dycm_cutout.png",760);s.hn=pill("હર્ષ સંઘવી, નાયબ મુખ્યમંત્રી",52);s.hd=pill("વાહન વ્યવહાર ખાતું",46);s.sq=lab("સીધો સવાલ!",130,RED);s.q1=lab("?",420,RED)
        s.sh=sheet();s.qm=lab("?",110,RED);s.ff=lab("તપાસાઈ હતી, તો ફેલ કેમ?",96,RED);s.bs=np.array(emoji("🚌",330));s.mg=np.array(emoji("🔍",190))
    def p(s,im,cx,cy,k=1.,op=1.):
        if k<=.03 or op<=0:return
        if abs(k-1)>.004: im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR)
        s.T.blit(s.f,im,cx-im.shape[1]/2,cy-im.shape[0]/2,op)
    def route(s,u,tj):
        s.f=s.mp.copy();g=min(1,max(0,u-.15)/(tj-.15));g=g*g*(3-2*g);q=np.array(s.q[:7]);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];z=g*d[-1];x,y=np.interp(z,d,q[:,0]),np.interp(z,d,q[:,1])
        P=[p for p,e in zip(s.q[:7],d) if e<z]+[(x,y)];cv2.polylines(s.f,[(np.array(P)*16).astype(np.int32)],False,(28,14,178),13,cv2.LINE_AA,4)
        for i,((n,_,_,sd),(a,b)) in enumerate(zip(PTS,s.q)):
            on=i==7 or d[min(i,6)]<=z+1;r=15 if i in(0,6,7) else 9;cv2.circle(s.f,(int(a),int(b)),r+4,(255,255,255),-1,cv2.LINE_AA);cv2.circle(s.f,(int(a),int(b)),r,(28,14,178) if on and i<7 else (120,120,126),-1,cv2.LINE_AA)
            im=s.L[i];s.p(im,a+sd*(im.shape[1]/2+(48 if i==6 else 14)),b)
        if u<tj: s.p(s.bus,x,y-44+3*math.sin(u*22))
        else: v=u-tj;s.p(s.boom,x+4*math.sin(v*40)*math.exp(-v*5),y-20,ease(v/.18)*(1+.06*math.sin(v*9)))
        return s.f
    def seats(s,u,a,b,c):
        s.f=s.bg.copy();s.p(s.t14,960,130,ease(u/.3))
        for i in range(14):
            x,y=420+(i%7)*155,335+(i//7)*215;k=ease((u-.1-i*.05)/.25);h=u>a+(i-4)*.12 and i in(4,5,6)
            s.p(s.pr if h else s.pg,x,y,k*(1+.14*math.exp(-max(0,u-a-(i-4)*.12)*7) if h else 1))
        k=ease((u-.9)/.25);s.p(s.pr if u>b else s.pd,1580,430,1.25*k*(1+.14*math.exp(-max(0,u-b)*7) if u>b else 1));s.p(s.td,1580,590,k)
        if u>c: s.p(s.t4,960,800,ease((u-c)/.25)*(1+.02*math.sin(u*6)))
        elif u>a: s.p(s.t3,960,800,ease((u-a)/.25))
        return s.f
    def fare(s,u,t):
        s.f=s.bg.copy();s.p(s.jn,960,105,ease(u/.3));s.p(s.fr,960,500,ease((u-.1)/.3)*(1+.05*math.exp(-max(0,u-t)*6)*(u>t)));i=ease((u-t)/.4) if u>t else 0;s.p(s.up,1600,640-190*i,i);s.p(s.up,320,640-190*i,i);return s.f
    def song(s,u,t2):
        s.f=s.bg.copy();b=lambda q:.9*(1+.035*abs(math.sin(q*6.3)))
        for j in range(6): ph=(u*.45+j*.17)%1;s.p(s.n[j%2],150+j*325+30*math.sin(u*3+j),900-ph*860,1,math.sin(ph*math.pi)*.9)
        s.p(s.p1,500,520+12*math.sin(u*6.3),ease(u/.3)*b(u))
        if u>t2: s.p(s.p2,1380,520-12*math.sin(u*6.3),ease((u-t2)/.3)*b(u+.2))
        return s.f
    def past(s,u,t):
        s.f=s.bg.copy();s.p(s.eh,960,240,ease(u/.3))
        for i,x in enumerate(t):
            if u>x: j=ease((u-x)/.4);s.p(s.ev[i],370+i*590,600+260*(1-j),1,j)
        s.p(s.src,1640,940,ease((u-t[0])/.4),1);return s.f
    def ask(s,u,t):
        s.f=s.bg.copy();i=ease(u/.45);s.p(s.hs,560-600*(1-i),540,1);s.p(s.hd,560,790,ease((u-.5)/.3));s.p(s.hn,560,900,ease((u-1.3)/.3))
        s.p(s.q1,1330,420,ease((u-.8)/.4)*(1+.03*math.sin(u*5)))
        if u>t: s.p(s.sq,1330,780,ease((u-t)/.2)*(1+.12*math.exp(-(u-t)*6)))
        return s.f
    def check(s,u,t):
        s.f=s.bg.copy();s.p(s.bs,380,470,ease(u/.3));s.p(s.mg,380+130*math.cos(u*2.2),500+60*math.sin(u*2.2),ease((u-.2)/.3));s.p(s.sh,1150,430+400*(1-ease(u/.4)),1)
        for i in range(3): s.p(s.qm,1310,312+i*165,ease((u-.9-i*.35)/.2))
        if u>t: s.p(s.ff,960,900,ease((u-t)/.25)*(1+.02*math.sin(u*7)))
        return s.f
