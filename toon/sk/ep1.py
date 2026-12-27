from sk import *
import googly as g
from multiprocessing import Pool
SC=[('sleep',3.2),('caw',2.8),('ask',2.6),('caw2',3.4),('title',3.6),('form',3.8),('which',2.6),('laugh',5.0),('money',9.0),('who',11.5),('year',5.2),('four',3.2),('drop',3.8),('wife',3.0),('send',6.0),('last',4.0),('end',4.6)]
ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC);ID={n:i for i,(n,_) in enumerate(SC)}
TX=dict(caw='લાખ રૂપિયા! લાખ રૂપિયા!',ask='ક્યાં પડ્યા છે?',caw2='રમેશના ઘરમાં! ને રમેશને જ ખબર નથી!',form='રમેશ! દીકરીનું ફોર્મ ભર્યું?',which='કયું ફોર્મ?',laugh='રીલ રોજની સો જુએ છે, ને લાખ રૂપિયાનું ફોર્મ નથી ખબર!',four='અમારી દીકરી તો ચાર મહિનાની છે!',drop='તો મોબાઈલ મૂક, ને ફોર્મ ઉપાડ!',wife='હું તો ક્યારની કહું છું!',send='તમારા ગામમાં કોના ઘરે દીકરી જન્મી છે? આ વિડિયો અત્યારે જ મોકલો!',last='નહીંતર સવારે હું કા-કા કરવા આવીશ!')
BP=dict(caw=(430,200,470,'r'),ask=(1400,190,700,'l'),caw2=(420,215,680,'r'),form=(1330,115,1050,'l'),which=(1400,130,700,'l'),laugh=(545,250,860,'r'),four=(1175,130,1150,'l'),drop=(1215,115,1100,'l'),wife=(620,130,900,'r'),send=(455,290,860,'r'),last=(1330,165,760,'l'))
B={k:BB(TX[k],BP[k][2],BP[k][3]) for k in TX}
T0=big('લાખ રૂપિયાની ઊંઘ!',RED,118);T1=big('સાવજ અને કાગો',RED,150);T2=big('તમારા હકનું : ભાગ 1',NV,76);E1=big('ફોલો કરો ભારત સેતુ ન્યુઝ',RED,104);E2=big('તમારા હકની વાત, દર વખતે સહેલી ભાષામાં',NV,58)
LB=Image.open('/home/claude/repo/assets/brand/bharat_setu_logo.png').convert('RGBA');LB=LB.crop(LB.getbbox());LB=LB.resize((440,int(440*LB.height/LB.width)),Image.LANCZOS)
YW=(255,226,120);WT=(250,250,240);BR={}
def board_text(rows,ttl,x0=760,x1=1880):
    k=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(k);d.text(((x0+x1)//2,118),ttl,font=f(82),fill=YW,anchor='mm');w=f(82).getlength(ttl);d.line([((x0+x1)//2-w/2,176),((x0+x1)//2+w/2,172)],fill=YW,width=6);L=[k]
    for fn in rows:
        k=Image.new('RGBA',(W,H),(0,0,0,0));fn(ImageDraw.Draw(k));L.append(k)
    return L
def row(y,a,b,c=WT):return lambda d:(d.text((1130,y),a,font=f(58),fill=WT,anchor='lm'),d.text((1870,y),b,font=f(74),fill=c,anchor='rm'))
def tick(y,*ls):
    def go(d):
        d.line([(1130,y),(1146,y+18),(1176,y-22)],fill=(120,230,130),width=11,joint='curve')
        for i,l in enumerate(ls):d.text((1204,y+i*58),l,font=f(50),fill=WT,anchor='lm')
    return go
def tot(d):d.rounded_rectangle((1120,600,1880,730),22,fill=YW);d.text((1500,665),'કુલ ₹1,10,000',font=f(88),fill=(20,70,40),anchor='mm')
def yr(d):
    d.text((1500,330),'દીકરીના જન્મના',font=f(76),fill=WT,anchor='mm');d.rounded_rectangle((1140,410,1860,570),26,fill=RED);d.text((1500,488),'1 વર્ષમાં જ',font=f(112),fill='white',anchor='mm');d.text((1500,650),'અરજી કરો!',font=f(96),fill=YW,anchor='mm')
src=lambda d:d.text((1880,772),'માહિતી: wcd.gujarat.gov.in',font=f(30),fill=(190,215,195),anchor='rm')
BT=dict(money=board_text([row(275,'પહેલા ધોરણમાં','₹4,000'),row(385,'નવમા ધોરણમાં','₹6,000'),row(495,'18 વર્ષે','₹1,00,000',YW),tot,src],'વ્હાલી દીકરી યોજના'),
 who=board_text([tick(262,'જન્મ 2 ઓગસ્ટ 2019','કે ત્યાર પછી'),tick(398,'પહેલાં ત્રણ સંતાનમાંની','બધી દીકરીઓને'),tick(534,'મા-બાપની ભેગી આવક','વર્ષે ₹2 લાખ સુધી'),tick(670,'દીકરીના જન્મ વખતે માતાની','ઉંમર 18 કે વધુ'),lambda d:0],'કોને મળે?'),year=board_text([yr],'યાદ રાખજો!'))
AT=dict(money=[.2,.9,2.4,3.9,5.7,6.6],who=[.2,1.0,3.3,5.6,7.9,99],year=[.1,.7])
ez=lambda p:(lambda q:q*q*(3-2*q))(min(1,max(0,p)))
def rays(t,a=(60,190,255),b=(40,160,250)):
    im=np.zeros((H,W,3),'u1');im[:]=b
    for i in range(12):
        q=t*.12+i*math.pi/6;cv2.fillPoly(im,[np.array([(960,470),(960+1700*C(q),470+1700*S(q)),(960+1700*C(q+math.pi/12),470+1700*S(q+math.pi/12))],'i4')],a,cv2.LINE_AA)
    return im
PL=cv2.resize(P['kago'][0:495,0:880],(W,H),interpolation=cv2.INTER_CUBIC);PL=cv2.GaussianBlur(PL,(0,0),5)
def duo_on(bg,t,s,dx,dy,**k):
    im=duop(t,**k);al=duop(t,im=AL,**k);M=np.float32([[s,0,dx],[0,s,dy]]);o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if s<1 else 2);a=cv2.warpAffine(al,M,(W,H))
    sh=np.zeros((H//4,W//4),'u1')
    for cx in(690,1230):cv2.ellipse(sh,(int((cx*s+dx)/4),int((1025*s+dy)/4)),(int(270*s/4) if cx<900 else int(190*s/4),int(24*s/4)),0,0,360,95,-1)
    sh=cv2.resize(cv2.GaussianBlur(sh,(0,0),3),(W,H))[...,None].astype('u2');bg=(bg.astype('u2')*(255-sh)//255);a=a[...,None].astype('u2');return ((o*a+bg*(255-a))//255).astype('u1')
def fr(i):
    t0=i/FPS;j=max(q for q,s in enumerate(ST) if t0>=s-1e-6);n,dd=SC[j];t=t0-ST[j];on=.2<t<dd-.45;e=ez(t/dd);ov=[]
    if n=='sleep':im=cam(cot(t0,sleep=1),1.42+.16*e,520,640);ov=[(T0,960,150,.15)]
    elif n=='caw':im=cam(cot(t0,crow=on,sleep=1),1.72+.05*e,520+800*ez(t/.35),640-360*ez(t/.35))
    elif n=='ask':im=cam(cot(t0,lion=on),1.68+.08*e,590,610)
    elif n=='caw2':im=cam(cot(t0,crow=on),1.6+.12*e,1290,290)
    elif n=='title':im=duo_on(rays(t0),t0,.76,960-1010*.76,30+(1-ez(t/.4))*500,crow=t<2.4,lion=1.2<t<3.2);ov=[(T1,960,885,.45),(T2,960,1012,.9)]
    elif n=='form':im=cam(yard(t0,lion=on),1.12+.26*ez(t/1.1),700,420)
    elif n=='which':im=cam(yard(t0,ram=on),1.72+.1*e,960,330)
    elif n=='laugh':im=cam(kago(t0,1),1+.07*e,1080,520)
    elif n in BT:
        im=board(t0,lion=on,crow=(n=='year' and t>2.8));p=Image.fromarray(im[...,::-1]).convert('RGBA')
        for k,(lay,a) in enumerate(zip(BT[n],AT[n])):
            q=(t-a)/.45
            if q>0:
                if q<1:lay=lay.copy();m=np.array(lay.getchannel('A'));m[:,int(700+1220*ez(q)):]=0;lay.putalpha(Image.fromarray(m))
                p.alpha_composite(lay)
        im=cam(np.array(p.convert('RGB'))[...,::-1].copy(),1+.03*e,1500,460)
    elif n=='four':im=cam(yard(t0,ram=on),1.62+.08*e,960,340)
    elif n=='drop':im=cam(yard(t0,lion=on),1.4+.06*e,690,400)
    elif n=='wife':im=cam(yard(t0,wife=on),1.68+.08*e,1180,340)
    elif n=='send':im=duo_on(cam(PL,1.04+.04*e,960,540),t0,1.02,230,-10,lion=on)
    elif n=='last':im=duo_on(cam(PL,1.04+.04*e,1100,540),t0,1.12,-590,-70,crow=on)
    else:im=duo_on(rays(t0),t0,.5,960-1010*.5,-2,crow=t<2,lion=1<t<3);ov=[(E1,960,908,.35),(E2,960,1022,.8)]
    if j and t<.12 and n not in('caw',):im=cv2.addWeighted(im,.55+3.75*t,np.full_like(im,255),.45-3.75*t,0)
    p=Image.fromarray(im[...,::-1]).convert('RGBA')
    if n in B:pops(p,B[n],BP[n][0],BP[n][1],(t-.15)/.24)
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
        a.append(a[0]);cv2.imwrite('e.jpg',np.vstack([np.hstack(a[i:i+2]) for i in range(0,18,2)]));print(D);sys.exit()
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
    for q in(.1,.4,.7):g.put(s,caw(480),A('last')+2.6+q,.6)
    for n in B:g.put(s,g.ding(900),A(n)+.15,.4)
    for n in('caw','title','form','money','send','end'):g.put(s,g.whoosh(),A(n)-.05,1)
    for n in BT:
        for q,a_ in enumerate(AT[n]):
            if a_<90:g.put(s,g.ding(1000+110*q),A(n)+a_,.7)
    for q in(.15,.45,.75,1.05):g.put(s,caw(600,.16),A('laugh')+q,.5)
    s.tofile('e.raw');p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','e.raw','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*FPS)),4):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
