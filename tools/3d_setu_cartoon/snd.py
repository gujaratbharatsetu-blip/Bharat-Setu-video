import numpy as np,re,wave
src=open('../3d_setu_patang/snd.py').read().split('import json')[0].replace('D=62.7','D=16.0');exec(src)
add(L,0,fade(road(16),.3,.8),.16)
for t in(.15,3.6,6.8,8.9,10.08,13.4):add(L,t,pop(),.5)
for t in(3.2,6.2,9.8,13.0):add(L,t,whoosh(.7),.35)
def horn(f,d):t=T(d);return fade(np.sign(np.sin(2*np.pi*f*t))*.3+np.sin(2*np.pi*f*1.26*t)*.5,.01,.04)
for t,f,d,p in((.7,430,.12,-.5),(.88,430,.2,-.5),(2.3,360,.3,.6),(5.0,300,.35,.5),(14.2,430,.12,.4),(14.4,430,.2,.4)):add(L,t,horn(f,d),.09,p)
add(L,1.1,whoosh(.4,500,3000),.4);add(L,1.5,ding(1100),.22);add(L,4.4,ding(1320),.2);add(L,6.5,ding(880),.25)
add(L,7.5,creak(1.7),.3);add(L,10.3,creak(1.0),.45);add(L,11.2,boom(),.75)
for k in range(9):x=T(.09);add(L,11.2+k*.09,rng.normal(size=len(x))*np.exp(-x*60),.45,(k%3-1)*.5)
for k in range(12):x=T(.12);add(L,11.6+rng.random()*1.2,flt(rng.normal(size=len(x)),'low',700)*np.exp(-x*40),.6,rng.random()-.5)
add(L,13.5,ding(1560),.25)
# marimba bed
sc=[261.6,329.6,392,440,523.3];pt=[0,2,4,2,1,3,4,2]
for i in range(int(15.4/.25)):
    b=i*.25
    if 9.95<b<13.2:continue
    f=sc[pt[i%8]]*(1 if (i//8)%2==0 else .75);x=T(.5);add(L,b,(np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*f*4*x)*np.exp(-x*20))*np.exp(-x*9),.13,(i%4-1.5)*.2)
y=np.tanh(L*1.15);y/=max(1,abs(y).max()/.9);y[-9600:]*=np.linspace(1,0,9600)[:,None]
w=wave.open('mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((y*32767).astype('<i2').tobytes())
