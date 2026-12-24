# three highlight Shorts (A, B, C), each for YouTube and Instagram. sh.py x = stills only
import sys;ARGS=sys.argv[1:];sys.argv=["k.py","sh"]
exec(open("k.py").read());exec(open("shcard.txt").read())
EL=3.3;o=[]
for n,(a0,a1) in {"A":(0,10.72),"B":(10.72,19.4),"C":(19.45,25.22)}.items():
    qE=a1-a0;TT=qE+EL;X=Mix(TT);X.put(vs(a0,a1),0);X.put(vs(25.3,26.65),qE+.15);X.put(fade(bed(TT,.05),.05,.4),0);X.put(S["boom"],0,1)
    sa=[dict(q,t0=max(0,q["t0"]-a0),t1=min(qE,q["t1"]-a0)) for q in SA if q["t0"]<a1-.1 and q["t1"]>a0+.1]
    la=[(0 if q[0]-a0<.2 else q[0]-a0,min(qE+1,q[1]-a0),q[2]) for q in LA if a0<=q[0]<a1-.1]
    for x,_,_ in la[1:]: X.put(S["whoosh"],x);X.put(S["ding"],x+.2,.9)
    for x in sa:
        if x["n"]=="tap": X.put(S["drip"],x["t0"]+.3);X.put(S["drip"],x["t0"]+1.2)
    X.put(S["whoosh"],qE);X.put(S["stamp"],qE+.3,.8);X.put(S["ding"],qE+1.7,.9);X.put(S["ding"],qE+2.3,.6);X.out(f"sh{n}.wav")
    def body(t):
        s=at(sa,t);fr=raw(s,t,False);T.blit(fr,T.ov,0,0);T.watermark(fr,t)
        if s["n"] in STOCK: T.blit(fr,CH,40,220)
        T.cards(fr,la,t)
        if t>qE-2.3: i=ease((t-qE+2.3)/.4);T.blit(fr,RP,16-(1-i)*700,290,i)
        return fr
    if ARGS: o+=[body(x) for x in(.6,qE*.5,qE-.5)]+[endf(2,PLS["YouTube" if n!="C" else "Instagram"])];continue
    es={k:enc(f"BharatSetu_Jafrabad_Pani_Short_{n}_{k}.mp4",f"sh{n}.wav","19","8M") for k in PLS}
    for i in range(int(round(qE*30))):
        z=cv2.cvtColor(body(i/30),cv2.COLOR_BGR2RGB).tobytes()
        for e in es.values(): e.stdin.write(z)
    for k,e in es.items():
        for i in range(int(EL*30)): e.stdin.write(cv2.cvtColor(endf(i/30,PLS[k]),cv2.COLOR_BGR2RGB).tobytes())
        e.stdin.close();e.wait()
    print(n,round(TT,2),flush=True)
if ARGS: sheet(o,"/home/claude/w/stsh.jpg",6)
