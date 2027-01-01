from PIL import Image,ImageDraw,ImageFont,ImageOps
R='/tmp/kutch/repo/';U='/mnt/user-data/uploads/';W,H=1080,1920;RED,DK=(190,14,28),(42,43,51)
F=lambda s:ImageFont.truetype(R+'tools/fonts/NotoGuj900.ttf',s)
im=Image.new('RGB',(W,H),'white')
ph=ImageOps.fit(Image.open(U+'f2ee9afd-image.jpg').convert('RGB'),(W,660),Image.LANCZOS,centering=(.5,.4))
m=Image.new('L',(W,660),255);d=ImageDraw.Draw(m)
for y in range(70): d.line((0,y,W,y),fill=int(255*y/70)); d.line((0,659-y,W,659-y),fill=int(255*y/70))
im.paste(ph,(0,340),m)
l=Image.open(R+'assets/brand/newyear_2027/Final_Logo_Welcome2027.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((420,300),Image.LANCZOS);im.paste(l,((W-l.width)//2,40),l)
d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
def t(x,y,s,z,c,a='mm',w=1010):
    while F(z).getlength(s)>w:z-=2
    d.text((x,y),s,font=F(z),fill=c,anchor=a)
lab='વાગડ, તા. ભચાઉ • કચ્છ';n=F(40).getlength(lab)
d.rounded_rectangle((40,350,40+n+70,432),14,fill=RED);t(75+n/2,391,lab,40,'white')
t(540,1085,'દુષ્કાળ જાહેર, પણ ઘાસ ક્યાં?',92,DK)
t(540,1240,'કોંગ્રેસ: “એક ટકો કામ નથી”',84,RED)
for i,s in enumerate(['પ્રાંત કચેરીએ મુખ્યમંત્રીના નામે આવેદનપત્ર','ઘાસડેપો, રોજગાર અને પીવાના પાણીની માગણી','સરકારી આંકડો: પશુ દીઠ સવા 2 કિલો ઘાસ પણ નહીં']):
    y=1370+i*76;d.ellipse((50,y-11,72,y+11),fill=RED);t(100,y,s,46,DK,'lm',930)
d.rounded_rectangle((70,1640,1010,1732),14,fill='white',outline=(200,200,200),width=3)
d.rounded_rectangle((70,1640,260,1732),14,fill=RED);t(165,1686,'અહેવાલ',44,'white')
t(635,1686,'એન. વિશ્વકર્મા, ભચાઉ પત્રકાર, કચ્છ',42,DK,w=720)
d.rectangle((0,1800,W,H),fill=RED);t(540,1860,'પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ',48,'white')
im.save('4_WhatsApp_Plate_Vagad_Dushkal.jpg',quality=94)
