import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1920,1080;SR=48000
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w):
    l=logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS);im=Image.new('RGBA',(l.width+30,l.height+30));s=Image.new('RGBA',im.size);s.paste((0,0,0,160),(15,19),l.getchannel('A'));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return im
LG=lg(250)
def put(fr,im,x,y,a=1.0):
    if a<=0: return
    if a<1: im=im.copy();im.putalpha(im.getchannel('A').point(lambda v:int(v*a)))
    fr.paste(im,(int(x),int(y)),im)
ease=lambda t:1-(1-min(1,max(0,t)))**3
def card(big,small=None,bs=76,ss=40,bc=RED,fill=WH):
    w=F(bs).getlength(big)
    if small: w=max(w,F(ss,700).getlength(small))
    w=int(w)+90;h=int(bs*1.45)+(int(ss*1.6) if small else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w,h),22,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE)
    d.text((52,12+bs*.72),big,font=F(bs),fill=bc,anchor='lm')
    if small: d.text((52,12+bs*1.45+ss*.75),small,font=F(ss,700),fill=DK if fill==WH else WH,anchor='lm')
    return im
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
# map
src=open(R+'website/map.js').read()
MAP=[(n,d) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
def polys(d):
    return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in MAP]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
VO=load('long_clean.wav')
rms=lambda x:np.sqrt((x**2).mean())
def ding(f=1320,d=.45):
    t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t))*np.exp(-t*9)*.09;return np.stack([x,x],1).astype(np.float32)
def whoosh(d=.35):
    n=int(d*SR);x=np.convolve(np.random.RandomState(1).randn(n),np.ones(24)/24,'same')*np.sin(np.linspace(0,np.pi,n))**2*.3;return np.stack([x,x],1).astype(np.float32)

HE=11.5
O=Image.open
def A(f): return O(f).convert('RGBA')
def photo(f): return ImageOps.fit(O(f).convert('RGB'),(W,H),Image.LANCZOS,centering=(.5,.35))
def dark(col=(14,24,56)):
    im=Image.new('RGB',(W,H),col);d=ImageDraw.Draw(im)
    for i in range(-H,W,90): d.line((i,H,i+H,0),fill=tuple(c+9 for c in col),width=30)
    return im
def framed(f,w=None,h=None,pad=14):
    im=A(f);s=min((w or 9999)/im.width,(h or 9999)/im.height);im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    o=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),WH+(255,));o.alpha_composite(im,(pad,pad));return o
def cut(f,h):
    im=A(f);return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
def tag(t,s=40,fill=RED): 
    w=int(F(s).getlength(t))+50;im=Image.new('RGBA',(w,int(s*1.8)));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,im.height-1),14,fill=fill);d.text((w/2,im.height/2),t,font=F(s),fill=WH,anchor='mm');return im
def maize(d,x,y,k,ang=0):
    for r in range(9):
        for c in range(4):
            wd=k*(1-abs(r-4)/11);cx=x+(c-1.5)*wd*.55;cy=y+(r-4)*k*.55
            d.ellipse((cx-wd*.27,cy-k*.3,cx+wd*.27,cy+k*.3),fill=(246,190,30),outline=(190,130,10),width=3)
    for sx in (-1,1):
        d.polygon([(x,y+k*3.2),(x+sx*k*1.9,y+k*.2),(x+sx*k*1.1,y-k*1.4),(x+sx*k*.9,y+k*.6)],fill=(70,140,60),outline=(40,90,35))
PS1=photo('ps1.jpg');PS2=photo('ps2.jpg')
ACC=cut('acc_cut.png',900);SP=cut('sp_cut.png',860)
REPD=card('ભારત સેતુ ન્યુઝ ડેસ્ક','અમરેલી  •  લાઠી',bs=60,bc=NAVY)
def amap(t):
    fr=dark((12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);am=[p for n,pp in P if n=='અમરેલી' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in am: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(am,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('અમરેલી જિલ્લો',bs=66),1230,300,ease((t-.4)/.4))
    put(fr,card('લાઠી તાલુકો',bs=66),1230,450,ease((t-1.0)/.4))
    put(fr,card('સરકારી પીપળવા',bs=78,bc=WH,fill=RED),1230,600,ease((t-1.7)/.4))
    return fr
def sc_ad(t):
    fr=dark();d=ImageDraw.Draw(fr)
    d.rounded_rectangle((120,170,940,900),36,fill=WH);d.text((530,250),'ઓનલાઈન જાહેરાત',font=F(54),fill=NAVY,anchor='mm')
    maize(d,530,500,80);d.text((530,820),'મકાઈ લે-વેચ',font=F(70),fill=RED,anchor='mm')
    put(fr,card('ફેસબુક પર જાહેરાત','ફોન કરો, માલ જુઓ',bs=68,ss=46),1030,200,ease(t/.4))
    if t>2.6:
        a=ease((t-2.6)/.5);put(fr,card('લાઠી થી ધુળિયા','દીકરો અને બે મિત્રો પહોંચ્યા',bs=68,ss=42),1030,430,a)
    put(fr,card('30 ટન મકાઈ','સોદો: ₹5,40,000',bs=86,ss=54,bc=WH,fill=RED),1030,660,ease((t-5.4)/.4))
    put(fr,tag('ગ્રાફિક્સ (પ્રતીકાત્મક)',30,NAVY),130,915)
    return fr
U1=framed('c_u48.png',h=340);U2=framed('c_u15.png',h=340);CH=framed('c_chit.png',w=760)
def sc_money(t):
    fr=dark((30,16,20));d=ImageDraw.Draw(fr)
    put(fr,CH,70,170,ease(t/.35));put(fr,tag('આંગડિયા ચિઠ્ઠી: ₹4,39,100'),70,150+CH.height,ease((t-.3)/.3))
    put(fr,U1,900,230,ease((t-1.2)/.35));put(fr,U2,1390,230,ease((t-1.6)/.35));put(fr,tag('UPI થી કુલ ₹95,000'),900,630,ease((t-1.9)/.3))
    put(fr,card('રોકડા ₹5,000',bs=54),70,740,ease((t-2.4)/.3))
    if t<5.9:
        v=int(539100*ease((t-1.0)/3.5));s=f'{v//100000},{v//1000%100:02d},{v%1000:03d}' if v>=100000 else str(v)
        put(fr,card('કુલ: ₹'+s,bs=100,bc=WH,fill=RED),900,760,ease((t-1.0)/.3))
    else:
        put(fr,card('મકાઈ? એક ડોડોય નહીં!','ફરિયાદ મુજબ',bs=92,ss=42,bc=WH,fill=RED),760,740,ease((t-5.9)/.3))
    return fr
def sc_acc(t):
    fr=dark((240,238,232)) if False else Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1150,0,W,H),fill=NAVY)
    put(fr,ACC,1180+int((1-ease(t/.4))*200),H-70-ACC.height)
    put(fr,tag('ફરિયાદી મુજબ આરોપી',46),1290,860,ease((t-.3)/.3))
    put(fr,card('ધુળિયાવાળા રાજુભાઈ','ધુળિયા, જિ. ધુલે, મહારાષ્ટ્ર',bs=76,ss=46),90,300,ease(t/.4))
    put(fr,card('આરોપ, હજી સાબિત નથી',bs=48,bc=NAVY),90,560,ease((t-1.2)/.4))
    return fr
FIR=framed('c_fir.png',w=1150)
def sc_fir(t):
    fr=dark();put(fr,FIR,80+int((1-ease(t/.4))*-300),170,ease(t/.3))
    put(fr,card('FIR: 05/10/2026','લાઠી પોલીસ સ્ટેશન',bs=62,ss=42),1300,200,ease((t-.5)/.3))
    put(fr,card('BNS કલમ 318(4)','છેતરપિંડી',bs=62,ss=42),1300,420,ease((t-1.8)/.3))
    put(fr,card('7 વર્ષ સુધી','કેદ અને દંડ',bs=84,ss=52,bc=WH,fill=RED),1300,640,ease((t-3.5)/.3))
    return fr
def sc_photo(img,cards):
    def f(t,dur):
        fr=zoom(img,1.02+.08*t/dur)
        for tt,c,y in cards: put(fr,c,70-(1-ease((t-tt)/.35))*900,y,1 if t>=tt else 0)
        return fr
    return f
def sc_nums(t):
    fr=zoom(PS2,1.05+.005*t).point(lambda v:int(v*.4))
    for i,(n,on) in enumerate((('મોબાઈલ નંબર 1',False),('મોબાઈલ નંબર 2',False),('મોબાઈલ નંબર 3',True))):
        c=card(n,'ફરિયાદી મુજબ હજી ચાલુ' if on else '84XXXXXXXX' if False else 'પોલીસને આપ્યો',bs=58,ss=40,bc=WH if on else RED,fill=RED if on else WH)
        put(fr,c,180+i*80,150+i*210,ease((t-.4-i*.9)/.3))
    put(fr,card('એક્શન: ઝીરો!','ફરિયાદીનો આરોપ',bs=110,ss=44),1070,450,ease((t-6.4)/.25))
    return fr
def snail(d,x,y):
    d.rounded_rectangle((x-150,y+20,x+120,y+80),40,fill=(150,190,110));d.ellipse((x-120,y-110,x+60,y+70),fill=(200,120,60),outline=WH,width=5)
    for r in (65,40,18): d.arc((x-30-r,y-20-r,x-30+r,y-20+r),0,300,fill=(110,60,30),width=9)
    for dx in (95,130): d.line((x+dx-20,y+30,x+dx,y-40),fill=(150,190,110),width=10);d.ellipse((x+dx-12,y-55,x+dx+12,y-31),fill=WH);d.ellipse((x+dx-5,y-48,x+dx+5,y-38),fill=(0,0,0))
def sc_wait(t):
    fr=zoom(PS1,1.02+.008*t)
    put(fr,card('ફરિયાદી: “ક્યાં પહોંચ્યું?”',bs=60),70,300,ease(t/.3))
    put(fr,card('“કાર્યવાહી ચાલુ છે...”',bs=72,bc=WH,fill=NAVY),900,440,ease((t-2.4)/.25))
    put(fr,card('“કાર્યવાહી ચાલુ છે...”',bs=72,bc=WH,fill=NAVY),960,600,ease((t-4.4)/.25))
    if t>7.2:
        d=ImageDraw.Draw(fr);x=200+int((t-7.2)*110);snail(d,x,850)
        put(fr,card('ગોકળગાય કાર્યવાહી',bs=66,bc=WH,fill=RED),900,800,ease((t-7.4)/.3))
    return fr
def sc_prov(t):
    fr=dark((24,70,40));d=ImageDraw.Draw(fr);maize(d,1450,520+int(12*np.sin(t*4)),95)
    if t>4: d.line((1250,250,1650,800),fill=RED,width=46);d.line((1650,250,1250,800),fill=RED,width=46)
    put(fr,card('ધીરજનાં ફળ મીઠાં...',bs=88),100,260,ease(t/.35))
    put(fr,card('પણ લાઠીમાં ધીરજ ખૂટી,',bs=76),100,470,ease((t-2.4)/.3))
    put(fr,card('ડોડોય ન મળ્યો!',bs=104,bc=WH,fill=RED),100,660,ease((t-4.2)/.25))
    return fr
SUB=framed('c_sub.png',w=1080);ST=framed('c_stamp.png',w=520)
def sc_sp(t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1220,0,W,H),fill=NAVY)
    put(fr,SP,1200+int((1-ease(t/.4))*200),H-70-SP.height)
    put(fr,card('એસ.પી. સંજય ખરાત','અમરેલી જિલ્લા પોલીસ અધિક્ષક',bs=50,ss=30,bc=NAVY),70,130,ease(t/.35))
    put(fr,SUB,70,340,ease((t-1.2)/.35));put(fr,ST,70,600,ease((t-4.2)/.3))
    put(fr,card('15 દિવસ!','ફરિયાદી: કંઈ થયું નથી',bs=90,ss=40,bc=WH,fill=RED),640,660,ease((t-7.4)/.3))
    return fr
def sc_q(t):
    fr=zoom(PS1,1.05+.004*t).point(lambda v:int(v*.35));put(fr,SP,1180,H-70-SP.height)
    for tt,txt,y in ((.4,'ચાલુ નંબરનું લોકેશન કેમ નહીં?',190),(3.0,'ધરપકડ નહીં, તો નોટિસ આપી?',350),(5.2,'એસ.પી. સાહેબ, જવાબ આપશો?',510)):
        put(fr,card(txt,bs=60),70,y,ease((t-tt)/.3))
    put(fr,card('ગૃહ વિભાગ, ફાઇલ ક્યાં સુધી ઊંઘશે?',bs=58,bc=WH,fill=RED),70,690,ease((t-7.6)/.3))
    put(fr,REPD,70,840,ease((t-9.5)/.3))
    return fr
# highlight scenes
def h1(t):
    fr=dark();d=ImageDraw.Draw(fr);maize(d,1450,500+int(10*np.sin(t*5)),95)
    put(fr,card('ફેસબુક પર મકાઈ!','અમરેલી  •  તા. લાઠી  •  સરકારી પીપળવા',bs=108,ss=46),70,640,ease(t/.25));put(fr,card('લાઠી',bs=150),70,180);return fr
def h2(t):
    fr=dark((30,16,20));put(fr,CH,90,180);put(fr,U1,1150,230)
    put(fr,card('પૈસા ગયા... પણ મકાઈ?','અમરેલી  •  તા. લાઠી',bs=96,ss=46,bc=WH,fill=RED),70,720,ease(t/.25));return fr
def h3(t):
    fr=zoom(PS1,1.05+.02*t);put(fr,ACC,1250,H-70-ACC.height) if False else None
    if t<2.6: put(fr,card('લાઠી પોલીસ, શું શેકો છો?','ત્રણ મહિના થયા!',bs=88,ss=50),70,740,ease(t/.25))
    else: put(fr,card('જુઓ પૂરો અહેવાલ',bs=104,bc=WH,fill=RED),70,780,ease((t-2.6)/.25))
    return fr
HL=[(0,4.75,h1),(4.75,6.55,h2),(6.55,HE,h3)]
def S(f): return lambda t,dur:f(t)
BODY=[(HE,16.45,S(amap)),(16.45,24.4,S(sc_ad)),(24.4,32.4,S(sc_money)),(32.4,35.75,S(sc_acc)),(35.75,41.9,S(sc_fir)),
 (41.9,44.15,sc_photo(PS2,[(0,card('અસલી વાત હજી બાકી છે!',bs=92,bc=WH,fill=RED),760)])),
 (44.15,52.35,S(sc_nums)),(52.35,63.5,S(sc_wait)),(63.5,70.55,S(sc_prov)),(70.55,82.15,S(sc_sp))]
CL=len(VO)/SR
BODY.append((82.15,CL+.4,S(sc_q)))
CV=load(R+'assets/brand/closing_voice_youtube.wav');CL_D=len(CV)/SR+1.0
def chrome(fr):
    d=ImageDraw.Draw(fr)
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'લાઠી, અમરેલી',font=F(36),fill=WH,anchor='mm')
    put(fr,LG,W-LG.width-30,20)
def scene(seg,sink):
    a,b,f=seg
    for i in range(round(b*30)-round(a*30)):
        fr=f(i/30,b-a) if f.__code__.co_argcount==2 else f(i/30)
        chrome(fr);sink.write(fr.tobytes())
def endcard(sink):
    N=int(CL_D*30)
    for i in range(N):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS);put(fr,big,(W-760)/2,90,ease(t/.4))
        y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        s=1+.03*np.sin(t*5);bw=int(1000*s);d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
def enc(out):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)

if len(sys.argv)>1:
    ims=[]
    for seg in HL+BODY:
        a,b,f=seg;t=(b-a)*.9
        fr=f(t,b-a) if f.__code__.co_argcount==2 else f(t);chrome(fr);ims.append(fr)
    s=Image.new('RGB',(1920,((len(ims)+2)//3)*360))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    s.save('stills.jpg',quality=88);sys.exit()
e=enc('A.mp4')
for s in HL: scene(s,e.stdin)
e.stdin.close();e.wait()
e=enc('C.mp4')
for s in BODY: scene(s,e.stdin)
endcard(e.stdin);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,(n//len(mu)+3,1))[off:off+n];return x+m*(.022/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def boing():
    t=np.arange(int(.5*SR))/SR;x=np.sin(2*np.pi*(220*t+90*np.sin(2*np.pi*9*t)/9))*np.exp(-t*6)*.12;return np.stack([x,x],1).astype(np.float32)
na=sum(round(b*30)-round(a*30) for a,b,f in HL)/30
A_=np.zeros((int(na*SR),2),np.float32);add(A_,VO[:int(HE*SR)],0);add(A_,ding(660,.7),0,1.1)
for s in HL[1:]: add(A_,whoosh(),s[0]-.1);add(A_,ding(),s[0]+.15)
A_=bed(A_)
nb=sum(round(b*30)-round(a*30) for a,b,f in BODY)/30
nc=nb+int(CL_D*30)/30
C=np.zeros((int(nc*SR),2),np.float32);add(C,VO[int(HE*SR):],0);add(C,CV*(rms(VO)/rms(CV)),nb+.15)
for s in BODY[1:]: add(C,whoosh(),s[0]-HE-.1);add(C,ding(),s[0]-HE+.15,.7)
for tt in (31.0,52.35+7.3,68.0): add(C,boing(),tt-HE,.8)
C=bed(C,len(A_))
for name,x in (('A',A_),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Lathi_Makai_16x9.mp4'],check=True)
# thumbnail
im=Image.new('RGB',(1280,720),(251,250,247))
ph=ImageOps.fit(O('ps1.jpg').convert('RGB'),(760,720),centering=(.5,.35));m=Image.new('L',(760,720),255);dm=ImageDraw.Draw(m)
for x in range(220): dm.line((x,0,x,720),fill=int(255*x/220))
im.paste(ph,(520,0),m);put(im,cut('acc_cut.png',500),1280-int(582*500/741),220)
d=ImageDraw.Draw(im)
d.text((40,95),'લાઠી',font=F(140),fill=RED,anchor='lm');d.text((46,200),'તા. લાઠી  •  જિ. અમરેલી',font=F(42),fill=DK,anchor='lm')
d.text((46,300),'30 ટન મકાઈ?',font=F(82),fill=DK,anchor='lm');d.text((40,440),'લાખો ગયા,',font=F(124),fill=RED,anchor='lm');d.text((40,580),'માલ ગાયબ!',font=F(112),fill=RED,anchor='lm')
d.rectangle((0,660,640,720),fill=NAVY);d.text((30,690),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(30),fill=WH,anchor='lm')
put(im,tag('ફરિયાદી મુજબ આરોપી',32),900,652);put(im,lg(220),1040,2)
im.save('1_YouTube_Long_Thumbnail_16x9.jpg',quality=94)
