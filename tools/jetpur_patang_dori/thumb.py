import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
P=Image.open("boy.png");P=P.resize((P.width*2,P.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,90,2));P=ImageEnhance.Color(P).enhance(1.08);P=ImageEnhance.Brightness(P).enhance(1.12)
def kite(S):
    k=3;im=Image.new("RGBA",(S*k,int(S*1.35*k)));d=ImageDraw.Draw(im);q=lambda *p:[(x*S*k,y*S*k) for x,y in p]
    for p,c in ((((.5,.02),(.95,.5),(.5,.5)),(214,30,40)),(((.5,.02),(.05,.5),(.5,.5)),(255,196,40)),(((.5,1),(.95,.5),(.5,.5)),(255,196,40)),(((.5,1),(.05,.5),(.5,.5)),(214,30,40)),(((.5,1),(.38,1.2),(.62,1.2)),(31,78,156))): d.polygon(q(*p),fill=c)
    d.line(q((.5,.02),(.5,1)),fill=(50,35,25),width=S*k//60);return im.resize((S,int(S*1.35)),Image.LANCZOS)
def bez(d,p0,p1,p2,w,c):
    L=[((1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0],(1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]) for u in np.linspace(0,1,80)];d.line(L,fill=c,width=w,joint="curve")
def mk(W,H,name,A=('ટાંકા','ગૌરવને!')):
  v=H>W;im=Image.new("RGB",(W,H),(250,250,250));d=ImageDraw.Draw(im)
  w=1240 if v else 1240;p=P.resize((w,int(P.height*w/P.width)),Image.LANCZOS)
  x,y=(20,650) if v else (W-1130,H-p.height+30)
  K=kite(230 if v else 200);kx,ky=(130,480) if v else (1020,40)
  g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((90,90,98),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.45)));im.paste(p,(x,y),p);d=ImageDraw.Draw(im)
  hx,hy=x+int(w*.245),y+int(p.height*.60)
  k2=(kx+K.width//2,ky+int(K.width*.5))
  for ww,c in((13,(255,255,255)),(6,RED)): bez(d,k2,(k2[0]-(60 if v else 160),(k2[1]+hy)//2+60),(hx,hy),ww,c)
  im.paste(K.rotate(-20,Image.BICUBIC,expand=True),(kx-30,ky-20),K.rotate(-20,Image.BICUBIC,expand=True))
  o=Image.new("RGBA",(W*2,H*2) if v else (W*2,H*2));od=ImageDraw.Draw(o);r=120 if v else 125;od.ellipse(((hx-r)*2,(hy-r)*2,(hx+r)*2,(hy+r)*2),outline=RED+(255,),width=24);o=o.resize((W,H),Image.LANCZOS);im.paste(o,(0,0),o)
  if v:
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,130)),(0,1190));ImageDraw.Draw(fd).rectangle((0,1320,W,H),fill=255);im.paste((250,250,250),mask=fd)
  d=ImageDraw.Draw(im);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,230),Image.LANCZOS);lx,ly=W-320,(205 if v else 14)
  g=Image.new("L",(W,H));g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(lx,ly),L)
  t=lambda x,y,s,f,c,an,w=10:d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
  def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
  def rp(x,y,h=100):
    f=F(46);n="ચિરાગ સોલંકી";w=d.textlength(n,f)+50;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm")
  if v:
    t(40,205+55,"જેતપુર",F(150),RED,"lm") if 0 else None
    t(36,290,"જેતપુર",F(205),RED,"lm");s="બાપુની વાડી, જિલ્લો રાજકોટ";t(44,445,s,fit(s,56,690,0),GR,"lm")
    t(W/2,1370,"પતંગ કોઈનો,",fit("પતંગ કોઈનો,",170,W-100),GR,"mm");t(W/2,1540,"ટાંકા ગૌરવને!",fit("ટાંકા ગૌરવને!",190,W-80),RED,"mm");w=200+d.textlength("ચિરાગ સોલંકી",F(46));rp((W-w)/2,1665)
  else:
    t(50,150,"જેતપુર",F(210),RED,"lm");s="બાપુની વાડી, જિલ્લો રાજકોટ";t(56,300,s,fit(s,58,760,0),GR,"lm")
    t(50,480,"પતંગ કોઈનો,",fit("પતંગ કોઈનો,",150,790),GR,"lm");t(50,675,A[0],F(200),RED,"lm");t(50,870,A[1],F(200),RED,"lm");rp(56,970,90)
  im.save(name,quality=93)
mk(1920,1080,"1_YouTube_Long_Thumbnail_Jetpur.jpg");mk(1080,1920,"3_Instagram_Cover_Jetpur.jpg")
mk(1920,1080,"endthumb.jpg",("ઈજા","કોને?"))
a=Image.open("1_YouTube_Long_Thumbnail_Jetpur.jpg").resize((1244,700));b=Image.open("3_Instagram_Cover_Jetpur.jpg").resize((394,700));o=Image.new("RGB",(1650,700));o.paste(a,(0,0));o.paste(b,(1256,0));o.save("tt.jpg",quality=92)
