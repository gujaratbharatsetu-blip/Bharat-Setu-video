import sys;sys.argv=["k","169"]
exec(open("k.py").read().split("SA=seq(")[0])
from PIL import Image,ImageDraw,ImageFilter
RED=(190,14,28);P=Image.open("cut.png");P=P.crop((0,0,P.width,1030))
def still(cl,t): return Image.fromarray(mosaic(list(frames(f"raw/{cl}.mp4",t,2))[-1],cl,t)[...,::-1])
S=still("750",4.2)
def cover(im,W,H,cx=.5,cy=.5):
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=int((im.width-W)*cx);y=int((im.height-H)*cy);return im.crop((x,y,x+W,y+H))
class K:
    def __init__(s,im): s.im=im;s.d=ImageDraw.Draw(im)
    def fit(s,t,z,mw,b=1):
        while tl(t,F(z,b))>mw: z-=2
        return F(z,b)
    def t(s,x,y,t,f,c,an="lm",w=9): s.d.text((x,y),t,font=f,fill=c,anchor=an,stroke_width=w,stroke_fill="white")
    def logo(s,x,y,w):
        L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((w,w),Image.LANCZOS);g=Image.new("L",s.im.size);g.paste(L.getchannel("A"),(x,y));s.im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));s.im.paste(L,(x,y),L);s.d=ImageDraw.Draw(s.im);return L.height
    def tag(s,x,y,h,fs,t="વીજપડી, સાવરકુંડલા"):
        f=F(fs,0);w=tl(t,f)+50;s.d.rounded_rectangle((x,y,x+w,y+h),12,fill=RED);s.d.text((x+w/2,y+h/2+3),t,font=f,fill="white",anchor="mm")
    def rp(s,x,y,h=100,c=0):
        f=F(46);n="રસીદ સુમરા";w=tl(n,f)+50;x=x-(150+w)/2 if c else x;d=s.d;d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),n,font=f,fill=DK,anchor="mm")
def mk(W,H,name):
    v=H>W;im=Image.blend(cover(S.convert("L").convert("RGB"),W,H).filter(ImageFilter.GaussianBlur(5)),Image.new("RGB",(W,H),"white"),.80)
    h=860 if v else 960;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x=(W-p.width)//2 if v else W-p.width+30;y=500 if v else H-h
    g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((80,80,88),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
    if v:
        fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1130));ImageDraw.Draw(fd).rectangle((0,1330,W,H),fill=255);im.paste((255,255,255),mask=fd)
    k=K(im)
    if v:
        k.logo(W-320,205,300);k.tag(50,230,82,44);k.t(W/2,1345,"રાત્રે ધમકી",k.fit("રાત્રે ધમકી",150,W-90),DK,"mm");k.t(W/2,1520,"સવારે હત્યા!",k.fit("સવારે હત્યા!",175,W-90),RED,"mm");k.t(W/2,1660,"11 કલાક... કોને ખબર હતી?",k.fit("11 કલાક... કોને ખબર હતી?",76,W-110),GR,"mm");k.rp(W/2,1725,100,1)
    else:
        k.logo(W-310,14,290);k.tag(60,56,88,50);k.t(56,300,"રાત્રે ધમકી",k.fit("રાત્રે ધમકી",185,880),DK);k.t(56,535,"સવારે હત્યા!",k.fit("સવારે હત્યા!",215,960),RED);k.t(60,750,"11 કલાક... કોને ખબર હતી?",k.fit("11 કલાક... કોને ખબર હતી?",84,860),GR);k.rp(60,890)
    im.save(name,quality=93)
mk(1920,1080,"BharatSetu_Vijpadi_Hatya_thumbnail_16x9.jpg");mk(1080,1920,"BharatSetu_Vijpadi_Hatya_cover_9x16.jpg")
# WhatsApp status plate
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");k=K(im);d=k.d
d.rectangle((0,0,W,16),fill=RED);k.logo(W//2-190,50,380);d=k.d
ph=cover(S,W-80,640,.45,.3);m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,ph.width-1,ph.height-1),26,fill=255);im.paste(ph,(40,370),m)
f=F(32,0);t="ફોટો: રિકન્સ્ટ્રક્શન વખતે વીજપડી";w=tl(t,f)+36;d.rounded_rectangle((58,938,58+w,992),10,fill=(20,20,26));d.text((58+w/2,966),t,font=f,fill="white",anchor="mm")
k.tag(W-40-tl("વીજપડી, સાવરકુંડલા",F(40,0))-50,338,74,40)
k.t(W/2,1105,"રાત્રે ધમકી,",k.fit("રાત્રે ધમકી,",118,W-90),DK,"mm",0);k.t(W/2,1250,"સવારે હત્યા!",k.fit("સવારે હત્યા!",150,W-90),RED,"mm",0)
for i,s in enumerate(["20 વર્ષની શિલ્પાબેન સોલંકીની હત્યા","બંને આરોપી ઝડપાયા, છરી કાઢી આપી","આગલી રાતની અરજી પર સવાલ"]):
    y=1395+i*84;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=k.fit(s,54,W-170,0),fill=GR,anchor="lm")
k.rp(W/2,1650,100,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=k.fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Vijpadi_Hatya_WhatsApp_plate.jpg",quality=94)
a=[Image.open(f"BharatSetu_Vijpadi_Hatya_{n}.jpg") for n in("thumbnail_16x9","cover_9x16","WhatsApp_plate")];o=Image.new("RGB",(2260,900));x=0
for q in a: q=q.resize((int(q.width*900/q.height*(0.75 if q.width>q.height else 1)),int(900*(0.75 if q.width>q.height else 1))));o.paste(q,(x,0));x+=q.width+8
o.crop((0,0,x,900)).save("tt.jpg",quality=92)
