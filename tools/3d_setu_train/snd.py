import numpy as np,json,wave,subprocess
TE=71.45;src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=77.0');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
IX=[7,12,16,20,25,29,35,46,48,60,67,72,78,81,84,87,93,100,107,114,120,125,129,139,145,151,160,166,173];c=[0]+[w(i)-.06 for i in IX]+[TE]
def clack(d,sp=.62,g=1):
    x=.5*flt(rng.normal(size=int(d*R)),'band',[60,420]);n=int(.09*R);k=np.exp(-np.arange(n)/R*55)
    for q in np.arange(0,d-.4,sp):
        for o in(0,.11,.27,.38):
            i=int((q+o*min(1,sp/.62))*R)
            if i+n<len(x):x[i:i+n]+=(np.sin(2*np.pi*150*np.arange(n)/R)+.6*rng.normal(size=n))*k*1.5
    return fade(x,.08,.12)*g
def horn(d,a=1):t=T(d);return fade(sum(np.tanh(1.6*np.sin(2*np.pi*f*t+.3*np.sin(2*np.pi*5*t))) for f in(370,466,554)),.05,.18)*.3*a
def squeal(d):t=T(d);return fade(np.sin(2*np.pi*np.cumsum(2300-500*t/d+60*np.sin(2*np.pi*23*t))/R)*.35+flt(rng.normal(size=len(t)),'band',[1800,4200])*.7,.05,.3)
def snap():t=T(1.2);return flt(rng.normal(size=len(t)),'high',900)*np.exp(-t*30)*1.4+sum(np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,k in((240,5),(610,7),(1130,9),(1870,12)))*.8
def thud():t=T(.5);return np.sin(2*np.pi*(62*t+8*(1-np.exp(-t*30))))*np.exp(-t*9)+.5*flt(rng.normal(size=len(t)),'low',600)*np.exp(-t*18)
def bell(d):
    x=np.zeros(int(d*R));t=T(.25)
    for q in np.arange(0,d-.26,.14):i=int(q*R);x[i:i+len(t)]+=(np.sin(2*np.pi*1980*t)+.5*np.sin(2*np.pi*3120*t))*np.exp(-t*18)
    return x
def crick(d):t=T(d);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*28*t)>0)*(np.sin(2*np.pi*1.7*t)>.1)*.25
def whistle():t=T(.5);return fade(np.sin(2*np.pi*np.cumsum(2500+160*np.sin(2*np.pi*34*t))/R),.02,.08)*.5
for q in c[1:-1]:add(L,q-.35,whoosh(.65),.2,rng.uniform(-.4,.4))
for n,sp,g in((0,.62,.5),(1,.62,.5),(3,.5,.5),(7,.8,.25),(8,.5,.7),(11,.8,.35),(12,1.1,.3),(13,1.1,.3),(18,.55,.4),(19,.6,.45),(21,.6,.35),(22,.6,.35),(28,.62,.45),(29,.75,.35)):add(L,c[n],clack(c[n+1]-c[n]+.1,sp,g))
P=lambda t,g=.4:add(L,t,pop(),g)
for t in[0,c[1],c[2],c[3],w(22),c[5],w(33)-.5,w(41)-.1,c[8],w(50),w(53),w(62)-.35,w(69)-.1,c[12],w(74),c[13],c[14],c[15],c[16],w(89),w(95),c[18],c[19],c[20],c[21],c[23],w(132),w(142)-.1,c[25],w(157)-.1,c[27],c[28],c[29]]:P(t+.04)
add(L,0,boom(),.6);add(L,.1,horn(.9),.5);add(L,.95,ding(1046),.2)
add(L,w(8)-.02,thud(),1.0);
add(L,c[2]+.2,creak(1.0),.35);add(L,c[5]+.1,whistle(),.35);add(L,c[5]+.1,ding(1318),.2)
d=c[7]-c[6];t=T(d);add(L,c[6],fade(clack(d,.2,1.3),.05,.4),.9);add(L,c[6]+.2,horn(1.3),.6);add(L,c[6]+.5,whoosh(1.6,250,2600),.7)
add(L,w(41),twang(147),.35);add(L,c[8],creak(1.1),.5)
b=w(51)-.05;add(L,b,snap(),1.2);add(L,b,boom(),1.0);add(L,c[9],clack(1.2,.5,.6));add(L,b+.1,squeal(1.3),.3)
add(L,c[10],clack(c[11]-c[10],.4,.6));add(L,c[10]+.5,horn(1.5),.75);add(L,c[10],boom(),.6)
add(L,w(73),ding(1318),.3);add(L,w(74),ding(1568),.35);add(L,c[13],boom(),.8);add(L,c[13]+.1,twang(110),.5)
add(L,c[14],bell(c[15]-c[14]),.4);add(L,c[14]+.1,whistle(),.4);add(L,c[14]+.65,whistle(),.4)
add(L,c[15],squeal(1.35),.6);add(L,c[15]+.1,horn(.6),.35)
add(L,c[16],crick(c[18]-c[16]),.25)
for q in np.arange(w(95)-.1,c[18]-.1,1/2.4):add(L,q,tick(),1.0);add(L,q,ding(880)[:int(.2*R)],.12)
add(L,c[18]+.2,horn(.8),.3);add(L,w(108),ding(1318),.35);add(L,w(112),ding(1568),.3)
add(L,c[21],boom(),.6);add(L,c[22]+.05,thud(),.7)
b1=w(131);b2=w(137)-.05
for q in(b1,b2):add(L,q,snap(),1.0);add(L,q,boom(),.9)
add(L,w(142)+.25,thud(),.6);add(L,w(143),ding(1046),.3);add(L,c[25]+.1,ding(1318),.3);add(L,c[25]+.25,ding(1568),.25)
add(L,w(153),creak(1.0),.35);add(L,w(158)-.05,snap(),1.0);add(L,c[27],boom(),.6);add(L,c[27]+.2,twang(110),.45);add(L,c[29]+.9,horn(.9),.3)
add(L,TE,ding(1046),.3);add(L,TE+2.6,pop(),.35)
# score: light pluck, soft bass and shaker (no dhol), A minor/C, 112 bpm
st=60/112/4;hz=lambda m:440*2**((m-69)/12);ch=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)]
def pad(m,d):t=T(d);return fade(sum(np.sin(2*np.pi*hz(m)*q*t*(1+dt)+k)/q for q in(1,2,3) for k,dt in((0,.002),(1,-.002))),.3,.4)*.09
def pl(m):t=T(.4);return(np.sin(2*np.pi*hz(m)*t)+.3*np.sin(8*np.pi*hz(m)*t)*np.exp(-t*22))*np.exp(-t*11)
def bs(m):t=T(.3);return np.tanh(1.5*np.sin(2*np.pi*hz(m)*t))*np.exp(-t*8)
def shk():t=T(.05);return flt(rng.normal(size=len(t)),'high',6500)*np.exp(-t*80)
bar=st*16;k=0;t0=0
while t0<TE-.2:
    C=ch[k%4]
    for m in C[1:]:add(mus,t0,pad(m,bar+.4),.5)
    for i in range(16):
        q=t0+i*st
        if q>TE-.2:break
        if i not in(1,5,9,13):add(mus,q,pl(C[1+[0,1,2,1,2,0,1,2][i%8]]+12),.2,.45*np.sin(i*1.7))
        if i in(0,3,6,8,11,14):add(mus,q,bs(C[0]-0),.2)
        if i%2:add(mus,q,shk(),.09)
    t0+=bar;k+=1
for m in(48,55,60,64,67):add(mus,TE,pad(m,5.3),.8)
ch1='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/cut.wav','-af',ch1,'-ar','48000','-ac','1','voice/bh.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i /home/claude/bharat-setu-video/assets/brand/closing_voice.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/close.wav'.split(),check=True)
rd=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.
v=rd('voice/bh.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N].copy();cl=rd('voice/close.wav');a=int((TE+.15)*R);n=min(len(cl),N-a);v[a:a+n]+=cl[:n]
rm=lambda x:np.sqrt((x**2).mean());kk=int(.15*R);e=np.convolve(np.abs(v),np.ones(kk)/kk,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus*rm(v)*.12/rm(mus);fx=L*duck[:,None];fx*=rm(v)*.28/rm(fx)
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.5)[:,None];mx=np.tanh(mx)*.95
q=wave.open('mix.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((mx*32767).astype(np.int16).tobytes());print('ok')
