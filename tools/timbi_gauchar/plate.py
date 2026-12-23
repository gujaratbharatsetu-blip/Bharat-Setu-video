exec(open("thumb.py").read().split("W,H=1920,1080;S=")[0])
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");k=K(im);k.d.rectangle((0,0,W,16),fill=RED);k.logo(W//2-190,50,380);d=k.d
S=Image.open("src/p857.png").convert("RGB").crop((300,330,1200,985));ph=cover(S,W-80,680,.5,.3);m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,ph.width-1,ph.height-1),26,fill=255);im.paste(ph,(40,375),m)
f=F(32,0);t="આવેદનપત્ર આપતા ટીંબીના આગેવાનો";w=tl(t,f)+36;d.rounded_rectangle((58,983,58+w,1037),10,fill=(20,20,26));d.text((58+w/2,1011),t,font=f,fill="white",anchor="mm")
k.tag(W-40-tl("ટીંબી, જાફરાબાદ",F(40,0))-50,340,74,40)
k.t(W/2,1140,"ગૌચર ગાયનું,",k.fit("ગૌચર ગાયનું,",125,W-90),DK,"mm",0);k.t(W/2,1290,"રાજ બાવળનું!",k.fit("રાજ બાવળનું!",155,W-90),RED,"mm",0)
for i,s in enumerate(["ગૌચરમાં પરદેશી બાવળ, ચરિયાણની તંગી","સિંહ-દીપડાની અવરજવર, એમ રજૂઆત","બાવળ હટાવવા પત્ર કોણે લખ્યો?"]):
    y=1425+i*82;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=k.fit(s,54,W-170,0),fill=GR,anchor="lm")
k.rp(W/2,1665,100,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=k.fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Timbi_Gauchar_WhatsApp_plate.jpg",quality=94)
