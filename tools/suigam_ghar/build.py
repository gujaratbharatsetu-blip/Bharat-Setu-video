import re,sys,subprocess,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
J=open('/home/claude/bharat-setu-video/tools/jesar_theme/long.py').read()
R='/home/claude/bharat-setu-video/';SR=48000
W,H=1920,1080
RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255);YE=(255,214,0)
# shared helpers from the saved theme
exec(J[J.index('def F('):J.index('def clip(n)')])
def clip(n): return glob.glob(f'/mnt/user-data/uploads/*-1000321{n}.mp4')[0]
def frames(n,ss,dur,w,h):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf',f'fps=30,scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(w*h*3)
        if len(b)==w*h*3: last=Image.frombytes('RGB',(w,h),b)
        yield last
def still(n,ss,w,h): return next(frames(n,ss,.1,w,h))
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
exec(J[J.index("src=open(R+'website/map.js')"):J.index('def mapframe')])
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p];d=ImageDraw.Draw(fr)
    vt=[p for n,pp in P if n=='વાવ-થરાદ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.5)
    for p in vt: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(vt,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('વાવ-થરાદ જિલ્લો',bs=66),1230,400,ease((t-.3)/.4))
    put(fr,card('સુઇગામ',bs=100,bc=WH,fill=RED),1230,560,ease((t-1.1)/.4))
    return fr
def load(p,ss=0,t=None):
    c=['ffmpeg','-v','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',p,'-vn','-f','f32le','-ac','2','-ar',str(SR),'-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
rms=lambda x:np.sqrt((x**2).mean())
exec(J[J.index('def ding('):J.index('HE=8.93')])
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0,lv=.025):
    n=len(x);m=np.tile(mu,(n//len(mu)+2,1))[off%len(mu):][:n];return x+m*(lv/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
def wav(x,name):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',name],input=x.astype(np.float32).tobytes(),check=True)
def enc(out,w,h,audio=None):
    a=['-i',audio,'-c:a','aac','-b:a','192k','-shortest'] if audio else []
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','30','-i','-']+a+['-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
# ---------- thumbnail (white style) ----------
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    ph=still(790,3.4,1280,720).crop((270,0,1000,720)).resize((730,720));m=Image.new('L',(730,720),255);dm=ImageDraw.Draw(m)
    for x in range(170): dm.line((x,0,x,720),fill=int(255*x/170))
    im.paste(ph,(550,0),m);d=ImageDraw.Draw(im)
    d.text((40,95),'સુઇગામ',font=F(140),fill=RED,anchor='lm');d.text((46,205),'જિ. વાવ-થરાદ',font=F(46),fill=DK,anchor='lm')
    d.text((46,310),'ગુજ્જુ લવ ગુરુના',font=F(62),fill=DK,anchor='lm');d.text((46,395),'પરિવારને',font=F(62),fill=DK,anchor='lm')
    d.text((40,525),'નવું ઘર!',font=F(140),fill=RED,anchor='lm')
    d.rectangle((0,660,640,720),fill=NAVY);d.text((30,690),'અહેવાલ: પત્રકાર નયન રાવરાણી',font=F(32),fill=WH,anchor='lm')
    put(im,lg(240),1010,8);return im
TH=thumb();TH.save('Suigam_Thumbnail_16x9.jpg',quality=94)
# ---------- long 16:9 ----------
VO=load('long_clean.wav');BITE=load(clip(805),0,9.5)
BITE*=rms(VO)/rms(BITE)
HE=8.35
def info(a,b=None,bs=76,ss=44,**k): return card(a,b,bs=bs,ss=ss,**k)
HL=[(0,2.4,798,1.0,info('હસાવનારો ગયો...','સુઇગામ  •  જિ. વાવ-થરાદ',bs=96)),
    (2.4,4.65,780,0.3,info('આંસુ લૂછવા ગુજરાત આવ્યું!',bs=92,bc=WH,fill=RED)),
    (4.65,7.0,794,1.0,info('કેટલા રૂપિયા ભેગા થયા?',bs=96)),
    (7.0,HE,791,1.0,info('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[(HE,11.25,'map',0,None),
 (11.25,15.1,791,2.0,info('આંખમાં આંસુ, આંગણે તોરણ','સુઇગામમાં ગૃહપ્રવેશ')),
 (15.1,21.3,789,0.5,info('17 સપ્ટેમ્બર: માર્ગ અકસ્માત','સ્વ. ચંદન રાઠોડ (ગુજ્જુ લવ ગુરુ)',bs=70)),
 (21.3,25.45,780,6.0,info('પાછળ રહ્યો પરિવાર',bs=76)),
 (25.45,29.9,790,0.5,info('નીતિન જાની (ખજૂરભાઈ)','પરિવાર માટે આગળ આવ્યા',bc=NAVY)),
 (29.9,33.8,787,5.0,info('અઢી મહિનામાં 4 રૂમનું ઘર','રાત-દિવસ કામ')),
 (33.8,38.66,798,8.0,info('ગૃહપ્રવેશમાં જનમેદની','કલાકાર, ક્રિએટર, પત્રકાર, ચાહકો')),
 (38.66,48.16,'bite',0,info('અભય શુક્લા','CID સિરિયલના કલાકાર',bc=NAVY)),
 (48.16,52.35,786,1.0,info('ખર્ચ: ₹53 થી 54 લાખ','ખજૂરભાઈના જણાવ્યા મુજબ',bs=90)),
 (52.35,59.2,776,0.0,info('કોઈનો 1 રૂપિયો લીધો નહીં','કોઈનું પેમેન્ટ બાકી નહીં',bs=70)),
 (59.2,62.85,797,2.0,info('સરકારી કોન્ટ્રાક્ટમાં','આવું સાંભળ્યું છે?',bs=80,ss=60)),
 (62.85,65.6,794,6.0,info('અસલી હિસાબ હજી બાકી છે!',bs=88,bc=WH,fill=RED)),
 (65.6,72.2,798,12.0,info('₹3.50 કરોડથી વધુની મદદ','ગુજરાતભરના લોકો તરફથી',bs=88)),
 (72.2,81.75,797,10.0,info('ઘરમાં મદદનો 1 રૂપિયો નહીં','રકમની FD  •  ખજૂરભાઈની સ્પષ્ટતા',bs=70)),
 (81.75,90.1,'gov',0,None),
 (90.1,96.35,'gov2',0,None),
 (96.35,106.4,'cm',0,None),
 (106.4,None,794,3.0,info('પત્રકાર નયન રાવરાણી','સુઇગામ  •  ભારત સેતુ ન્યૂઝ',bs=72,bc=NAVY))]
cm=Image.open(R+'assets/people/bhupendra_patel_cm_cutout.png').convert('RGBA');cm=cm.crop(cm.getbbox())
k=min(660/cm.width,940/cm.height);cm=cm.resize((int(cm.width*k),int(cm.height*k)),Image.LANCZOS)
def graphic(kind,t,dur):
    if kind=='cm':
        fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=NAVY)
        put(fr,cm,1550-cm.width/2+int((1-ease(t/.4))*200),H-70-cm.height)
        put(fr,card('મુખ્યમંત્રી ભૂપેન્દ્ર પટેલ',bs=60,bc=NAVY),70,180,ease(t/.4))
        put(fr,card('₹1.70 લાખમાં','આજે કયું ઘર બને છે?',bs=96,ss=62),70,370,ease((t-1.5)/.4))
        if t<6.3: put(fr,card('એક સીધો સવાલ',bs=54,bc=WH,fill=RED),70,680,ease((t-.8)/.4))
        else: put(fr,card('ગરીબે ખજૂરભાઈની','રાહ જોવાની?',bs=70,ss=56,bc=WH,fill=RED),70,680,ease((t-6.3)/.4))
        return fr
    fr=Image.new('RGB',(W,H),(12,22,52))
    if kind=='gov':
        put(fr,card('હવે સરકારનો હિસાબ',bs=72,bc=WH,fill=RED),120,130,ease(t/.4))
        put(fr,card('ગ્રામીણ આવાસ સહાય: ₹1,20,000','પ્રધાનમંત્રી આવાસ યોજના (ગ્રામીણ)',bs=80,ss=42),120,360,ease((t-1.5)/.4))
        put(fr,card('+ રાજ્યની વધારાની ₹50,000','સ્રોત: ગ્રામ વિકાસ વિભાગ, ગુજરાત',bs=80,ss=42),120,640,ease((t-5)/.4))
    else:
        put(fr,card('માગ્યા વગર મા ન પીરસે...',bs=100),120,260,ease(t/.4))
        put(fr,card('ને સરકાર? માગો તોય','પહેલાં ફોર્મ પીરસે!',bs=100,ss=84,bc=WH,fill=RED),120,560,ease((t-2.6)/.4))
    return fr
def chrome(fr,t,wm):
    d=ImageDraw.Draw(fr,'RGBA');d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'સુઇગામ, વાવ-થરાદ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,200),(1300,420),(120,480),(900,90)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
chipP=card('સુઇગામ','જિ. વાવ-થરાદ',bs=54,ss=30)
def scene(seg,sink,hook=False,pick=None):
    a,b,n=seg[:3];c=seg[-1];ss=seg[3] if len(seg)==5 else 0
    N=round(b*30)-round(a*30);FR=None
    if n=='bite': FR=frames(805,0,b-a,W,H)
    elif isinstance(n,int): FR=frames(n,ss,b-a,W,H)
    for i in range(N):
        t=i/30
        if n=='map': fr=mapframe(t)
        elif isinstance(n,str) and n!='bite': fr=graphic(n,t,b-a)
        else:
            fr=next(FR)
            if n!='bite': fr=zoom(fr,1.02+.06*t/(b-a))
            if c is not None: put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
        if not hook and (isinstance(n,int) or n=='bite'): put(fr,chipP,40,40)
        chrome(fr,a+t,isinstance(n,int))
        if pick is None or i==pick: sink.write(fr.tobytes())
        if pick is not None and i==pick: return
def endframe(t):
    fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
    big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS);put(fr,big,(W-760)/2,90,ease(t/.4));y=90+big.height+70
    d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
    bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
    d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
    d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
    return fr
BODY[-1]=(106.4,round((len(VO)/SR+9.5+.25)*30)/30,794,3.0,BODY[-1][-1])
def long_build():
    e=enc('A.mp4',W,H)
    for s in HL: scene(s,e.stdin,hook=True)
    e.stdin.close();e.wait()
    cl=load(R+'assets/brand/closing_voice_youtube.wav');cl*=rms(VO)/rms(cl);CD=len(cl)/SR+.5
    e=enc('C.mp4',W,H)
    for s in BODY: scene(s,e.stdin)
    for i in range(int(CD*30)): e.stdin.write(endframe(i/30).tobytes())
    e.stdin.close();e.wait()
    na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
    A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
    for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.2)
    nc=(sum(round(b*30)-round(a*30) for a,b,*_ in BODY)+int(CD*30))/30
    C=np.zeros((int(nc*SR),2),np.float32);cut=38.66
    add(C,VO[int(HE*SR):int(cut*SR)],0);add(C,BITE,cut-HE);add(C,VO[int(cut*SR):],cut-HE+9.5)
    add(C,cl,BODY[-1][1]-HE+.15)
    C=bed(C,len(A)+SR*12,.022)
    for s in BODY: add(C,whoosh(),max(0,s[0]-HE-.1))
    for tt in (11.4,48.4,62.95,65.8,83.2,86.8,96.5): add(C,ding(),tt-HE)
    wav(bed(A),'A.wav');wav(C,'C.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
     '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
     '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Suigam_Ghar_16x9.mp4'],check=True)
# ---------- 15 s Short 9:16 ----------
def short_build(stills=False):
    W,H=1080,1920
    VS=load('short_clean.wav');QE=8.55
    def box(big,small=None,bs=84,ss=52,bc=RED,fill=WH,w=940):
        while F(bs).getlength(big)>w-70: bs-=2
        h=int(bs*1.45)+(int(ss*1.5) if small else 0)+30
        im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),24,fill=fill)
        d.text((w/2,15+bs*.72),big,font=F(bs),fill=bc,anchor='mm')
        if small: d.text((w/2,15+bs*1.45+ss*.7),small,font=F(ss),fill=DK,anchor='mm')
        return im
    BIG=box('સુઇગામ','જિ. વાવ-થરાદ',bs=170,ss=64,w=1000);SM=box('સુઇગામ','વાવ-થરાદ',bs=70,ss=38,w=520)
    REP=box('અહેવાલ: પત્રકાર નયન રાવરાણી',bs=40,bc=NAVY,w=640)
    segs=[(0,2.4,798,1.0,box('હસાવનારો ગયો...',bs=96)),(2.4,4.75,780,0.3,box('આંસુ લૂછવા ગુજરાત આવ્યું!',bs=80,bc=WH,fill=RED)),(4.75,QE,794,1.0,box('કેટલા રૂપિયા ભેગા થયા?',bs=80))]
    FR=[frames(n,ss,b-a,848,478) for a,b,n,ss,c in segs]
    tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA')
    bgE=ImageOps.fit(still(798,1.0,848,478),(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    L=lg(290)
    def vbase(src,zm):
        bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
        bh=1000;ch=478/zm;cw=ch*W/bh;x=(848-cw)/2;y=(478-ch)/2
        bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,60,2)),(0,620));return bg
    for VAR in ('YouTube','Instagram'):
        YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VS)/rms(cta);CT=len(VS)/SR+.1;TOT=CT+len(cta)/SR+.15
        M=np.zeros((int(TOT*SR),2),np.float32);add(M,VS,0);add(M,cta,CT);M=bed(M,lv=.03)
        for a in (2.4,4.75,QE): add(M,whoosh(),a-.1);add(M,ding(),a+.2)
        add(M,ding(660,.7),0,1.3);wav(M,'mix.wav')
        out=f'2_{"YouTube_Short" if YT else "Instagram"}_Suigam_Ghar_9x16.mp4'
        gens=[frames(n,ss,b-a,848,478) for a,b,n,ss,c in segs]
        e=None if stills else enc(out,W,H,'mix.wav');got=[]
        for i in range(int(TOT*30)):
            t=i/30
            if t<QE:
                k=0 if t<2.4 else 1 if t<4.75 else 2;a,b,n,ss,c=segs[k]
                fr=vbase(next(gens[k]),1.02+.08*(t-a)/(b-a));put(fr,L,750,190)
                if t<2.0: put(fr,BIG,40,440)
                else: put(fr,SM,30,200)
                if k==2: put(fr,REP,30,420,ease((t-a)/.3))
                put(fr,c,70,1285-c.height)
                if k: ImageDraw.Draw(fr,'RGBA').text([(60,1360),(660,1440)][k-1],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
                d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
                d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'સુઇગામ',font=F(48),fill=WH,anchor='mm')
            else:
                u=t-QE;fr=bgE.copy();put(fr,L,750,190);put(fr,SM,30,200)
                q=box('તમારા ગામમાં ગરીબનું ઘર','કેટલા વખતમાં બને છે?',bs=70,ss=62);put(fr,q,70,450)
                put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
                d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
                d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
                put(fr,box('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',bs=62,bc=WH,fill=RED,w=880),100,1212,ease((u-.2)/.3))
                if YT and u>.5:
                    o=13*np.sin(u*9);pts=[(x,y+o*.6) for x,y in [(960,1270),(1040,1340),(1030,1470),(910,1550),(720,1585)]];tip=[(600,1600+o*.6),(735,1535+o*.6),(742,1645+o*.6)]
                    d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
                if not YT: put(fr,box('પૂરો અહેવાલ YouTube પર',bs=52,bc=DK,w=880),100,1390,ease((u-.6)/.3))
            if stills:
                if i in (30,100,200,int(TOT*30)-5): got.append(fr)
            else: e.stdin.write(fr.tobytes())
        if stills:
            s=Image.new('RGB',(2160,960));[s.paste(m.resize((540,960)),(j*540,0)) for j,m in enumerate(got)];s.save('stills_s.jpg');return
        e.stdin.close();e.wait();print(out,TOT)
def long_stills():
    ims=[]
    for seg in [HL[0],BODY[0],BODY[4],BODY[7],BODY[14],BODY[16]]:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(seg,K(),hook=seg in HL,pick=int((seg[1]-seg[0])*30*.85));ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    ims+= [TH.resize((W,H)),endframe(2)]
    s=Image.new('RGB',(1280,1440))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
    s.save('stills.jpg')
if sys.argv[1]=='stills': long_stills();short_build(True)
elif sys.argv[1]=='long': long_build()
else: short_build()
