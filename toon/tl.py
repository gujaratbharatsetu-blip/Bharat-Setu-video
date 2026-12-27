import subprocess,sys;sys.path.insert(0,'/home/claude/pub/tv')
import googly as g
from rig import *
from long import bubble,svg,put as put0,ease,B as B0,RED,GN,NV
from multiprocessing import Pool
def txt(w,h,fn):
    k=Image.new('RGBA',(w,h),(0,0,0,0));fn(ImageDraw.Draw(k));return k
T_=lambda t,s,c,w,h:txt(w,h,lambda d:d.text((w/2,h/2+3),t,font=f(s),fill=c,anchor='mm'))
SH=[('ચાની કીટલી','#c4392c','#ffd23c'),('કરિયાણું','#1d6fb8','#fff'),('શાકભાજી','#2f9e4f','#fff'),('મીઠાઈ','#d9548f','#fff'),('ચોપડા સેન્ટર','#7a4fc0','#ffd23c')];SI=[T_(n,58,(255,255,255) if c=='#fff' else (255,210,60),380,76) for n,_,c in SH]
OF=T_('સાહેબની ઓફિસ',56,(255,255,255),520,80);KAL=txt(330,84,lambda d:(d.rounded_rectangle((3,3,327,81),14,fill='white',outline=(58,36,24),width=6),d.text((165,45),'કાલે આવજો',font=f(50),fill=RED,anchor='mm')))
B=dict(b1=bubble('ટીપું, જલ્દી! ફોર્મ ભરવા જઈએ!',700,'l'),b2=bubble('કાકા, ઊભા રહો ને!',620,'l'),b3=bubble('દોડ ઢીંગલી! ઓફિસ બંધ થઈ જશે!',720,'l'),b4=bubble('સાહેબ!! દીકરીનું ફોર્મ ક્યાં છે?',760,'l'),b5=bubble('હેં! આ... આ રહ્યું!',520,'r'),h0=big('તમારા હકનું',RED,170),h1=big('ફોર્મ મંજૂર!',(255,206,40),150,o=(140,0,16)),h2=big('₹1,10,000',(255,255,255),190,o=(18,120,60)),z=big('ઘોરરર...',NV,90),h3=big('કુલ સહાય, 3 હપ્તામાં',(255,206,40),70,o=(140,0,16)))
def put(im,n,x,y,t,a,z=1e9):put0(im,B[n] if isinstance(n,str) else n,x,y,t,a,z)
def wheel(x,y,r,a):return E(x,y,r,r,'#2b2b33',6)+E(x,y,r*.58,r*.58,'#ffce28',5)+''.join(P(f'M{x} {y} L{x+r*.5*C(a+i*1.05):.1f} {y+r*.5*S(a+i*1.05):.1f}',w=6) for i in range(6))+''.join(P(f'M{x+r*.82*C(a+i*.52):.1f} {y+r*.82*S(a+i*.52):.1f} L{x+r*.97*C(a+i*.52):.1f} {y+r*.97*S(a+i*.52):.1f}',w=8,st='#55555f') for i in range(12))
def wrap(i,gap,off,n):return (i*gap-off)%(gap*n)-gap
def farm(t):
    s='<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a4d"/><stop offset=".6" stop-color="#ffe0a0"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#a)"/>'+E(1380,430,120,120,'#fff1a8')+E(1380,430,170,170,'#fff1a8',0,'opacity=".35"')
    for i in range(5):x=wrap(i,640,t*40,5);s+=P(f'M{x} 640 q200 -190 420 -60 q120 -90 260 60Z','#c98a6a',0)
    s+='<rect y="620" width="1920" height="460" fill="#8fbf4a"/>'
    for i in range(4):   # windmill of the well and huts
        x=wrap(i,760,t*120,4);s+=P(f'M{x} 700 L{x+36} 430 L{x+72} 700',w=9)+P(f'M{x+12} 610 H{x+60}',w=7)+G(''.join(P(f'M0 0 L{90*C(q*.785):.0f} {90*S(q*.785):.0f} L{90*C(q*.785+.35):.0f} {90*S(q*.785+.35):.0f}Z','#fff',4) for q in range(8)),x+36,430,1,t*140)+P(f'M{x+330} 700 v-90 h170 v90Z','#e8b878')+P(f'M{x+300} 616 L{x+415} 520 L{x+530} 616Z','#a9662f')
    for r,(y,v,c,n,sz) in enumerate(((735,260,'#5f9e34',26,.8),(815,420,'#4b8a29',20,1.15))):
        for i in range(n):x=wrap(i,2300/n,t*v+r*50,n);k=S(t*3+i)*5;s+=G(P(f'M0 0 Q{k} -40 {k*2} -76 M0 -20 Q-26 -34 -30 -58 M0 -30 Q26 -42 30 -66',w=9,st=c)+(E(k*2,-80,15,13,'#fff',4)+E(k*2-24,-62,11,10,'#fff',4)),x,y,sz)
    s+='<rect y="826" width="1920" height="254" fill="#c98a4a"/>'
    for i in range(14):x=wrap(i,170,t*640,14);s+=P(f'M{x} {900+(i*53)%150} h{60+i%3*30}',w=9,st='#a86c32')
    return s
def tractor(x,y,t):
    j=S(t*31)*4;s=E(x,y+4,330,24,'#000',0,'opacity=".22"');b=P('M20 -210 h210 q40 4 44 50 v70 h-254Z','#d4122a')+P('M40 -178 h170 M40 -150 h190',w=7,st='#8c0010')+E(258,-150,17,20,'#fff6b0',5)+P('M214 -212 v-86 h20 v86Z','#44444f',5)+P('M-190 -140 h230 v60 h-230Z','#8c0010')+P('M-120 -150 q-6 -70 30 -76 h60 v80Z','#33333d',5)+P('M20 -196 L-14 -270 M-44 -282 L14 -256',w=12)
    for i in range(5):a=(t*2.4+i*.2)%1;b+=E(224-a*160,-310-a*150,16+a*34,14+a*28,'#8a8a94',0,f'opacity="{.55*(1-a):.2f}"')
    return s+G(G(girl2(-250,-140,.82,t,turn=.8,mood='joy',arms=((250+S(t*8)*20,10),(290+S(t*8)*20,10)),bag=0),0,0)+P('M-350 -146 h170 v56 h-170Z','#1d6fb8')+G(kaka2(-70,-60,.78,t,turn=.8,mood='joy',talk=.3,arms=((30,-20),(20,-20)),stick=0))+b,x,y+j)+wheel(x-90,y-86,92,t*8)+wheel(x+190,y-54,58,t*13)+wheel(x-300,y-50,52,t*13)
def bazar(t):
    s='<rect width="1920" height="1080" fill="#9ed8f5"/>';o=t*430
    for i in range(6):x=wrap(i,430,t*90,6);s+=f'<rect x="{x:.0f}" y="{240+i%3*50}" width="330" height="500" fill="{("#f0cfa0","#e8b7a0","#d8c8e8")[i%3]}"/>'+''.join(f'<rect x="{x+40+q*100:.0f}" y="{300+i%3*50}" width="52" height="70" fill="#7fa8c8"/>' for q in range(3))
    pos=[]
    for i in range(5):
        x=wrap(i,560,o,5);n,c,_=SH[i];pos.append(x);s+=P(f'M{x} 300 h520 v500 h-520Z','#ffe9c4')+P(f'M{x+20} 316 h480 v96 h-480Z',c)+''.join(P(f'M{x-14+q*61} 430 h61 v56 q-30 34 -61 0Z',c if q%2 else '#fff',5) for q in range(9))+P(f'M{x+40} 540 h440 v170 h-440Z','#6b4024',5)+P(f'M{x+20} 700 h480 v110 h-480Z','#b8743c')
        for q in range(7):
            X=x+70+q*62;s+=[E(X,676,22,28,'#e8e0d0',5)+P(f'M{X-12} 640 h24',w=7),P(f'M{X-24} 700 v-66 h48 v66Z',('#e8a51c','#d94f3a','#3f9b5a')[q%3],5),E(X,684,26,20,('#e2402c','#5cab4a','#f59a23')[q%3],5),P(f'M{X-26} 700 L{X} 640 L{X+26} 700Z','#f7a824',5),P(f'M{X-14} 700 v-90 h28 v90Z',('#d4122a','#1d6fb8','#2f9e4f')[q%3],5)][i]
    s+='<rect y="800" width="1920" height="280" fill="#b9b4ac"/><rect y="800" width="1920" height="26" fill="#8f8a82"/>'
    for i in range(12):x=wrap(i,200,o,12);s+=P(f'M{x} 950 h90',w=12,st='#fff')
    return s,pos
def office(t,sh):
    s='<rect width="1920" height="1080" fill="#bfe0cf"/><rect y="560" width="1920" height="270" fill="#8cc0a6"/><rect y="820" width="1920" height="260" fill="#a7927a"/>'+P('M0 820 H1920',w=7)+''.join(P(f'M{x} 820 L{x*1.5-480} 1080',w=4,st='#8f7a62') for x in range(0,1921,160))
    a=t*13;s+=P('M960 0 V120',w=12)+G(''.join(P(f'M0 0 L{250*C(a+q*2.094):.0f} {26*S(a+q*2.094):.0f}',w=34)+P(f'M0 0 L{250*C(a+q*2.094):.0f} {26*S(a+q*2.094):.0f}',w=24,st='#d9c9a8') for q in range(3))+E(0,0,34,24,'#a9662f',6),960,130)
    s+=P('M120 170 h420 v340 h-420Z','#a9defa')+P('M330 170 v340 M120 340 h420',w=8)+E(1500,250,74,74,'#fff',8)+P(f'M1500 250 L{1500+44*C(t*3):.0f} {250+44*S(t*3):.0f} M1500 250 L{1500+58*C(t*9):.0f} {250+58*S(t*9):.0f}',w=8)
    for q,(x,n) in enumerate(((1690,9),(1800,13))):
        for i in range(n):s+=P(f'M{x-50+S(i*2+q)*9+sh*S(t*50+i)*6:.1f} {820-i*32} h100 v-30 h-100Z',('#e8c27a','#d98e6a','#8fb4d8','#e8e0c8')[(i+q)%4],5)
    return s
DESK=P('M1010 760 h560 v40 h-560Z','#a9662f')+P('M1040 800 h500 v150 h-500Z','#8a4a22')+P('M1070 826 h200 v100 h-200Z M1310 826 h200 v100 h-200Z','#7a3f1c',5)
def garba(t):
    s='<defs><radialGradient id="g" cx=".5" cy=".35" r=".9"><stop offset="0" stop-color="#c2286f"/><stop offset="1" stop-color="#2a1050"/></radialGradient></defs><rect width="1920" height="1080" fill="url(#g)"/>';Q=('#ffd23c','#5be38a','#6bc7ff','#ff7a5b')
    s+=''.join(f'<path d="M960 -60 L{960+1500*C(a):.0f} {-60+1500*S(a):.0f} L{960+1500*C(a+.12):.0f} {-60+1500*S(a+.12):.0f}Z" fill="{Q[i%4]}" opacity=".16"/>' for i,a in enumerate([.35+q*.3+.12*S(t*2+q) for q in range(9)]))
    for i in range(11):
        x=i*192;s+=P(f'M{x} 0 L{x+96} {130+(i%2)*30} L{x+192} 0Z',Q[i%4],5)
    s+='<ellipse cx="960" cy="930" rx="1100" ry="230" fill="#6a1f5c"/><ellipse cx="960" cy="930" rx="820" ry="150" fill="none" stroke="#ffd23c" stroke-width="7" stroke-dasharray="26 22" opacity=".7"/>'
    return s
def coins(t):return ''.join(E((i*271)%1880+20,(t*520+i*157)%1300-120,abs(C(t*6+i))*28+4,28,'#ffce28',6) for i in range(30))
SC=[('farm',5.6),('baz',6.0),('off',7.6),('gar',6.4)];ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC)
def fr(i):
    T=i/25;j=max(q for q,s in enumerate(ST) if T>=s);n,_=SC[j];t=T-ST[j]
    if n=='farm':
        x=-420+1330*ease(t/2.0)+S(t*1.4)*24;im=svg(farm(t)+tractor(x,1000,t)+dog(x-590+S(t*2)*40,1020,1.05,t,t*19,1,max(0,S(t*5))*30));put(im,'h0',960,140,t,.3,2.4);put(im,'b1',1130,200,t,2.5)
    elif n=='baz':
        s,pos=bazar(t);run=t>2.9;ph=t*8 if not run else t*15;kx=900+(230*ease((t-2.9)/.8) if run else 0);gx=520+(-90*S(min(1,t/2.6)*math.pi) if not run else 330*ease((t-3.1)/1.2)-10);s2=svg(s)
        for x,k in zip(pos,SI):
            if -400<x<1880:
                a=int(x+70);c=max(0,-a)
                if c<k.width:s2.alpha_composite(k.crop((c,0,k.width,k.height)),(a+c,326))
        im=s2;im.alpha_composite(svg(kaka2(kx,1020,1.0,T,ph,.8,mood='ok' if not run else 'joy',run=run,stick=not run)+girl2(gx,1035,1.18,T,ph*1.15,.8,mood='shock' if 1.2<t<2.7 else 'joy' if run else 'ok',run=1 if t>1.2 else 0)+dog(gx-290,1045,.9,T,T*19)))
        put(im,'b2',820,215,t,1.0,2.8);put(im,'b3',1330,150,t,3.1)
    elif n=='off':
        hit=3.3;sh=max(0,1-(t-hit)/.9) if t>=hit else 0;wk=t<2.3;kx=-160+800*min(1,t/2.3);mood='sleep' if t<hit else 'shock' if t<5.4 else 'ok';up=95*S(min(1,(t-hit)/.55)*math.pi) if t>=hit else 0
        ka=((110,-30),(-70+ (0 if t<hit-.12 else 95),-15)) if 2.3<t<5.4 else ((100,20),(80,-20));ge=t-1.0
        gg=girl2(-200+520*min(1,ge/2.2),1030,1.15,T,ge*9 if 0<ge<2.2 else None,.8,mood='shock' if t>hit and t<4.4 else 'joy' if t>5.4 else 'ok',air=0 if not t>5.6 else abs(S((t-5.6)*7))*50)
        sa=((60,60),(120,-60)) if mood=='sleep' else ((235+S(t*20)*14,10),(305+S(t*20)*14,-10)) if mood=='shock' else ((110,-40),(200,-10))
        c=office(T,sh)+sahib(1290,790,1.15,T,mood,.6*abs(S(t*10)),up,sa)+DESK+gg+kaka2(kx,1030,1.05,T,t*8 if wk else None,.8,talk=.7*abs(S(t*11)) if t>3.6 and t<5.3 else 0,mood='angry' if t>2.3 and t<5.4 else 'joy' if t>5.4 else 'ok',arms=ka)
        if t>=hit:
            for q in range(16):
                a=t-hit-q*.02
                if a>0:X=1300+(q-8)*70*a*1.3;Y=740-620*a+430*a*a+q%3*30;c+=G(P('M-36 -46 h72 v92 h-72Z','#fff',4)+P('M-22 -26 h44 M-22 -6 h44 M-22 14 h30',w=4,st='#8fa6c8'),X,Y,1,a*260+q*40)
        if t>5.6:c+=G(P('M-70 -92 h140 v184 h-140Z','#fff')+P('M-44 -52 h88 M-44 -22 h88 M-44 8 h60',w=6,st='#8fa6c8')+E(24,52,28,28,'#d4122a'),1040,640,1.05*ease((t-5.6)/.3)+.01,-8)
        im=svg(c);im.alpha_composite(KAL,(1125,834))
        if sh>0:im=Image.fromarray(np.roll(np.asarray(im),(int(S(t*70)*16*sh),int(C(t*61)*12*sh)),(0,1)))
        if t<hit:
            for q in range(2):
                a=(t*.7+q*.5)%1;put(im,'z',1500+int(a*90),int(440-a*170),1,0) if q==0 else 0
        put(im,'b4',930,200,t,3.55,5.4);put(im,'b5',1060,210,t,5.45)
    else:
        a=t*1.5;ac=[]
        for q,(k,o) in enumerate((('k',0),('g',2.1),('s',4.2))):
            X=960+560*C(a+o);Y=930+120*S(a+o);z=.82+.2*(S(a+o)+1)/2;tn=-S(a+o);tn=max(-1,min(1,tn*1.6));bt=T*7.2+q;ar=((200+S(bt)*70,-30),(340-S(bt)*70,30));jp=abs(S(bt*.5+q))*46
            ac.append((Y,kaka2(X,Y,z,T,None,tn,.4,ar,'joy',S(bt)*7,0,0,jp) if k=='k' else girl2(X,Y,z*1.15,T,None,tn,.4,ar,'joy',S(bt)*9,0,jp*1.2,'#e3192f','#8c0010',0) if k=='g' else dog(X,Y,z*1.05,T,T*15,1 if tn>=0 else -1,jp*1.4)))
        im=svg(garba(T)+coins(t)+''.join(z for _,z in sorted(ac)));put(im,'h1',960,150,t,.2,2.6);put(im,'h2',960,160,t,2.7);put(im,'h3',960,315,t,3.1)
    im.alpha_composite(LG,(1920-LG.width-28,24))
    if t<.2 and j:   # iris-like white flash
        im=Image.blend(im.convert('RGB'),Image.new('RGB',im.size,'white'),1-t/.2)
    return im.convert('RGB').tobytes()
if __name__=='__main__':
    if len(sys.argv)>1:
        X=[1.7,4.2,6.9,9.9,13.2,15.3,18.3,20.4,23.4]
        for q,x in enumerate(X):Image.frombytes('RGB',(1920,1080),fr(int(x*25))).resize((800,450)).save(f'm{q}.jpg')
        sys.exit()
    SR=g.SR;s=np.zeros((int(D*SR),2),'f4');w=g.pcm(g.Q+'win.mp3',0,None);a=D-13.45
    for z in range(4):
        at=a-z*12.4
        if at<-12.4:break
        x=g.ramp(w if z==0 else w[:int(12.7*SR)],.3 if at>0 else .01,.3);c=max(0,int(-at*SR));x=x[c:];at=max(0,at);i=int(at*SR);n=min(len(x),len(s)-i);s[i:i+n]+=x[:n]*.5
    lo,hi=int(ST[2]*SR),int((ST[2]+3.25)*SR);s[lo:hi]*=np.linspace(.35,.2,hi-lo)[:,None]
    for q in ST[1:]:g.put(s,g.whoosh(),q-.1,1)
    for q in(.3,2.5,ST[1]+1,ST[1]+3.1,ST[2]+3.55,ST[2]+5.45,ST[3]+.2,ST[3]+2.7):g.put(s,g.ding(1050),q,.7)
    n=int(.5*SR);u=np.arange(n)/SR;th=(np.sin(2*np.pi*(150*u-110*u*u))*np.exp(-u*9)+np.random.default_rng(1).standard_normal(n)*np.exp(-u*30)*.5)*.8;g.put(s,np.stack([th,th],1).astype('f4'),ST[2]+3.3,1)
    u=np.arange(int(5.4*SR))/SR;en=(np.sin(2*np.pi*46*u)+.6*np.sin(2*np.pi*92*u+1))*(.6+.4*np.sign(np.sin(2*np.pi*11*u)))*.07;g.put(s,np.stack([en,en],1).astype('f4'),0,1)
    for q in range(2):
        u=np.arange(int(1.1*SR))/SR;sn=np.random.default_rng(q).standard_normal(len(u));sn=np.convolve(sn,np.ones(40)/40,'same')*np.sin(np.pi*u/1.1)**2*(1+np.sin(2*np.pi*32*u))*.9;g.put(s,np.stack([sn,sn],1).astype('f4'),ST[2]+.4+q*1.5,1)
    s.astype('f4').tofile('t.raw');p=subprocess.Popen(['ffmpeg','-v','quiet','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','t.raw','-vf','scale=1280:720','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart','/home/claude/out/Tamara_Haknu_Dhamal_Namuno.mp4'],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*25)),5):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
