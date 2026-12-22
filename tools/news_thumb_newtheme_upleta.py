from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import numpy as np,cv2
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",s,layout_engine=ImageFont.Layout.RAQM)
c=np.array(Image.open("cut44.4.png"));a=c[...,3];n,l,s,_=cv2.connectedComponentsWithStats((a>40).astype(np.uint8));k=1+np.argmax(s[1:,4]);c[...,3]=np.where(l==k,a,0)
P=Image.fromarray(c);P=P.crop(P.getbbox());P=ImageEnhance.Brightness(P).enhance(1.12)
bg0=Image.open("p52.0.png").convert("L").convert("RGB")
def mk(W,H,name):
  v=H>W;im=Image.blend(bg0.resize((int(H*16/9),H)).crop(((int(H*16/9)-W)//2,0,(int(H*16/9)-W)//2+W,H)).filter(ImageFilter.GaussianBlur(7)),Image.new("RGB",(W,H),"white"),.87)
  h=1000 if v else 850;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS)
  x=(W-p.width)//2 if v else W-p.width-10;y=H-h-(0 if not v else 160)
  if v:
    y=430
  m=p.getchannel("A");o=Image.new("RGBA",(W,H));g=Image.new("L",(W,H));g.paste(m,(x,y));g=g.filter(ImageFilter.GaussianBlur(14));im.paste((120,120,125),mask=g.point(lambda q:int(q*.55)))
  im.paste(p,(x,y),p);d=ImageDraw.Draw(im)
  L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,230),Image.LANCZOS);im.paste(L,(W-320,215 if v else 16),L)
  def t(x,y,s,f,c,an): d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=7,stroke_fill="white")
  def rp(x,y):
    d.rounded_rectangle((x,y,x+520,y+100),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+100),14,fill=RED)
    d.text((x+75,y+53),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+335,y+52),"નયન રાવરાણી",font=F(48),fill=(45,45,52),anchor="mm")
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,230)),(0,1200));ImageDraw.Draw(fd).rectangle((0,1430,W,H),fill=255);im.paste((255,255,255),mask=fd)
    d.rounded_rectangle((50,235,390,315),12,fill=RED);d.text((220,277),"ઉપલેટા, રાજકોટ",font=F(44,0),fill="white",anchor="mm")
    t(W/2,1420,"પ્રમુખ ગરમ!",F(178),RED,"mm");t(W/2,1570,"સવાલ ફાયર વાહનોનો",F(84),GR,"mm");rp(W/2-260,1650)
  else:
    d.rounded_rectangle((60,60,470,146),12,fill=RED);d.text((265,106),"ઉપલેટા, રાજકોટ",font=F(50,0),fill="white",anchor="mm")
    rp(60,900);t(60,310,"પ્રમુખ",F(230),RED,"lm");t(60,540,"ગરમ!",F(230),RED,"lm")
    t(60,735,"સવાલ ફાયર વાહનોનો",F(82),GR,"lm")
    d.text((60,840),"મીડિયા સાથે બોલાચાલી",font=F(66,0),fill=RED,anchor="lm")
  im.save(name,quality=92)
mk(1920,1080,"BharatSetu_Upleta_thumbnail_16x9_v2.jpg");mk(1080,1920,"BharatSetu_Upleta_cover_9x16_v2.jpg")
a=Image.open("BharatSetu_Upleta_thumbnail_16x9_v2.jpg").resize((1067,600));b=Image.open("BharatSetu_Upleta_cover_9x16_v2.jpg").resize((338,600));o=Image.new("RGB",(1420,600));o.paste(a,(0,0));o.paste(b,(1080,0));o.save("tt.jpg")
