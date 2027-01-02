exec(open('long.py').read().split('# timeline')[0])
ph=next(frames(214,3.0,0.1));W,H=1080,1350
im=Image.new('RGB',(W,H),(250,249,246));d=ImageDraw.Draw(im)
ph=ImageOps.fit(ph,(1080,590),centering=(.4,.6));im.paste(ph,(0,500))
p=hs.resize((int(hs.width*640/hs.height),640),Image.LANCZOS);put(im,p,W-p.width+30,1090-640)
def txt(s,size,y,fill,mw=1000,x=40):
    while F(size).getlength(s)>mw: size-=2
    d.text((x,y),s,font=F(size),fill=fill,anchor='lm')
txt('લખણપુર',140,120,RED,660)
txt('તા. સુખસર, જિ. દાહોદ',48,228,DK,660)
txt('ખુરશી ગઈ ને',96,320,DK)
txt('પથ્થર છૂટ્યા!',112,425,RED)
put(im,lg(300),W-340,15)
d.rectangle((0,1090,W,1230),fill=RED)
d.text((540,1160),'ગૃહમંત્રીજી, જવાબ આપો!',font=F(68),fill=WH,anchor='mm')
d.rectangle((0,1230,W,H),fill=NAVY)
d.text((540,1265),'રિપોર્ટ: કિશોર ડબગર, દાહોદ',font=F(36),fill=WH,anchor='mm')
d.text((540,1318),'સમાચાર અને જાહેરાત: 9326358974',font=F(34,700),fill=YE,anchor='mm')
im.save('4_WhatsApp_Plate_Lakhanpur.jpg',quality=94)
