from com import *
W,H=1920,1080
VO=load('long_clean.wav');HE=6.4
def card(big,small=None,bs=76,ss=40,bc=RED,fill=WH):
    w=F(bs).getlength(big)
    if small: w=max(w,F(ss,700).getlength(small))
    w=int(w)+100;h=int(bs*1.45)+(int(ss*1.6) if small else 0)+24
    im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),22,fill=fill+(248,))
    d.rounded_rectangle((0,0,20,h),10,fill=RED if fill==WH else YE)
    d.text((52,12+bs*.72),big,font=F(bs),fill=bc,anchor='lm')
    if small: d.text((52,12+bs*1.45+ss*.75),small,font=F(ss,700),fill=DK if fill==WH else WH,anchor='lm')
    return im
src=open(R+'website/map.js').read()
P=[(n,[list(zip(v[0::2],v[1::2])) for v in ([float(a) for a in re.findall(r'-?\d+\.?\d*',s)] for s in d.split('M')) if len(v)>5]) for n,d in re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"([^"]+)"',src)]
xs=[x for _,pp in P for p in pp for x,y in p];ys=[y for _,pp in P for p in pp for x,y in p]
def mapframe(t):
    fr=Image.new('RGB',(W,H),(12,22,52));sc=min(1150/(max(xs)-min(xs)),880/(max(ys)-min(ys)))
    T=lambda p:[((x-min(xs))*sc+80,(y-min(ys))*sc+90) for x,y in p];d=ImageDraw.Draw(fr)
    am=[p for n,pp in P if n=='અમરેલી' for p in pp];assert am
    for n,pp in P:
        for p in pp: d.polygon(T(p),fill=(48,66,112),outline=(150,170,215))
    a=ease((t-.2)/.4)
    for p in am: d.polygon(T(p),fill=tuple(int(c0+(c1-c0)*a) for c0,c1 in zip((48,66,112),(220,30,40))),outline=WH,width=3)
    q=T(max(am,key=len));cx=sum(x for x,y in q)/len(q);cy=sum(y for x,y in q)/len(q)
    r=30+(t*60)%60;d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=YE,width=5)
    put(fr,card('અમરેલી જિલ્લો',bs=66),1230,330,ease((t-.2)/.3))
    put(fr,card('સાવરકુંડલા તાલુકો',bs=66),1230,480,ease((t-.6)/.3))
    put(fr,card('ખોડિયાણા ગામ',bs=82,bc=WH,fill=RED),1230,630,ease((t-1.1)/.3))
    return fr
VFA='scale=1920:1103:flags=lanczos,crop=1920:1080,unsharp=5:5:0.6'
VFB='crop=960:540:0:420,scale=1920:1080:flags=lanczos,unsharp=5:5:0.7,eq=brightness=0.02'
def footage(seg):
    key,ss=seg;N=int((seg_dur+1)*30);return video(key,ss,seg_dur,VFA if key=='A' else VFB,W,H)
def lionmark(fr,key,ct,z,t):
    q=lion(key,ct)
    if not q: return
    x,y=q
    if key=='A': x,y,r=x*1920/864,y*1103/496-11,150
    else: x,y,r=x*2,(y-420)*2,max(70,(y-450)*.55)
    x=(x-W/2)*z+W/2;y=(y-H/2)*z+H/2;ring(fr,x,y,r*z,t)
def counter(t):
    fr=Image.new('RGB',(W,H),(12,22,52));d=ImageDraw.Draw(fr)
    d.text((960,170),'2025ની સિંહ વસ્તી ગણતરી',font=F(70),fill=YE,anchor='mm')
    n=int(339*ease(t/1.2));put(fr,box([('અમરેલી જિલ્લો',56,DK),(str(n),210,RED),('સિંહ',56,DK)],w=740),130,340)
    if t>4.4:
        u=t-4.4;n=int(98+27*ease(u/1.5));put(fr,box([('સાવરકુંડલા-લીલિયા પંથક',50,DK),(str(n),210,RED),('પહેલાં 98, હવે 125',48,NAVY)],w=740),1050,340,ease(u/.3))
    if t>8.6: put(fr,card('ગામડાંનું રક્ષણ કેટલું વધ્યું?',bs=72,bc=WH,fill=RED),(W-card('ગામડાંનું રક્ષણ કેટલું વધ્યું?',bs=72).width)//2,830,ease((t-8.6)/.3))
    return fr
def photo(path):
    im=Image.open(path).convert('RGBA');im=im.crop(im.getbbox());h=690;im=im.resize((int(im.width*h/im.height),h),Image.LANCZOS)
    if im.width>760: im=im.resize((760,int(h*760/im.width)),Image.LANCZOS)
    return im
MIN=photo(R+'assets/people/arjun_modhwadia_van_mantri.png');MLA=photo(R+'assets/people/mahesh_kaswala_mla_savarkundla_cutout.png')
def person(t,img,cards):
    fr=Image.new('RGB',(W,H),(246,244,240));d=ImageDraw.Draw(fr);d.rectangle((1220,0,W,H),fill=NAVY)
    put(fr,img,1570-img.width//2+int((1-ease(t/.4))*200),H-70-img.height)
    for at,c,y in cards:
        if t>=at: put(fr,c,60-(1-ease((t-at)/.35))*300,y,ease((t-at)/.35))
    return fr
def chrome(fr,t,logo,i,wm):
    d=ImageDraw.Draw(fr,'RGBA')
    d.rectangle((0,H-70,1250,H),fill=WH);d.rectangle((1250,H-70,W,H),fill=RED)
    d.text((625,H-35),'ભારત સેતુ ન્યૂઝ',font=F(38),fill=RED,anchor='mm');d.text((1585,H-35),'સાવરકુંડલા, અમરેલી',font=F(36),fill=WH,anchor='mm')
    if wm:
        x,y=[(90,250),(1200,420),(120,480),(800,130)][int(t//5)%4];d.text((x,y),'ભારત સેતુ ન્યૂઝ',font=F(34,700),fill=(255,255,255,100))
    put(fr,logo[min(i,len(logo)-1)],1422,8)
chip=card('ખોડિયાણા','તા. સાવરકુંડલા  •  જિ. અમરેલી',bs=54,ss=30)
cam=lambda txt:card(txt,bs=34,bc=DK)
# (start,end,kind,(clip,ss),(card,sub))
HL=[(0,3.1,'v',('A',5.0),card('રાતે 12 વાગ્યે કોણ નીકળ્યું?','ખોડિયાણા  •  તા. સાવરકુંડલા  •  જિ. અમરેલી',bs=88,ss=46)),
 (3.1,5.18,'v',('B',20.0),card('ન ચોકીદાર, ન પોલીસ!',bs=96,bc=WH,fill=RED)),
 (5.18,HE,'v',('A',26.3),card('જુઓ પૂરો અહેવાલ',bs=96,bc=WH,fill=RED))]
BODY=[(6.4,8.55,'map'),
 (8.55,13.4,'v',('B',17.5),card('બજારમાં પધાર્યા 2 ડાલામથ્થા!','રાત્રે 12 વાગ્યા પછી')),
 (13.4,19.4,'v',('A',3.2),card('ન માસ્ક, ન પાસ, ન રોકટોક!','જાણે બજાર બાપુજીની!')),
 (19.4,23.4,'v',('A',24.4),card('કેમેરા 1: ફૂલના હાર નીચેથી','CCTV  •  31-12-2026, રાત્રે 12:09',bs=66)),
 (23.4,26.0,'v',('B',25.5),card('કેમેરા 2: લાઇટ નીચે ટહેલે','CCTV  •  31-12-2026, રાત્રે 12:08',bs=66)),
 (26.0,28.75,'v',('B',29.0),card('શિકાર? કે નવા વર્ષની ખરીદી?',bs=80,bc=WH,fill=RED)),
 (28.75,33.3,'v',('B',14.5),card('સિંહના ટોળાં ન હોય?','સાહેબ, અમરેલી આવો!',bs=88,ss=56)),
 (33.3,37.75,'v',('A',25.0),card('લુવારામાં 7 સાવજ!','આગલા દિવસે  •  અમારી માહિતી મુજબ',bs=96)),
 (37.75,39.6,'v',('B',21.0),card('અસલી વાત હજી બાકી છે!',bs=96,bc=WH,fill=RED)),
 (39.6,52.35,'count'),
 (52.35,63.45,'min'),
 (63.45,71.15,'song'),
 (71.15,len(VO)/SR+.25,'mla')]
MC=[(0,card('વન મંત્રી અર્જુન મોઢવાડિયા',bs=60,bc=NAVY),150),(.4,card('જૂન 2026: ચતુરી (ખાંભા)','બાળકનું મૃત્યુ, નવી SOPની વાત',bs=54,ss=40),330),(8.8,card('છ મહિના થયા, SOPનું શું થયું?',bs=60,bc=WH,fill=RED),620)]
KC=[(0,card('ધારાસભ્ય મહેશ કસવાલા',bs=62,bc=NAVY),180),(1.4,card('ખેતરે જતા ખેડૂતની','ચોકી કોણ કરશે?',bs=62,ss=56),380),(6.3,card('વન વિભાગનું પેટ્રોલિંગ','કયા કેમેરામાં દેખાશે?',bs=62,ss=56,bc=WH,fill=RED),640)]
def scene(seg,sink,logo,base_i,hook):
    global seg_dur
    a,b,kind=seg[:3];seg_dur=b-a;N=round(b*30)-round(a*30)
    if kind=='v': (key,ss),c=seg[3],seg[4];FR=video(key,ss,b-a,VFA if key=='A' else VFB,W,H)
    if kind=='song': FR=video('B',16.0,b-a,VFB,W,H)
    for i in range(N):
        t=i/30
        if kind=='map': fr=mapframe(t)
        elif kind=='count': fr=counter(t)
        elif kind=='min': fr=person(t,MIN,MC)
        elif kind=='mla': fr=person(t,MLA,KC)
        elif kind=='song':
            fr=FR[min(i,len(FR)-1)].point(lambda v:int(v*.6));d=ImageDraw.Draw(fr)
            for k in range(7): d.text((180+k*250,330+60*np.sin(t*3+k*1.7)),'♪' if k%2 else '♫',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',90),fill=YE)
            s1=box([('શેરી સૂની, બજાર સૂમસામ,',74,DK)],w=1300);s2=box([('સાવજ ફરે... સાહેબ, જાગો છો કે આરામ?',66,RED)],w=1300)
            put(fr,s1,310,640,ease(t/.4));put(fr,s2,310,800,ease((t-3.4)/.4))
        else:
            z=1.02+.06*t/(b-a);f0=FR[min(i,len(FR)-1)]
            w,h=W/z,H/z;fr=f0.resize((W,H),Image.BILINEAR,box=((W-w)/2,(H-h)/2,(W+w)/2,(H+h)/2))
            lionmark(fr,key,ss+t,z,t)
            put(fr,c,70-(1-ease(t/.35))*900,H-105-c.height)
        if not hook and kind=='v': put(fr,chip,40,40)
        chrome(fr,a+t,logo,base_i+i,wm=kind=='v')
        sink.write(fr.tobytes())
    return N
CV=load(R+'assets/brand/closing_voice_youtube.wav')
CV*=rms(VO[np.abs(VO).max(1)>.02])/rms(CV[np.abs(CV).max(1)>.02]); CL_D=len(CV)/SR+.5
def endcard(sink,logo,base_i):
    lw=logo_frames((900,544),CL_D,off=0)
    for i in range(int(CL_D*30)):
        t=i/30;fr=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(fr)
        put(fr,lw[i],510,30,ease(t/.4))
        d.text((960,640),'તમારા વિસ્તારના સ્થાનિક સમાચાર માટે',font=F(56),fill=DK,anchor='mm')
        s=1+.03*np.sin(t*5);bw=1060*s;d.rounded_rectangle((960-bw/2,710,960+bw/2,840),65,fill=RED)
        d.text((960,775),'સબસ્ક્રાઇબ કરો: ભારત સેતુ ન્યૂઝ',font=F(58),fill=WH,anchor='mm')
        d.text((960,930),'જાહેરાત માટે સંપર્ક કરો: 9326358974',font=F(44),fill=NAVY,anchor='mm')
        sink.write(fr.tobytes())
LOGO=logo_frames((490,296),100)
if len(sys.argv)>1:
    got=[]
    class K:
        def write(s,b): got.append(b)
    ims=[]
    for seg in HL[:2]+[BODY[0],BODY[1],BODY[3],BODY[6],BODY[9],BODY[10],BODY[11],BODY[12]]:
        got.clear();scene(seg,K(),LOGO,0,seg in HL);ims.append(Image.frombytes('RGB',(W,H),got[int(len(got)*.85)]))
    got.clear();endcard(K(),LOGO,0);ims.append(Image.frombytes('RGB',(W,H),got[-1]))
    s=Image.new('RGB',(1920,2160))
    for i,m in enumerate(ims): s.paste(m.resize((640,360)),((i%3)*640,(i//3)*360))
    s.save('stills.jpg',quality=88);sys.exit()
e=enc('A.mp4',W,H);k=0
for s in HL: k+=scene(s,e.stdin,LOGO,k,True)
e.stdin.close();e.wait();na=k
e=enc('C.mp4',W,H);k=0
for s in BODY: k+=scene(s,e.stdin,LOGO,na+k,False)
endcard(e.stdin,LOGO,na+k);e.stdin.close();e.wait()
A=np.zeros((int(na/30*SR),2),np.float32);add(A,VO[:int(HE*SR)],0);add(A,ding(660,.7),0,1.2)
for s in HL[1:]: add(A,whoosh(),s[0]-.1);add(A,ding(),s[0]+.2)
A=bed(A)
C=np.zeros((int((k+int(CL_D*30))/30*SR),2),np.float32);add(C,VO[int(HE*SR):],0);add(C,CV,k/30+.15)
for s in BODY: add(C,whoosh(),max(0,s[0]-HE-.1))
for tt in (9,13.6,33.5,37.9,39.8,44.2,61.2,72.6,77.5): add(C,ding(),tt-HE)
C=bed(C,len(A));wav('A.wav',A);wav('C.wav',C)
subprocess.run(['ffmpeg','-v','error','-y','-i','A.mp4','-i','A.wav','-i',R+'assets/brand/BharatSetu_RedIntro_16x9.mp4','-i','C.mp4','-i','C.wav','-filter_complex',
 '[0:v]setsar=1[v0];[2:v]scale=1920:1080,fps=30,setsar=1,format=yuv420p[v1];[2:a]aresample=48000,aformat=channel_layouts=stereo[a1];[3:v]setsar=1[v2];[v0][1:a][v1][a1][v2][4:a]concat=n=3:v=1:a=1[v][a]',
 '-map','[v]','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart','1_YouTube_Long_Khodiyana_Sinh_16x9.mp4'],check=True)
