from thumb import *
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((360,275),Image.LANCZOS);im.paste(L,((W-L.width)//2,40),L)
a=cv2.imread("p2.jpg")[25:825,0:1055];a=cv2.fastNlMeansDenoisingColored(a,None,4,6,5,15);b=Image.fromarray(a[...,::-1]);w,h=940,713;b=b.resize((w,h),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,70,2));m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(b,(70,380),m)
f=F(48,0);s="નવાગઢ, જેતપુર, જિલ્લો રાજકોટ";w1=d.textlength(s,f)+60;x=(W-w1)/2;d.rounded_rectangle((x,1050,x+w1,1136),12,fill=RED);d.text((W/2,1096),s,font=f,fill="white",anchor="mm")
s="અણધારી વિદાય";d.text((W/2,1225),s,font=fit(d,s,150,W-100),fill=RED,anchor="mm");s="અતુલ ગોરધનભાઈ ગોહિલ (41 વર્ષ)";d.text((W/2,1345),s,font=fit(d,s,72,W-110),fill=DK,anchor="mm")
for i,s in enumerate(["ચાલતા ચાલતા છાતીમાં દુખાવો, ત્યાં જ ઢળી પડ્યા","હાર્ટ એટેકના કારણે અવસાન થયું","છાતીમાં દુખાવો થાય તો તરત 108 પર ફોન કરો"]):
    y=1440+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
w=240+d.textlength("ચિરાગ સોલંકી, જેતપુર",F(46));rep(d,(W-w)/2,1676)
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Jetpur_Atul_Gohil.jpg",quality=94);im.resize((540,960)).save("t.jpg")
