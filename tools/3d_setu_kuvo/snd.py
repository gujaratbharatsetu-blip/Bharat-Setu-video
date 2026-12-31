import numpy as np,wave,subprocess
src=open('/home/claude/voice-sample/tools/3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=43.8');exec(src)
TE=38.2
def nz(d):return rng.normal(size=len(T(d)))
def splash():t=T(.55);x=flt(nz(.55),'low',2500)*np.exp(-t*6)*(1+.8*np.sin(2*np.pi*17*t));return fade(x+.5*np.sin(2*np.pi*(380*t+260*t*t))*np.exp(-t*9),.01,.1)
def drop():t=T(.18);return np.sin(2*np.pi*(700*t+2600*t*t))*np.exp(-t*22)
def cricket():t=T(.45);return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*32*t)>0)*np.sin(np.pi*t/.45)
def bark():t=T(.22);f=420-700*t;x=np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/R))+.3*nz(.22);return fade(flt(x,'low',1500),.01,.06)
def thud():t=T(.45);return np.sin(2*np.pi*62*t)*np.exp(-t*9)
for a,b in[(0,4.5),(10.45,22.1),(32.45,38.2)]:
    q=a+.2
    while q<b-.5:add(L,q,cricket(),.07,rng.uniform(-.6,.6));q+=.75+rng.random()*.4
for q in[4.55,10.45,13.05,16.1,20.55,22.15,26.45,29.55,32.45]:add(L,q-.3,whoosh(.55),.16,rng.uniform(-.4,.4))
for q in[14.05,14.75,15.45]:add(L,q,splash(),.75)
for q in[1.7,2.5,3.2]:add(L,q,drop(),.35)
add(L,3.6,boom(),.45);add(L,10.8,bark(),.22,-.6);add(L,11.2,bark(),.18,-.6)
for i in range(6):add(L,16.2+i*.32,thud(),.3)
add(L,20.65,boom(),.75);add(L,24.95,boom(),.6);add(L,24.2,pop(),.4)
for q in[30.9,31.3,31.75,32.1]:add(L,q,drop(),.45)
add(L,31.0,boom(),.4)
for q in[.05,2.35,5.55,7.35,8.7,11.45,17.4,18.35,22.2,26.5,27.5,35.3,36.05]:add(L,q+.03,pop(),.3)
add(L,32.6,ding(1046),.28);add(L,TE,ding(1046),.28);add(L,TE+2.6,pop(),.35)
def pad(f,d):t=T(d);return fade(sum(np.sin(2*np.pi*f*k*t*(1+e))/k for k in(1,2,3) for e in(0,.003)),.6,.6)
q=0;k=0
while q<TE:
    for f in([110,164.8],[103.8,155.6])[k%2]:add(mus,q,pad(f,5.6),.2)
    add(mus,q+1.2,pad([659,622][k%2],2.2),.03);q+=5;k+=1
for f in(130.8,196,261.6):add(mus,TE,pad(f,5.4),.15)
ch='highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5'
subprocess.run(['ffmpeg','-v','error','-y','-i','voice/cut.wav','-af',ch,'-ar','48000','-ac','1','voice/v.wav'],check=True)
subprocess.run('ffmpeg -v error -y -i /home/claude/voice-sample/assets/brand/closing_voice.wav -af loudnorm=I=-16:TP=-1.5 -ar 48000 -ac 1 voice/close.wav'.split(),check=True)
rd=lambda f:np.frombuffer(wave.open(f).readframes(10**9),np.int16)/32768.
v=rd('voice/v.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N].copy();cl=rd('voice/close.wav');a=int((TE+.15)*R);n=min(len(cl),N-a);v[a:a+n]+=cl[:n]
rm=lambda x:np.sqrt((x**2).mean());kk=int(.15*R);e=np.convolve(np.abs(v),np.ones(kk)/kk,'same');duck=1-.5*np.clip(e/.05,0,1)
bed=mus*rm(v)*.11/rm(mus);fx=L*duck[:,None];fx*=rm(v)*.28/rm(fx)
mx=v[:,None]+bed+fx;mx*=np.minimum(1,(D-np.arange(N)/R)/.5)[:,None];mx=np.tanh(mx)*.95
q=wave.open('mix.wav','wb');q.setnchannels(2);q.setsampwidth(2);q.setframerate(R);q.writeframes((mx*32767).astype(np.int16).tobytes());print('ok')
