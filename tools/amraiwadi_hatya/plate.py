import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/home/claude/bharat-setu-video/';B=open(R+'tools/jesar_theme/hl.py').read()
W,H=1080,1350
exec(B[B.index('RED='):B.index('def clip(n)')]); exec(B[B.index('logo=Image'):B.index('LG=lg')]); exec(B[B.index('def put'):B.index('ease=lambda')])
raw=subprocess.run(['ffmpeg','-v','error','-ss','5','-i','/mnt/user-data/uploads/82bae0d3-1000322982.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
f=Image.frombytes('RGB',(478,850),raw)
im=Image.new('RGB',(W,H),(251,250,247))
ph=ImageOps.fit(f.crop((0,200,478,554)),(1080,800),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2));m=Image.new('L',(1080,800),255);dm=ImageDraw.Draw(m)
for y in range(90): dm.line((0,y,1080,y),fill=int(255*y/90))
im.paste(ph,(0,470),m);d=ImageDraw.Draw(im)
d.text((44,110),'અમરાઈવાડી',font=F(122),fill=RED,anchor='lm');d.text((50,205),'અમદાવાદ શહેર',font=F(40),fill=DK,anchor='lm')
d.text((50,305),'તલવાર-છરીથી',font=F(70),fill=DK,anchor='lm');d.text((46,415),'જાહેરમાં હત્યા!',font=F(104),fill=RED,anchor='lm')
d.rectangle((0,1200,W,1265),fill=NAVY);d.text((540,1232),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(34),fill=WH,anchor='mm')
d.rectangle((0,1265,W,H),fill=RED);d.text((540,1308),'પૂરો અહેવાલ: YouTube પર ભારત સેતુ ન્યૂઝ',font=F(38),fill=WH,anchor='mm')
put(im,lg(240),815,12);im.save('4_WhatsApp_Plate_Amraiwadi_Hatya.jpg',quality=94)
