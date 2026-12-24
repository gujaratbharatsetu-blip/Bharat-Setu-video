import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
P=Image.open("cm_cut.png");P=P.crop(P.getchannel("A").getbbox());P=ImageEnhance.Contrast(ImageEnhance.Color(P).enhance(1.1)).enhance(1.05)
bg0=Image.open("bg.png").convert("RGB")
def mk(W,H,name):
  v=H>W;r=max(W/bg0.width,H/bg0.height)*1.0;b=bg0.resize((int(bg0.width*r)+1,int(bg0.height*r)+1),Image.LANCZOS);x=int((b.width-W)*.42)
  im=Image.blend(b.crop((x,(b.height-H)//2,x+W,(b.height-H)//2+H)).filter(ImageFilter.GaussianBlur(1.5)),Image.new("RGB",(W,H),"white"),.34);d=ImageDraw.Draw(im)
  h=930 if v else 822;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x=W-p.width+4 if v else W-p.width+20;y=520 if v else H-h
  g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));sh=g.filter(ImageFilter.GaussianBlur(20));im.paste((80,80,88),mask=sh.point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,230)),(0,1150));ImageDraw.Draw(fd).rectangle((0,1380,W,H),fill=255);im.paste((255,255,255),mask=fd)
  
  if not v:
    g=np.zeros((H,W),np.uint8);g[:]=(np.clip((1250-np.arange(W))/700,0,1)*215).astype("uint8");m=np.array(im);m2=Image.fromarray(g);o=im.copy();o.paste((255,255,255),mask=m2)
    o.paste(p,(x,y),p);im=o
  d=ImageDraw.Draw(im);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,230),Image.LANCZOS);lx,ly=W-320,(205 if v else 14)
  g=Image.new("L",(W,H));g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
  t=lambda x,y,s,f,c,an,w=9:d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
  def fit(s,z,mw):
    while d.textlength(s,F(z))>mw: z-=2
    return F(z)
  def tag(x,y,h,fs):
    s="પંચવટી સોસાયટી, જેતપુર";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
  def rp(x,y,h=100):
    f=F(46);n="નયનભાઈ રાવરાણી";w=d.textlength(n,f)+50;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm")
  def ff(x,y): return
  def ff_(x,y): f=F(28,0);s="ફાઇલ ફોટો";w=d.textlength(s,f)+28;d.rounded_rectangle((x-w,y-44,x,y),8,fill=(30,30,36));d.text((x-w/2,y-20),s,font=f,fill="white",anchor="mm")
  if v:
    tag(50,230,82,44);t(W/2,1430,"નદી કોણે બનાવી?",fit("નદી કોણે બનાવી?",180,W-90),RED,"mm");s="4 દિવસથી રસ્તા પર પાણી, રહીશોમાં રોષ";t(W/2,1575,s,fit(s,82,W-110),GR,"mm");w=200+d.textlength("નયનભાઈ રાવરાણી",F(46));rp((W-w)/2,1655);ff(W-30,1310)
  else:
    tag(60,56,88,50);t(56,320,"આ નદી",fit("આ નદી",225,930),RED,"lm");t(56,560,"કોણે બનાવી?",fit("કોણે બનાવી?",250,930),RED,"lm");s="4 દિવસથી રસ્તા પર પાણી, રહીશોમાં રોષ";t(60,765,s,fit(s,82,900),GR,"lm");rp(60,890);ff(W-24,H-24)
  im.save(name,quality=93)
mk(1920,1080,"BharatSetu_Jetpur_Panchvati_thumbnail_16x9.jpg");mk(1080,1920,"BharatSetu_Jetpur_Panchvati_cover_9x16.jpg")
a=Image.open("BharatSetu_Jetpur_Panchvati_thumbnail_16x9.jpg").resize((1244,700));b=Image.open("BharatSetu_Jetpur_Panchvati_cover_9x16.jpg").resize((394,700));o=Image.new("RGB",(1650,700));o.paste(a,(0,0));o.paste(b,(1256,0));o.save("tt.jpg",quality=92)
