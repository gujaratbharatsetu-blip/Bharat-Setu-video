s=open('/home/claude/repo/tools/limkheda_ration/short.py').read()
def cut(a,b,new):
    global s;i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
N="Bordi_Samadhiyala_CC_Road"
s=s.replace("Limkheda_Ration_Dukandar",N).replace("# Limkheda","# Bordi Samadhiyala").replace('T=Theme(1,"લીમખેડા, જિ. દાહોદ")','T=Theme(1,"બોરડી સમઢિયાળા")').replace("from sc import *","import gs").replace(";SH=Show(T)",";G=gs.make(1)")
# story = voice 0-9.93 (through "bhrashtachar?"), clip of the long video cut before the answer, then the question
cut("A,CL=7.6","# CA is",'A,CL=9.75,2.4;V0,V1=91.62,93.75;QE=A+CL;EL=6.6 if YT else 7.0;TOT=QE+EL;QV=(110.12,113.52)\n')
cut("# CA is","SG=[",'CA=11.65+4.3+(51.3-11.95+.15)+(66.56-50.72+.15)+V0-51.55-.05\n')
cut("SG=[","def head",'''SG=[("GH",0,0,4.25),("v916.mp4",1.0,4.25,7.62),("GH",1,7.62,A)]
CD=[(0,4.1,C("સાવધાન!",[("આ રોડ નીચે ",0),("કંઈક છુપાયું છે",1)])),(4.4,7.5,C("ઉપવાસ પર બેઠા!",[("પંચાયત કચેરીના ",0),("આંગણે",1)])),(7.75,A+1,C("ભૂત કે ભ્રષ્ટાચાર?",[("રોડમાં ",0),("છે શું?",1)]))]
''')
s=s.replace('a,b="લીમખેડા","તા. લીમખેડા, જિ. દાહોદ";f,g=F(140),F(46,0);w,h=610,250','a,b="બોરડી સમઢિયાળા","તા. જેતપુર, જિ. રાજકોટ";f,g=F(82),F(46,0);w,h=690,230')
s=s.replace("અનાજ મળશે, કે તાળું?","રોડ ખોદાશે, કે ફરિયાદ દટાશે?")
s=s.replace("BIO=boxc(","BIO=boxc(").replace('def story(f,u,sc):','''def gh(u,m):
    if m: return G.road(u,.3+.5*ease((u-.1)/.8),900,1+.09*ease(u/3),14*np.exp(-u*4))
    r=.33*ease((u-1.0)/.6) if u>1 else 0
    if u>3.05: r+=.4*ease((u-3.05)/.6)
    return G.road(u,r,80+u*300,1+.02*u,12*np.exp(-(u-3.05)*5) if u>3.05 else 5*np.exp(-u*4))
def story(f,u,sc):''')
cut('    if sc[0]=="SHOP"',"def clipf",'''    if sc[0]=="GH": return gh(u,sc[1])
    p=u/(sc[3]-sc[2]);q=T.fit(f,.485,.45,1.02+.05*p);return cv2.warpAffine(q,np.float32([[1,0,0],[0,1,235]]),(W,H),borderMode=cv2.BORDER_REFLECT)
''')
s=s.replace("c=2.55;","c=3.45;").replace("sc[0]!='SHOP'","sc[0]!='GH'").replace("T.watermark(fr,x) if","(T.blit(fr,T.wm,40,1010,.8) if True else 0) if")
s=s.replace('ta=load("tail.wav");qv=fade(ta[','qv=fade(vo[').replace("put(vs(0,7.62),0)","put(vs(0,9.98),0)").replace("put(cta,QE+2.5,","put(cta,QE+3.45,").replace('put(S["whoosh"],QE+2.5,.6);put(S["ding"],QE+2.85,.8)','put(S["whoosh"],QE+3.4,.6);put(S["ding"],QE+3.75,.8)')
s=s.replace('put(S["whoosh"],1.0);put(S["stamp"],1.72,1.6)','''SP=load("spook.wav");put(fade(SP[:int(4.25*SR)],.01,.3),0,.55);put(fade(SP[:int(4.5*SR)],.01,.5),7.62,.6)
for x in(1.0,3.05,7.65): put(S["stamp"],x,1.5)''')
s=s.replace('if ".mp4" in sc[0] else None,sc))','if ".mp4" in sc[0] else None,sc))')
open('short.py','w').write(s)
