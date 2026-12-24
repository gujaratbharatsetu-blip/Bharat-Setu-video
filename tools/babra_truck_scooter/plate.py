from thumb import *
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,380,290,350,46)
w,h=1000,640;ph=bgd(w,h,.45);paste(ph,TR,-30,60,800);paste(ph,P,500,150,540);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m);d=ImageDraw.Draw(im)
f=F(42,0);s="બાબરા, અમરેલી";pill(d,60+(d.textlength(s,f)+54)/2,352,78,s,f,RED)
s="બાબરાના દયારામ સર્કલે";d.text((W/2,1125),s,font=fit(d,s,110,W-90),fill=DK,anchor="mm");s="વળાંકમાં ટક્કર!";d.text((W/2,1275),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["ટ્રક અને સ્કૂટર વચ્ચે અકસ્માત","અરવિંદભાઈ મુળીયા અને પત્ની કાન્તાબેનને ઇજા","પતિ-પત્નીને સારવાર અર્થે ખસેડાયાં"]):
    y=1425+i*84;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,56,W-170,0),fill=GR,anchor="lm")
pill(d,W/2,1670,96,"વળાંકમાં સાચવજો!",F(50,0),DK)
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"BharatSetu_{N}_WhatsApp_plate.jpg",quality=94)
