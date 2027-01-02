from thumbs import *
TH=thumb();TH.save('1_YouTube_Long_Thumbnail_Hathsani.jpg',quality=94)
tall(1920,False).save('2_Short_Cover_Hathsani_9x16.jpg',quality=94)
tall(1350,True).save('4_WhatsApp_Plate_Hathsani.jpg',quality=94)
CTA=load(R+'assets/brand/cta_youtube.wav')
# ---------- SHORT 9:16
W,H=1080,1920;LG=lg(290)
BIG=card('હાથસણી','રૂગનાથપુર રોડ  •  તા. સાવરકુંડલા, અમરેલી',bs=160,ss=44,maxw=1000)
SM=card('હાથસણી–રૂગનાથપુર રોડ','સાવરકુંડલા  •  અમરેલી',bs=52,ss=36,maxw=660)
REP=card('અહેવાલ: અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર',bs=46,ss=34,bc=NAVY)
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'સાવરકુંડલા, અમરેલી',font=F(40),fill=WH,anchor='mm')
def base(src,zoom,cx=424):
    bg=ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.45))
    bh=940;ch=478/zoom;cw=ch*W/bh;x=min(max(cx-cw/2,0),848-cw);y=(478-ch)/2
    bg.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,70,2)),(0,600));return bg
CL=11.9
segs=[(0,2.07,'a',1,None,330),(2.07,4.24,'b',47,card('કપચીનું ગોડાઉન?',bs=92,maxw=960),424),(4.24,6.22,'a',51,card('ડામર શોધો, ઇનામ!',bs=88,bc=WH,fill=RED,maxw=960),400),(6.22,9.45,'b',22,card('મંજૂરી ક્યારે મળી?',bs=88,maxw=960),424),(9.45,CL,'b',63,card('અને આગળ શું?',bs=92,bc=WH,fill=RED,maxw=960),350)]
FR=[frames(s,ss,b-a,'scale=848:478',848,478) for a,b,s,ss,c,cx in segs]
def short(var):
    YT=var=='YouTube';cta=match(load(R+f'assets/brand/cta_{var.lower()}.wav'));TOT=CL+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32);add(M,VS[:int(9.4*SR)],0)
    clip=match(VL[int(12.62*SR):int(14.95*SR)]).copy();clip[-2000:]*=np.linspace(1,0,2000)[:,None];add(M,clip,9.5);add(M,cta,CL)
    for a in (2.07,4.24,6.22,9.45,CL): add(M,whoosh(),a-.15);add(M,ding(),a)
    add(M,ding(660,.7),0,1.3);wav(bed(M),'mix.wav')
    out=f'2_{"YouTube_Short" if YT else "Instagram"}_Hathsani_Road_9x16.mp4'
    e=enc(out,W,H,'mix.wav')
    tn=TH.resize((800,450),Image.LANCZOS).convert('RGBA')
    bgE=ImageOps.fit(FR[-1][-1],(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.4))
    for i in range(int(TOT*30)):
        t=i/30
        if t<CL:
            k=max(j for j,s in enumerate(segs) if t>=s[0]);a,b,s,ss,c,cx=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
            fr=base(FR[k][j],1.06+.1*(t-a)/(b-a),cx);put(fr,LG,750,180)
            if t<2.07: put(fr,BIG,(W-BIG.width)/2,450)
            else: put(fr,SM,30,210)
            if 4.4<t<9.4: put(fr,REP,30,420,ease((t-4.4)/.3))
            if c: put(fr,c,(W-c.width)/2-(1-ease((t-a)/.3))*900,1285-c.height)
            if k in(1,3): ImageDraw.Draw(fr,'RGBA').text((640,1460),'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
            bottom(fr)
        else:
            u=t-CL;fr=bgE.copy();put(fr,LG,750,180);put(fr,SM,30,210)
            q=card('ડામર ક્યારે?',bs=100,maxw=900);put(fr,q,(W-q.width)/2,530)
            put(fr,tn,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=540,960
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=card('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',bs=62,bc=WH,fill=RED,maxw=900);put(fr,p,(W-p.width)/2,1215,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9)*.6;pts=[(x,y+o) for x,y in [(1000,1270),(1045,1340),(1030,1470),(910,1550),(720,1585)]]
                tip=[(600,1600+o),(735,1535+o),(742,1645+o)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT:
                p2=card('પૂરો અહેવાલ YouTube પર',bs=52,bc=DK,maxw=900);put(fr,p2,(W-p2.width)/2,1390,ease((u-.6)/.3))
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
# ---------- LONG 16:9
def run_long():
    W,H=1920,1080;LG=lg(250)
    VF='scale=1920:1080:force_original_aspect_ratio=increase:flags=lanczos,crop=1920:1080,unsharp=5:5:0.6'
    src=open(R+'website/map.js').read()
    def polys(d): return [list(zip(n[0::2],n[1::2])) for n in ([float(v) for v in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(n)>5]
    P=[(n,polys(d)) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
    xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
    def mapframe(t):
        fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
        T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p]
        d=ImageDraw.Draw(fr);hl=[p for n,pp in P if n=='અમરેલી' for p in pp];assert hl
        for n,pp in P:
            for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
        a=ease((t-.3)/.5)
        for p in hl: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
        q=T(max(hl,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
        r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
        put(fr,card('અમરેલી જિલ્લો',bs=66),1230,330,ease((t-.5)/.4))
        put(fr,card('સાવરકુંડલા તાલુકો',bs=66),1230,480,ease((t-1.3)/.4))
        put(fr,card('હાથસણી–રૂગનાથપુર રોડ',bs=58,bc=WH,fill=RED,maxw=660),1230,630,ease((t-2.4)/.4))
        return fr
    def road(t):
        # graphic: finished stretch vs gravel stretch
        fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr)
        d.text((960,190),'રોડનો હિસાબ (પ્રતીકાત્મક ગ્રાફિક્સ)',font=F(52),fill=NAVY,anchor='mm')
        d.rectangle((140,470,900,650),fill=(45,45,50))
        for x in range(170,880,130): d.rectangle((x,553,x+70,567),fill=YE)
        n=int(900*ease(t/1.5));rs=np.random.RandomState(3)
        d.rectangle((900,470,1780,650),fill=(176,160,132))
        for _ in range(n):
            x=rs.randint(910,1770);y=rs.randint(478,642);r=rs.randint(5,13);g=rs.randint(100,190)
            d.ellipse((x-r,y-r,x+r,y+r),fill=(g,g,g-8))
        for x,t1,s in ((140,'સાવરકુંડલા',None),(900,'હાથસણી',None),(1780,'રૂગનાથપુર',None)):
            d.ellipse((x-22,538,x+22,582),fill=RED,outline=WH,width=5);d.text((min(max(x,230),1680),420),t1,font=F(48),fill=DK,anchor='mm')
        put(fr,card('ડામર: પૂરો',bs=60,bc=NAVY),360,700,ease((t-.6)/.4))
        put(fr,card('કપચી: અધૂરો',bs=60,bc=WH,fill=RED),1150,700,ease((t-1.6)/.4))
        return fr
    def bridge(t):
        fr=Image.new('RGB',(W,H),(14,30,80));d=ImageDraw.Draw(fr)
        d.text((960,130),'સાવરકુંડલાનો બીજો અધૂરો હિસાબ',font=F(64),fill=WH,anchor='mm')
        d.text((960,220),'મહુવા રોડ ઓવરબ્રિજ (ગ્રાફિક્સ)',font=F(40,700),fill=YE,anchor='mm')
        # pillars, deck with gap
        for x in (330,620,1300,1590): d.rectangle((x-30,400,x+30,640),fill=(170,180,200))
        d.rectangle((200,370,760,420),fill=(220,224,232));d.rectangle((1160,370,1720,420),fill=(220,224,232))
        if int(t*2)%2==0: d.text((960,400),'?',font=F(150),fill=RED,anchor='mm',stroke_width=6,stroke_fill=WH)
        d.rectangle((200,640,1720,655),fill=(110,120,150))
        n=int(round(53.81*100*ease(t/1.4)))/100
        put(fr,card(f'₹{n:.2f} કરોડ','ખર્ચ',bs=80),170,700,ease(t/.3))
        put(fr,card('24 મહિના','સમયમર્યાદા',bs=80,bc=NAVY),780,700,ease((t-1.8)/.4))
        put(fr,card('હજી અધૂરો',bs=80,bc=WH,fill=RED),1330,715,ease((t-3.4)/.4))
        put(fr,card('સ્રોત: ETV Bharat, 1 જાન્યુઆરી 2027',bs=30,bc=DK),170,920)
        return fr
    K=kas(900)
    def mla(t,at):
        fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1180,0,W,H),fill=NAVY)
        put(fr,K,1220+(700-K.width)/2+int((1-ease(t/.4))*200),H-70-K.height)
        put(fr,card('ધારાસભ્ય મહેશ કસવાલા','ભાજપ  •  સાવરકુંડલા',bs=66,ss=40,bc=NAVY,maxw=1080),60,220,ease(t/.4))
        if at<63.2: put(fr,card('કરોડોના રસ્તા મંજૂર,','એવા સમાચાર તો છપાય છે!',bs=66,ss=52),60,500,ease((at-60.0)/.4))
        elif at<65.3: put(fr,card('ડામર કયા મુહૂર્તે?',bs=96,bc=WH,fill=RED),60,500,ease((at-63.2)/.3))
        else: put(fr,card('કોન્ટ્રાક્ટર અને વિભાગ પાસે','જવાબ કોણ માંગશે?',bs=62,ss=56),60,500,ease((at-65.3)/.3))
        return fr
    chip=card('હાથસણી–રૂગનાથપુર રોડ','તા. સાવરકુંડલા  •  જિ. અમરેલી',bs=48,ss=30)
    def chrome(fr,t,wm):
        d=ImageDraw.Draw(fr,'RGBA')
        d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
        d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'સાવરકુંડલા, અમરેલી',font=F(36),fill=WH,anchor='mm')
        if wm:
            x,y=[(90,240),(1300,420),(120,480),(900,120)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
        put(fr,LG,W-LG.width-30,20)
    # highlight: voice 0-9.33 + saved "જુઓ પૂરો અહેવાલ"
    see=match(CTA[int(1.68*SR):]);HE=9.45+len(see)/SR+.2
    HL=[(0,2.07,'a',1,card('હાથસણીથી રૂગનાથપુર','તા. સાવરકુંડલા  •  જિ. અમરેલી',bs=100,ss=48)),(2.07,4.24,'b',47,card('કપચીનું ગોડાઉન?',bs=104)),(4.24,6.22,'a',51,card('ડામર શોધો, ઇનામ!',bs=100,bc=WH,fill=RED)),(6.22,9.45,'b',22,card('મંજૂરી ક્યારે મળી?',bs=100)),(9.45,HE,'a',66,card('જુઓ પૂરો અહેવાલ',bs=100,bc=WH,fill=RED))]
    END=72.5
    B=[(0,4.4,'map'),(4.4,7.8,'a',6,card('મંજૂરીને વર્ષ ઉપર, રોડ અધૂરો','સ્થાનિકોનો આક્ષેપ')),(7.8,9.7,'b',4,card('વારે કોન્ટ્રાક્ટર, વાહ!',bs=96,bc=WH,fill=RED)),
     (9.7,16.65,'road'),(16.65,21.0,'b',41,card('ત્રણ મહિના પહેલાં કપચી','પછી કામ ઠપ્પ (સ્થાનિકો)')),(21.0,24.7,'b',50,card('ફરી ખોદ્યું, કપચી પાથરી','અને પાછા ગાયબ!')),
     (24.7,27.9,'a',60,card('કપચી રે કપચી,','તું ક્યારે ડામર થાશે?',bs=88,ss=64)),(27.9,30.9,'a',70,card('સાહેબની ફાઈલ જાગશે,','ત્યારે વારો આવશે!',bs=88,ss=64)),
     (30.9,33.25,'b',24,card('અસલી વાત હજી બાકી છે!',bs=88,bc=WH,fill=RED)),(33.25,37.1,'a',50,card('વિદ્યાર્થી, ખેડૂત, વાહનચાલક','રોજ આ જ રસ્તે')),(37.1,41.35,'b',62,card('ટાયર, સસ્પેન્શન','અને અકસ્માતનો ડર')),
     (41.35,43.95,'a',0,card('ધીરજનાં ફળ મીઠાં?',bs=96)),(43.95,46.2,'a',82,card('અહીં ધીરજનાં ફળ... કપચી!',bs=92,bc=WH,fill=RED)),(46.2,49.4,'b',33,card('એકલો આ હિસાબ નથી!',bs=92)),
     (49.4,55.65,'bridge'),(55.65,57.9,'bridge2'),(57.9,68.5,'mla'),(68.5,END,'a',75,card('અસ્લમ ગાહા','અમરેલી સહયોગી પત્રકાર  •  ભારત સેતુ',bs=80,ss=44,bc=NAVY))]
    def scene(s,sink,hook=False,still=False):
        a,b,n=s[:3];N=round(b*30)-round(a*30)
        FR=frames(n,s[3],b-a,VF,W,H) if n in('a','b') else None
        for i in ([int(N*.8)] if still else range(N)):
            t=i/30;at=a+t
            if n=='map': fr=mapframe(t)
            elif n=='road': fr=road(t)
            elif n=='bridge': fr=bridge(t)
            elif n=='bridge2':
                fr=bridge(6+t);put(fr,card('તંત્ર: રેલવેની અડચણ',bs=56,bc=NAVY),1120,905,ease(t/.3))
            elif n=='mla': fr=mla(t,at)
            else:
                im=FR[min(i,len(FR)-1)];z=1.02+.07*t/(b-a);w,h=W/z,H/z
                fr=im.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
                c=s[4];put(fr,c,70-(1-ease(t/.35))*1200,H-110-c.height)
                if not hook: put(fr,chip,40,40)
            chrome(fr,at,FR is not None)
            if still: return fr
            sink.write(fr.tobytes())
    CLV=load(R+'assets/brand/closing_voice_youtube.wav');CLV=match(CLV);CD=len(CLV)/SR+.5
    def endframe(t):
        fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        big=logo.resize((760,int(logo.height*760/logo.width)),Image.LANCZOS);put(fr,big,(W-760)/2,90,ease(t/.4));y=90+big.height+70
        d.text((960,y),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        bw=int(1000*(1+.03*np.sin(t*5)));d.rounded_rectangle((960-bw/2,y+60,960+bw/2,y+190),65,fill=RED)
        d.text((960,y+125),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,y+270),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm');return fr
    if 'stills' in sys.argv:
        s=Image.new('RGB',(1280,1800));L=[HL[0],B[0],B[1],B[3],B[6],B[14],B[15],B[16],B[17]]
        ims=[scene(x,None,x is HL[0],True) for x in L]+[endframe(2)]
        for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%2)*640,(i//2)*360))
        s.save('stills_long.jpg');return
    e=enc('A.mp4',W,H)
    for s in HL: scene(s,e.stdin,True)
    e.stdin.close();e.wait()
    e=enc('C.mp4',W,H)
    for s in B: scene(s,e.stdin)
    for i in range(int(CD*30)): e.stdin.write(endframe(i/30).tobytes())
    e.stdin.close();e.wait()
    na=sum(round(b*30)-round(a*30) for a,b,*_ in HL)/30
    A=np.zeros((int(na*SR),2),np.float32);add(A,VS[:int(9.4*SR)],0);add(A,see,9.5);add(A,ding(660,.7),0,1.2)
    for s in HL[1:]: add(A,whoosh(),s[0]-.15);add(A,ding(),s[0])
    A=bed(A)
    nc=(sum(round(b*30)-round(a*30) for a,b,*_ in B)+int(CD*30))/30
    C=np.zeros((int(nc*SR),2),np.float32);add(C,VL[:int(END*SR)],0);add(C,CLV,END+.15)
    for s in B[1:]: add(C,whoosh(),s[0]-.15)
    for tt in (4.4,9.7,31.1,49.6,58.1,63.2,68.7): add(C,ding(),tt)
    C=bed(C,len(A));wav(A,'A.wav');wav(C,'C.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
     '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
     '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Hathsani_Road_16x9.mp4'],check=True)
if __name__=='__main__':
    if 'stills' in sys.argv: run_long()
    else: short('YouTube');short('Instagram');run_long()
