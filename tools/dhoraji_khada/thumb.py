import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
car=Image.open("a.png").convert("RGB");car=car.resize((2160,2868),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,90,2));car=ImageEnhance.Color(car).enhance(1.12)
P=Image.open("cut.png").convert("RGBA").transpose(Image.FLIP_LEFT_RIGHT);P=P.resize((P.width*4,P.height*4),Image.LANCZOS)
logo=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA")
def outl(im,p,x,y,w=9):
    g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));sh=g.filter(ImageFilter.GaussianBlur(22));im.paste((30,30,36),mask=sh.point(lambda q:int(q*.6)))
    a=cv2.dilate(np.array(g),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*w+1,2*w+1)));im.paste((255,255,255),mask=Image.fromarray(cv2.GaussianBlur(a,(0,0),1.2)));im.paste(p,(x,y),p)
def fitf(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def lg(im,x,y,s):
    L=logo.copy();L.thumbnail(s,Image.LANCZOS);g=Image.new("L",im.size);g.paste(L.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(x,y),L)
def tag(d,x,y,h,fs,s,c=None):
    f=F(fs,0);w=d.textlength(s,f)+50;x=x if c is None else c-w/2;d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
def rp(d,x,y,h=100,c=None):
    f=F(46);n="ઇન્દ્રજીત સાયરીયા";w=d.textlength(n,f)+50;x=x if c is None else c-(150+w)/2;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm")
def lab(d,xr,yb,s="પ્રતીકાત્મક ગ્રાફિક"):
    f=F(28,0);w=d.textlength(s,f)+28;d.rounded_rectangle((xr-w,yb-44,xr,yb),8,fill=(30,30,36));d.text((xr-w/2,yb-20),s,font=f,fill="white",anchor="mm")
def T(d,x,y,s,f,c,an,w=9): d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");c=car.crop((0,1080,2160,2500)).resize((1520,999),Image.LANCZOS);c=c.resize((1643,1080),Image.LANCZOS)
    m=Image.fromarray((np.clip((np.arange(1643)-60)/330,0,1)[None]*np.ones((1080,1))*255).astype(np.uint8));im.paste(c,(620,0),m)
    p=P.resize((880,int(880*P.height/P.width)),Image.LANCZOS);outl(im,p,W-880,H-p.height);d=ImageDraw.Draw(im);lg(im,W-330,14,(310,236))
    tag(d,60,56,88,50,"વોર્ડ નં. 1, ધોરાજી");s="ખાડામાં કાર,";T(d,56,310,s,fitf(d,s,205,900),RED,"lm",12);s="ઊંઘમાં તંત્ર!";T(d,56,545,s,fitf(d,s,215,930),RED,"lm",12);s="પાઇપ રિપેર માટે ખોદ્યો, પૂરશે કોણ?";T(d,60,750,s,fitf(d,s,82,880),GR,"lm");rp(d,60,880);lab(d,W-24,H-24);im.save("BharatSetu_Dhoraji_Khada_thumbnail_16x9.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=car.crop((0,560,2160,2868)).resize((1085,1159),Image.LANCZOS);c=c.resize((1212,1295),Image.LANCZOS).crop((0,0,1080,1295))
    m=Image.fromarray((np.clip((1295-np.arange(1295))/170,0,1)[:,None]*np.ones((1,1080))*255).astype(np.uint8));im.paste(c,(0,90),m)
    p=P.resize((640,int(640*P.height/P.width)),Image.LANCZOS);y=1330-p.height;outl(im,p,W-640,y);d=ImageDraw.Draw(im);d.rectangle((0,1326,W,H),fill="white");d.rectangle((0,1326,W,1334),fill=RED);d.rectangle((0,0,W,96),fill="white");lg(im,W-320,205,(300,230));lab(d,W-20,1312)
    tag(d,50,230,82,44,"વોર્ડ નં. 1, ધોરાજી");s="ખાડામાં કાર,";T(d,W/2,1425,s,fitf(d,s,140,W-90),RED,"mm");s="ઊંઘમાં તંત્ર!";T(d,W/2,1565,s,fitf(d,s,140,W-90),RED,"mm");s="પાઇપ રિપેર માટે ખોદ્યો, પૂરશે કોણ?";T(d,W/2,1680,s,fitf(d,s,66,W-110),GR,"mm");rp(d,0,1745,94,W/2);im.save("BharatSetu_Dhoraji_Khada_cover_9x16.jpg",quality=93)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);L=logo.copy();L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
    w,h=1000,680;c=car.crop((0,1100,2160,2569)).resize((w,h),Image.LANCZOS);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255)
    pp=P.resize((400,int(400*P.height/P.width)),Image.LANCZOS);q=c.copy();outl(q,pp,w-400,h-pp.height,6);im.paste(q,(40,390),m);d=ImageDraw.Draw(im);tag(d,60,352,76,40,"વોર્ડ નં. 1, ધોરાજી");lab(d,W-52,452)
    s="ખાડામાં કાર,";d.text((W/2,1165),s,font=fitf(d,s,130,W-90),fill=DK,anchor="mm");s="ઊંઘમાં તંત્ર!";d.text((W/2,1310),s,font=fitf(d,s,150,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["પાઇપલાઇન રિપેરિંગના ખાડા 10 દિવસથી ખુલ્લા","ખુલ્લા ખાડામાં એક કાર ફસાઈ","રહીશોની માંગ: ખાડા તાત્કાલિક પૂરો"]):
        y=1435+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fitf(d,s,54,W-170,0),fill=GR,anchor="lm")
    rp(d,0,1665,100,W/2);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fitf(d,s,50,W-80,0),fill="white",anchor="mm");im.save("BharatSetu_Dhoraji_Khada_WhatsApp_plate.jpg",quality=94)
    o=Image.new("RGB",(2056,700));x=0
    for f,w in(("thumbnail_16x9",1244),("cover_9x16",394),("WhatsApp_plate",394)): o.paste(Image.open(f"BharatSetu_Dhoraji_Khada_{f}.jpg").resize((w,700),Image.LANCZOS),(x,0));x+=w+12
    o.save("tt.jpg",quality=92)
