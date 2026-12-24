src=open("thumb.py").read().split("def bez")[0];exec(src)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
b=Image.open("f8332_2.png").convert("RGB");w,h=1000,590;b=b.resize((int(b.width*h/b.height),h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2));b=b.crop((20,0,20+w,h));m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(b,(40,400),m)
def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
f=F(44,0);s="જેતપુર, જિલ્લો રાજકોટ";w1=d.textlength(s,f)+56;d.rounded_rectangle((60,362,60+w1,442),12,fill=RED);d.text((60+w1/2,405),s,font=f,fill="white",anchor="mm")
d.text((W/2,1085),"પતંગ કોઈનો,",font=fit("પતંગ કોઈનો,",140,W-90),fill=GR,anchor="mm");d.text((W/2,1250),"ટાંકા ગૌરવને!",font=fit("ટાંકા ગૌરવને!",180,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["12 વર્ષનો વિદ્યાર્થી સ્કૂલેથી ઘરે જતો હતો","બાપુની વાડીમાં પતંગની દોરી હાથમાં વાગી","સરકારી હોસ્પિટલમાં ટાંકા લેવા પડ્યા"]):
    y=1410+i*80;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
f=F(46);n="ચિરાગ સોલંકી";w=d.textlength(n,f)+50;x=(W-150-w)/2;y=1660;d.rounded_rectangle((x,y,x+150+w,y+100),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+100),14,fill=RED);d.text((x+75,y+53),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+52),n,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Jetpur.jpg",quality=94)
