import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R="/home/claude/work/repo/";P="/home/claude/work/photos/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
a=cv2.imread(P+"8_gay_chahero.jpg");a=cv2.resize(a,(750,1000),interpolation=cv2.INTER_AREA)
cv2.imwrite("/home/claude/work/cow_s.jpg",a)
pts=np.array([(750,385),(715,393),(645,398),(600,385),(545,368),(500,352),(492,336),(470,337),(455,318),(430,302),(400,294),(384,304),(374,326),(350,316),(335,320),(334,340),(343,366),(320,386),(290,412),(266,445),(250,480),(242,525),(222,572),(185,632),(150,690),(118,738),(97,758),(88,784),(92,812),(112,838),(140,853),(190,858),(225,848),(252,820),(300,810),(360,820),(420,812),(470,814),(525,802),(560,842),(600,885),(630,915),(655,932),(690,938),(750,938)],np.float32)
z=np.zeros((4000,3000),np.uint8);cv2.fillPoly(z,[np.round(pts*4).astype(np.int32)],255);z=cv2.GaussianBlur(z,(0,0),9);z=((z>150)*255).astype(np.uint8);k=cv2.resize(cv2.GaussianBlur(z,(0,0),4),(750,1000),interpolation=cv2.INTER_AREA)
c=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGR2RGB)).convert("RGBA");c.putalpha(Image.fromarray(k));c=c.crop(c.getbbox());print(c.size);c.save("cow_cut.png")
rmc=Image.open("/mnt/user-data/uploads/d7ba462a-image.jpg").convert("RGB");bones=Image.open(P+"1_hadka.jpg").convert("RGB")
def grad(w,h,up): g=Image.linear_gradient("L").resize((w,h)); return g if up else ImageOps.flip(g)
def mk(W,H,name):
  v=H>W;im=Image.new("RGB",(W,H),"white")
  if v:
    b=ImageOps.fit(rmc,(W,760),centering=(.5,.1));im.paste(Image.blend(b,Image.new("RGB",b.size,"white"),.45),(0,300));im.paste((255,255,255),(0,300,W,420),grad(W,120,False))
    ch,cx,base=800,None,1180
  else:
    b=ImageOps.fit(rmc,(1300,800),centering=(.5,0));im.paste(Image.blend(b,Image.new("RGB",b.size,"white"),.45),(W-1300,0));im.paste((255,255,255),(W-1300,560,W,800),grad(1300,240,True));im.paste((255,255,255),(W-1300,0,W-700,800),grad(800,600,False).rotate(90,expand=True).resize((600,800)))
    ch,cx,base=860,None,H-60
  q=c.resize((int(c.width*ch/c.height),ch),Image.LANCZOS);x,y=W-q.width,base-ch
  sh=Image.new("L",(W,H));sh.paste(q.getchannel("A"),(x,y));im.paste((255,255,255),mask=sh.filter(ImageFilter.GaussianBlur(14)).point(lambda t:min(255,int(t*1.5))));im.paste(q,(x,y),q)
  if v: b=ImageOps.fit(bones,(W,220));g=np.minimum(np.clip(np.arange(220)/50,0,1),np.clip((219-np.arange(220))/50,0,1))[:,None]*np.ones((1,W))*255;im.paste(b,(0,1050),Image.fromarray(g.astype('uint8')))
  else:
    s=ImageOps.fit(bones,(1150,250));g=np.clip(np.arange(250)/60,0,1)[:,None]*np.clip((np.arange(1150)-20)/260,0,1)[None]*255;im.paste(s,(W-1150,H-250),Image.fromarray(g.astype("uint8")))
  d=ImageDraw.Draw(im)
  L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,230),Image.LANCZOS);lx,ly=W-320,205 if v else 14
  g=Image.new("L",im.size);g.paste(L.getchannel("A"),(lx,ly));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda t:min(255,int(t*1.6))));im.paste(L,(lx,ly),L)
  def fit(s,z,mw):
    while d.textlength(s,F(z))>mw:z-=2
    return F(z)
  t=lambda x,y,s,z,mw,col,an:d.text((x,y),s,font=fit(s,z,mw),fill=col,anchor=an,stroke_width=10,stroke_fill="white")
  def tag(x,y,h,fs):
    s="સોખડા, રાજકોટ";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
  def strip(x,y,cen=False,h=100):
    s="ઇન્દ્રજીત સાયરીયા";f=F(46);w=d.textlength(s,f)+50;x=(W-w-150)/2 if cen else x
    d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),s,font=f,fill=DK,anchor="mm")
  def sym(x,y):
    s="પ્રતીકાત્મક ફોટો";f=F(28,0);w=d.textlength(s,f)+28;d.rounded_rectangle((x-w,y,x,y+44),8,fill=(30,30,34));d.text((x-w/2,y+24),s,font=f,fill="white",anchor="mm")
  if v:
    tag(50,230,82,44);sym(W-30,1170);t(W/2,1350,"દાટેલાં હાડકાં",150,W-90,DK,"mm");t(W/2,1520,"વેચાયાં?",200,W-90,RED,"mm");t(W/2,1660,"ભાવ સાંભળી ચોંકશો!",84,W-110,GR,"mm");strip(0,1740,True)
  else:
    tag(60,56,88,50);sym(W-24,H-66);t(56,310,"દાટેલાં હાડકાં",200,960,DK,"lm");t(56,560,"વેચાયાં?",290,960,RED,"lm");t(60,760,"ભાવ સાંભળી ચોંકશો!",96,900,GR,"lm");strip(60,890)
  im.save(name,quality=93);return im
A=mk(1920,1080,"BharatSetu_Rajkot_Hadka_thumbnail_16x9.jpg");B=mk(1080,1920,"BharatSetu_Rajkot_Hadka_cover_9x16.jpg")
o=Image.new("RGB",(1650,700),"white");o.paste(A.resize((1244,700)),(0,0));o.paste(B.resize((394,700)),(1256,0));o.save("tt.jpg")
