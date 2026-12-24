import numpy as np,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
P=Image.open("man_cut.png").crop((0,0,690,1240));P=P.crop(P.getchannel("A").point(lambda q:255 if q>60 else 0).getbbox())
a=np.array(P).astype(np.float32);a[...,:3]=np.clip(255*(a[...,:3]/255)**.72,0,255);al=a[...,3];al[al<70]=0;P=Image.fromarray(a.astype(np.uint8));P=ImageEnhance.Color(P).enhance(1.12)
if __name__=="__main__": P.save(R+"assets/people/jafrabad_pani_trench_man_cutout.png")
bg0=Image.open("src/p15.jpg").convert("RGB");PLC="જાફરાબાદ, અમરેલી";RN="રસીદ સુમરા"
def mk(W,H,name):
  v=H>W;b=bg0 if v else Image.open("src/p9.jpg").convert("RGB").crop((0,640,899,1146));r=max(W/b.width,H/b.height);b=b.resize((int(b.width*r)+1,int(b.height*r)+1),Image.LANCZOS)
  im=Image.blend(b.crop((0,0,W,H)).filter(ImageFilter.GaussianBlur(1.2)),Image.new("RGB",(W,H),"white"),.22)
  if not v:
    g=np.zeros((H,W),np.uint8);g[:]=(np.clip((1380-np.arange(W))/620,0,1)*225).astype("uint8");im.paste((255,255,255),mask=Image.fromarray(g))
  h=1000 if v else 960;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x=110 if v else 1235;y=420 if v else H-h+30
  g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(16)).point(lambda q:min(255,int(q*1.5))));im.paste(p,(x,y),p)
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1080));ImageDraw.Draw(fd).rectangle((0,1280,W,H),fill=255);im.paste((255,255,255),mask=fd)
  d=ImageDraw.Draw(im);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,230),Image.LANCZOS);lx,ly=W-320,(205 if v else 14)
  g=Image.new("L",(W,H));g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
  def fit(s,z,mw):
    while d.textlength(s,F(z))>mw: z-=2
    return F(z)
  t=lambda x,y,s,z,mw,c,an:d.text((x,y),s,font=fit(s,z,mw),fill=c,anchor=an,stroke_width=9,stroke_fill="white")
  def tag(x,y,h,fs): f=F(fs,0);w=d.textlength(PLC,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),PLC,font=f,fill="white",anchor="mm")
  def rp(x,y,h=100):
    f=F(46);w=d.textlength(RN,f)+50;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),RN,font=f,fill=DK,anchor="mm")
  if v: tag(50,230,82,44);t(W/2,1365,"15 દિવસે પાણી!",190,W-80,RED,"mm");t(W/2,1535,"હવે નળમાં પાણી કે હવા?",100,W-90,GR,"mm");rp((W-200-d.textlength(RN,F(46)))/2,1645)
  else: tag(60,56,88,50);t(56,320,"15 દિવસે",255,1150,RED,"lm");t(56,575,"પાણી!",285,1150,RED,"lm");t(60,785,"હવે નળમાં પાણી કે હવા?",100,1130,GR,"lm");rp(60,900)
  im.save(name,quality=93)
if __name__=="__main__":
  mk(1920,1080,"BharatSetu_Jafrabad_Pani_thumbnail_16x9.jpg");mk(1080,1920,"BharatSetu_Jafrabad_Pani_cover_9x16.jpg")
