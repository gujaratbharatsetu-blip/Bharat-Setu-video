src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read().split("DR=Image.open")[0];exec(src)
def small(d,x,y,s,an="lm"): d.text((x,y),s,font=F(28,0),fill="white",anchor=an,stroke_width=4,stroke_fill=(20,20,26))
def desk(d,x,y,c=0,z=1.):
    n,p="રસીદ સુમરા","રિપોર્ટર, અમરેલી";f,g,k=F(44*z,0),F(56*z),F(38*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+64*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.77),p,font=k,fill=RED,anchor="mm")
L_="1_YouTube_Long_Babarkot_Sinh_Thumbnail.jpg";Cv="2_YouTube_Short_Babarkot_Sinh_Cover.jpg";Pl="4_WhatsApp_Plate_Babarkot_Sinh.jpg"
def shot(n,box,w):
    x0,y0,x1,y1=box;p=Image.open(n).convert("RGB").crop(box).resize((w,int(w*(y1-y0)/(x1-x0))),Image.LANCZOS).filter(ImageFilter.UnsharpMask(5,130,2));return en(p,1.12)
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(shot("n.png",(0,268,372,592),1240).resize((1240,1080),Image.LANCZOS),(690,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((830-np.arange(W))/140,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(50,120,"બાબરકોટ",fit(d,"બાબરકોટ",180,720),RED);t(56,240,"તા. જાફરાબાદ, જિ. અમરેલી",F(56,0),DK);t(50,410,"સાવજ સામે",fit(d,"સાવજ સામે",150,720),DK);t(50,640,"ધોકો!",fit(d,"ધોકો!",300,760),RED);s="અંજામ શું આવે?";t(56,840,s,fit(d,s,96,740),GR);desk(d,56,915);im.save(L_,quality=94)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(shot("n.png",(0,157,340,546),W),(0,0));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,160)),(0,1070));ImageDraw.Draw(fd).rectangle((0,1230,W,H),fill=255);im.paste((255,255,255),mask=fd)
    logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,250,"બાબરકોટ",fit(d,"બાબરકોટ",150,680),RED,"lm");t(46,365,"તા. જાફરાબાદ, જિ. અમરેલી",F(50,0),DK,"lm");s="સાવજ સામે";t(W/2,1275,s,fit(d,s,150,W-90),DK);s="ધોકો!";t(W/2,1470,s,fit(d,s,260,W-90),RED);s="અંજામ શું આવે?";t(W/2,1630,s,F(84),GR);desk(d,W/2,1710,1);im.save(Cv,quality=94)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=shot("n.png",(0,322,352,565),1000);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"બાબરકોટ, તા. જાફરાબાદ, જિ. અમરેલી",F(42,0));small(d,70,1050,"વાયરલ વીડિયોનું દૃશ્ય")
    s="ધોળા દિવસે";d.text((W/2,1160),s,font=fit(d,s,96,W-90),fill=DK,anchor="mm");s="સાવજ સામે ધોકો!";d.text((W/2,1290),s,font=fit(d,s,165,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["સિંહની પજવણીનો વીડિયો વાયરલ","વન્યજીવ પ્રેમીઓમાં રોષ","અહેવાલો મુજબ વનવિભાગની તપાસ શરૂ"]):
        y=1415+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    desk(d,W/2,1638,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in((L_,0,(1220,686)),(Cv,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
