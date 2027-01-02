import sys,subprocess,glob,re,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';B=open(R+'tools/jesar_theme/long.py').read()
# shared helpers from the approved Jesar builder (fonts, cards, logo, map data, audio)
exec(B[:B.index('def clip(n)')]); exec(B[B.index('def zoom'):B.index('def mapframe')]); exec(B[B.index("chain='highpass"):B.index("VO=load(")]); exec(B[B.index('rms=lambda'):B.index('HE=8.93')])
U='/mnt/user-data/uploads/';CL={'a':U+'82bae0d3-1000322982.mp4','b':U+'935f0ee5-1000322983.mp4'}
VO=load('long_clean.wav');HE=8.52;END=len(VO)/SR
FW,FH=608,1080;FX=1010
def grab(k,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',CL[k],'-t',str(dur+.3),'-vf',f'fps=30,scale={FW}:{FH}:force_original_aspect_ratio=increase:flags=lanczos,crop={FW}:{FH},unsharp=5:5:0.6','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    n=FW*FH*3;return [Image.frombytes('RGB',(FW,FH),p[i:i+n]) for i in range(0,len(p)-n+1,n)]
def panel(f,z=1.0):
    bg=ImageOps.fit(f,(192,108)).filter(ImageFilter.GaussianBlur(3)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.42))
    w,h=FW/z,FH/z;f2=f.resize((FW,FH),Image.BILINEAR,box=((FW-w)/2,(FH-h)/2,(FW+w)/2,(FH+h)/2))
    bg.paste(f2,(FX,0));ImageDraw.Draw(bg).rectangle((FX-5,0,FX,H),fill=WH);return bg
station=Image.open(R+'assets/places/ahmedabad/amraiwadi_police_station.png').convert('RGB')
def cut(p,h):
    im=Image.open(p).convert('RGBA');im=im.crop(im.getbbox());return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
hs=cut(R+'assets/people/harsh_sanghavi_dycm_cutout.png',640);ag=cut(R+'assets/people/anupamsinh_gahlaut_cp_cutout.png',640)
P2=[p for n,pp in P if n=='અમદાવાદ' for p in pp];assert P2
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p];d=ImageDraw.Draw(fr)
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.3)/.5)
    for p in P2: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(P2,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('અમદાવાદ',bs=84),1230,300,ease((t-.4)/.4))
    put(fr,card('અમરાઈવાડી',bs=96,bc=WH,fill=RED),1230,460,ease((t-1.2)/.4))
    put(fr,card('29 ડિસેમ્બર 2026',bs=60,bc=NAVY),1230,640,ease((t-3.4)/.4))
    return fr
def stationframe(t,dur):
    bg=ImageOps.fit(station,(W,H)).filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.45))
    z=1+.05*t/dur;im=station.resize((int(1240*z),int(1240*z*station.height/station.width)),Image.LANCZOS)
    bg.paste(im,(W-im.width-60,60));return bg
def cards(fr,t,lst,x=60):
    for im,y,at in lst: put(fr,im,x-(1-ease((t-at)/.35))*1000,y,1.0 if t>=at else 0)
def dark(t): 
    fr=Image.new('RGB',(W,H),(14,30,80));d=ImageDraw.Draw(fr);d.rectangle((0,0,W,14),fill=RED);return fr
def txt(fr,s,x,y,size,c): ImageDraw.Draw(fr).text((x,y),s,font=F(size),fill=c,anchor='mm')
# (start,end,renderer)
def vid(k,ss,lst,z0=1.0):
    def make(dur):
        fs=grab(k,ss,dur)
        def f(i,t):
            fr=panel(fs[min(i,len(fs)-1)],z0+.05*t/dur);cards(fr,t,lst);return fr
        return f
    return make
def fn(g): return lambda dur:(lambda i,t:g(t,dur))
def st(lst):
    def g(t,dur):
        fr=stationframe(t,dur);cards(fr,t,lst);return fr
    return fn(g)
def names(t,dur):
    fr=dark(t);txt(fr,'પોલીસના દાવા મુજબ: ભરતની પૂછપરછમાંથી',960,120,50,YE)
    for i,(n,r,at) in enumerate([('સુધીર ગોહિલ','આરોપ',1.2),('રોબિન ગોહિલ','સુધીરનો ભાઈ',2.2),('મહેશ ગોહિલ','પિતા',3.2),('ભરત પરમાર','મામાનો દીકરો',4.2)]):
        put(fr,card(n,r,bs=66,ss=40),180+(i%2)*860,250+(i//2)*260,ease((t-at)/.35))
    put(fr,card('ચારેયે કાવતરું ઘડ્યાનો આરોપ',bs=62,bc=WH,fill=RED),430,800,ease((t-6)/.35));return fr
def figure(t,dur):
    fr=dark(t);v=int(197*ease(t/1.4))
    txt(fr,'અમદાવાદમાં બે વર્ષમાં',960,240,76,WH);txt(fr,str(v),960,500,330,YE);txt(fr,'હત્યાના કેસ',960,750,90,WH)
    txt(fr,'અહેવાલ: ગુજરાત સમાચાર, ફેબ્રુઆરી 2026 (રાજ્યના ગૃહ વિભાગના આંકડા ટાંકીને)',960,900,36,(190,200,230));return fr
def leaders(t,dur):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr)
    put(fr,hs,60+int((1-ease(t/.4))*-300),250);put(fr,ag,W-ag.width-60+int((1-ease((t-1.8)/.4))*300),250,1.0 if t>1.8 else 0)
    put(fr,card('હર્ષ સંઘવી','ગૃહમંત્રી અને નાયબ મુખ્યમંત્રી',bs=52,ss=32,bc=NAVY),60,820,ease(t/.4))
    put(fr,card('અનુપમસિંહ ગહલૌત','પોલીસ કમિશ્નર, અમદાવાદ',bs=52,ss=32,bc=NAVY),1300,820,ease((t-1.8)/.4))
    put(fr,card('અમરાઈવાડીમાં તલવાર લઈને','ફરવાની હિંમત આવે છે ક્યાંથી?',bs=56,ss=52),max(0,(W-int(F(56).getlength('અમરાઈવાડીમાં તલવાર લઈને'))-90)//2),60,ease((t-4.6)/.4))
    return fr
red=dict(bc=WH,fill=RED)
HL=[(0,1.85,vid('a',4.0,[(card('અમરાઈવાડી','અમદાવાદ',bs=120,ss=60),380,0)])),
 (1.85,4.05,vid('a',2.0,[(card('તલવાર-છરી!',bs=100),420,0),(card('જાહેરમાં હત્યા!',bs=100,**red),600,.5)],1.12)),
 (4.05,7.34,vid('a',6.5,[(card('એક આરોપી',bs=96),420,0),(card('ક્યાં છુપાયો?',bs=96,**red),600,.5)])),
 (7.34,HE,vid('a',0.3,[(card('જુઓ પૂરો અહેવાલ',bs=96,**red),500,0)]))]
BODY=[(HE,15.3,fn(lambda t,d:mapframe(t))),
 (15.3,19.5,st([(card('ભારતીનગર ગેટ નં. 2 પાસે','સાંજે આશરે 7:30',bs=62,ss=44),780,.2)])),
 (19.5,23.8,st([(card('ભાવેશ ઉર્ફે રાજા સોલંકીનું મોત',bs=62),640,0),(card('કારણ? પોલીસ કહે: જૂની અદાવત',bs=58,**red),800,1.6)])),
 (23.8,28.6,vid('a',9.0,[(card('ક્રાઈમ બ્રાન્ચ દોડી',bs=80,**red),300,.1),(card('આરોપી સુધીર ગોહિલ','સાબરમતી વિસ્તારમાંથી મળ્યો',bs=66,ss=44),700,2.0)])),
 (28.6,33.4,vid('b',0.5,[(card('દર્દી બનીને છુપાયા!',bs=76,**red),300,1.6),(card('ખાનગી હોસ્પિટલ, સાબરમતી','અહેવાલો મુજબ',bs=58,ss=40),700,.4)])),
 (33.4,37.0,vid('b',11.0,[(card('હવે સિવિલમાં',bs=80),520,0),(card('“સરકારી મહેમાન”',bs=80,**red),680,1.2)])),
 (37.0,42.15,vid('a',2.5,[(card('બીજો આરોપી','ભરત ઉર્ફે મુછળ પરમાર',bs=76,ss=50),560,.2),(card('31 ડિસેમ્બરે ચાંદખેડાથી ઝડપાયો',bs=50,bc=NAVY),800,2.6)])),
 (42.15,44.4,vid('b',19.0,[(card('અસલી વાત હજી બાકી છે!',bs=74,**red),480,0)],1.12)),
 (44.4,53.0,fn(names)),
 (53.0,58.5,vid('a',4.0,[(card('પરિવાર સાથે બેસીને',bs=70),340,.1),(card('જમવાનું નક્કી થાય,',bs=70),500,.5),(card('અહીં આરોપ હત્યા નક્કી કરવાનો!',bs=54,**red),700,2.8)])),
 (58.5,61.3,vid('a',10.0,[(card('આરોપ સાબિત કરવાનું','કામ હવે કોર્ટનું',bs=68,ss=56),600,.1),(card('હત્યા: BNS કલમ 103(1)','ફાંસી કે આજીવન કેદ અને દંડ',bs=54,ss=40,bc=NAVY),200,.3)])),
 (61.3,67.9,st([(card('પાણી પછી પાળ!',bs=100,**red),520,1.2),(card('ઝઘડો જૂનો હતો, તો ખબર કેમ ન પડી?',bs=58),780,4.0)])),
 (67.9,72.2,st([(card('સુધીર પર દારૂબંધીના 2 કેસ','અહેવાલો મુજબ, પહેલેથી',bs=64,ss=42),560,0),(card('તો નજર ક્યાં હતી?',bs=84,**red),800,2.6)])),
 (72.2,76.15,fn(figure)),
 (76.15,END,fn(leaders))]
desk=card('ભારત સેતુ ન્યુઝ ડેસ્ક',bs=36,bc=NAVY)
def chrome(fr,t,footage):
    d=ImageDraw.Draw(fr,'RGBA');d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'અમરાઈવાડી, અમદાવાદ',font=F(36),fill=WH,anchor='mm')
    if footage:
        x,y=[(60,120),(420,930),(60,930),(520,130)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
def scene(a,b,make,sink,hook=False,only=None):
    N=round(b*30)-round(a*30);f=make(b-a)
    for i in (range(N) if only is None else [int(N*only)]):
        t=i/30;fr=f(i,t);q=make.__name__
        footage=q=='make' and f.__code__.co_freevars.count('fs')>0
        if footage and not hook:
            put(fr,card('અમરાઈવાડી, અમદાવાદ',bs=44),40,30)
        if a<HE or a>=76: pass
        if 42.15<=a<44.4: put(fr,desk,60,700)
        chrome(fr,a+t,footage);sink(fr)
def endcard(sink,dur,only=False):
    N=int(dur*30)
    for i in ([N-1] if only else range(N)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((700,int(logo.height*700/logo.width)),Image.LANCZOS);put(fr,big,(W-700)/2,80,ease(t/.4))
        y=80+big.height+60;d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(54),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+55,960+bw/2,y+180),62,fill=RED)
        d.text((960,y+117),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(56),fill=WH,anchor='mm')
        d.text((960,y+250),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(42),fill=NAVY,anchor='mm')
        d.text((960,y+320),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(34),fill=DK,anchor='mm');sink(fr)
close=load(R+'assets/brand/closing_voice_youtube.wav');close*=rms(VO)/rms(close);CD=len(close)/SR+.6
def thumb():
    im=Image.new('RGB',(1280,720),(251,250,247))
    raw=subprocess.run(['ffmpeg','-v','error','-ss','5','-i',CL['a'],'-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    ph=Image.frombytes('RGB',(478,850),raw).crop((60,190,478,750)).resize((604,809),Image.LANCZOS).crop((0,40,604,760)).filter(ImageFilter.UnsharpMask(2,70,2))
    m=Image.new('L',ph.size,255);dm=ImageDraw.Draw(m)
    for x in range(120): dm.line((x,0,x,720),fill=int(255*x/120))
    im.paste(ph,(676,0),m);d=ImageDraw.Draw(im)
    d.text((40,95),'અમરાઈવાડી',font=F(118),fill=RED,anchor='lm');d.text((46,190),'અમદાવાદ શહેર',font=F(44),fill=DK,anchor='lm')
    d.text((46,300),'તલવાર-છરીથી',font=F(72),fill=DK,anchor='lm');d.text((40,425),'જાહેરમાં',font=F(132),fill=RED,anchor='lm');d.text((40,575),'હત્યા!',font=F(140),fill=RED,anchor='lm')
    d.rectangle((0,660,640,720),fill=NAVY);d.text((30,690),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(30),fill=WH,anchor='lm')
    put(im,lg(170),1090,0);return im
thumb().save('1_YouTube_Long_Amraiwadi_Hatya_Thumbnail.jpg',quality=94)
if len(sys.argv)>1:
    ims=[]
    for s in HL+BODY: scene(*s,ims.append,hook=s[0]<HE,only=.85)
    endcard(ims.append,CD,only=True)
    sh=Image.new('RGB',(1920,360*7),'white')
    for i,m in enumerate(ims): sh.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    sh.save('stills.jpg',quality=85);print(len(ims));sys.exit()
def enc(out): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
def write(e): return lambda fr:e.stdin.write(fr.tobytes())
e=enc('A.mp4')
for s in HL: scene(*s,write(e),hook=True)
e.stdin.close();e.wait()
e=enc('C.mp4')
for s in BODY: scene(*s,write(e))
endcard(write(e),CD);e.stdin.close();e.wait()
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(.022/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
frames_len=lambda L:sum(round(b*30)-round(a*30) for a,b,*_ in L)/30
A=np.zeros((int(frames_len(HL)*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.15)
A=bed(A)
C=np.zeros((int((frames_len(BODY)+int(CD*30)/30)*SR),2),np.float32);add(C,VO[int(HE*SR):],0);add(C,close,END-HE+.25)
for s in BODY: add(C,whoosh(),max(0,s[0]-HE-.1))
for tt in (9.8,29.0,42.3,45.6,46.6,47.6,48.6,72.4,78.0): add(C,ding(),tt-HE)
C=bed(C,len(A))
for n,x in (('A',A),('C',C)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',n+'.wav'],input=x.astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Amraiwadi_Hatya_16x9.mp4'],check=True)
