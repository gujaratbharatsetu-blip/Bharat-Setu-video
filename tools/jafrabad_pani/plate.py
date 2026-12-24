from thumb import *
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
b=Image.open("src/p14.jpg").convert("RGB");w,h=1000,640;r=w/b.width;b=b.resize((w,int(b.height*r)),Image.LANCZOS);ph=ImageEnhance.Brightness(b.crop((0,200,w,200+h))).enhance(1.12)
m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m)
def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
f=F(40,0);w0=d.textlength(PLC,f)+50;d.rounded_rectangle((60,352,60+w0,428),12,fill=RED);d.text((60+w0/2,393),PLC,font=f,fill="white",anchor="mm")
s="15 દિવસે એક વાર પાણી!";d.text((W/2,1125),s,font=fit(s,130,W-80),fill=RED,anchor="mm");s="હવે નળમાં પાણી કે હવા?";d.text((W/2,1270),s,font=fit(s,110,W-90),fill=DK,anchor="mm")
for i,s in enumerate(["પીપળીકાંઠામાં 1.35 કરોડની નવી પાઇપલાઇન","ધાતરવડી લાઇનનું સમારકામ, નવા વાલ્વ","પાલિકાનો દાવો: નિયમિત પાણી મળશે"]):
    y=1400+i*80;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
f=F(46);w=d.textlength(RN,f)+50;x=(W-150-w)/2;y=1650;d.rounded_rectangle((x,y,x+150+w,y+100),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+100),14,fill=RED);d.text((x+75,y+53),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+52),RN,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Jafrabad_Pani_WhatsApp_plate.jpg",quality=94)
