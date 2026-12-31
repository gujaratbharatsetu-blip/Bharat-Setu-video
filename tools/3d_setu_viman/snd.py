import numpy as np,json,wave,subprocess
TE=79.2;src=open('/home/claude/bharat-setu-video/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=85.2');exec(src)
W=json.load(open('pub/words.json'));w=lambda i:W[i][1]
IX=[5,7,13,20,24,30,41,49,51,57,62,72,78,84,89,98,103,108,117,126,135,139,148,159,169,177];c=[0]+[w(i)-.06 for i in IX]+[TE]
def thunder(d=2.4):t=T(d);x=flt(rng.normal(size=len(t)),'low',220)*np.exp(-t*1.6)*(.7+.3*np.sin(t*19))*3;return x+flt(rng.normal(size=len(t)),'high',1800)*np.exp(-t*22)*1.2
def zap(d=.8):t=T(d);return fade(np.tanh(3*np.sin(2*np.pi*110*t))*(rng.random(len(t))>.55)*.4+flt(rng.normal(size=len(t)),'band',[2000,6000])*(np.sin(2*np.pi*37*t)>0),.02,.2)
def drone(d):t=T(d);return fade(flt(rng.normal(size=len(t)),'band',[90,700])+.2*np.sin(2*np.pi*180*t),.15,.2)
def rainS(d):t=T(d);return fade(flt(rng.normal(size=len(t)),'high',2500)*.6,.3,.3)
for q in c[1:-1]:add(L,q-.35,whoosh(.65),.18,rng.uniform(-.4,.4))
add(L,0,boom(),.5)
for n in(0,4,5,8,11,12,17,19,21,22,26):add(L,c[n],drone(c[n+1]-c[n]+.1),.3)
for q,g in((w(6),1.0),(w(8),1.1),(w(55),.8),(w(58),.7),(w(73),.7),(w(80),.7),(w(85)-.4,.8),(w(142),.8)):add(L,q,thunder(),g*.6);add(L,q,zap(.5),g*.4)
add(L,w(66),zap(w(72)-w(66)),.45);add(L,w(73),zap(1.2),.4);add(L,w(85),zap(1.6),.4);add(L,w(16),ding(1046),.2)
for q in(w(26),w(33),w(45),w(82),w(93),w(100),w(106),w(127),w(137),w(160),w(163),w(177)):add(L,q,pop(),.35)
for q in(w(88),w(121),w(123),w(131),w(133)):add(L,q,ding(1318),.3)
add(L,c[18],boom(),.7);add(L,w(113),thud() if 'thud' in globals() else boom(),.5)
add(L,c[23],rainS(TE-c[23]),.3);add(L,w(157),twang(98),.6);add(L,w(157),boom(),.8)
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
