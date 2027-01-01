from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';W,H=1080,1920
RED=(190,14,28);DK=(42,43,51);NAVY=(14,30,80)
def F(z,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',z,layout_engine=ImageFont.Layout.RAQM)
def t(d,x,y,s,z,c,a='mm',w=1010):
    while F(z).getlength(s)>w:z-=2
    d.text((x,y),s,font=F(z),fill=c,anchor=a)
src=Image.open('/mnt/user-data/uploads/0137932f-image.jpg').convert('RGB')
def make(out,kind):
    im=Image.new('RGB',(W,H),'white');h=660;top=340 if kind=='plate' else 420
    ph=ImageOps.fit(src,(W,h),Image.LANCZOS,centering=(.5,.35))
    m=Image.new('L',(W,h),255);d=ImageDraw.Draw(m)
    for y in range(60): d.line((0,y,W,y),fill=int(255*y/60)); d.line((0,h-1-y,W,h-1-y),fill=int(255*y/60))
    im.paste(ph,(0,top),m)
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((420,300),Image.LANCZOS)
    im.paste(l,((W-l.width)//2,40 if kind=='plate' else 110),l)
    d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
    lab='ડુંગરાના પાણી, તા. ફતેપુરા • દાહોદ';n=F(38).getlength(lab)
    d.rounded_rectangle((30,top+h-80,30+n+60,top+h-4),14,fill=RED);t(d,60+n/2,top+h-42,lab,38,'white')
    if kind=='plate':
        t(d,540,1085,'પત્નીને લેવા ગયા,',96,DK);t(d,540,1225,'પાછા ન ફર્યા!',120,RED)
        for i,s in enumerate(['રસ્તા પર ગંભીર ઘાયલ મળ્યા, સારવારમાં મોત','સસરા સામે હત્યાનો ગુનો, પોલીસે અટક કરી','આરોપ કોર્ટમાં સાબિત થવાનો બાકી']):
            y=1370+i*76;d.ellipse((50,y-11,72,y+11),fill=RED);t(d,100,y,s,46,DK,'lm',930)
        d.rounded_rectangle((70,1640,1010,1732),14,fill='white',outline=(200,200,200),width=3)
        d.rounded_rectangle((70,1640,260,1732),14,fill=RED);t(d,165,1686,'અહેવાલ',44,'white')
        t(d,635,1686,'ભારત સેતુ ન્યુઝ ડેસ્ક',42,DK,w=720)
        d.rectangle((0,1800,W,H),fill=RED);t(d,540,1860,'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',48,'white')
    else:
        t(d,540,1180,'ફતેપુરા',180,RED);t(d,540,1330,'પત્નીને લેવા ગયા,',100,DK);t(d,540,1465,'પાછા ન ફર્યા!',120,RED)
        d.rectangle((0,1800,W,H),fill=RED);t(d,540,1860,'ભારત સેતુ ન્યૂઝ',56,'white')
    im.save(out,quality=94)
make('4_WhatsApp_Plate_Fatepura_Jamai.jpg','plate')
make('2_YouTube_Short_Cover_Fatepura_Jamai.jpg','cover')
make('3_Instagram_Cover_Fatepura_Jamai.jpg','cover')
