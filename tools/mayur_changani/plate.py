# WhatsApp status news plate 1080x1920
from PIL import Image,ImageDraw,ImageFilter
from jb import R,F,DK,GR
RED=(190,14,28);W,H=1080,1920
b=Image.open("raw/M3V.jpg").convert("RGB");b=b.resize((W,int(b.height*W/b.width)));im=Image.new("RGB",(W,H),"white");im.paste(b.crop((0,250,W,1450)),(0,150))
fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,220)),(0,900));ImageDraw.Draw(fd).rectangle((0,1120,W,H),fill=255);im.paste((255,255,255),mask=fd)
d=ImageDraw.Draw(im);d.rectangle((0,0,W,150),fill="white");d.rectangle((0,150,W,158),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((330,250));g=Image.new("L",(W,H));g.paste(L.getchannel("A"),(W-L.width-24,14));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(W-L.width-24,14),L)
d.text((40,78),"23 ડિસેમ્બર 2026",font=F(46,0),fill=GR,anchor="lm")
d.rounded_rectangle((40,190,420,268),12,fill=RED);d.text((230,231),"ભરૂચ, મહુવા",font=F(46,0),fill="white",anchor="mm")
def fit(s,z,m,k=1):
    while d.textlength(s,F(z,k))>m:z-=2
    return F(z,k)
d.text((W/2,1130),"ખેડૂતપુત્રને જામીન!",font=fit("ખેડૂતપુત્રને જામીન!",150,1000),fill=RED,anchor="mm",stroke_width=8,stroke_fill="white")
d.text((W/2,1258),"મયુર ચાંગણીને મળ્યાના અહેવાલ",font=fit("મયુર ચાંગણીને મળ્યાના અહેવાલ",68,990),fill=DK,anchor="mm")
y=1335
for s in("વાલનેરમાં પાવરગ્રીડની લાઇનનો વિરોધ, પછી ધરપકડ","ફરિયાદી ખુદ હાંસોટ પોલીસ","મયુરનો આક્ષેપ: ફરિયાદ ખોટી છે","વકીલ: તોસેફ ખાન પઠાણ"):
    d.rounded_rectangle((50,y,W-50,y+84),14,fill=(245,245,247));d.rounded_rectangle((50,y,64,y+84),7,fill=RED);d.text((92,y+44),s,font=fit(s,48,880,0),fill=DK,anchor="lm");y+=98
d.text((W/2,1760),"આરોપ હજી સાબિત થયા નથી  |  સ્ત્રોત: ETV Bharat, અકિલા, YouTube",font=fit("આરોપ હજી સાબિત થયા નથી  |  સ્ત્રોત: ETV Bharat, અકિલા, YouTube",32,1000,0),fill=GR,anchor="mm")
d.rectangle((0,1810,W,H),fill=RED);d.text((W/2,1868),"ફોલો કરો: ભારત સેતુ ન્યૂઝ",font=F(62,0),fill="white",anchor="mm");im.save("BharatSetu_Mayur_Changani_WhatsApp_Status.jpg",quality=93)
