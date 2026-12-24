import sys;ARGS=sys.argv[1:];sys.argv=["m.py","sh"]
exec(open("m.py").read())
# segments of the approved voice: (from,to)
DEF={"A":[(0,5.12)],"B":[(5.06,9.24),(34.36,36.78)],"C":[(9.12,17.82)]}
def scenes(n):
    if n=="A": return SA[:3],LA[:3],5.12,[2.25,4.32]
    if n=="B":
        a=[dict(q,t0=q["t0"]-5.06,t1=q["t1"]-5.06) for q in SA[3:5]];a[0]["t0"]=0;a[1]["t1"]=4.18;a.append(P("cr",*BO,4.18,6.6))
        return a,[(0,1.64,LA[3][2]),(1.74,4.1,LA[4][2]),(4.25,6.6,C("અસલી ડ્રામા શરૂ!",[("પણ પછી ",0),("શું થયું?",1)]))],6.6,[1.74,4.25]
    a=[dict(q,t0=q["t0"]-9.12,t1=q["t1"]-9.12) for q in SA[5:10]];a[0]["t0"]=0;a[-1]["t1"]=8.7
    return a,[(max(0,x-9.12) if i else 0,y-9.12,im) for i,(x,y,im) in enumerate(LA[5:10])],8.7,[1.98,4.03,5.73]
def shape(w,h_,fn):
    k=3;im=Image.new("RGBA",(w*k,h_*k));fn(ImageDraw.Draw(im),k);return np.array(im.resize((w,h_),Image.LANCZOS))
im=Image.new("RGBA",(W,H));d=ImageDraw.Draw(im);d.text((W/2,530),"પૂરો વીડિયો જુઓ",font=F(128),fill=RED,anchor="mm",stroke_width=12,stroke_fill="white")
w,h_=960,540;x,y=60,640;im.alpha_composite(shadowed(w+16,h_+16,40,24,170,18),(x-48,y-48));d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+w+8,y+h_+8),24,fill="white");t=Image.open("BharatSetu_Rajkot_Manthan_Bhakti_thumbnail_16x9.jpg").resize((w,h_),Image.LANCZOS);m=Image.new("L",(w,h_));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h_-1),18,fill=255);im.paste(t,(x,y),m);EN=np.array(im)
def pill(t_):
    f_=F(62,0);w_=int(tl(t_,f_))+100;im=shadowed(w_,124,30,62,130,12);d=ImageDraw.Draw(im);d.rounded_rectangle((30,30,30+w_,154),62,fill=RED);d.text((30+w_/2,94),t_,font=f_,fill="white",anchor="mm");return np.array(im)
PLS={"YouTube":pill("નીચે આપેલી લિંક પર ક્લિક કરો"),"Instagram":pill("YouTube પર, લિંક બાયોમાં છે")}
pb=lambda r:shape(2*r+8,2*r+8,lambda d,k:(d.ellipse((0,0,(2*r+8)*k-1,(2*r+8)*k-1),fill="white"),d.ellipse((6*k,6*k,(2*r+2)*k,(2*r+2)*k),fill=RED),d.polygon([((r+4-r*.28)*k,(r+4-r*.48)*k),((r+4-r*.28)*k,(r+4+r*.48)*k),((r+4+r*.52)*k,(r+4)*k)],fill="white")))
PB=[pb(r) for r in range(68,81)];AR_=shape(150,80,lambda d,k:(d.line([(14*k,14*k),(75*k,62*k),(136*k,14*k)],fill="white",width=30*k,joint="curve"),d.line([(18*k,16*k),(75*k,60*k),(132*k,16*k)],fill=RED,width=17*k,joint="curve")))
BG=cv2.resize(cv2.GaussianBlur(cv2.resize(ST_["cl"],(135,240),interpolation=cv2.INTER_AREA),(0,0),6),(W,H),interpolation=cv2.INTER_CUBIC);BG=cv2.addWeighted(BG,.3,np.full((H,W,3),255,np.uint8),.7,0)
def endf(t,PL):
    fr=BG.copy();T.blit(fr,T.ov,0,0);i=ease(t/.35);T.blit(fr,EN,0,(1-i)*160,i);r=PB[int(round(6+6*np.sin(t*2*np.pi*1.1)))];T.blit(fr,r,540-r.shape[1]//2,910-r.shape[0]//2,ease((t-.25)/.25));j=ease((t-.3)/.3);T.blit(fr,PL,(W-PL.shape[1])//2,1235+(1-j)*60,j)
    if t>.6:
        for n in(0,1): T.blit(fr,AR_,(W-150)//2,1400+n*58+14*np.sin(t*2*np.pi*1.4),ease((t-.6)/.2)*(.55+.45*np.sin(t*2*np.pi*1.4-n*1.1)))
    return fr
EL=3.3;sh_=[]
for n in "ABC":
    sa,la,qE,booms=scenes(n);TT=qE+EL;X=Mix(TT);p=0
    for a,b in DEF[n]: X.put(vs(a,b),p);p+=b-a
    X.put(vs(17.82,19.3),qE+.15);X.put(fade(loopbed(TT,.13),.05,.4),0);X.put(S["boom"],0,1)
    for a,_,_ in la[1:]: X.put(S["whoosh"],a);X.put(S["boom" if a in booms else "stamp"],a+.15,.9)
    X.put(S["whoosh"],qE);X.put(S["stamp"],qE+.3,.8);X.put(S["ding"],qE+1.7,.9);X.put(S["ding"],qE+2.3,.6);X.out(f"sh{n}.wav")
    def body(t):
        s=at(sa,t);fr=raw(s,t,True);T.blit(fr,T.ov,0,0);T.watermark(fr,t)
        if s["n"] in PH: T.blit(fr,CH,40,220)
        T.cards(fr,la,t);return fr
    N=int(round(qE*30))
    if ARGS: sh_+=[body(x) for x in(.5,qE*.45,qE-.4)]+[endf(2,PLS["YouTube"])];continue
    es={k:enc(f"BharatSetu_Manthan_Bhakti_Short_{n}_{k}.mp4",f"sh{n}.wav","19","8M") for k in PLS}
    for i in range(N):
        z=cv2.cvtColor(body(i/30),cv2.COLOR_BGR2RGB).tobytes()
        for e in es.values(): e.stdin.write(z)
    for k,e in es.items():
        for i in range(int(EL*30)): e.stdin.write(cv2.cvtColor(endf(i/30,PLS[k]),cv2.COLOR_BGR2RGB).tobytes())
        e.stdin.close();e.wait()
    print(n,round(TT,2),flush=True)
if ARGS: sheet(sh_,"stsh.jpg",6)
