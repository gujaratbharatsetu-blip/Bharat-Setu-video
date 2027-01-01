import re,sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
src=open('../repo/tools/jesar_theme/long.py').read()
R='/home/claude/kolithad/repo/'
# reuse the locked theme helpers (fonts, logo, cards, audio helpers)
head=src[:src.index("def clip(n)")].replace("/home/claude/bharat-setu-video/",R)
exec(head)
exec(src[src.index("chain='highpass"):src.index("HE=8.93")])
RAW='../raw/'
V={'crowd':'9a0bbfdf-1000321233','pan':'349ff8a2-1000321236','bite':'5c596896-1000321235','talk':'9bdf622f-1000321234'}
def frames(n,ss,dur):
    p=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',RAW+V[n]+'.mp4','-t',str(dur+.3),'-vf','fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.5','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(int(dur*30)+2):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=Image.frombytes('RGB',(W,H),b)
        yield last
def zoom(im,z):
    w,h=W/z,H/z;return im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
PH={k:ImageOps.fit(Image.open(RAW+v+'-image.jpg').convert('RGB'),(W,H),Image.LANCZOS) for k,v in dict(w='4083a7c9',m='4ff36692',m2='1cf56963',crowd='e8a69f19',talk='cb005f7e',row='8c9bb7b5',bank='daa9656b').items()}
ms=open(R+'website/map.js').read()
def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
P=[(n,polys(d)) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',ms)]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
    d=ImageDraw.Draw(fr);sel=[p for n,pp in P if n=='રાજકોટ' for p in pp]
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.4)
    for p in sel: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(sel,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('રાજકોટ જિલ્લો',bs=66),1230,330,ease((t-.4)/.4))
    put(fr,card('ગોંડલ તાલુકો',bs=66),1230,480,ease((t-1.0)/.4))
    put(fr,card('કોલીથડ ગામ',bs=90,bc=WH,fill=RED),1230,630,ease((t-1.7)/.4))
    return fr
def person(path,h,circle=False):
    im=Image.open(path).convert('RGBA')
    if not circle: return im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    im=im.resize((h,h),Image.LANCZOS);m=Image.new('L',(h*3,h*3));ImageDraw.Draw(m).ellipse((0,0,h*3-1,h*3-1),fill=255);im.putalpha(m.resize((h,h),Image.LANCZOS))
    o=Image.new('RGBA',(h+24,h+24));ImageDraw.Draw(o).ellipse((0,0,h+23,h+23),fill=RED);o.alpha_composite(im,(12,12));return o
CM=person(R+'assets/people/bhupendra_patel_cm_cutout.png',940)
MIN=person(R+'website/neta/m154.webp',400,True);MLA=person(R+'website/neta/m73.webp',400,True)
def page(): 
    fr=Image.new('RGB',(W,H),(246,244,240));return fr,ImageDraw.Draw(fr)
def g2022(t):
    fr=zoom(PH['bank'],1.04+.01*t).point(lambda v:int(v*.35));d=ImageDraw.Draw(fr)
    n=int(100*ease((t)/1.6))
    d.text((960,330),f'{n}%',font=F(300),fill=YE,anchor='mm')
    put(fr,card('હર ઘર જલ!',bs=110,bc=WH,fill=RED),(W-card('હર ઘર જલ!',bs=110).width)/2,520,ease((t-.8)/.4))
    c=card('ગુજરાત: ઓક્ટોબર 2022ની જાહેરાત',bs=54);put(fr,c,(W-c.width)/2,760,ease((t-1.5)/.4));return fr
def cm(t):
    fr,d=page();d.rectangle((1150,0,W,H),fill=NAVY);put(fr,CM,1120+int((1-ease(t/.4))*250),140)
    put(fr,card('29 ડિસેમ્બર, 2026',bs=50,bc=WH,fill=RED),70,190,ease(t/.3))
    put(fr,card('“પાણીના પ્રશ્નો','સમયમર્યાદામાં ઉકેલો”',bs=82,ss=72,bc=NAVY),70,330,ease((t-.8)/.4))
    put(fr,card('મુખ્યમંત્રી ભૂપેન્દ્ર પટેલ',bs=50),70,600,ease((t-.3)/.4))
    put(fr,card('સાહેબ, કોલીથડની સમયમર્યાદા કઈ?',bs=54,bc=WH,fill=RED),70,760,ease((t-6.0)/.4));return fr
def mins(t):
    fr,d=page();d.rectangle((0,0,W,170),fill=NAVY);d.text((960,85),'જવાબ આપો!',font=F(90),fill=WH,anchor='mm')
    for im,x,n,r,dl in ((MIN,480,'ઈશ્વરસિંહ પટેલ','પાણી પુરવઠા રાજ્યમંત્રી',.1),(MLA,1440,'ગીતાબા જાડેજા','ધારાસભ્ય, ગોંડલ',2.2)):
        a=ease((t-dl)/.4);put(fr,im,x-im.width//2,230+int((1-a)*120),a)
        if a>0:
            d.text((x,730),n,font=F(72),fill=RED,anchor='mm');d.text((x,830),r,font=F(48,700),fill=DK,anchor='mm')
    return fr
def proverb(t):
    fr=zoom(PH['row'],1.03+.012*t)
    put(fr,card('કહેવત: પાણી પહેલાં પાળ',bs=68),70,640,ease(t/.3))
    put(fr,card('અહીં: પાણી પહેલાં પોસ્ટર!',bs=84,bc=WH,fill=RED),70,800,ease((t-2.6)/.35));return fr
LGC=chrome_logo=LG
def chrome(fr,t,wm=True):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'કોલીથડ, ગોંડલ',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,220),(1300,300),(60,480),(900,140)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,LG,W-LG.width-30,20)
chip=card('કોલીથડ','તા. ગોંડલ  •  જિ. રાજકોટ',bs=54,ss=30)
def C(*a,**k): return card(*a,**k)
# segments: (start,end,kind,source,ss,card)
HL=[(0,2.5,'v','crowd',0,C('સરકાર કહે: 100% નળ!','કોલીથડ  •  તા. ગોંડલ  •  જિ. રાજકોટ',bs=96,ss=46)),
 (2.5,4.3,'p','w',0,C('બહેનો પૂછે છે...',bs=96,bc=WH,fill=RED)),
 (4.3,7.05,'v','bite',9.5,C('પાણી કોણ આપશે?',bs=110)),
 (7.05,8.9,'v','crowd',5,C('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[(8.9,12.4,'map',None,0,None),
 (12.4,15.85,'v','pan',0,C('રસોડું છોડ્યું, રસ્તો પકડ્યો!','કોલીથડમાં મહિલાઓનો રસ્તા રોકો',bs=76)),
 (15.85,18.5,'p','w',0,C('માંગ મેટ્રોની નથી...',bs=80)),
 (18.5,20.75,'p','crowd',0,C('માત્ર નર્મદાનું પાણી!',bs=96,bc=WH,fill=RED)),
 (20.75,24.7,'p','talk',0,C('8-10 દિવસે પાણી','મહિલાઓનું કહેવું',bs=96,ss=46)),
 (24.7,28.4,'p','row',0,C('માણસો ઝાઝા, પાણી 10 દિવસે!',bs=80)),
 (28.4,33.4,'v','pan',8,C('નહાવું, ધોવું કે પીવું?','ટાઇમટેબલ પણ સરકાર જ આપે!',bs=80,ss=46)),
 'BITE',
 (33.4,36.4,'p','bank',0,C('ગ્રામ સચિવાલયનો ઘેરાવ','અહેવાલો મુજબ',bs=78)),
 (36.4,39.1,'p','m',0,C('24 કલાકમાં ઉકેલની માંગ','અહેવાલો મુજબ',bs=78)),
 (39.1,41.45,'v','crowd',9,C('અસલી વાત હજી બાકી છે!',bs=92,bc=WH,fill=RED)),
 (41.45,46.5,g2022,None,0,None),
 (46.5,50.6,'p','m2',0,C('ઢોલ વાગ્યા, અભિનંદન અપાયાં!',bs=80)),
 (50.6,54.1,'v','bite',14,C('ઢોલ તો સંભળાયો...',bs=84)),
 (54.1,59.9,cm,None,0,None),
 (59.9,64.4,cm,None,5.8,None),
 (64.4,70.3,mins,None,0,None),
 (70.3,76.0,proverb,None,0,None),
 (76.0,79.38,'v','crowd',2,C('તમારા ગામમાં પાણી કેટલા દિવસે?','કોમેન્ટમાં લખો',bs=72,ss=46,bc=WH,fill=RED))]
BL=9.6
def scene(seg,sink,hook=False):
    if seg=='BITE':
        FR=frames('bite',0,BL);cap=C('“અમારે નર્મદાનું પાણી જોઈએ”','કોલીથડની મહિલાઓ',bs=70,ss=40)
        for i in range(round(BL*30)):
            t=i/30;fr=next(FR).copy();put(fr,cap,70-(1-ease(t/.35))*900,H-110-cap.height);put(fr,chip,40,40);chrome(fr,t);sink.write(fr.tobytes())
        return
    a,b,k,s,ss,c=seg;N=round(b*30)-round(a*30)
    FR=frames(s,ss,b-a) if k=='v' else None
    for i in range(N):
        t=i/30
        if k=='map': fr=mapframe(t)
        elif callable(k): fr=k(t+ss)
        else:
            fr=zoom(next(FR) if k=='v' else PH[s],1.02+.07*t/(b-a))
            put(fr,c,70-(1-ease(t/.35))*900,H-110-c.height)
        real=k in ('v','p')
        if not hook and real: put(fr,chip,40,40)
        chrome(fr,a+t,wm=real)
        sink.write(fr.tobytes())
tail=src[src.index("def endcard(sink)"):src.index("if len(sys.argv)>1")]
CL_D=len(load(R+'assets/brand/closing_voice_youtube.wav'))/SR+.6
exec(tail)
if len(sys.argv)>1:
    ims=[]
    for seg in [HL[0],BODY[0],BODY[4],BODY[12],BODY[15],BODY[17],BODY[18]]:
        got=[]
        class K:
            def write(s,b): got.append(b)
        scene(seg,K(),hook=seg in HL);ims.append(Image.frombytes('RGB',(W,H),got[int(len(got)*.9)]))
    got=[];endcard(K());ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    s=Image.new('RGB',(1280,1440))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
    s.save('stills.jpg');sys.exit()
e=enc('A.mp4')
for s in HL: scene(s,e.stdin,True)
e.stdin.close();assert e.wait()==0
e=enc('C.mp4')
for s in BODY: scene(s,e.stdin)
endcard(e.stdin);e.stdin.close();assert e.wait()==0
mu=load(R+'assets/music/lokdayro_instrumental_90s.mp3')
def bed(x,off=0):
    n=len(x);m=np.tile(mu,((n+off)//len(mu)+2,1))[off:off+n];return x+m*(.025/rms(mu))
def add(M,x,t,g=1):
    i=int(t*SR);x=x[:max(0,len(M)-i)];M[i:i+len(x)]+=x*g
HE=8.9;CUT=33.4
na=sum(round(s[1]*30)-round(s[0]*30) for s in HL)/30
A=np.zeros((int(na*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.15)
A=bed(A)
dur=lambda s:round(BL*30)/30 if s=='BITE' else (round(s[1]*30)-round(s[0]*30))/30
nc=sum(dur(s) for s in BODY)+int(CL_D*30)/30
M=np.zeros((int(nc*SR),2),np.float32)
bite=load(RAW+V['bite']+'.mp4',0,BL);bite*=rms(VO)/rms(bite)
fade=np.linspace(0,1,int(.15*SR))[:,None];bite[:len(fade)]*=fade;bite[-len(fade):]*=fade[::-1]
t=0
for s in BODY:
    add(M,whoosh(),max(0,t-.1))
    if s=='BITE': add(M,bite,t)
    else:
        add(M,VO[int(s[0]*SR):int(s[1]*SR)],t)
        if s[5] is not None or callable(s[2]): add(M,ding(),t+.2,.7)
        if s[2] is proverb:   # comic sting
            for j,f in enumerate((392,330,262)): add(M,ding(f,.35),t+4.9+j*.16,1.1)
    t+=dur(s)
cl=load(R+'assets/brand/closing_voice_youtube.wav');cl*=rms(VO)/rms(cl);add(M,cl,t+.15)
M=bed(M,len(A))
for name,x in (('A',A),('C',M)):
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0',name+'.wav'],input=x.astype(np.float32).tobytes(),check=True)
OUT='1_YouTube_Long_Kolithad_Pani_16x9.mp4'
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT],check=True)
