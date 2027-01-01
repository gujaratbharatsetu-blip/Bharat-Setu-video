
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
R='/home/claude/bharat-setu-video/';RED=(196,18,30);DK=(30,30,36);NAVY=(14,30,80);WH=(255,255,255)
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
im=Image.new('RGB',(1280,720),(251,250,247))
src=Image.open('/mnt/user-data/uploads/0137932f-image.jpg').convert('RGB')
ph=ImageOps.fit(src.crop((380,0,1260,960)),(660,720),Image.LANCZOS,centering=(.5,.5))
m=Image.new('L',ph.size,255);d=ImageDraw.Draw(m)
for x in range(70): d.line((x,0,x,720),fill=int(255*x/70))
im.paste(ph,(620,0),m);d=ImageDraw.Draw(im)
def T(x,y,t,s,c,w=640):
    while F(s).getlength(t)>w: s-=2
    d.text((x,y),t,font=F(s),fill=c,anchor='lm')
T(40,105,'ફતેપુરા',160,RED);T(46,220,'ડુંગરાના પાણી  •  જિ. દાહોદ',42,DK)
T(46,340,'પત્નીને લેવા ગયા,',68,DK);T(40,465,'પાછા ન',120,RED);T(40,590,'ફર્યા!',130,RED)
d.rectangle((0,660,640,720),fill=NAVY);d.text((30,690),'અહેવાલ: ભારત સેતુ ન્યુઝ ડેસ્ક',font=F(30),fill=WH,anchor='lm')
l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l=l.resize((240,int(l.height*240/l.width)),Image.LANCZOS)
sh=Image.new('RGBA',(270,l.height+30));b=Image.new('RGBA',sh.size);b.paste((0,0,0,160),(15,19),l.getchannel('A'));b=b.filter(ImageFilter.GaussianBlur(7));b.alpha_composite(l,(15,15))
im.paste(b,(1280-285,10),b)
im.save('1_YouTube_Long_Fatepura_Jamai_Thumbnail.jpg',quality=94)
