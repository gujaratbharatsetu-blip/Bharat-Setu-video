import sys;sys.path.insert(0,"/home/claude/repo/tools/thumb_white")
from thumb import white,F,fit,RED,DK,R
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
import numpy as np
N="Vadhera_Shevad_Kheti"
def up(p,o,k=3):
    im=Image.open(p).convert("RGB");im=im.resize((im.width*k,im.height*k),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,90,2));im.save(o,quality=95);return o
Image.open("raw/k.jpg").convert("RGB").resize((3200,1442),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2)).save("bg_o.jpg",quality=95)
white("bg_o.jpg","man_raw.png","વઢેરા","તા. જાફરાબાદ, જિ. અમરેલી",[("દરિયામાં ખેતી!","dark",118,420),("હળ વગર,","red",170,578),("જમીન વગર!","red",170,770)],f"1_YouTube_Long_{N}_Thumbnail.jpg",("ભારત સેતુ","ન્યુઝ ડેસ્ક"),h=960,x=1000,by=1100,cx=.45)
LG=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");LG=LG.crop(LG.getbbox())
def logo(im,w,x,y):
    l=LG.resize((w,int(LG.height*w/LG.width)),Image.LANCZOS);g=Image.new("L",im.size);g.paste(l.getchannel("A"),(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(4)));im.paste(l,(x,y),l)
def man(im,h,x,by):
    p=Image.open("man_raw.png");p=p.crop(p.getbbox());p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);G=Image.new("L",im.size);G.paste(p.getchannel("A"),(x,by-h));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,by-h),p)
def rp(d,cx,y,z=1.):
    a,n="અહેવાલ","ભારત સેતુ ન્યુઝ ડેસ્ક";f,g=F(int(44*z),0),F(int(48*z));A=f.getlength(a)+46*z;w=A+g.getlength(n)+54*z;h=104*z;x=cx-w/2
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+A,y+h),14,fill=RED);d.text((x+A/2,y+h/2+3),a,font=f,fill="white",anchor="mm");d.text((x+A+(w-A)/2,y+h/2+3),n,font=g,fill=DK,anchor="mm")
def tall(name,dy,ig,plate=0):
    W,H=1080,1920;im=Image.new("RGB",(W,H),(250,250,251));b=Image.open("bg_o.jpg");s=1000/b.height;b=b.resize((int(b.width*s),1000),Image.LANCZOS);o=int((b.width-W)*.5);b=ImageEnhance.Color(b.crop((o,0,o+W,1000))).enhance(1.12)
    y=np.arange(1000);m=(np.clip(y/230,0,1)*np.clip((1000-y)/160,0,1)*240)[:,None].repeat(W,1).astype(np.uint8);y0=330 if plate else 400;im.paste(b,(0,y0),Image.fromarray(m));man(im,820 if not plate else 720,330 if not plate else 360,y0+ (900 if not plate else 800))
    cut=y0+(880 if not plate else 780);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,120)),(0,cut-120));ImageDraw.Draw(fd).rectangle((0,cut,W,H),fill=255);im.paste((246,246,248),mask=fd)
    logo(im,290,W-316,(60 if plate else 200)+dy);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    if plate: d.rectangle((0,0,W,16),fill=RED)
    ty=(150 if plate else 275+dy);t(40,ty,"વઢેરા",fit("વઢેરા",150,700),RED,"lm");t(46,ty+110,"તા. જાફરાબાદ, જિ. અમરેલી",F(52,0),DK,"lm")
    if plate:
        t(W/2,1190,"દરિયામાં ખેતી!",fit("દરિયામાં ખેતી!",130,W-90),DK);t(W/2,1345,"હળ-જમીન વગર!",fit("હળ-જમીન વગર!",190,W-90),RED)
        for i,s in enumerate(["વઢેરાના 8 પરિવારોને શેવાળની ખેતીની તાલીમ","જીએચસીએલ ફાઉન્ડેશન અને ક્લાઈમાક્રૂની પહેલ","ગુજરાતમાં શેવાળની ખેતીમાં ફક્ત 378 લોકો, સરકાર ક્યાં?"]):
            y=1475+i*70;d.ellipse((70,y-11,92,y+11),fill=RED);g=F(50,0)
            while g.getlength(s)>W-190: g=F(g.size-2,0)
            d.text((116,y+3),s,font=g,fill=DK,anchor="lm")
        rp(d,W/2,1672,.95);d.rectangle((0,1795,W,H),fill=RED);d.text((W/2,1860),"પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ",font=F(50,0),fill="white",anchor="mm")
    else:
        a,b2,c,e,z=(1320,1480,1600,1650,.9) if ig else (1350,1540,1680,1740,1.0);t(W/2,a,"દરિયામાં ખેતી!",fit("દરિયામાં ખેતી!",140 if not ig else 124,W-90),DK);t(W/2,b2,"હળ-જમીન વગર!",fit("હળ-જમીન વગર!",200 if not ig else 170,W-90),RED);t(W/2,c,"તો વાવ્યું શું?",F(80 if not ig else 68),(75,75,82));rp(d,W/2,e,z)
    im.save(name,quality=93,subsampling=0)
tall(f"2_YouTube_Short_{N}_Cover.jpg",0,0);tall(f"3_Instagram_{N}_Cover.jpg",60,1);tall(f"4_WhatsApp_Plate_{N}.jpg",0,0,1)
o=Image.new("RGB",(2500,700),"gray")
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1244,700)),(f"2_YouTube_Short_{N}_Cover.jpg",1260,(394,700)),(f"3_Instagram_{N}_Cover.jpg",1670,(394,700)),(f"4_WhatsApp_Plate_{N}.jpg",2080,(394,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg")
