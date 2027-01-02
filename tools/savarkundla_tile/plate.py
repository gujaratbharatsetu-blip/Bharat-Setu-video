exec(open('build.py').read().split('# ---------- 16:9')[0])
W,H=1080,1350
im=Image.new('RGB',(W,H),(251,250,247));f=vid(36.0,.1)[0]
ph=ImageOps.fit(f.crop((0,330,704,1060)),(1080,800),Image.LANCZOS);m=Image.new('L',(1080,800),255);dm=ImageDraw.Draw(m)
for y in range(90): dm.line((0,y,1080,y),fill=int(255*y/90))
im.paste(ph,(0,470),m);d=ImageDraw.Draw(im)
d.text((44,110),'સાવરકુંડલા',font=F(128),fill=RED,anchor='lm');d.text((50,205),'તા. સાવરકુંડલા  •  જિ. અમરેલી',font=F(40),fill=DK,anchor='lm')
d.text((50,305),'ધંધો ટાઇલ્સનો,',font=F(70),fill=DK,anchor='lm');d.text((46,415),'ઘા માથાનો!',font=F(108),fill=RED,anchor='lm')
d.rectangle((0,1200,W,1265),fill=NAVY);d.text((540,1232),'અહેવાલ: અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર',font=F(34),fill=WH,anchor='mm')
d.rectangle((0,1265,W,H),fill=RED);d.text((540,1308),'પૂરો અહેવાલ: YouTube પર ભારત સેતુ ન્યૂઝ',font=F(38),fill=WH,anchor='mm')
put(im,lg(240),815,12);im.save('4_WhatsApp_Plate_Savarkundla.jpg',quality=94)
