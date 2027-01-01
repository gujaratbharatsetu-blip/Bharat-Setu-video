from com import *
W,H=1080,1920
VO=load('short_clean.wav');QE=len(VO)/SR+.05
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'સાવરકુંડલા, અમરેલી',font=F(46),fill=WH,anchor='mm')
def bgof(src): return ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.42))
def base(key,src,ct,z):
    sw,sh=src.size;bh=920
    ch=(496 if key=='A' else 720)/z;cw=ch*W/bh
    q=lion(key,ct);cx,cy=q if q else ((260,250) if key=='A' else (660,660))
    x=min(max(cx-cw/2,0),sw-cw);y=0+(sh-ch)/2 if key=='A' else min(max(cy-ch*.55,240),1070-ch)
    fr=bgof(src);fr.paste(src.resize((W,bh),Image.LANCZOS,box=(x,y,x+cw,y+ch)).filter(ImageFilter.UnsharpMask(2,80,2)),(0,640))
    if q:
        px,py=(q[0]-x)*W/cw,(q[1]-y)*bh/ch+640-(20 if key=='A' else 45)
        if 0<px<W: ring(fr,px,py,150,ct)
    return fr
BIG=box([('ખોડિયાણા',84,RED),('તા. સાવરકુંડલા',40,DK),('જિ. અમરેલી',40,DK)],w=500)
SM=box([('ખોડિયાણા',64,RED),('સાવરકુંડલા • અમરેલી',34,DK)],w=500)
CAP=[box([('રાતે 12 વાગ્યે કોણ?',84,RED)],w=960),box([('ન ચોકીદાર, ન પોલીસ!',80,WH)],w=960,fill=RED,bar=False),box([('જુઓ પૂરો અહેવાલ',84,RED)],w=960),box([('છેલ્લે સાવજ ક્યારે દેખાયો?',70,WH)],w=980,fill=RED,bar=False)]
segs=[(0,3.35,'A',4.6),(3.35,5.38,'B',20.0),(5.38,6.86,'A',26.3),(6.86,QE,'B',29.0)]
FR=[video(k,ss,b-a+.3,'null',*((864,496) if k=='A' else (960,1080))) for a,b,k,ss in segs]
TN=Image.open('1_YouTube_Long_Thumbnail_Khodiyana.jpg').resize((800,450),Image.LANCZOS).convert('RGBA')
LOGO=logo_frames((510,308),16)
for VAR in ('YouTube','Instagram'):
    YT=VAR=='YouTube';cta=load(R+f'assets/brand/cta_{VAR.lower()}.wav');cta*=rms(VO)/rms(cta);TOT=QE+len(cta)/SR+.15
    M=np.zeros((int(TOT*SR),2),np.float32);add(M,VO,0);add(M,cta,QE);M=bed(M,8*SR,.028)
    for a,*_ in segs[1:]: add(M,whoosh(),a-.1);add(M,ding(),a+.2)
    add(M,whoosh(),QE-.1);add(M,ding(),QE+.2);add(M,ding(660,.7),0,1.3);wav('mix.wav',M)
    out=('2_YouTube_Short' if YT else '3_Instagram')+'_Khodiyana_Sinh_9x16.mp4'
    e=enc(out,W,H,'mix.wav')
    for i in range(int(TOT*30)):
        t=i/30
        if t<QE:
            k=max(j for j,s in enumerate(segs) if t>=s[0]);a,b,key,ss=segs[k];f=FR[k][min(int((t-a)*30),len(FR[k])-1)]
            fr=base(key,f,ss+t-a,1.0+.08*(t-a)/(b-a))
            put(fr,BIG if t<2 else SM,30,205)
            c=CAP[k];put(fr,c,(W-c.width)/2-((1-ease((t-a)/.3))*900 if k else 0),1285-c.height)
            if k: ImageDraw.Draw(fr,'RGBA').text([(0,0),(60,1360),(640,1440),(330,560)][k],'ભારત સેતુ ન્યૂઝ',font=F(36,700),fill=(255,255,255,110))
        else:
            u=t-QE;fr=bgof(FR[0][30]);put(fr,SM,30,205)
            q=CAP[2];put(fr,q,(W-q.width)/2,560)
            put(fr,TN,140,735+(1-ease(u/.35))*120,ease(u/.35))
            d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));cx,cy=690,900
            d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=RED,outline=WH,width=6);d.polygon([(cx-18,cy-30),(cx-18,cy+30),(cx+32,cy)],fill=WH)
            p=box([('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',62,WH)],w=880,fill=RED,bar=False);put(fr,p,100,1212,ease((u-.2)/.3))
            if YT and u>.5:
                o=13*np.sin(u*9);pts=[(x,y+o*.6) for x,y in [(960,1330),(1040,1390),(1030,1500),(910,1575),(720,1610)]]
                tip=[(600,1625+o*.6),(735,1560+o*.6),(742,1670+o*.6)]
                d.line(pts,fill=WH,width=52,joint='curve');d.polygon(tip,fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
            if not YT: put(fr,box([('પૂરો અહેવાલ YouTube પર',52,DK)],w=880),100,1390,ease((u-.6)/.3))
        put(fr,LOGO[min(i,len(LOGO)-1)],560,195);bottom(fr)
        e.stdin.write(fr.tobytes())
    e.stdin.close();e.wait();print(out,TOT)
