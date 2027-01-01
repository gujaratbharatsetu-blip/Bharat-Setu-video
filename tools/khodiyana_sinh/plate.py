from com import *
RED2,DK2=(190,14,28),(42,43,51);W,H=1080,1920
cut=Image.open(R+'assets/people/mahesh_kaswala_mla_savarkundla_cutout.png').convert('RGBA')
def t(d,x,y,s,z,c,a='mm',w=1010):
    while F(z).getlength(s)>w:z-=2
    d.text((x,y),s,font=F(z),fill=c,anchor=a)
def make(out,kind):
    im=Image.new('RGB',(W,H),'white');h=660
    ph=video('A',28.0,.1,'null',864,496)[0].crop((0,40,746,496)).resize((1080,660),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,80,2))
    m=Image.new('L',(W,h),255);d=ImageDraw.Draw(m)
    for y in range(70): d.line((0,y,W,y),fill=int(255*y/70)); d.line((0,h-1-y,W,h-1-y),fill=int(255*y/70))
    top=340 if kind=='plate' else 420
    im.paste(ph,(0,top),m)
    c=cut.resize((int(cut.width*470/cut.height),470),Image.LANCZOS);put(im,c,W-c.width+20,top+h-c.height-40)
    l=Image.open(R+'assets/brand/newyear_2027/Final_Logo_Welcome2027.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((420,300),Image.LANCZOS)
    put(im,l,(W-l.width)//2,40 if kind=='plate' else 110)
    d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED2)
    lab='ખોડિયાણા, તા. સાવરકુંડલા • અમરેલી';n=F(40).getlength(lab)
    d.rounded_rectangle((40,top+10,40+n+70,top+92),14,fill=RED2);t(d,75+n/2,top+51,lab,40,'white')
    if kind=='plate':
        t(d,540,1085,'રાતે બજારમાં કોણ નીકળ્યું?',96,DK2)
        t(d,540,1240,'ખોડિયાણામાં 2 ડાલામથ્થા!',84,RED2)
        for i,s in enumerate(['ગામની બજારમાં સાવજની લટાર','આખી ઘટના CCTV કેમેરામાં કેદ','ગામડાંનું રક્ષણ કોણ કરશે?']):
            y=1370+i*76;d.ellipse((50,y-11,72,y+11),fill=RED2);t(d,100,y,s,46,DK2,'lm',930)
        d.rounded_rectangle((70,1640,1010,1732),14,fill='white',outline=(200,200,200),width=3)
        d.rounded_rectangle((70,1640,260,1732),14,fill=RED2);t(d,165,1686,'અહેવાલ',44,'white')
        t(d,635,1686,'ભારત સેતુ ન્યુઝ ડેસ્ક',42,DK2,w=720)
        d.rectangle((0,1800,W,H),fill=RED2);t(d,540,1860,'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',48,'white')
    else:
        t(d,540,1170,'ખોડિયાણા',170,RED2);t(d,540,1310,'બજારમાં 2 સાવજ!',104,DK2);t(d,540,1440,'ચોકી કોણ કરશે?',96,RED2)
        d.rectangle((0,1800,W,H),fill=RED2);t(d,540,1860,'ભારત સેતુ ન્યૂઝ',56,'white')
    im.save(out,quality=94)
make('4_WhatsApp_Plate_Khodiyana_Sinh.jpg','plate')
make('2_YouTube_Short_Khodiyana_Sinh_Cover.jpg','cover')
make('3_Instagram_Khodiyana_Sinh_Cover.jpg','cover')
