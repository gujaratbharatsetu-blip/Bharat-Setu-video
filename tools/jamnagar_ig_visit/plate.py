src=open("thumb.py").read().split("bg0=")[0];exec(src)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
b=Image.open("bg.png").convert("RGB");h=640;w=W-80;r=max(w/b.width,h/b.height);b=b.resize((int(b.width*r)+1,int(b.height*r)+1),Image.LANCZOS);x=int((b.width-w)*.35);ph=b.crop((x,(b.height-h)//2,x+w,(b.height-h)//2+h))
ph=Image.blend(ph,Image.new("RGB",ph.size,"white"),.12);hh=600;p=P.resize((int(P.width*hh/P.height),hh),Image.LANCZOS);px,py=(w-p.width)//2+60,h-hh
g=Image.new("L",ph.size);g.paste(p.getchannel("A"),(px,py));ph.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda q:int(q*.6)));ph.paste(p,(px,py),p)
m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m)
def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(cx,y,h,s,f,fill,col="white"): w=d.textlength(s,f)+50;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill=fill);d.text((cx,y+h/2+3),s,font=f,fill=col,anchor="mm")
f=F(40,0);w0=d.textlength("જામનગર",f)+50;pill(60+w0/2,352,76,"જામનગર",f,RED)
s="સાહેબની ઓચિંતી એન્ટ્રી";d.text((W/2,1125),s,font=fit(s,120,W-90),fill=DK,anchor="mm");s="પોલીસમાં દોડધામ!";d.text((W/2,1275),s,font=fit(s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["રેન્જ આઈજી નિર્લિપ્ત રાય જામનગર પહોંચ્યા","ત્રણ સર્કલ અને એરફોર્સ રોડ પર સમીક્ષા","એસપી ડો. રવિ મોહન સૈની સાથે રહ્યા"]):
    y=1415+i*80;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
s="થર્ટી ફર્સ્ટ પહેલાં સુરક્ષા સમીક્ષા";f=F(46,0);pill(W/2,1665,96,s,f,DK)
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Jamnagar_IG_Visit_WhatsApp_plate.jpg",quality=94)
