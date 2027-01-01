from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
import subprocess,io
R='/home/claude/bharat-setu-video/';W,H=1080,1920;RED,DK=(190,14,28),(42,43,51)
F=lambda s:ImageFont.truetype(R+'tools/fonts/NotoGuj900.ttf',s)
raw=subprocess.run(['ffmpeg','-v','error','-ss','27.5','-i','/mnt/user-data/uploads/670fb4d2-1000319699.mp4','-frames:v','1','-vf','scale=1080:1920','-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
f=Image.open(io.BytesIO(raw)).convert('RGB')
for b in [(878,1385,1062,1520),(880,820,1080,1000)]:
    r=f.crop(b);f.paste(r.resize((8,6)).resize(r.size).filter(ImageFilter.GaussianBlur(6)),b)
im=Image.new('RGB',(W,H),'white')
ph=ImageOps.fit(f.crop((0,560,1080,1540)),(1080,660),centering=(.5,.3))
m=Image.new('L',(W,660),255);d=ImageDraw.Draw(m)
for y in range(70): d.line((0,y,W,y),fill=int(255*y/70)); d.line((0,659-y,W,659-y),fill=int(255*y/70))
im.paste(ph,(0,340),m)
l=Image.open(R+'assets/brand/newyear_2027/Final_Logo_Welcome2027.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((420,300),Image.LANCZOS);im.paste(l,((W-l.width)//2,40),l)
d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
def t(x,y,s,z,c,a='mm',w=1010):
    while F(z).getlength(s)>w:z-=2
    d.text((x,y),s,font=F(z),fill=c,anchor=a)
lab='વિસાવદર • જૂનાગઢ';n=F(40).getlength(lab)
d.rounded_rectangle((40,350,40+n+70,432),14,fill=RED);t(75+n/2,391,lab,40,'white')
t(540,1085,'દુકાન ખુલ્લી રાખો!',96,DK)
t(540,1240,'તો લાઇટ કોણ બંધ કરાવે છે?',84,RED)
for i,s in enumerate(['કાયદો કહે છે દુકાન 24 કલાક ખુલ્લી રાખી શકાય','ગોપાલ ઇટાલિયાનો પોલીસ પર આક્ષેપ','ગૃહ વિભાગ પાસે જવાબ ક્યાં છે?']):
    y=1370+i*76;d.ellipse((50,y-11,72,y+11),fill=RED);t(100,y,s,46,DK,'lm',930)
d.rounded_rectangle((70,1640,1010,1732),14,fill='white',outline=(200,200,200),width=3)
d.rounded_rectangle((70,1640,260,1732),14,fill=RED);t(165,1686,'સ્રોત',44,'white')
t(635,1686,'ધારાસભ્ય ગોપાલ ઇટાલિયાનો વિડિયો',42,DK,w=720)
d.rectangle((0,1800,W,H),fill=RED);t(540,1860,'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',48,'white')
im.save('4_WhatsApp_Plate_Gujarat_Light_Bandh.jpg',quality=94)
