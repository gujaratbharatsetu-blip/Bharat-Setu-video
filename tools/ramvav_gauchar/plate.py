from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R='/tmp/bsr/';W,H=1080,1920;RED,DK,GR=(190,14,28),(42,43,51),(72,73,82)
F=lambda s,w=900:ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
im=Image.new('RGB',(W,H),'white')
b=ImageOps.fit(Image.open('ban.png').convert('RGB'),(1080,660),Image.LANCZOS,centering=(.5,.4))
b=Image.blend(b,Image.new('RGB',b.size,(235,235,235)),.35);im.paste(b,(0,350))
p=Image.open('person.png').convert('RGBA');p=p.crop(p.getbbox());p=p.resize((int(p.width*640/p.height),640),Image.LANCZOS)
x,y=W-p.width-40,370
halo=p.getchannel('A').filter(ImageFilter.MaxFilter(13));im.paste('white',(x,y),halo);im.paste(p,(x,y),p)
fade=Image.new('L',(W,110));d=ImageDraw.Draw(fade)
for i in range(110): d.line((0,i,W,i),fill=int(255*i/109))
im.paste('white',(0,905),fade)
d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((int(l.width*290/l.height),290),Image.LANCZOS);im.paste(l,((W-l.width)//2,38),l)
f=F(40);w=f.getlength('રામવાવ • રાપર • કચ્છ');d.rounded_rectangle((40,370,40+w+56,452),14,fill=RED);d.text((68,411),'રામવાવ • રાપર • કચ્છ',font=f,fill='white',anchor='lm')
d.text((48,560),'ગૌચર',font=F(104),fill=RED,anchor='lm',stroke_width=11,stroke_fill='white')
d.text((48,680),'બચાવો',font=F(92),fill=DK,anchor='lm',stroke_width=11,stroke_fill='white')
def fit(t,s,mw):
    while F(s).getlength(t)>mw:s-=2
    return F(s)
d.text((540,1075),'ગાયનું ઘાસ',font=fit('ગાયનું ઘાસ',130,1000),fill=DK,anchor='mm')
d.text((540,1235),'ગયું ક્યાં?',font=fit('ગયું ક્યાં?',160,1000),fill=RED,anchor='mm')
for i,t in enumerate(['અરજદાર: શિવુભા દેશળજી જાડેજા','ભચાઉ પ્રાંત કચેરી ખાતે અનશન','ગૌચર પરનું દબાણ હટાવવા ચોથી વાર આંદોલન','2024માં પણ પોલીસ ફરિયાદ નોંધાઈ હતી']):
    yy=1367+i*78;d.ellipse((58,yy-12,82,yy+12),fill=RED);d.text((104,yy),t,font=fit(t,48,930),fill=GR,anchor='lm')
n='એન. વિશ્વકર્મા, પત્રકાર, ભચાઉ';f1,f2=F(42),fit(n,42,700);a=f1.getlength('અહેવાલ')+60;wn=f2.getlength(n)+60;x0=(W-a-wn)/2
d.rounded_rectangle((x0,1668,x0+a+wn,1764),14,fill='white',outline=(200,200,208),width=3);d.rounded_rectangle((x0,1668,x0+a,1764),14,fill=RED)
d.text((x0+a/2,1716),'અહેવાલ',font=f1,fill='white',anchor='mm');d.text((x0+a+30,1716),n,font=f2,fill=DK,anchor='lm')
d.rectangle((0,1800,W,H),fill=RED);d.text((540,1860),'ફોલો કરો: ભારત સેતુ ન્યૂઝ',font=F(48),fill='white',anchor='mm')
im.save('4_WhatsApp_Plate_Ramvav_Gauchar.jpg',quality=94)
