"""The moving sample, second quality: light and shade on every figure, a moving camera, fuller places, effects, 1080p30."""
import cv2,io
from tl import *
import tl
FPS=30;W0,H0=1920,1080;cv2.setNumThreads(1)
def raw(body):
    a=np.frombuffer(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080">{body}</svg>'.encode(),output_width=1920,output_height=1080),'u1');return cv2.cvtColor(cv2.imdecode(a,cv2.IMREAD_UNCHANGED),cv2.COLOR_BGRA2RGBA)
def shift(a,dx,dy):return cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(W0,H0))
def lit(L,tint=(40,16,60),dark=.42,rim=(255,240,200),glow=.5,dirx=1):
    """light from the upper side: dark inner edge away from it, warm rim towards it"""
    a=L[...,3];q=cv2.resize(a,(W0//2,H0//2),interpolation=cv2.INTER_AREA)
    sh=lambda dx,dy,b:cv2.resize(cv2.GaussianBlur(cv2.subtract(q,cv2.warpAffine(q,np.float32([[1,0,dx*dirx/2],[0,1,dy/2]]),(W0//2,H0//2))),(0,0),b),(W0,H0))
    m=cv2.min(sh(-34,-22,5),a);r=cv2.min(sh(13,11,1.6),a);rgb=L[...,:3];y=cv2.cvtColor(rgb,cv2.COLOR_RGB2GRAY);r[y<70]=0
    m3=cv2.merge([m]*3).astype('u2');r3=cv2.merge([r]*3).astype('u2');d=int(dark*256);g=int(glow*256);T=np.array(tint,'u2');C_=np.array(rim,'u2')
    x=rgb.astype('u2');k=(m3*d)>>8;x=(x*(255-k)+T*k)//255;k=(r3*g)>>8;x=(x*(255-k)+C_*k)//255;return np.dstack([x.astype('u1'),a])
def over(b,L):
    ys=np.where(L[...,3].any(1))[0]
    if len(ys):
        s=slice(ys[0],ys[-1]+1);a=L[s][...,3:].astype('u2');b[s]=((L[s][...,:3].astype('u2')*a+b[s].astype('u2')*(255-a))//255).astype('u1')
    return b
yy,xx=np.mgrid[0:H0,0:W0].astype('f4');VG=np.clip(1.06-.42*(((xx-960)/1200)**2+((yy-520)/760)**2)**1.3,.55,1);VG=cv2.merge([(VG*255).astype('u1')]*3)
def glowat(x,y,r,c,k):d=np.exp(-(((xx-x)**2+(yy-y)**2)/(r*r)))*k;return np.dstack([(d*v).astype('u1') for v in c])
SUN=glowat(1380,430,620,(255,190,90),.40);LAMP=glowat(960,120,900,(255,250,210),.11);STAGE=glowat(960,820,900,(255,120,190),.16)
def smooth(p):p=min(1,max(0,p));return p*p*(3-2*p)
def cam(im,keys,t,roll=0,shake=0):
    """keys: (time, zoom, x, y)"""
    a=keys[0]
    for b in keys[1:]:
        if t<b[0]:p=smooth((t-a[0])/(b[0]-a[0]));z,x,y=[a[i]+(b[i]-a[i])*p for i in(1,2,3)];break
        a=b
    else:z,x,y=a[1:]
    w,h=960/z,540/z;m=1.0+abs(roll)*.03;w/=m;h/=m;x=min(max(x,w),1920-w)+shake*S(t*83);y=min(max(y,h),1080-h)+shake*C(t*71)
    M=cv2.getRotationMatrix2D((x,y),roll,z*m);M[0,2]+=960-x;M[1,2]+=540-y;return cv2.warpAffine(im,M,(W0,H0),flags=cv2.INTER_LINEAR if z*m<1.02 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def person(x,y,s,c,t,k,hat=0,tal=0):
    b=S(t*3+k)*4;g=P('M-50 70 Q-56 -14 0 -18 Q56 -14 50 70Z',c)+E(0,-58,38,41,('#d79a66','#c98852','#e3ab78')[k%3],6)+(P('M-40 -66 Q-52 -108 0 -112 Q52 -108 40 -66 Q0 -84 -40 -66Z',('#f4f0e4','#e8503a','#3f9b5a')[k%3]) if hat else P('M-38 -62 Q-36 -106 0 -106 Q36 -106 38 -62 Q0 -84 -38 -62Z','#26170f'))
    g+=E(-13,-56,4.5,6 if blink(t,k)>.3 else 1,INK)+E(13,-56,4.5,6 if blink(t,k)>.3 else 1,INK)+mouth(0,-38,10,tal*abs(S(t*9+k)));g+=arm(44,-2,-60+S(t*8+k)*24,-10,34,34,c,20,'#d79a66',12) if k%2 else '';return G(g,x,y+b,s)
def birds(t,y=170,c='#3a2418'):return ''.join(P(f'M{(t*90+q*170)%2300-200-24:.0f} {y+q*31%90-abs(S(t*9+q))*16:.0f} q18 -4 24 {8+abs(S(t*9+q))*10:.0f} q6 {-12-abs(S(t*9+q))*10:.0f} 24 -8',w=6,st=c) for q in range(5))
def kites(t):
    s=''
    for q,(x,y,c,e) in enumerate(((330,130,'#d4122a','#ffce28'),(760,90,'#1d6fb8','#fff'),(1500,150,'#2f9e4f','#ffce28'))):
        X=x+S(t*1.7+q*2)*46;Y=y+C(t*2.3+q)*22;s+=P(f'M{X:.0f} {Y:.0f} Q{X-90:.0f} {Y+260:.0f} {X-260:.0f} 620',w=2.5,st='#fff')+G(P('M0 -52 L46 0 L0 52 L-46 0Z',c,5)+P('M0 -52 L46 0 L0 0Z',e,0)+P('M0 52 l-14 26 h28Z',e,4),X,Y,1,18*S(t*2.6+q))
    return s
def dust(x,y,t,n=5):return ''.join(E(x-a*170+q*9,y-a*46-q%2*10,14+a*30,11+a*22,'#fff6e4',0,f'opacity="{.75*(1-a):.2f}"') for q in range(n) for a in [((t*2.4+q/n)%1)])
def lines(t):return ''.join(P(f'M{(1-((t*3+q*.37)%1))*2500-300:.0f} {150+q*83%860} h{160+q*47%220}',w=5,st='#fff',x='opacity=".6"') for q in range(13))
def star(x,y,r,a):return P('M'+' L'.join(f'{x+r*(1 if q%2 else .62)*C(q*math.pi/11+a):.0f} {y+r*(1 if q%2 else .62)*S(q*math.pi/11+a):.0f}' for q in range(22))+'Z','#ffd21f',10)
B['dh']=big('ધડામ!',(212,18,42),104);B['t1']=bubble('ટીપું, જલ્દી! ફોર્મ ભરવા જઈએ!',760,'l');B['b4']=bubble('સાહેબ!! દીકરીનું ફોર્મ ક્યાં છે?',620,'l')
SC=[('farm',5.8),('baz',6.4),('off',8.6),('gar',6.6)];ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC);HIT=3.9
def bgblur(b,k):return cv2.GaussianBlur(b,(0,0),k)
def fr(i):
    T=i/FPS;j=max(q for q,s in enumerate(ST) if T>=s-1e-6);n,dd=SC[j];t=T-ST[j];txt=[]
    if n=='farm':
        x=-420+1330*ease(t/2.0)+S(t*1.4)*24;b=bgblur(raw(farm(t)+birds(t,150,'#7a3a20'))[...,:3],1.3);L=raw(tractor(x,1000,t)+dust(x-190,1000,t,6)+dog(x-590+S(t*2)*40,1020,1.05,t,t*19,1,max(0,S(t*5))*30))
        im=over(b,lit(L,(90,20,50),.45,(255,214,130),.75,-1));fg=raw(''.join(G(P('M0 0 Q-14 -90 -46 -150 M0 0 Q6 -110 0 -190 M0 0 Q20 -90 56 -140',w=20,st='#33621c')+E(0,-196,26,22,'#fff',5)+E(56,-146,20,17,'#fff',5),wrap(q,700,t*1250,4),1120,1.25) for q in range(4)))
        im=over(im,bgblur(fg,5));im=cv2.add(im,SUN);im=cam(im,[(0,1,960,540),(2.3,1,960,540),(3.4,1.42,860,560),(5.8,1.5,840,550)],t);txt=[('h0',960,150,.3,2.3),('t1',1210,170,3.0,99)]
    elif n=='baz':
        s,pos=bazar(t);o=t*430;run=t>3.1;ph=t*8 if not run else t*15;kx=900+(230*ease((t-3.1)/.8) if run else 0);gx=520+(-90*S(min(1,t/2.8)*math.pi) if not run else 330*ease((t-3.3)/1.2)-10)
        i0=s.index('<rect y="800"');shop=''.join(person(x+120+(k%2)*250,612,.95,('#2f6fd6','#c4392c','#2fae5f','#8a4fc0','#e8a51c')[k],t,k,k%2,.8) for k,x in enumerate(pos));road=s[i0:]
        walkers=''.join(person((wrap(q,900,t*(560 if q%2 else 340),4)),742+q%2*10,1.1,('#1aa5a5','#d9548f','#e8a51c','#5a78d8')[q],t,q+1,q%2) for q in range(4))
        b0=raw(s[:i0]+kites(t)+birds(t,90)+shop+road+walkers+cow(wrap(1,2600,t*430-500,2)+400,880,.95,t))[...,:3];B1=Image.fromarray(b0).convert('RGBA')
        for x,k in zip(pos,SI):
            a=int(x+70);c=max(0,-a)
            if -400<x<1880 and c<k.width:B1.alpha_composite(k.crop((c,0,k.width,k.height)),(a+c,326))
        b=bgblur(np.asarray(B1.convert('RGB')),1.5);sq=1.2<t<2.9
        sw=''.join(P(f'M{gx-104+q*22} {600-abs(S(t*7+q))*36:.0f} q-9 16 0 22 q9 -6 0 -22Z','#7fd0ff',3) for q in range(3)) if sq else ''
        L=raw((dust(kx-60,1024,t,5)+dust(gx-60,1040,t+.2,5) if run else '')+kaka2(kx,1020,1.0,T,ph,.8,mood='ok' if not run else 'joy',run=run,stick=not run)+girl2(gx,1035,1.18,T,ph*1.15,.8,mood='shock' if sq else 'joy' if run else 'ok',run=1 if t>1.2 else 0)+dog(gx-290,1045,.9,T,T*19)+sw+(lines(t) if run else ''))
        im=over(b,lit(L,(30,30,80),.4));im=cv2.add(im,(LAMP*.6).astype('u1'));im=cam(im,[(0,1,960,540),(.9,1,960,540),(1.6,1.45,600,640),(2.7,1.45,600,640),(3.4,1.04,960,540),(6.4,1.14,1000,600)],t);txt=[('b2',900,220,1.5,3.0),('b3',1330,170,3.5,99)]
    elif n=='off':
        hit=HIT;t0=max(0,t-.9);sh=max(0,1-(t-hit)/.9) if t>=hit else 0;wk=.0<t0<2.3;kx=-160+800*min(1,t0/2.3);mood='sleep' if t<hit else 'shock' if t<6.2 else 'ok';up=105*S(min(1,(t-hit)/.55)*math.pi) if t>=hit else 0
        wind=smooth((t-hit+.62)/.45);ka=((110,-30),(80-165*wind,-15)) if 3.2<t<hit-.09 else ((110,-30),(24,-10)) if hit-.09<=t<6.2 else ((100,20),(80,-20));ge=t-1.6
        gg=girl2(-200+520*min(1,ge/2.1),1030,1.15,T,ge*9 if 0<ge<2.1 else None,.8,mood='shock' if hit<t<5.2 else 'joy' if t>6.2 else 'ok',air=0 if t<6.4 else abs(S((t-6.4)*7))*50)
        sa=((60,60),(120,-60)) if mood=='sleep' else ((235+S(t*20)*14,10),(305+S(t*20)*14,-10)) if mood=='shock' else ((110,-40),(200,-10))
        web=P('M0 0 L190 30 M0 0 L150 120 M0 0 L40 190 M90 14 Q84 60 62 72 Q40 80 20 92 M150 24 Q142 96 112 90 Q70 132 32 152',w=3.5,st='#fff',x='opacity=".8"')
        b=bgblur(raw(office(T,sh)+web+P('M640 230 h200 v150 h-200Z','#fff6dc')+P('M664 262 h150 M664 292 h150 M664 322 h96',w=7,st='#c4392c'))[...,:3],1.1)
        fly=''.join(E(1290+S(t*5+q*2)*120,430+C(t*7+q)*50,6,5,'#222')+E(1284+S(t*5+q*2)*120,425+C(t*7+q)*50,6,3,'#dff') for q in range(3)) if t<hit else ''
        cup=P('M1460 712 h52 v34 q-26 18 -52 0Z','#fff',5)+P('M1512 720 q22 4 4 22',w=5)+''.join(P(f'M{1474+q*22} {700-10*q} q{10*S(t*3+q):.0f} -16 0 -32 q{-10*S(t*3+q):.0f} -14 0 -30',w=5,st='#fff',x='opacity=".7"') for q in range(2))
        kk=kaka2(kx,1030,1.05,T,t0*8 if wk else None,.8,talk=.7*abs(S(t*11)) if 4.3<t<6.1 else 0,mood='angry' if 3.2<t<6.2 else 'joy' if t>=6.2 else 'ok',arms=ka,lean=-7*wind if 3.2<t<hit-.09 else 9*sh)
        c=sahib(1290,790,1.15,T,mood,.6*abs(S(t*10)),up,sa)+fly+DESK+cup+gg+kk
        if t>=hit:
            for q in range(26):
                a=t-hit-q*.014
                if a>0:X=1290+(q-13)*58*a*1.4;Y=740-(560+q*37%260)*a+400*a*a;c+=G(P('M-36 -46 h72 v92 h-72Z','#fff',4)+P('M-22 -26 h44 M-22 -6 h44 M-22 14 h30',w=4,st='#8fa6c8'),X,Y,.8+q%4*.12,a*230+q*40)
        if t>6.3:c+=G(P('M-70 -92 h140 v184 h-140Z','#fff')+P('M-44 -52 h88 M-44 -22 h88 M-44 8 h60',w=6,st='#8fa6c8')+E(24,52,28,28,'#d4122a'),1040,640,1.05*ease((t-6.3)/.3)+.01,-8)
        L=lit(raw(c),(20,40,60),.4,(255,255,240),.55);K_=np.asarray(KAL);y0,x0=834,1125;z=L[y0:y0+84,x0:x0+330];al=K_[...,3:].astype('u2');z[...,:3]=((K_[...,:3].astype('u2')*al+z[...,:3].astype('u2')*(255-al))//255).astype('u1')
        im=cv2.add(over(b,L),LAMP)
        im=cam(im,[(0,1.75,1290,560),(1.0,1.6,1290,570),(2.3,1.02,960,560),(3.7,1.06,960,560),(3.95,1.32,1080,600),(5.0,1.24,1060,600),(6.2,1.02,960,540),(6.9,1.02,960,540),(8.6,1.3,820,640)],t,shake=18*sh)
        if hit<=t<hit+.7:
            p=ease((t-hit)/.12);s_=raw(star(930,215,235*p,.2*S(t*30)));im=over(im,s_);txt=[('dh',930,215,hit,hit+.7)]
        if t<3.3:txt+=[('z',1330+int((t*.8%1)*120),int(330-(t*.8%1)*150),-9,99)]
        txt+=[('b4',760,190,4.65,6.2),('b5',1080,190,6.25,99)]
    else:
        a=t*1.5;ac=[];cr=''.join(person(90+q*158+S(t*2+q)*8,590-abs(S(t*7.2/2+q))*26,1.05,('#2f6fd6','#ffb81c','#2fae5f','#d9548f','#1aa5a5')[q%5],t,q,q%2,1) for q in range(12))
        for k,o in(('k',0),('g',2.1),('s',4.2)):
            X=960+540*C(a+o);Y=940+100*S(a+o);z=.86+.22*(S(a+o)+1)/2;tn=max(-1,min(1,-S(a+o)*1.6));bt=T*7.2+o;ar=((200+S(bt)*70,-30),(340-S(bt)*70,30));jp=abs(S(bt*.5+o))*60;sq=1+.07*S(bt)
            ac.append((Y,G(kaka2(0,0,1,T,None,tn,.4,ar,'joy',S(bt)*7,0,0,jp) if k=='k' else girl2(0,0,1.18,T,None,tn,.4,ar,'joy',S(bt)*9,0,jp*1.2,'#e3192f','#8c0010',0) if k=='g' else dog(0,0,1.1,T,T*15,1 if tn>=0 else -1,jp*1.4),X,Y,z*sq,0,0,0,z*(2-sq))))
        bg=raw(garba(T)+cr)[...,:3];b=bgblur(bg,2.2);cf=''.join(f'<rect x="{(q*173+S(t*3+q)*40)%1920:.0f}" y="{(t*(230+q%5*50)+q*97)%1200-60:.0f}" width="16" height="{4+abs(C(t*7+q))*16:.0f}" fill="{("#ffd23c","#5be38a","#6bc7ff","#ff7a5b","#fff")[q%5]}" transform="rotate({q*31} {(q*173)%1920} 500)"/>' for q in range(46))
        im=over(b,lit(raw(coins(t)+''.join(z for _,z in sorted(ac))),(60,0,80),.45,(255,210,120),.8));im=over(im,raw(cf));im=cv2.add(im,STAGE);im=cam(im,[(0,1.35,960,760),(1.5,1.02,960,540),(6.6,1.16,960,620)],t,1.6*S(t*1.8));txt=[('h1',960,150,.3,2.7),('h2',960,160,2.8,99),('h3',960,315,3.2,99)]
    im=cv2.multiply(im,VG,scale=1/255);p=Image.fromarray(im).convert('RGBA')
    for q,x,y,a,z in txt:put(p,q,x,y,t,a,z)
    p.alpha_composite(LG,(1920-LG.width-28,24));im=np.asarray(p.convert('RGB'))
    if t<.3 and j:   # a circle opens on the new place
        m=np.zeros((H0,W0),'u1');cv2.circle(m,(960,560),int(1250*smooth(t/.3))+2,255,-1,cv2.LINE_AA);im=cv2.bitwise_and(im,cv2.merge([m]*3))
    return im.tobytes()
def sound():
    SR=g.SR;s=np.zeros((int(D*SR),2),'f4');w=g.pcm(g.Q+'win.mp3',0,None);a=D-13.45;st=lambda x:np.stack([x,x],1).astype('f4');u=lambda d:np.arange(int(d*SR))/SR;rn=np.random.default_rng(4)
    for z in range(4):
        at=a-z*12.4
        if at<-12.4:break
        x=g.ramp(w if z==0 else w[:int(12.7*SR)],.3 if at>0 else .01,.3);c=max(0,int(-at*SR));x=x[c:];at=max(0,at);i=int(at*SR);n=min(len(x),len(s)-i);s[i:i+n]+=x[:n]*.5
    lo,hi=int(ST[2]*SR),int((ST[2]+HIT)*SR);s[lo:hi]*=.16
    for q in ST[1:]:g.put(s,g.whoosh(),q-.1,1)
    for q in(.3,3.0,ST[1]+1.5,ST[1]+3.5,ST[2]+4.65,ST[2]+6.25,ST[3]+.3,ST[3]+2.8):g.put(s,g.ding(1050),q,.6)
    v=u(.7);g.put(s,st((np.sin(2*np.pi*(150*v-90*v*v))*np.exp(-v*7)+rn.standard_normal(len(v))*np.exp(-v*26)*.6)*.95),ST[2]+HIT,1)
    v=u(5.7);g.put(s,st((np.sin(2*np.pi*46*v)+.6*np.sin(2*np.pi*92*v+1))*(.6+.4*np.sign(np.sin(2*np.pi*11*v)))*.06),0,1)
    def bark():v=u(.13);f0=620-1900*v;x=np.sign(np.sin(2*np.pi*np.cumsum(f0)/SR))*.5+rn.standard_normal(len(v))*.25;return st(np.convolve(x,np.ones(9)/9,'same')*np.sin(np.pi*v/.13)*.42)
    for q in(.9,1.12,2.5,ST[1]+4.6,ST[1]+4.8,ST[3]+1.2,ST[3]+1.4):g.put(s,bark(),q,1)
    def step():v=u(.07);return st(np.convolve(rn.standard_normal(len(v)),np.ones(14)/14,'same')*np.exp(-v*55)*.9)
    q=ST[1]
    while q<ST[1]+6.2:g.put(s,step(),q,.8);q+=.39 if q<ST[1]+3.1 else .21
    q=ST[2]+.9
    while q<ST[2]+3.2:g.put(s,step(),q,1);q+=.39
    for q in range(3):v=u(1.0);x=np.convolve(rn.standard_normal(len(v)),np.ones(40)/40,'same')*np.sin(np.pi*v)**2*(1+np.sin(2*np.pi*32*v))*.9;g.put(s,st(x),ST[2]+.2+q*1.2,1)
    v=u(.45);g.put(s,st(np.sin(2*np.pi*np.cumsum(260+700*v+60*np.sin(2*np.pi*18*v))/SR)*np.exp(-v*5)*.3),ST[2]+HIT+.08,1);return s
if __name__=='__main__':
    if len(sys.argv)>1:
        X=[1.7,4.9,8.0,11,12.9,15.6,16.25,17.6,20.2,22,26]
        for q,x in enumerate(X):Image.frombytes('RGB',(1920,1080),fr(int(x*FPS))).resize((800,450)).save(f'u{q}.jpg')
        sys.exit()
    sound().astype('f4').tofile('t2.raw');p=subprocess.Popen(['ffmpeg','-v','quiet','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-f','f32le','-ar',str(g.SR),'-ac','2','-i','t2.raw','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart','/home/claude/out/Tamara_Haknu_Dhamal_Namuno_2.mp4'],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*FPS)),5):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
