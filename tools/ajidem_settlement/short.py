import sys;ST_=[float(x) for x in sys.argv[1:]];VV=True;sys.argv=["build.py","x"]
exec(open("build.py").read().split('BAF="highpass')[0])
S_=sfx();VO=load("voice.wav");qE=6.55;EL=3.4;TOT=qE+EL
SG=[(0,1.2,46.0,1.0,1.04),(1.2,2.43,48.0,1.12,1.18),(2.43,4.5,90.2,1.0,1.06),(4.5,5.5,93.0,1.14,1.18),(5.5,qE,36.0,1.0,1.1)]
CD=[(0,1.2,C("પોલીસ સ્ટેશન?",[("આજી ડેમ, ",1),("રાજકોટ",0)])),(1.25,2.4,C("સેટલમેન્ટની દુકાન?",[("યુવકના ",0),("આક્ષેપથી સવાલ",1)])),(2.46,4.45,C("રૂપિયા પણ ગયા!",[("યુવકનો ",0),("દાવો",1)])),(4.55,5.45,C("ગાડી પણ ગઈ!",[("યુવકનો ",0),("દાવો",1)])),(5.52,qE+.3,C("ત્રીજું શું ગયું?",[("જવાબ ",0),("પૂરા અહેવાલમાં",1)]))]
def plate():
    f=F(150);g=F(48,0);a,b="આજી ડેમ","તાલુકો-જિલ્લો રાજકોટ";w=int(max(tl(a,f),tl(b,g)))+66;h=280;im=shadowed(w,h,30,24);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,30+h),24,fill="white");d.rounded_rectangle((30,30,48,30+h),9,fill=RED);d.text((36+w/2,145),a,font=f,fill=RED,anchor="mm");d.text((36+w/2,262),b,font=g,fill=DK,anchor="mm");return np.array(im)
PT=plate();RP_=np.array(rep(.95))
def mk():
    im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);s="આજી ડેમનો પૂરો વીડિયો જુઓ";d.text((W/2,575),s,font=fitf(s,84,1000),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
    w,h=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h+8),24,fill="white");t=Image.open("1_YouTube_Long_AjiDem_Thumbnail.jpg").convert("RGB").resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),18,fill=255);im.paste(t,(x,y),m);return np.array(im)
EN=mk()
def pill():
    f=F(62,0);t="YouTube પર: ભારત સેતુ ન્યૂઝ";w=int(tl(t,f))+100;im=shadowed(w,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w,154),62,fill=RED);d.text((30+w/2,94),t,font=f,fill="white",anchor="mm");return np.array(im)
PL=pill()
def shape(w,h,fn):
    k=3;im=Image.new("RGBA",(w*k,h*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h),Image.LANCZOS))
pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)];AR=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
BG=soft(SIGN,.25,255)
def endf(t):
    fr=BG.copy();T.blit(fr,T.ov[H-T.bh:],0,H-T.bh);T.logo(fr,t);T.blit(fr,PT,8,195);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160+20,i);r=PB[int(round(6+6*np.sin(t*6.9)))];T.blit(fr,r,540-r.shape[1]//2,930-r.shape[0]//2,ease((t-.25)/.25))
    j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1265+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR,(W-150)//2,1435+n*58+14*np.sin(t*8.8),ease((t-.6)/.2)*(.55+.45*np.sin(t*8.8-n*1.1)))
    T.blit(fr,RP_,(W-RP_.shape[1])//2,1605,ease((t-.45)/.3));return fr
GN=cv2.GaussianBlur(np.random.default_rng(3).standard_normal((600,W,1)).astype(np.float32),(0,0),2.2)[...,None]*9
HF=lambda f:9
def one(s,f,t):
    z=s[3]+(s[4]-s[3])*(t-s[0])/(s[1]-s[0]);k=max(H*.8/850*z*1.12,W/478*1.02);y0=425-14*k;M=np.float32([[k,0,W/2-239*k],[0,k,y0]])
    q=cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);q=cv2.addWeighted(q,1.45,cv2.GaussianBlur(q,(0,0),3),-.45,0)
    n=int(y0)+6;row=np.concatenate([f[0:8,20:110].reshape(-1,3),f[0:8,-90:].reshape(-1,3)]).mean(0);L_=f[0:8,10:110].reshape(-1,3).mean(0);R__=f[0:8,-60:].reshape(-1,3).mean(0);u=np.linspace(0,1,W)[None,:,None];top=np.repeat(L_*(1-u)+R__*u,n+40,0).astype(np.float32)+GN[:n+40];al=np.ones((n+40,1,1),np.float32);al[-46:]=np.linspace(1,0,46)[:,None,None]
    q[:n+40]=np.clip(q[:n+40]*(1-al)+top*al,0,255).astype(np.uint8) if HF(f)>2 else q[:n+40]
    T.blit(q,T.ov[H-T.bh:],0,H-T.bh);T.logo(q,t);T.blit(q,PT,8,195);T.blit(q,CH,(W-CH.shape[1])//2,1735);T.cards(q,CD,t);return q
if ST_:
    o=[]
    for x in ST_:
        if x>=qE: o.append(endf(x-qE));continue
        s=[s for s in SG if s[0]<=x<s[1]][0];o.append(one(s,list(frames("src.mp4",s[2]+x-s[0],1))[-1],x))
    cv2.imwrite("sts.jpg",np.hstack([cv2.resize(x,(360,640),interpolation=cv2.INTER_AREA) for x in o]));sys.exit()
M,put=mixer(TOT);put(fade(VO[:int(6.52*SR)]),0);put(fade(VO[int(6.54*SR):int(7.93*SR)]),qE+.1);put(fade(bed(TOT,.05),.1,.3),0);put(S_["stamp"],0,.9)
for a,_,_ in CD[1:]: put(S_["whoosh"],a,.7);put(S_["ding"],a+.25,.7)
put(S_["whoosh"],qE);put(S_["stamp"],qE+.3,.8);put(S_["ding"],qE+1.7,.9);put(S_["ding"],qE+2.3,.6);wavout(M,TOT,"mixs.wav")
e=venc("sv.mp4");w=lambda fr:e.stdin.write(cv2.cvtColor(fr,cv2.COLOR_BGR2RGB).tobytes());i=0
for s in SG:
    n=int(round(s[1]*30))-i
    for f in frames("src.mp4",s[2],n): w(one(s,f,i/30));i+=1
while i<int(round(TOT*30)): w(endf(i/30-qE));i+=1
e.stdin.close();e.wait()
for n in("2_YouTube_Short_AjiDem.mp4",): subprocess.run(["ffmpeg","-v","error","-y","-i","sv.mp4","-i","mixs.wav","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",n])
