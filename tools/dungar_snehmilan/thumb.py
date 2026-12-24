import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
P=Image.open("man_cut.png");P=ImageEnhance.Contrast(ImageEnhance.Color(P).enhance(1.1)).enhance(1.05)
G0=Image.open("grp.jpg").convert("RGB").crop((0,40,1260,1040))
DESK="ભારત સેતુ ન્યૂઝ ડેસ્ક"
def logo(im,W,lx,ly,sz=(300,230)):
  L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail(sz,Image.LANCZOS);g=Image.new("L",im.size);g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
def strip(d,x,y,h=100):
  f=F(46);w=d.textlength(DESK,f)+50;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),DESK,font=f,fill=DK,anchor="mm");return 150+w
def mk(W,H,name):
  v=H>W;im=Image.new("RGB",(W,H),"white");r=max(W/G0.width,(1000 if v else H)/G0.height);b=G0.resize((int(G0.width*r)+1,int(G0.height*r)+1),Image.LANCZOS)
  x0=(b.width-W)//2;y0=0 if v else int((b.height-H)*.75);b=b.crop((x0,y0,x0+W,y0+min(H,b.height-y0)));b=Image.blend(b.filter(ImageFilter.GaussianBlur(2)),Image.new("RGB",b.size,"white"),.30);im.paste(b,(0,190 if v else 0))
  if not v:
    g=(np.clip((1400-np.arange(W))/800,0,1)*235).astype("uint8");im.paste((255,255,255),mask=Image.fromarray(np.repeat(g[None],H,0)))
  h=1000 if v else 930;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x=(W-p.width)//2-20 if v else W-p.width-10;y=400 if v else H-h
  g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((60,60,70),mask=g.filter(ImageFilter.GaussianBlur(22)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,220)),(0,1060));ImageDraw.Draw(fd).rectangle((0,1280,W,H),fill=255);im.paste((255,255,255),mask=fd)
  d=ImageDraw.Draw(im);logo(im,W,W-320,205 if v else 14)
  t=lambda x,y,s,f,c,an,w=9:d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
  def fit(s,z,mw):
    while d.textlength(s,F(z))>mw: z-=2
    return F(z)
  def tag(x,y,h,fs): s="ડુંગર, રાજુલા";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
  a,b_,c="35 વર્ષે","ફરી ક્લાસમાં!","માથાં કોની સામે ઝૂક્યાં?"
  if v:
    tag(50,230,82,44);t(W/2,1285,a,fit(a,190,W-90),RED,"mm");t(W/2,1450,b_,fit(b_,170,W-90),RED,"mm");t(W/2,1585,c,fit(c,86,W-110),GR,"mm");w=150+d.textlength(DESK,F(46))+50;strip(d,(W-w)/2,1665)
  else:
    tag(60,56,88,50);t(56,310,a,fit(a,270,1000),RED,"lm");t(56,560,b_,fit(b_,230,1010),RED,"lm");t(60,755,c,fit(c,96,960),GR,"lm");strip(d,60,890)
  im.save(name,quality=93)
def plate():
  W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
  L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((360,275),Image.LANCZOS);im.paste(L,((W-L.width)//2,40),L)
  def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
  ph=Image.open("grp.jpg").convert("RGB").crop((0,140,1260,1050));w=W-80;h=int(ph.height*w/ph.width);ph=ph.resize((w,h),Image.LANCZOS);m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,350),m)
  f=F(40,0);s="ડુંગર, તાલુકો રાજુલા";w0=d.textlength(s,f)+50;d.rounded_rectangle((60,312,60+w0,388),12,fill=RED);d.text((60+w0/2,353),s,font=f,fill="white",anchor="mm")
  y=350+h;s="35 વર્ષે પહેલી વાર";d.text((W/2,y+95),s,font=fit(s,130,W-90),fill=DK,anchor="mm");s="સ્કૂલમાં સ્નેહમિલન!";d.text((W/2,y+240),s,font=fit(s,150,W-90),fill=RED,anchor="mm")
  for i,s in enumerate(["શ્રી જે. એન. મહેતા હાઈસ્કૂલ, ડુંગર","1989 થી 1991 ની બેચ ફરી ભેગી થઈ","ભૂતપૂર્વ વિદ્યાર્થીઓએ ગુરુજનોનું માન કર્યું"]):
    q=y+365+i*78;d.ellipse((70,q-11,92,q+11),fill=RED);d.text((116,q+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
  w=200+d.textlength(DESK,F(46));strip(d,(W-w)/2,1690)
  d.rectangle((0,H-110,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-53),s,font=fit(s,50,W-80,0),fill="white",anchor="mm");im.save("BharatSetu_Dungar_Snehmilan_WhatsApp_plate.jpg",quality=94)
mk(1920,1080,"BharatSetu_Dungar_Snehmilan_thumbnail_16x9.jpg");mk(1080,1920,"BharatSetu_Dungar_Snehmilan_cover_9x16.jpg");plate()
o=Image.new("RGB",(2060,700),"white");x=0
for n,w in(("thumbnail_16x9",1244),("cover_9x16",394),("WhatsApp_plate",394)): o.paste(Image.open(f"BharatSetu_Dungar_Snehmilan_{n}.jpg").resize((w,700)),(x,0));x+=w+12
o.save("tt.jpg",quality=92)
