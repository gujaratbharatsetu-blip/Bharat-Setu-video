import re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/repo/';D='/home/claude/dhoraji/';W,H=1920,1080;SR=48000
CODE=open(R+'tools/jesar_theme/long.py').read()
# approved helpers (fonts, logo, cards, zoom, map data, sounds) reused as they are
exec(CODE[CODE.index('RED=('):CODE.index('def clip(n)')])
exec(CODE[CODE.index('def zoom'):CODE.index('def mapframe')])
exec(CODE[CODE.index('chain='):CODE.index("VO=load(")].replace('chain=','chain_='))
exec(CODE[CODE.index("rms=lambda"):CODE.index('HE=')])
LG=lg(250)
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',D+f'raw/{n}.mp4','-t',str(dur+.4),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.6','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    while True:
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
def person(n,h):
    im=Image.open(D+f'work/cut/{n}.png').convert('RGBA');return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
PD,VG=person('padalia',760),person('vaghela',760)
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);rj=[p for n,pp in P if n=='રાજકોટ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in rj: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(rj,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('રાજકોટ જિલ્લો',bs=66),1230,300,ease((t-.4)/.4))
    put(fr,card('ધોરાજી',bs=104,bc=WH,fill=RED),1230,450,ease((t-1.2)/.4))
    put(fr,card('સરદાર પટેલ ટાઉનહોલ',bs=54),1230,660,ease((t-2.2)/.4))
    return fr
def plain(t): 
    fr=Image.new('RGB',(W,H),(14,30,80));d=ImageDraw.Draw(fr)
    for i in range(-H,W,120): d.line((i+(t*30)%120,H,i+H+(t*30)%120,0),fill=(20,40,100),width=30)
    return fr
def old(head,fact,source,when):
    def f(t):
        fr=plain(t);put(fr,card('જૂનો હિસાબ',bs=56,bc=WH,fill=RED),140,190,ease(t/.3))
        c=card(head,fact,bs=100,ss=62);put(fr,c,140-(1-ease((t-.2)/.4))*900,360,1)
        put(fr,card(when,bs=52,bc=NAVY),140,660,ease((t-1.0)/.4));put(fr,card('અહેવાલ: '+source,bs=40,bc=DK),140,800,ease((t-1.3)/.4));return fr
    return f
def officials(t):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((0,520,W,H),fill=(14,30,80))
    a=ease(t/.4);put(fr,VG,480-VG.width/2-(1-a)*500,130);put(fr,PD,1440-PD.width/2+(1-a)*500,130)
    for x,n,q in ((480,'મુકેશ વાઘેલા','ચીફ ઓફિસર, ધોરાજી નગરપાલિકા'),(1440,'ડૉ. મહેન્દ્ર પાડલીયા','ધારાસભ્ય, ધોરાજી (ભાજપ)')):
        c=card(n,q,bs=54,ss=36);put(fr,c,x-c.width/2,700,ease((t-.4)/.4))
    if t>6:
        qs='લાદી ક્યારે ચોંટશે?' if t<8.6 else ('લિફ્ટ ક્યારે ચાલશે?' if t<10.4 else 'કે લાદી પણ પ્રજા ઘરેથી લાવે?')
        c=card(qs,bs=70,bc=WH,fill=RED);put(fr,c,(W-c.width)/2,875,1)
    return fr
def C(*a,**k): return card(*a,**k)
chip=card('સરદાર પટેલ ટાઉનહોલ','ધોરાજી  •  જિ. રાજકોટ',bs=46,ss=30)
# kind: clip list (n,ss) or function
HL=[(0,2.27,('521',1.0),C('ટાઉનહોલ સરદારના નામનો','ધોરાજી  •  જિ. રાજકોટ',bs=92,ss=46)),
    (2.27,3.8,('528',4.6),C('લાદી રામભરોસે!',bs=110,bc=WH,fill=RED)),
    (3.8,5.28,('513',9.0),C('પગ મૂકો ત્યાં ઉખડે!',bs=96)),
    (5.28,6.9,('527',1.0),C('લિફ્ટ રજા પર?',bs=110)),
    (6.9,8.65,('522',1.0),C('પ્રજાના પૈસા ગયા ક્યાં?',bs=96)),
    (8.65,10.1,('525',0.5),C('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[(0,4.4,mapframe,None),
 (4.4,7.6,('525',0),C('બહાર બોર્ડ લાલચટાક','શ્રી સરદાર પટેલ ટાઉનહોલ, ધોરાજી')),
 (7.6,9.5,('520',1),C('અંદર તળિયું વેરવિખેર!',bs=90)),
 (9.5,11.5,('521',4),C('નીચેથી કપચી ડોકિયાં કરે!',bs=80)),
 (11.5,14.4,('514',1),C('નામ મોટાં ને દર્શન ખોટાં?',bs=84)),
 (14.4,17.45,('528',5.5),C('નામ મોટાં ને તળિયાં ખોટાં!',bs=90,bc=WH,fill=RED)),
 (17.45,21.1,('516',1),C('લિફ્ટ બંધ','પગથિયાં ચડો, કસરત મફત!',bs=96,ss=56)),
 (21.1,25.75,('519',0.5),C('પ્રતિમાની છત્રીની કિનાર તૂટેલી','સરદાર વલ્લભભાઈ પટેલ',bs=72,ss=46)),
 (25.75,29.0,('531',0.5),C('છત્રીને જ ટેકાની જરૂર!',bs=88)),
 (29.0,36.9,('529',2.0),C('ભ્રષ્ટાચારનો આક્ષેપ','પ્રશાંત ચાવડા, પ્રમુખ, ધોરાજી–ઉપલેટા વિધાનસભા કોંગ્રેસ',bs=76,ss=40)),
 ('bite',),
 (36.9,39.0,('530',1),C('નાગરિકો પૂછે છે...',bs=88,bc=WH,fill=RED)),
 (39.0,42.0,('515',0.5),C('દેખરેખ કોની?',bs=100)),
 (42.0,43.8,('524',1),C('સમારકામ કેમ નથી થયું?',bs=88)),
 (43.8,45.95,('512',1),C('મરામતની રકમ ક્યાં વપરાય છે?',bs=76)),
 (45.95,48.3,('513',2),C('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
 (48.3,54.35,old('સવા બે કરોડની શાક માર્કેટ','બાર વર્ષથી ધૂળ ખાય છે','ઈ.ટી.વી. ભારત','ધોરાજી  •  ડિસેમ્બર 2026'),None),
 (54.35,59.0,old('પાલિકા કચેરીની લિફ્ટ','ખોટકાતાં લોકો ફસાયા હતા','જી.એસ.ટી.વી.','ધોરાજી  •  એપ્રિલ 2026'),None),
 (59.0,72.6,officials,None),
 (72.6,76.34,('525',3),C('નયન રાવરાણી','પત્રકાર  •  ભારત સેતુ',bs=76,bc=NAVY))]
BA,BB=78.5,92.45
def chrome(fr,t,wm):
    d=ImageDraw.Draw(fr)
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'ધોરાજી, રાજકોટ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,120)][int(t//5)%4]
        o=Image.new('RGBA',fr.size);ImageDraw.Draw(o).text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100));fr.paste(o,(0,0),o)
    put(fr,LG,W-LG.width-30,20)
def n_of(a,b): return round(b*30)-round(a*30)
def scene(seg,sink,clock,hook=False,only=None):
    if seg[0]=='bite':
        a,b,k,c=BA,BB,('529',BA),C('ઉગ્ર આંદોલનની ચીમકી','પ્રશાંત ચાવડા, કોંગ્રેસ પ્રમુખ',bs=76,ss=40,bc=WH,fill=RED)
    else: a,b,k,c=seg
    N=n_of(a,b);FR=None if callable(k) else frames(k[0],k[1],b-a)
    for i in range(N):
        t=i/30
        if FR is not None: fr=next(FR)
        if only is not None and i!=int(N*only): continue
        if callable(k): fr=k(t)
        else:
            fr=zoom(fr,1.02+.07*t/(b-a))
            if c is not None: put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
            if not hook: put(fr,chip,40,40)
        chrome(fr,clock+t,FR is not None and seg[0]!='bite' and k[0]!='529')
        sink.write(fr.tobytes())
    return N/30
def endcard(sink,dur):
    for i in range(int(dur*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS);put(fr,big,(W-760)/2,90,ease(t/.4))
        y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
class K:
    def __init__(s): s.got=[]
    def write(s,b): s.got.append(b)
if len(sys.argv)>1:
    segs=HL[::2]+BODY
    sheet=Image.new('RGB',(1920,360*((len(segs)+1+3)//4)))
    ims=[]
    for sg in segs:
        k=K();scene(sg,k,0,hook=sg in HL,only=.8);ims.append(Image.frombytes('RGB',(W,H),k.got[0]))
    k=K();endcard(k,1);ims.append(Image.frombytes('RGB',(W,H),k.got[-1]))
    for i,m in enumerate(ims): sheet.paste(m.resize((480,270),Image.LANCZOS),((i%4)*480,(i//4)*270))
    sheet.crop((0,0,1920,270*((len(ims)+3)//4))).save('stills.jpg',quality=85);sys.exit()
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
CL=load(R+'assets/brand/closing_voice_youtube.wav');CLD=len(CL)/SR+.8
VO=load(D+'work/long_clean.wav');HV=load(D+'work/hl_clean.wav',0,10.05)
e=enc('A.mp4');clock=0
for s in HL: clock+=scene(s,e.stdin,clock,hook=True)
e.stdin.close();e.wait();na=clock
e=enc('C.mp4');clock=0;starts=[]
for s in BODY: starts.append(clock);clock+=scene(s,e.stdin,clock)
endcard(e.stdin,CLD);e.stdin.close();e.wait();nc=clock+int(CLD*30)/30
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(n,off,lv): 
    m=np.tile(mu,((off+n)//len(mu)+2,1))[off:off+n];return m*(lv/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def sting():  # short comic falling notes
    out=[]
    for f,d in ((392,.16),(370,.16),(349,.16),(330,.5)):
        t=np.arange(int(d*SR))/SR;x=(np.sin(2*np.pi*f*t+.6*np.sin(2*np.pi*6*t))+.35*np.sin(4*np.pi*f*t))*np.minimum(1,t*60)*np.exp(-t*3)*.11;out.append(x)
    x=np.concatenate(out);return np.stack([x,x],1).astype(np.float32)
A=np.zeros((int(round(na*SR)),2),np.float32);add(A,HV,0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.15,.8)
A+=bed(len(A),0,.022)
Cx=np.zeros((int(round(nc*SR)),2),np.float32)
bi=BODY.index(('bite',));split=int(36.9*SR);bd=n_of(BA,BB)/30;tb=starts[bi]
add(Cx,VO[:split],0);add(Cx,VO[split:],tb+bd)
bite=load(D+'raw/529.mp4',BA,bd)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','highpass=f=90,afftdn=nf=-25,loudnorm=I=-16:TP=-1.5','-ar',str(SR),'bite_n.wav'],input=bite.tobytes(),check=True)
bn=load('bite_n.wav')[:int(bd*SR)];f=int(.05*SR);bn[:f]*=np.linspace(0,1,f)[:,None];bn[-f:]*=np.linspace(1,0,f)[:,None];add(Cx,bn,tb)
add(Cx,CL,clock+.3)
m=bed(len(Cx),len(A),.022);m[int(tb*SR):int((tb+bd)*SR)]*=.4;Cx+=m
for s,t0 in zip(BODY,starts):
    add(Cx,whoosh(),max(0,t0-.1),.7)
    if s[0]!='bite' and s[0] in (14.4,45.95,48.3,54.35,59.0): add(Cx,ding(),t0+.2,.8)
    if s[0]==14.4: add(Cx,sting(),t0+2.65,.7)
for name,x in (('A',A),('C',Cx)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',f'{name}.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Dhoraji_Townhall_16x9.mp4'],check=True)
print('highlight',na,'intro+body',nc,'bite at',tb)
