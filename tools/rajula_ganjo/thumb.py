from desk import *
L_="1_YouTube_Long_Rajula_Ganjo_Thumbnail.jpg";Cv="2_YouTube_Short_Rajula_Ganjo_Cover.jpg";Pl="4_WhatsApp_Plate_Rajula_Ganjo.jpg"
MN=Image.open("man.png")
def cov(n,w,h,cx,cy,z=1.,b=1.05):
    p=Image.open(n).convert("RGB");k=max(w/p.width,h/p.height)*z;cw,ch=w/k,h/k;x=min(max(0,cx*p.width-cw/2),p.width-cw);y=min(max(0,cy*p.height-ch/2),p.height-ch);return en(p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS),b)
def man(im,h,x,y):
    p=MN.resize((int(MN.width*h/MN.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.18).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p)
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("riksha.jpg",800,H,.5,.42),(1120,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1290-np.arange(W))/170,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
man(im,960,770,H-960+20);logo(im,310,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,125,"રાજુલા",fit(d,"રાજુલા",210,720),RED);t(56,262,"જિ. અમરેલી",F(60,0),DK);t(50,420,"રિક્ષામાં",fit(d,"રિક્ષામાં",160,700),DK);s="શું હતું?";t(50,625,s,fit(d,s,235,790),RED);s="ચેકિંગમાં ભાગ્યો!";t(56,810,s,fit(d,s,84,740),GR);desk(d,56,905);im.save(L_,quality=94)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("riksha.jpg",W,1200,.5,.40),(0,0));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,140)),(0,1060));ImageDraw.Draw(fd).rectangle((0,1200,W,H),fill=255);im.paste((255,255,255),mask=fd);g=Image.new("L",(W,H));g.paste(ImageOps.invert(Image.linear_gradient("L")).resize((W,520)) if 0 else Image.linear_gradient("L").transpose(Image.FLIP_TOP_BOTTOM).resize((W,520)),(0,0));im.paste((255,255,255),mask=g)
man(im,760,240,470);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,60)),(0,1150));ImageDraw.Draw(fd).rectangle((0,1210,W,H),fill=255);im.paste((255,255,255),mask=fd)
logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,260,"રાજુલા",F(170),RED,"lm");t(46,385,"જિ. અમરેલી",F(56,0),DK,"lm");s="રિક્ષામાં";t(W/2,1290,s,fit(d,s,150,W-90),DK);s="શું હતું?";t(W/2,1475,s,fit(d,s,230,W-90),RED);s="ચેકિંગમાં ભાગ્યો!";t(W/2,1630,s,F(84),GR);desk(d,W/2,1710,1);im.save(Cv,quality=94)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("riksha.jpg",1000,690,.5,.42);man(p,640,230,70);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"રાજુલા, જિ. અમરેલી",F(42,0))
s="ચેકિંગ વખતે દોટ મૂકી, પણ...";d.text((W/2,1160),s,font=fit(d,s,80,W-90),fill=DK,anchor="mm");s="રિક્ષામાં ગાંજો!";d.text((W/2,1290),s,font=fit(d,s,165,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["ઊનાથી ગાંજો આપવા આવેલો આરોપી ઝડપાયો","કુલ ₹43 હજારનો ગાંજો જપ્ત","એકની અટકાયત, એક મહિલા ફરાર"]):
    y=1415+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
desk(d,W/2,1638,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((L_,0,(1220,686)),(Cv,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
