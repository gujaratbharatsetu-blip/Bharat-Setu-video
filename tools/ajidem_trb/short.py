import sys;ST_=[float(x) for x in sys.argv[1:]];sys.argv=["k.py","short"]
from k import *
S_=sfx();VO=load("voice.wav");qE=6.45;EL=3.55;TOT=qE+EL
SG=[("f",10.35,.6,0,1.38,1.0),("f",10.85,.2,1.38,2.62,1.1),("f",10.5,.42,2.62,5.35,1.0),("f",10.95,.15,5.35,qE,1.14)]
CD=[(0,1.34,C("પગ પગથિયે!",[("ગાડીના ",0),("પગથિયે",1)])),(1.42,2.58,LA[1][2]),(2.72,5.3,LA[2][2]),(5.42,qE+.3,C("સત્તા કોની?",[("જવાબ ",0),("પૂરા અહેવાલમાં",1)]))]
def plate():
    f=F(118);g=F(46,0);a,b="આજીડેમ ચોકડી","તાલુકો-જિલ્લો રાજકોટ";f=fitf(a,118,640);w=int(max(tl(a,f),tl(b,g)))+66;h=250;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((30+w/2+6,30+100),a,font=f,fill=RED,anchor="mm");d.text((30+w/2+6,30+202),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate();RP_=np.array(rep(.95));CH2=CH
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);s="આજીડેમનો પૂરો વીડિયો જુઓ";d.text((W/2,565),s,font=fitf(s,84,1000),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white");t=Image.open("1_YouTube_Long_Ajidem_TRB_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="YouTube પર: ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
PL=pill()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)];AR=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
q=T.fit(cv2.imread("h341.png"),.28,.5,1.);BG=cv2.addWeighted(cv2.resize(cv2.GaussianBlur(cv2.resize(q,(135,240),interpolation=cv2.INTER_AREA),(0,0),5),(W,H),interpolation=cv2.INTER_CUBIC),.4,np.full((H,W,3),255,np.uint8),.6,0)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,8,195);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160+20,i);r=PB[int(round(6+6*np.sin(t*6.9)))];T.blit(fr,r,540-r.shape[1]//2,930-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1265+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR,(W-150)//2,1435+n*58+14*np.sin(t*8.8),ease((t-.6)/.2)*(.55+.45*np.sin(t*8.8-n*1.1)))
    T.blit(fr,RP_,(W-RP_.shape[1])//2,1605,ease((t-.45)/.3));return fr
def dr(fr,part,t,s): T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,8,195);T.blit(fr,CH2,(W-CH2.shape[1])//2,1735);T.cards(fr,CD,t)
if ST_:
    o=[]
    for x in ST_:
        if x>=qE: o.append(endf(x-qE));continue
        s=[s for s in SG if s[3]<=x<s[4]][0];fr=still(s,x);dr(fr,"C",x,s);o.append(fr)
    cv2.imwrite("sts.jpg",np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M,put=mixer(TOT);put(fade(VO[:int(6.42*SR)]),0);put(fade(VO[int(6.48*SR):int(7.6*SR)]),qE+.12);put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.28,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.5,.9);put(S_["ding"],qE+2.1,.6)
out="2_YouTube_Short_Ajidem_TRB.mp4";e=enc(M,TOT,"mixs.wav",out);w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());play(SG,"C",w,dr)
for i in range(int(round(TOT*30))-int(round(qE*30))): w(endf(i/30))
e.stdin.close();e.wait();os.replace("tmp_"+out,out);print(out,TOT)
