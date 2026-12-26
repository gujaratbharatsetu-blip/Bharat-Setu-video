from sc import *
from PIL import ImageEnhance
LG=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");TP=Image.open("raw/temple.jpg").convert("RGB");MN=Image.open("man.png")
def logo(im,mw,x,y):
    L=LG.copy();L.thumbnail((mw,mw),Image.LANCZOS);x=x if x>=0 else im.width-L.width+x;g=Image.new("L",im.size);g.paste(L.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(x,y),L)
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def man(im,h,x,y):
    q=MN.resize((int(MN.width*h/MN.height),h),Image.LANCZOS);a=q.getchannel("A");r=ImageEnhance.Contrast(q.convert("RGB")).enhance(1.1).filter(ImageFilter.UnsharpMask(4,110,2))
    g=Image.new("L",im.size);g.paste(a,(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(3)));im.paste(r,(x,y),a);return q.width
def rp(d,x,y,z=1.,c=0):
    a,n="અહેવાલ","રિપોર્ટર રસીદ સુમરા";f,g=F(46*z,0),F(52*z);A=d.textlength(a,f)+46*z;w=A+d.textlength(n,g)+54*z;h=110*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+A,y+h),14,fill=RED);d.rectangle((x+A-14,y,x+A,y+h),fill=RED);d.text((x+A/2,y+h/2+3),a,font=f,fill="white",anchor="mm");d.text((x+A+(w-A)/2,y+h/2+3),n,font=g,fill=DK,anchor="mm")
def grad(W,H): g=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-int(v*.12));return Image.merge("RGB",(g,g,g))
def photo(w,h,cx,cy,z=1.):
    q,_,_=crop(np.array(TP),w,h,z,cx,cy);return ImageEnhance.Color(Image.fromarray(q)).enhance(1.15)
if __name__=="__main__":
    W,H=1920,1080;im=grad(W,H);p=photo(980,1080,.52,.5);m=Image.fromarray(np.tile((np.clip((np.arange(980)-10)/260,0,1)*235).astype(np.uint8),(H,1)));im.paste(p,(940,0),m)
    man(im,800,1040,280);logo(im,330,-16,12);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=13,stroke_fill="white")
    s="મોટા પીઠડિયા";t(56,125,s,fit(d,s,170,1000),RED);t(62,245,"તાલુકો બગસરા | જિલ્લો અમરેલી",F(56,0),DK)
    s="ભગવાનના ઘરમાં";t(56,420,s,fit(d,s,170,1080),DK);t(56,635,"જ ચોર!",fit(d,"જ ચોર!",300,900),RED);s="શું ઉઠાવી ગયો?";t(60,845,s,fit(d,s,104,900),GR);rp(d,60,930,1.05)
    im.save("1_YouTube_Long_Mota_Pithadiya_Mandir_Chori_Thumbnail.jpg",quality=93,subsampling=0)
    def tall(name,dy,ig):
        W,H=1080,1920;im=grad(W,H);p=photo(1080,1000,.5,.42,1.0);m=np.full((1000,1080),235,np.uint8).astype(np.float32);y=np.arange(1000);m*=np.clip(y/230,0,1)[:,None]*np.clip((1000-y)/160,0,1)[:,None];im.paste(p,(0,400),Image.fromarray(m.astype(np.uint8)))
        man(im,860,300,500);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,150)),(0,1130));ImageDraw.Draw(fd).rectangle((0,1280,W,H),fill=255);im.paste((240,240,242),mask=fd)
        logo(im,290,-26,200+dy);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=13,stroke_fill="white")
        s="મોટા પીઠડિયા";t(40,275+dy,s,fit(d,s,150,705),RED,"lm");s="તાલુકો બગસરા | જિલ્લો અમરેલી";t(46,385+dy,s,fit(d,s,56,700,0),DK,"lm")
        s="ભગવાનના ઘરમાં";a,b,c,e,z=(1290,1435,1545,1600,.9) if ig else (1330,1520,1650,1720,1.0);t(W/2,a,s,fit(d,s,150 if not ig else 130,W-90),DK);t(W/2,b,"જ ચોર!",F(220 if not ig else 175),RED);t(W/2,c,"શું ઉઠાવી ગયો?",F(84 if not ig else 70),GR);rp(d,W/2,e,z,1);im.save(name,quality=93,subsampling=0)
    tall("2_YouTube_Short_Mota_Pithadiya_Mandir_Chori_Cover.jpg",0,0);tall("3_Instagram_Mota_Pithadiya_Mandir_Chori_Cover.jpg",60,1)
    # WhatsApp status plate
    W,H=1080,1920;im=grad(W,H);d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);p=photo(1080,840,.5,.42);m=np.full((840,1080),240.);y=np.arange(840);m*=np.clip(y/160,0,1)[:,None]*np.clip((840-y)/140,0,1)[:,None];im.paste(p,(0,330),Image.fromarray(m.astype(np.uint8)));man(im,700,370,450)
    fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,110)),(0,1000));ImageDraw.Draw(fd).rectangle((0,1110,W,H),fill=255);im.paste((241,241,243),mask=fd);logo(im,300,-26,60);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=13,stroke_fill="white")
    s="મોટા પીઠડિયા";t(40,150,s,fit(d,s,150,690),RED,"lm");s="તાલુકો બગસરા | જિલ્લો અમરેલી";t(46,262,s,fit(d,s,56,690,0),DK,"lm");s="ભગવાનના ઘરમાં";t(W/2,1150,s,fit(d,s,140,W-90),DK);t(W/2,1310,"જ ચોર!",F(200),RED)
    for i,s in enumerate(["કેશવધામ આશ્રમના મંદિરમાં ચોરી","તલવાર, છત્ર અને રોકડની ઉઠાંતરી","અજાણ્યો ઇસમ સીસીટીવી કેમેરામાં કેદ"]):
        y=1445+i*70;d.ellipse((90,y-11,112,y+11),fill=RED);d.text((136,y+3),s,font=fit(d,s,54,W-200,0),fill=DK,anchor="lm")
    rp(d,W/2,1645,1.0,1);d.rectangle((0,1795,W,H),fill=RED);d.text((W/2,1860),"પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ",font=F(50,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Mota_Pithadiya_Mandir_Chori.jpg",quality=93,subsampling=0)
    o=Image.new("RGB",(2500,700))
    for n,x,s in(("1_YouTube_Long_Mota_Pithadiya_Mandir_Chori_Thumbnail.jpg",0,(1244,700)),("2_YouTube_Short_Mota_Pithadiya_Mandir_Chori_Cover.jpg",1260,(394,700)),("3_Instagram_Mota_Pithadiya_Mandir_Chori_Cover.jpg",1670,(394,700)),("4_WhatsApp_Plate_Mota_Pithadiya_Mandir_Chori.jpg",2080,(394,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg")
