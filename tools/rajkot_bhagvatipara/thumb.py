from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,ImageChops
import numpy as np
from gfx import F,RED,GR,DK,R,shadowed
P=Image.open("m_u2net_human_seg.png")
pl=[(175,75),(200,64),(250,60),(320,74),(336,130),(328,212),(365,218),(620,160),(710,170),(710,235),(540,272),(470,330),(436,400),(445,560),(470,726),(100,726),(122,508),(0,535),(0,392),(120,312),(180,268),(145,235),(140,180),(178,100)]
m=Image.new("L",P.size);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in pl],fill=255);m=m.filter(ImageFilter.GaussianBlur(3))
a=np.array(ImageChops.multiply(P.getchannel("A"),m)).astype(float);a*=np.clip((np.arange(a.shape[1])-20)/200,0,1);P.putalpha(Image.fromarray(a.astype("uint8")))
q=P.convert("RGB");q=ImageEnhance.Contrast(ImageEnhance.Brightness(q).enhance(1.12)).enhance(1.12).filter(ImageFilter.UnsharpMask(5,90,2));q.putalpha(P.getchannel("A"));P=q;P.save("pointing_man_cutout.png")
ph=Image.open("f_325_3.0.png").convert("RGB")
def photo(w,h,box):
    x0,y0,x1,y1=box;ar=w/h;ch=min(y1-y0,(x1-x0)/ar);cw=ch*ar;cx,cy=(x0+x1)/2,(y0+y1)/2
    i=ph.crop([int(z) for z in(cx-cw/2,cy-ch/2,cx+cw/2,cy+ch/2)]).resize((w,h),Image.LANCZOS);i=ImageEnhance.Brightness(ImageEnhance.Contrast(i).enhance(1.12)).enhance(1.3);return i.filter(ImageFilter.UnsharpMask(5,45,2))
def mk(W,H,name):
    v=H>W;im=Image.new("RGB",(W,H),(250,250,251));d=ImageDraw.Draw(im)
    x,y,w,h=(60,340,960,860) if v else (1010,250,870,790)
    im.paste(shadowed(w,h,40,26,150,18),(x-40,y-40),shadowed(w,h,40,26,150,18));pm=Image.new("L",(w,h));ImageDraw.Draw(pm).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(photo(w,h,(110,215,576,760)),(x,y),pm);ImageDraw.Draw(im).rounded_rectangle((x,y,x+w,y+h),26,outline=RED,width=8)
    mh=720 if v else 760;p=P.resize((int(P.width*mh/P.height),mh),Image.LANCZOS);X,Y=(-20,1200-mh+10) if v else (640,H-mh)
    g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(X,Y));out=g.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(2));im.paste((255,255,255),mask=out);im.paste(p,(X,Y),p)
    if v: ImageDraw.Draw(im).rectangle((0,1210,W,H),fill=(250,250,251))
    d=ImageDraw.Draw(im);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((300,225),Image.LANCZOS);im.paste(L,(W-330,110 if v else 14),L)
    def t(x,y,s,f,c,an): d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    def fit(s,z,mw):
        while d.textlength(s,F(z))>mw: z-=2
        return F(z)
    def tag(x,y,hh,fs):
        s="ભગવતીપરા પુલ, રાજકોટ";f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+hh),12,fill=RED);d.text((x+w/2,y+hh/2+3),s,font=f,fill="white",anchor="mm")
    n="ઇન્દ્રજીત સાયરીયા";f=F(42);nw=d.textlength(n,f)+50
    def rp(x,y,hh=92): d.rounded_rectangle((x,y,x+150+nw,y+hh),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+hh),14,fill=RED);d.text((x+75,y+hh/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+nw/2,y+hh/2+2),n,font=f,fill=DK,anchor="mm")
    def note(xr,yb): s="ટ્રાફિક સંભાળતી વ્યક્તિ";f=F(28,0);w=d.textlength(s,f)+28;d.rounded_rectangle((xr,yb-46,xr+w,yb),8,fill=(30,30,36));d.text((xr+w/2,yb-21),s,font=f,fill="white",anchor="mm")
    if v:
        tag(50,215,84,44);t(W/2,1335,"રોંગ સાઈડમાં",fit("રોંગ સાઈડમાં",170,W-90),RED,"mm");t(W/2,1505,"કોણ?",F(190),RED,"mm");s="પુલ પર ધડાકો, પછી પોલીસ!";t(W/2,1650,s,fit(s,76,W-110),GR,"mm");rp((W-150-nw)/2,1720);note(80,1185)
    else:
        tag(60,50,88,50);t(56,290,"રોંગ સાઈડમાં",fit("રોંગ સાઈડમાં",190,900),RED,"lm");t(56,500,"કોણ?",F(240),RED,"lm");s="પુલ પર ધડાકો!";t(60,705,s,fit(s,92,620),GR,"lm");rp(60,900);note(1050,1020)
    im.save(name,quality=93)
mk(1920,1080,"BharatSetu_Rajkot_Rickshaw_Creta_thumbnail_16x9.jpg");mk(1080,1920,"BharatSetu_Rajkot_Rickshaw_Creta_cover_9x16.jpg")
a=Image.open("BharatSetu_Rajkot_Rickshaw_Creta_thumbnail_16x9.jpg").resize((1244,700));b=Image.open("BharatSetu_Rajkot_Rickshaw_Creta_cover_9x16.jpg").resize((394,700));o=Image.new("RGB",(1650,700));o.paste(a,(0,0));o.paste(b,(1256,0));o.save("tt.jpg",quality=92)
