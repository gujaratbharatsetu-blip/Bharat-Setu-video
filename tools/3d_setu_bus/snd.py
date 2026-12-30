import numpy as np,json,wave,subprocess
TE=53.4;src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=58.9');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
IX=[10,15,23,29,39,47,55,66,75,85,95,110,121,130];c=[0]+[w(i)-.08 for i in IX]+[TE]
def thud():t=T(.5);return np.sin(2*np.pi*(62*t+8*(1-np.exp(-t*30))))*np.exp(-t*9)+.5*flt(rng.normal(size=len(t)),'low',600)*np.exp(-t*18)
def snap():t=T(.25);return flt(rng.normal(size=len(t)),'high',900)*np.exp(-t*30)
def moo():t=T(1.1);f=150-45*t/1.1;p=2*np.pi*np.cumsum(f)/R;return fade(flt(np.tanh(2*np.sin(p))+.5*np.sin(2*p),'low',700),.12,.3)*.7
def tick():t=T(.05);return np.sin(2*np.pi*2400*t)*np.exp(-t*90)
P=lambda t,g=.4:add(L,t,pop(),g)
for q in c[1:-1]:add(L,q-.3,whoosh(.55),.18,rng.uniform(-.4,.4))
for t in[0.0,w(5),c[1],w(18)-.1,w(20),w(25),w(28),c[4],w(33),w(36)-.1,c[5]+.2,w(44),c[6],w(53)-.1,w(55),w(58),w(61)-.1,c[8],w(70),w(75)-.1,w(79),w(82),c[10],w(91)-.1,w(98)-.1,w(101),w(104),c[12],w(113),w(117),c[13],w(125),w(128)-.1,c[14],w(135),w(137)]:P(t+.03)
add(L,w(7),thud(),1.1);add(L,w(106),thud(),1.1)
add(L,w(12),twang(147),.4);add(L,c[2]+.1,ding(1318),.3);add(L,w(36),moo(),.9);add(L,w(36),boom(),.45)
add(L,w(61),moo(),.7)
for i in range(int((w(61)-c[7])/.25)):add(L,c[7]+i*.25,tick(),.35)
add(L,w(70),creak(.6),.3);add(L,c[9]+.02,snap(),.25);add(L,w(79),ding(1046),.3);add(L,w(82),ding(1318),.3)
add(L,w(91),boom(),.8);add(L,w(91),twang(110),.5);add(L,w(117),twang(130),.45)
add(L,w(121),whoosh(1.0),.3);add(L,w(127),twang(196),.35);add(L,c[14],moo(),.4)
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
