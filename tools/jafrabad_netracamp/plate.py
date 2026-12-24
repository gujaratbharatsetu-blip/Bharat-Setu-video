from thumb_base import *
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED)
L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((380,290),Image.LANCZOS);im.paste(L,((W-L.width)//2,46),L)
w,h=W-80,640;b=Image.open("bg.png").convert("RGB");r=max(w/b.width,h/b.height);b=b.resize((int(b.width*r)+1,int(b.height*r)+1),Image.LANCZOS);y0=int((b.height-h)*.75);ph=Image.blend(b.crop(((b.width-w)//2,y0,(b.width-w)//2+w,y0+h)).filter(ImageFilter.GaussianBlur(2)),Image.new("RGB",(w,h),"white"),.45)
def put(P,hh,x):
    q=P.resize((int(P.width*hh/P.height),hh),Image.LANCZOS);g=Image.new("L",ph.size);g.paste(q.getchannel("A"),(x,h-hh));ph.paste((40,40,48),mask=g.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*.6)));ph.paste(q,(x,h-hh),q)
put(BM,600,-10);put(HS,575,w-565)
m=Image.new("L",ph.size);ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,390),m)
def fit(s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(cx,y,h,s,f,fill,col="white"): w=d.textlength(s,f)+50;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill=fill);d.text((cx,y+h/2+3),s,font=f,fill=col,anchor="mm")
f=F(40,0);w0=d.textlength("જાફરાબાદ, અમરેલી",f)+50;pill(60+w0/2,352,76,"જાફરાબાદ, અમરેલી",f,RED)
def nm(cx,y,s,r_):
    a,b_=F(42),F(29,0);w_=max(d.textlength(s,a),d.textlength(r_,b_))+44;d.rounded_rectangle((cx-w_/2,y,cx+w_/2,y+98),12,fill="white",outline=(205,205,210),width=3);d.rectangle((cx-w_/2,y+8,cx-w_/2+9,y+90),fill=RED);d.text((cx+4,y+34),s,font=a,fill=RED,anchor="mm");d.text((cx+4,y+75),r_,font=b_,fill=DK,anchor="mm")
nm(270,958,"ભરતભાઈ મેર","બક્ષીપંચ મોરચા ઉપપ્રમુખ");nm(770,958,"હીરાભાઈ સોલંકી","ધારાસભ્ય, રાજુલા")
s="આંખનું ઓપરેશન મફત!";d.text((W/2,1165),s,font=fit(s,130,W-90),fill=RED,anchor="mm");s="જાફરાબાદમાં નિઃશુલ્ક નેત્ર કેમ્પ";d.text((W/2,1300),s,font=fit(s,90,W-100),fill=DK,anchor="mm")
for i,s in enumerate(["24 ડિસેમ્બર, નગરપાલિકા ટાઉનહોલ","વિરનગર આંખની હોસ્પિટલના તબીબોએ તપાસ કરી","જરૂરિયાતમંદોને દવા અને નેત્રમણિ નિઃશુલ્ક","મોટી સંખ્યામાં દર્દીઓએ લાભ લીધો"]):
    y=1430+i*84;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(s,54,W-170,0),fill=GR,anchor="lm")
d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(s,50,W-80,0),fill="white",anchor="mm")
im.save("BharatSetu_Jafrabad_NetraCamp_WhatsApp_plate.jpg",quality=94)
