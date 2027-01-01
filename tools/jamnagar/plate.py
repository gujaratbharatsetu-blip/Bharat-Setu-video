from PIL import Image,ImageDraw,ImageFont
R='/home/claude/bharat-setu-video/';F=lambda s,b=1:ImageFont.truetype(R+'tools/fonts/'+('NotoGuj900.ttf' if b else 'Hind700.ttf'),s)
RED,DK,BG=(196,18,30),(30,30,36),(251,250,247);W,H=1080,1920
im=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');L=L.crop(L.getbbox());L.thumbnail((360,265));im.paste(L,((W-L.width)//2,50),L)
s=Image.open('p34.png').convert('RGB');k=1000/s.width*1.25;s2=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS)
ph=s2.crop(((s2.width-1000)//2,0,(s2.width-1000)//2+1000,640));m=Image.new('L',ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,639),26,fill=255);im.paste(ph,(40,390),m)
def fit(t,z,w,b=1):
    while d.textlength(t,F(z,b))>w: z-=2
    return F(z,b)
f=F(38);t='જામનગર, તા. જામનગર, જિ. જામનગર';d.rounded_rectangle((60,352,60+d.textlength(t,f)+52,418),12,fill=RED);d.text((86,385),t,font=f,fill='white',anchor='lm')
f=F(34);t='પોલીસ મુજબ આરોપી';w=d.textlength(t,f)+40;d.rounded_rectangle((1025-w,962,1025,1016),12,fill=(14,30,80));d.text((1025-w/2,989),t,font=f,fill='white',anchor='mm')
d.text((540,1105),'નકલી IPS ઝડપાયો!',font=fit('નકલી IPS ઝડપાયો!',130,990),fill=DK,anchor='mm')
d.text((540,1250),'કમરે એરગન, રોફ સાહેબનો',font=fit('કમરે એરગન, રોફ સાહેબનો',100,990),fill=RED,anchor='mm')
for i,t in enumerate(['2023 બેચના IPS હોવાની ઓળખ આપતો','એક જ નામના બે આધારકાર્ડ, 3 મોબાઈલ','31 ડિસેમ્બરની રાત્રે SOGએ ઝડપ્યો']):
    y=1385+i*82;d.ellipse((62,y-11,84,y+11),fill=RED);d.text((108,y),t,font=fit(t,52,930),fill=(70,70,80),anchor='lm')
f=F(40);n='અસ્લમ ગાહા, અમરેલી સહયોગી પત્રકાર';a=int(d.textlength('અહેવાલ',f))+46;w=a+int(d.textlength(n,f))+60;x=(W-w)//2;y=1665
d.rounded_rectangle((x,y,x+w,y+94),14,fill='white',outline=(205,206,212),width=3);d.rounded_rectangle((x,y,x+a,y+94),14,fill=RED);d.text((x+a/2,y+48),'અહેવાલ',font=f,fill='white',anchor='mm');d.text((x+a+(w-a)/2,y+48),n,font=f,fill=(14,30,80),anchor='mm')
d.rectangle((0,1800,W,H),fill=RED);t='પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ';d.text((540,1860),t,font=fit(t,50,1000),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Jamnagar.jpg',quality=94)
