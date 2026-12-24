src=open("/home/claude/th.py").read().split("bg0=")[0];exec(src)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
b=Image.open("f8235.png").convert("RGB");h=640;w=W-80;r=max(w/b.width,h/b.height);b=b.resize((int(b.width*r)+1,int(b.height*r)+1),Image.LANCZOS);x=int((b.width-w)*.35);ph=b.crop((x,(b.height-h)//2,x+w,(b.height-h)//2+h))
ph=Image.blend(ph,Image.new("RGB",ph.size,"white"),.12);hh=560;p=P.resize((int(P.width*hh/P.height),hh),Image.LANCZOS);px,py=w-p.width+70,h-hh
g=Image.new("L",ph.size);g.paste(p.getchannel("A"),(px,py));ph.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda q:int(q*.6)));ph.paste(p,(px,py),p)
k=330;B=Image.open("f8246.png").convert("RGB").crop((150,0,628,478));B=ImageEnhance.Color(B).enhance(1.25).resize((k,k),Image.LANCZOS);cm=Image.new("L",(k*2,k*2));ImageDraw.Draw(cm).ellipse((0,0,k*2-1,k*2-1),fill=255);ph.paste((255,255,255),(18,158),cm.resize((k+20,k+20)));ph.paste(B,(28,168),cm.resize((k,k),Image.LANCZOS))
m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m)
def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(cx,y,h,s,f,fill,col="white"): w=d.textlength(s,f)+50;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill=fill);d.text((cx,y+h/2+3),s,font=f,fill=col,anchor="mm")
f=F(40,0);w0=d.textlength("લાદી રોડ, જેતપુર",f)+50;pill(60+w0/2,352,76,"લાદી રોડ, જેતપુર",f,RED)
f=F(32,0);s="ધારાસભ્ય જયેશભાઈ રાદડિયા, ફાઇલ ફોટો";w1=d.textlength(s,f)+36;d.rounded_rectangle((58,966,58+w1,1018),10,fill=(20,20,26));d.text((58+w1/2,994),s,font=f,fill="white",anchor="mm")
s="નળમાં લાલ પાણી!";d.text((W/2,1125),s,font=fit(s,120,W-90),fill=DK,anchor="mm");s="સાહેબ, એક ગ્લાસ?";d.text((W/2,1275),s,font=fit(s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["15 દિવસથી નળમાં લાલ, ગંદું પાણી","પીવાનું પાણી ટેન્કરથી વેચાતું","માંગ: તાત્કાલિક શુદ્ધ પાણી આપો"]):
    y=1415+i*80;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
f=F(46);n="ચિરાગ સોલંકી";w=d.textlength(n,f)+50;x=(W-150-w)/2;y=1660;d.rounded_rectangle((x,y,x+150+w,y+100),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+100),14,fill=RED);d.text((x+75,y+53),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+52),n,font=f,fill=DK,anchor="mm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("4_WhatsApp_Plate_Jetpur_LadiRoad.jpg",quality=94)
