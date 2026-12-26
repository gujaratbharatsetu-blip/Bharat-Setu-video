from thumb import *
W,H=1080,1920
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,370,280,355,38)
p=cut(PU,0,1230,1472,1000,1000,680);put(p,JP,560,430,680);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,679),26,fill=255);im.paste(p,(40,380),m);d=ImageDraw.Draw(im)
f=F(48,0);s="લીલીયા, જિ. અમરેલી";w=d.textlength(s,f)+56;d.rounded_rectangle((60,342,60+w,428),12,fill=RED);d.text((60+w/2,388),s,font=f,fill="white",anchor="mm")
nm(d,790,985,44)
s="ખાડો કોનો?";d.text((W/2,1160),s,font=fit(d,s,112,W-90),fill=DK,anchor="mm");s="ભોગ કોનો?";d.text((W/2,1318),s,font=fit(d,s,172,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["પાણીની લાઇનના ખાડામાં બાઈક સાથે બે જણા ખાબક્યા","બંનેને સામાન્ય ઈજા, લોકોએ બહાર કાઢ્યા","રાત્રે આડશ નહોતી: સ્થાનિકોનો આક્ષેપ"]):
    y=1450+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1652,1.,1);d.rectangle((0,H-115,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-55),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Liliya_Khado.jpg",quality=94)
