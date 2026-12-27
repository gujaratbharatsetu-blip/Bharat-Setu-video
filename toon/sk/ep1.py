from sets import *
import googly as g
from multiprocessing import Pool
SC=[('sleep',3.2),('caw',2.8),('ask',2.6),('caw2',3.4),('title',3.8),('walk',3.6),('form',4.4),('which',2.6),('laugh',5.0),('money',9.0),('who',11.5),('year',5.2),('four',3.2),('drop',3.8),('wife',3.0),('send',6.0),('last',4.0),('end',4.6)]
ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC);ID={n:i for i,(n,_) in enumerate(SC)}
TX=dict(caw='લાખ રૂપિયા! લાખ રૂપિયા!',ask='ક્યાં પડ્યા છે?',caw2='રમેશના ઘરમાં! ને રમેશને જ ખબર નથી!',walk='ચાલ, રમેશને જગાડીએ!',form='રમેશ! દીકરીનું ફોર્મ ભર્યું?',which='કયું ફોર્મ?',laugh='રીલ રોજની સો જુએ છે, ને લાખ રૂપિયાનું ફોર્મ નથી ખબર!',four='અમારી દીકરી તો ચાર મહિનાની છે!',drop='તો મોબાઈલ મૂક, ને ફોર્મ ઉપાડ!',wife='હું તો ક્યારની કહું છું!',send='તમારા ગામમાં કોના ઘરે દીકરી જન્મી છે? આ વિડિયો અત્યારે જ મોકલો!',last='નહીંતર સવારે હું કા-કા કરવા આવીશ!')
BP=dict(walk=(1330,150,900,'l'),caw=(430,200,470,'r'),ask=(1400,190,700,'l'),caw2=(420,215,680,'r'),form=(1240,115,1050,'l'),which=(1400,130,700,'l'),laugh=(545,250,860,'r'),four=(1175,130,1150,'l'),drop=(1215,115,1100,'l'),wife=(620,130,900,'r'),send=(455,290,860,'r'),last=(1330,165,760,'l'))
B={k:BB(TX[k],BP[k][2],BP[k][3]) for k in TX}
T0=big('લાખ રૂપિયાની ઊંઘ!',RED,118);T1=big('સાવજ અને કાગો',RED,150);T2=big('તમારા હકનું : ભાગ 1',NV,76);E1=big('ફોલો કરો ભારત સેતુ ન્યુઝ',RED,104);E2=big('તમારા હકની વાત, દર વખતે સહેલી ભાષામાં',NV,58)
LB=Image.open('/home/claude/repo/assets/brand/bharat_setu_logo.png').convert('RGBA');LB=LB.crop(LB.getbbox());LB=LB.resize((440,int(440*LB.height/LB.width)),Image.LANCZOS)
YW=(255,226,120);WT=(250,250,240);BR={}
def board_text(rows,ttl,x0=760,x1=1880):
    k=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(k);d.text(((x0+x1)//2,118),ttl,font=f(82),fill=YW,anchor='mm');w=f(82).getlength(ttl);d.line([((x0+x1)//2-w/2,176),((x0+x1)//2+w/2,172)],fill=YW,width=6);L=[k]
    for fn in rows:
        k=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(k));L.append(k)
    return L
def row(y,a,b,c=WT):return lambda d:(d.text((1190,y),a,font=f(50),fill=WT,anchor='lm'),d.text((1870,y),b,font=f(66),fill=c,anchor='rm'))
def tick(y,*ls):
    def go(d):
        d.line([(1186,y),(1202,y+18),(1232,y-22)],fill=(120,230,130),width=11,joint='curve')
        for i,l in enumerate(ls):d.text((1258,y+i*58),l,font=f(48),fill=WT,anchor='lm')
    return go
def tot(d):d.rounded_rectangle((1190,600,1880,730),22,fill=YW);d.text((1535,665),'કુલ ₹1,10,000',font=f(80),fill=(20,70,40),anchor='mm')
def yr(d):
    d.text((1540,330),'દીકરીના જન્મના',font=f(76),fill=WT,anchor='mm');d.rounded_rectangle((1200,410,1880,570),26,fill=RED);d.text((1540,488),'1 વર્ષમાં જ',font=f(112),fill='white',anchor='mm');d.text((1540,650),'અરજી કરો!',font=f(96),fill=YW,anchor='mm')
src=lambda d:d.text((1880,772),'માહિતી: wcd.gujarat.gov.in',font=f(30),fill=(190,215,195),anchor='rm')
BT=dict(money=board_text([row(275,'પહેલા ધોરણમાં','₹4,000'),row(385,'નવમા ધોરણમાં','₹6,000'),row(495,'18 વર્ષે','₹1,00,000',YW),tot,src],'વ્હાલી દીકરી યોજના'),
 who=board_text([tick(262,'જન્મ 2 ઓગસ્ટ 2019','કે ત્યાર પછી'),tick(398,'પહેલાં ત્રણ સંતાનમાંની','બધી દીકરીઓને'),tick(534,'મા-બાપની ભેગી આવક','વર્ષે ₹2 લાખ સુધી'),tick(670,'દીકરીના જન્મ વખતે માતાની','ઉંમર 18 કે વધુ'),lambda d:0],'કોને મળે?'),year=board_text([yr],'યાદ રાખજો!'))
AT=dict(money=[.2,.9,2.4,3.9,5.7,6.6],who=[.2,1.0,3.3,5.6,7.9,99],year=[.1,.7])
DL=dict(form=1.3,caw=.6)
ez=lambda p:(lambda q:q*q*(3-2*q))(min(1,max(0,p)))
def cot2(t,lion_,wake):
    im=P['cot'].copy();o=tk(t,lion_);b=bl(t,1.2) if not wake else (1. if t<ST[1]+.9 else bl(t,1.2));lid(im,505,604,25,27,YEL,-10,b);lid(im,578,557,19,20,YEL,-10,b)
    if lion_:
        s=4;x0,y0=540,610;p=cv2.resize(im[y0:y0+110,x0:x0+110],None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);h=4+15*o;cv2.ellipse(p,(int(52*s),int((50+h*.55)*s)),(int(25*s),int(h*s)),-36,0,360,(30,20,24),-1,cv2.LINE_AA);cv2.ellipse(p,(int(54*s),int((52+h*1.0)*s)),(int(14*s),int(max(1,h*.45)*s)),-36,0,360,(92,92,226),-1,cv2.LINE_AA);im[y0:y0+110,x0:x0+110]=cv2.resize(p,(110,110),interpolation=cv2.INTER_AREA);mv(im,584,705,48,30,2,9*o)
    rot(im,1270,830,45,60,1235,900,16*S(t*2.4));mv(im,760,760,210,130,0,-5*S(t*2.1));rot(im,905,690,75,70,830,640,9*S(t*3.7)*(1 if lion_ else .3));rot(im,540,600,175,155,470,760,1.6*S(t*1.1)+(4*S(t*5.3) if lion_ else 0));return im
def guest(t,im,talk,**k):   # the lion standing beside the cot
    shadow(im,330,1030,270,24);lion(im,place(1,330,1035,700),t,talk,point=1,**k);return im
def rays(t,a=(60,190,255),b=(40,160,250)):
    im=np.zeros((H,W,3),'u1');im[:]=b
    for i in range(12):
        q=t*.12+i*math.pi/6;cv2.fillPoly(im,[np.array([(960,470),(960+1700*C(q),470+1700*S(q)),(960+1700*C(q+math.pi/12),470+1700*S(q+math.pi/12))],'i4')],a,cv2.LINE_AA)
    return im
PL=cv2.resize(P['kago'][0:495,0:880],(W,H),interpolation=cv2.INTER_CUBIC);PL=cv2.GaussianBlur(PL,(0,0),5)
PS=cv2.resize(P['kago'][0:495,0:880],(W,H),interpolation=cv2.INTER_CUBIC);PS=cv2.GaussianBlur(PS,(0,0),2.2)
GR=cv2.resize(P['kago'][640:1000,0:560],(W,420),interpolation=cv2.INTER_CUBIC)
def road(x):   # village lane sliding past while they walk
    bg=np.empty((H,W,3),'u1');b=cv2.resize(PS,(2400,1350))[60:760];b=np.hstack([b,b[:,::-1]]);o=int(x*.55)%4800;q=np.take(b,np.arange(o,o+W)%4800,1);bg[:700]=q;g_=np.hstack([GR,GR[:,::-1]]);o=int(x)%(2*W);g2=np.take(g_,np.arange(o,o+W)%(2*W),1);bg[660:]=g2;u=np.linspace(0,1,60)[:,None,None];bg[640:700]=(q[640:700]*(1-u)+g2[:60]*u).astype('u1') if q.shape[0]>=700 else g2[:60];return bg
gest=lambda t,t1,a=.25:ez((t-a)/.35)*ez((t1-t)/.35)
def pair(cv,t0,s,x,y,L,K,gap=545,ground=1):
    if ground:shadow(cv,x-0,y,260*s,24*s);shadow(cv,x+gap*s,y,170*s,18*s)
    lion(cv,place(s,x,y,700),t0,**L);crow(cv,place(s,x+gap*s,y,1245),t0,**K)
def fr(i):
    t0=i/FPS;j=max(q for q,s in enumerate(ST) if t0>=s-1e-6);n,dd=SC[j];t=t0-ST[j];on=.2<t<dd-.45;e=ez(t/dd);ov=[]
    if n=='sleep':im=cam(cot(t0,sleep=1),1.42+.16*e,520,640);ov=[(T0,960,150,.15)]
    elif n=='caw':
        im=QB.copy();P['cot'],o_=QB,P['cot'];im=cot2(t0,0,1);P['cot']=o_;q=ez(t/.9);flying(im,R(-14*(1-q),1350,250,1,900*(1-q)**1.5,-160*(1-q)),t0,on);im=cam(im,1.25+.35*ez(t/1.2),760+470*ez(t/.8),470-170*ez(t/.8))
    elif n=='ask':P['cot'],o_=QB,P['cot'];im=cot2(t0,on,0);P['cot']=o_;im=cam(im,1.68+.08*e,590,610)
    elif n=='caw2':P['cot'],o_=QB,P['cot'];im=cot2(t0,0,0);P['cot']=o_;flying(im,R(4*S(t*3),1350,250,1,30*S(t*2.3),18*S(t*3.1)),t0,on);im=cam(im,1.5+.12*e,1270,300)
    elif n=='title':
        im=rays(t0);j_=abs(S(t*5.2))*70*(t>.5);q=ez(t/.45);a_=gest(t,9)
        pair(im,t0,.76,700-(1-q)*900,815,dict(talk=1.2<t<3.3,fore=-105*a_-22*a_*S(t*7),up=-10*a_,staff=-7*a_*S(t*5.2),lift=26*a_*abs(S(t*5.2))),dict(talk=t<2.6,ru=-14*a_*S(t*7),rf=26*a_*S(t*10.4),lf=-95*a_-25*a_*S(t*9),lu=12*a_,hop=j_*.8,legs=12*abs(S(t*5.2))));ov=[(T1,960,890,.45),(T2,960,1016,.9)]
    elif n=='walk':
        im=road(t*430);p=t*7.4;pair(im,t0,.9,700,1010,dict(walk=p,up=9*S(p),fore=-18-16*S(p)),dict(walk=p*1.25+.6,talk=on,ru=-16*S(p*1.25),rf=20*S(p*1.25),lu=18*S(p*1.25),lf=-70*gest(t,3.3)))
    elif n=='form':
        im=home(t0);q=min(1,t/1.25);w_=t<1.25;gt=gest(t,4.2,1.25);A=place(1,330-900*(1-q),1035,700);shadow(im,330-900*(1-q),1030,270,24);lion(im,A,t0,1.2<t<3.9,walk=t*7.2 if w_ else None,up=-6*gt,fore=(-8*S(t*7) if w_ else -92*gt-24*gt*S(t*7.5)),point=not w_,pa=-9*gt*S(t*8)+2*S(t*3));im=cam(im,1+.32*ez((t-1.1)/.6),640,430);on=t>1.2
    elif n=='which':im=cam(guest(t0,home(t0,ram=on,nod=-4),0),1.72+.1*e,960,330)
    elif n=='laugh':im=cam(laugh(t0),1+.07*e,1080,520)
    elif n in BT:
        k_=max([0]+[q for q,a in enumerate(AT[n]) if t>=a]);aim=dict(money=[-6,2,12,20,24,24],who=[-6,1,11,20,27,27],year=[-4,14])[n];u=ez((t-AT[n][k_])/.4);arm=aim[max(0,k_-1)]*(1-u)+aim[k_]*u;im=room(t0,on,(n=='year' and t>2.8),arm+3*S(t*6)*on);p=Image.fromarray(im[...,::-1]).convert('RGBA')
        for k,(lay_,a) in enumerate(zip(BT[n],AT[n])):
            q=(t-a)/.45
            if q>0:
                if q<1:lay_=lay_.copy();m=np.array(lay_.getchannel('A'));m[:,int(700+1220*ez(q)):]=0;lay_.putalpha(Image.fromarray(m))
                p.alpha_composite(lay_)
        im=cam(np.array(p.convert('RGB'))[...,::-1].copy(),1+.03*e,1500,460)
    elif n=='four':im=cam(guest(t0,home(t0,ram=on,nod=3),0),1.62+.08*e,960,340)
    elif n=='drop':g_=gest(t,3.6);im=cam(guest(t0,home(t0),on,up=-8*g_,fore=-100*g_-28*g_*S(t*8),pa=-22*g_*abs(S(t*4))),1.4+.06*e,640,400)
    elif n=='wife':im=cam(guest(t0,home(t0,wife=on,nod=6),0),1.68+.08*e,1180,340)
    elif n=='send':
        im=cam(PL,1.04+.04*e,960,540);a_=gest(t,5.7);pair(im,t0,1.,960,1062,dict(talk=on,fore=-88*a_-26*a_*S(t*5.4),up=-12*a_-8*a_*S(t*2.7),staff=-6*a_*S(t*5.4),lift=22*a_*abs(S(t*5.4))),dict(ru=-8*S(t*3),rf=12*S(t*4.4),lf=-20-20*S(t*2)))
    elif n=='last':
        im=cam(PL,1.04+.04*e,1100,540);a_=gest(t,3.8);h_=abs(S(t*6))*46*a_;pair(im,t0,1.1,180,1075,dict(fore=0),dict(talk=on,ru=-22*a_*abs(S(t*6)),rf=34*a_*S(t*12),lu=34*a_*abs(S(t*6)),lf=-88*a_-26*a_*S(t*12),hop=h_,legs=16*abs(S(t*6))))
    else:
        im=rays(t0);a_=gest(t,9);pair(im,t0,.5,830,520,dict(talk=1<t<3,fore=-112*a_-22*a_*S(t*9),up=-8*a_,lift=30*a_*abs(S(t*6)),staff=8*a_*S(t*6)),dict(talk=t<2,ru=-16*a_*S(t*9),rf=28*a_*S(t*12),lu=14*a_,lf=-98*a_-24*a_*S(t*12),hop=60*abs(S(t*6)),legs=14*abs(S(t*6))));ov=[(E1,960,908,.35),(E2,960,1022,.8)]
    if j and t<.12 and n not in('caw',):im=cv2.addWeighted(im,.55+3.75*t,np.full_like(im,255),.45-3.75*t,0)
    p=Image.fromarray(im[...,::-1]).convert('RGBA')
    if n in B:pops(p,B[n],BP[n][0],BP[n][1],(t-DL.get(n,.15))/.24)
    if n=='sleep':
        for q in range(3):
            z=(t*.55+q/3)%1;k=big('Z',NV,int(50+60*z));k.putalpha(k.getchannel('A').point(lambda v:int(v*min(1,3*(1-z)))));p.alpha_composite(k,(int(1010+150*z+20*S(6*z)),int(470-230*z)))
    if n=='end':
        q=ez((t-.1)/.4);l=LB.resize((max(1,int(LB.width*q)),max(1,int(LB.height*q)))) if q<1 else LB;p.alpha_composite(l,(960-l.width//2,690-l.height//2))
    for k,x,y,a in ov:pops(p,k,x,y,(t-a)/.28)
    if n!='end':p.alpha_composite(LG,(W-LG.width-28,24))
    return p.convert('RGB').tobytes()
def pops(im,k,cx,cy,p):
    if p<=0:return
    q=min(1,p);z=1+2.2*(q-1)**3+1.2*(q-1)**2 if q<1 else 1;k=k.resize((max(1,int(k.width*z)),max(1,int(k.height*z))),Image.LANCZOS) if z!=1 else k;im.alpha_composite(k,(max(0,int(cx-k.width/2)),max(0,int(cy-k.height/2))))
if __name__=='__main__':
    OUT='/home/claude/out/Savaj_Kago_Bhag_1_Vhali_Dikri.mp4'
    if len(sys.argv)>1:
        a=[]
        for n,d in SC:a.append(cv2.resize(np.frombuffer(fr(int((ST[ID[n]]+d*(.86 if n in BT else .62))*FPS)),'u1').reshape(H,W,3)[...,::-1],(960,540),interpolation=cv2.INTER_AREA))
        a+=a[:len(a)%2];cv2.imwrite('e.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,len(a),2)]));print(D);sys.exit()
    SR=g.SR;s=np.zeros((int(D*SR),2),'f4');w=g.pcm(g.Q+'win.mp3',0,None);a=D-13.45;st=lambda x:np.stack([x,x],1).astype('f4');rn=np.random.default_rng(3)
    for z in range(9):
        at=a-z*12.4
        if at<-12.4:break
        x=g.ramp(w if z==0 else w[:int(12.7*SR)],.3 if at>0 else .01,.3);c=max(0,int(-at*SR));x=x[c:];at=max(0,at);k=int(at*SR);m=min(len(x),len(s)-k);s[k:k+m]+=x[:m]*.3
    def caw(fz=520,d=.26):v=np.arange(int(d*SR))/SR;ph=np.cumsum(fz*(1-.35*v/d))/SR;y=np.sign(np.sin(2*np.pi*ph))*.35+.5*rn.standard_normal(len(v))*(np.sin(2*np.pi*75*v)>0);y=np.convolve(y,np.ones(9)/9,'same');return st(y*np.sin(np.pi*np.minimum(1,v/d))**.6*.5)
    def snore(d=1.1):v=np.arange(int(d*SR))/SR;y=np.convolve(rn.standard_normal(len(v)),np.ones(60)/60,'same')*(1+np.sign(np.sin(2*np.pi*32*v)))*np.sin(np.pi*v/d)**2;return st(y*1.6)
    A=lambda n:ST[ID[n]]
    for q in(.3,1.7):g.put(s,snore(),q,.8)
    for n in('caw','caw2'):
        for q in(.1,.5):g.put(s,caw(),A(n)+q,.6)
    for q in(.1,.4,.7):g.put(s,caw(480),A('last')+2.3+q,.6)
    def step():v=np.arange(int(.07*SR))/SR;return st(np.convolve(rn.standard_normal(len(v)),np.ones(14)/14,'same')*np.exp(-v*55))
    for q in range(8):g.put(s,step(),A('walk')+.2+q*.42,.9)
    for q in range(3):g.put(s,step(),A('form')+.15+q*.42,.9)
    for n in B:g.put(s,g.ding(900),A(n)+DL.get(n,.15),.4)
    for n in('caw','title','walk','form','money','send','end'):g.put(s,g.whoosh(),A(n)-.05,1)
    for n in BT:
        for q,a_ in enumerate(AT[n]):
            if a_<90:g.put(s,g.ding(1000+110*q),A(n)+a_,.7)
    for q in(.15,.45,.75,1.05):g.put(s,caw(600,.16),A('laugh')+q,.5)
    s.tofile('e.raw');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','e.raw','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*FPS)),4):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
