import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
def ld(p): i=Image.open(p);return i.crop(i.getchannel("A").point(lambda q:255 if q>40 else 0).getbbox())
HS,BM=ld('hira.png'),ld('bharat.png');bg0=Image.open('bg.png').convert('RGB')
def mk(W,H,name):
  v=H>W;r=max(W/bg0.width,H/bg0.height);b=bg0.resize((int(bg0.width*r)+1,int(bg0.height*r)+1),Image.LANCZOS);x=(b.width-W)//2;y0=(b.height-H)//2
  im=Image.blend(b.crop((x,y0,x+W,y0+H)).filter(ImageFilter.GaussianBlur(3)),Image.new('RGB',(W,H),'white'),.72)
  def put(P,h,x,y):
    p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);g=Image.new('L',(W,H));g.paste(p.getchannel('A'),(x,y));im.paste((70,70,78),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p);return p.width
  if v: put(BM,800,-10,540);put(HS,800,W-745,590)
  else: put(BM,760,870,H-760);put(HS,760,W-700,H-740)
  if v:
    fd=Image.new('L',(W,H));fd.paste(Image.linear_gradient('L').resize((W,150)),(0,1240));ImageDraw.Draw(fd).rectangle((0,1390,W,H),fill=255);im.paste((255,255,255),mask=fd)
  d=ImageDraw.Draw(im);L=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');L.thumbnail((300,230),Image.LANCZOS);lx,ly=W-320,(205 if v else 14)
  g=Image.new('L',(W,H));g.paste(L.getchannel('A'),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
  def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
  t=lambda x,y,s,z,mw,c,an:d.text((x,y),s,font=fit(s,z,mw),fill=c,anchor=an,stroke_width=9,stroke_fill='white')
  def pill(x,y,h,s,fs):
    f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill='white',anchor='mm')
  def nm(cx,y,s,r,fs):
    f,g_=F(fs),F(fs*.68,0);w=max(d.textlength(s,f),d.textlength(r,g_))+44;h=fs*2.35;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill='white',outline=(205,205,210),width=3);d.rectangle((cx-w/2,y+8,cx-w/2+9,y+h-8),fill=RED)
    d.text((cx+4,y+h*.33),s,font=f,fill=RED,anchor='mm');d.text((cx+4,y+h*.74),r,font=g_,fill=DK,anchor='mm')
  A,B,C='આંખનું ઓપરેશન','મફત!','પણ મોટું ઓપરેશન આવે તો?'
  if v:
    pill(50,230,82,'જાફરાબાદ, અમરેલી',44);nm(235,1215,'ભરતભાઈ મેર','બક્ષીપંચ મોરચા ઉપપ્રમુખ',40);nm(775,1215,'હીરાભાઈ સોલંકી','ધારાસભ્ય, રાજુલા',44)
    t(W/2,1415,A,140,W-110,DK,'mm');t(W/2,1605,B,215,W-90,RED,'mm');t(W/2,1775,C,84,W-110,GR,'mm')
  else:
    pill(60,56,88,'જાફરાબાદ, અમરેલી',50);t(56,310,A,190,860,DK,'lm');t(56,570,B,340,860,RED,'lm');t(60,830,C,84,800,GR,'lm')
    nm(1075,950,'ભરતભાઈ મેર','બક્ષીપંચ મોરચા ઉપપ્રમુખ',40);nm(1590,945,'હીરાભાઈ સોલંકી','ધારાસભ્ય, રાજુલા',46)
  im.save(name,quality=93);return im
a=mk(1920,1080,'BharatSetu_Jafrabad_NetraCamp_thumbnail_16x9.jpg');b=mk(1080,1920,'BharatSetu_Jafrabad_NetraCamp_cover_9x16.jpg')
o=Image.new('RGB',(1650,700));o.paste(a.resize((1244,700)),(0,0));o.paste(b.resize((394,700)),(1256,0));o.save('tt.jpg',quality=92)
