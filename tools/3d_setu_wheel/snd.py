import numpy as np,json,wave,subprocess
TE=65.5;src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=71.0');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
IX=[4,13,17,21,30,38,41,48,56,60,67,73,80,92,100,105,112,116,123,129,138,145,153];c=[0]+[w(i)-.08 for i in IX]+[TE]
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
for n,sp,g in((0,.5,.55),(1,.6,.3),(2,.9,.2),(4,.9,.2),(5,.7,.3),(15,.55,.45),(21,.55,.5),(23,.62,.4)):add(L,c[n],clack(c[n+1]-c[n]+.1,sp,g))
P=lambda t,g=.4:add(L,t,pop(),g)
for t in[0,c[1],w(8),c[2],c[4],w(26)-.3,c[5],w(42),w(46),w(48),w(51),c[9],w(65)-.1,w(69)-.1,w(72)-.15,c[12],w(76),w(82)-.2,w(88),c[14],w(99),c[16],c[18],w(120),c[20],c[21],w(143),c[22],w(151),c[23]]:P(t+.04)
add(L,0,boom(),.6);add(L,.1,horn(.9),.5);add(L,w(3),thud(),.8)
add(L,w(12),ding(1046),.3);add(L,w(14),thud(),1.0);add(L,w(14),boom(),.6)
add(L,c[3]+.1,ding(1318),.3);add(L,c[3]+.25,ding(1568),.25)
add(L,c[6],boom(),.6);add(L,w(53),twang(147),.4);add(L,c[9]+.1,ding(1318),.3)
add(L,w(65),twang(196),.3);add(L,w(76),creak(1.0),.4)
add(L,w(84),ding(1568),.3);add(L,w(95),ding(880),.3)
add(L,w(102)-.1,ding(1046),.35);add(L,w(102),ding(1568),.3);add(L,c[15],horn(1.0),.35)
add(L,w(114)-.2,ding(1318),.3)
add(L,w(121),thud(),.8);add(L,c[19],squeal(c[20]-c[19]+.2),.55)
add(L,w(136),thud(),1.2);add(L,w(136),boom(),.8);add(L,c[21]+.3,horn(1.0),.4)
add(L,w(143),whistle(),.35);add(L,w(152),twang(110),.45)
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
