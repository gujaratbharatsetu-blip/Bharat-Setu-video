import re
s=open('../anjar_acb/k.py').read()
pre_end=s.index("from gfx import *")
head=s[pre_end:s.index("MapScene.PIN=(596,585)")]
pre=s[:pre_end].replace("# Anjar ACB trap story","# Khangela checkpost (Dahod) story").replace("jb.santa=lg","jb.santa=lg")
def rep1(t,a,b):
    assert a in t,a;return t.replace(a,b)
head=rep1(head,'"અંજાર, કચ્છ"','"ખંગેલા, દાહોદ"');head=rep1(head,'NAME="Anjar_ACB"','NAME="Khangela"')
head=rep1(head,"AL,IN,V0,VE=5.9,4.3,6.0,100.5","AL,IN,V0,VE=13.3,4.3,13.3,125.0")
head=rep1(head,"B=lambda v:v-V0\nEND=VE-V0;","B=lambda v:(v+14.45 if v>76.93 else v)-V0\nEND=110.55+14.45-V0;")
head=rep1(head,'("st1","st2","st3","acc")','()')
body=open('body.py').read()
rest=s[s.index("def rep():"):]
rest=rep1(rest,"RT=B(98.3)","RT=B(107.0)")
a=rest.index("def raw(sc,t):");b=rest.index("HDH=box")
rest=rest[:a]+'''_C={}
def raw(sc,t):
    n,p,a,b=sc
    if n=="v":
        if (p,a) not in _C: _C.clear();_C[(p,a)]=list(frames(f"clips/{p[0]}.mp4",p[1],int((b-a)*FPS)+3,p[2]))
        L=_C[(p,a)];u=min(1,max(0,(t-a)/(b-a)));return T.fit(L[max(0,min(len(L)-1,int((t-a)*FPS)))],.5,.5,1.0+(0 if p[0]=="sp" else .06*u))
    return fn[n](t,a,b)
'''+rest[b:]
rest=rep1(rest,'"અંજાર",84,RED),txt(d,p+210,p+136,"કચ્છ જિલ્લો"','"ખંગેલા",84,RED),txt(d,p+210,p+136,"જિ. દાહોદ"')
rest=rep1(rest,'    if n=="s":\n        T.watermark(fr,G_)','    if n=="v":\n        if not(part=="C" and B(76.9)<=t<B(76.95)): T.watermark(fr,G_)')
a=rest.index('    vo=load("voice.wav")');b=rest.index("M=M[:int(TOT*SR)];subprocess")
rest=rest[:a]+'''    vo=load("master.wav");vs=lambda a,b:fade(vo[int(a*SR):int(b*SR)]);O=AL
    put(vs(0,AL),0);put(vs(V0,V0+END),O)
    put(load(R+"assets/brand/redlogo.wav"),O+END+.05,.55)
    E0=O+END+IN;cv_=load(R+"assets/brand/closing_voice.wav");rms=lambda x:np.sqrt((x**2).mean());assert len(cv_)/SR<5.35,len(cv_)/SR;put(cv_,E0,rms(vs(0,AL))/rms(cv_));put(S["ding"],E0+1.2,.6)
    put(fade(bed(AL),.2,.3),0);put(fade(bed(END),.4,.6),O,.8);put(S["stamp"],.1,.9)
    for a,_,_ in LA[1:]: put(S["whoosh"],a);put(S["ding"],a+.28)
    for a,_,_ in LB:
        if abs(a-B(76.9))>1: put(S["whoosh"],O+a,.8);put(S["ding"],O+a+.28,.6)
    for v_ in(14.6,16.0,25.8,27.1,28.1,31.3,45.5,48.6,51.3,54.2,56.7,59.4,62.5,65.9,71.6,74.8,83.9,89.3,90.9,92.4,95.1,97.6,100.1,103.3,107.0,108.6,109.6): put(S["whoosh"],O+B(v_)-.1,.45);put(S["stamp"],O+B(v_)+.1,.45)
    put(S["whoosh"],O+RT);'''+rest[b:]
open('k.py','w').write(pre+head+body+rest)
