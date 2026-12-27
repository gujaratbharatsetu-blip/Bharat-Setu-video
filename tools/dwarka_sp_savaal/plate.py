exec("\n".join(open("thumb.py").read().split("\n")[:5]))
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,340,370,34)
p=cov(TM,1000,740,.42,.36,1.0);h=690;w=int(RH.width*h/RH.height);man(p,h,1000-w+40,740-h+10);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,739),26,fill=255);im.paste(p,(40,380),m);d=ImageDraw.Draw(im);pill(d,60,342,80,"દ્વારકા, જિ. દેવભૂમિ દ્વારકા",F(42,0))
s="24 કલાકમાં FIR!";d.text((W/2,1195),s,font=fit(d,s,92,W-90),fill=DK,anchor="mm");s="મોટા માણસ પર કેમ નહીં?";d.text((W/2,1320),s,font=fit(d,s,140,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["મંદિરમાં વીડિયો ઉતારવા બદલ રાહુલભાઈ સામે ગુનો","24 કલાકમાં જ FIR થઈ: રાહુલભાઈનો દાવો","હવે દ્વારકા SPને સીધો સવાલ, જવાબની રાહ"]):
    y=1435+i*80;d.ellipse((60,y-11,82,y+11),fill=RED);d.text((106,y+3),s,font=fit(d,s,50,W-150,0),fill=GR,anchor="lm")
s="કાયદો ગુનો જોઈને ચાલે છે, કે માણસ જોઈને?";d.text((W/2,1715),s,font=fit(d,s,60,W-90),fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save("4_WhatsApp_Plate_Dwarka_SP_Savaal.jpg",quality=94)
