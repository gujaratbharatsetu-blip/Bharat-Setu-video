src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read().split("DR=Image.open")[0];exec(src)
def small(d,x,y,s,an="lm"): d.text((x,y),s,font=F(28,0),fill="white",anchor=an,stroke_width=4,stroke_fill=(20,20,26))
def desk(d,x,y,c=0,z=1.):
    f,g=F(44*z,0),F(50*z);n="ભારત સેતુ ન્યૂઝ ડેસ્ક";a=d.textlength("અહેવાલ",f)+46*z;w=a+d.textlength(n,g)+54*z;h=108*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");d.text((x+a+(w-a)/2,y+h/2+3),n,font=g,fill=DK,anchor="mm")
LR="g/lioness_roar_vivek_doshi.jpg"
def cctv(w,h,cx=.478,cy=.482,z=6.2,n="f41.png"):
    p=Image.open(n).convert("RGB");cw=p.width/z;ch=cw*h/w;x,y=cx*p.width-cw/2,cy*p.height-ch/2;p=p.crop((int(x),int(y),int(x+cw),int(y+ch))).resize((w,h),Image.LANCZOS);p=en(p,1.15);d=ImageDraw.Draw(p)
    d.ellipse((w*.16,h*.16,w*.84,h*.93),outline="white",width=13);d.ellipse((w*.16+3,h*.16+3,w*.84-3,h*.93-3),outline=RED,width=8);d.rounded_rectangle((12,12,142,58),8,fill=(20,20,26));d.ellipse((24,27,40,43),fill=(235,30,40));d.text((50,36),"CCTV",font=F(32,0),fill="white",anchor="lm");return p
L_="1_YouTube_Long_Morzar_Sinh_Thumbnail.jpg";Cv="2_YouTube_Short_Morzar_Sinh_Cover.jpg";Pl="4_WhatsApp_Plate_Morzar_Sinh.jpg"
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov(LR,1200,H,.51,.63,1.75,1.25),(720,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1010-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    frame(im,cctv(470,330),1400,690,4);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(56,130,"મોરઝર",fit(d,"મોરઝર",190,760),RED);t(62,262,"તા. ધારી, જિ. અમરેલી",F(58,0),DK);t(56,425,"રાતે 3:30 વાગ્યે",fit(d,"રાતે 3:30 વાગ્યે",130,820),DK);t(56,650,"કોણ આવ્યું?",fit(d,"કોણ આવ્યું?",240,900),RED);s="CCTVમાં બધું કેદ!";t(60,825,s,fit(d,s,84,760),GR);desk(d,60,915);small(d,960,1048,"સિંહણ: ફાઇલ ફોટો");im.save(L_,quality=94)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=cov(LR,W,1250,.51,.50,1.45,1.25);im.paste(c,(0,0));fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,200)),(0,1050));ImageDraw.Draw(fd).rectangle((0,1250,W,H),fill=255);im.paste((255,255,255),mask=fd)
    frame(im,cctv(430,310),600,850,4);logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,275,"મોરઝર",F(160),RED,"lm");t(46,400,"તા. ધારી, જિ. અમરેલી",F(52,0),DK,"lm");small(d,40,1150,"સિંહણ: ફાઇલ ફોટો");s="રાતે 3:30 વાગ્યે";t(W/2,1330,s,fit(d,s,130,W-90),DK);s="કોણ આવ્યું?";t(W/2,1510,s,fit(d,s,210,W-90),RED);desk(d,W/2,1665,1);im.save(Cv,quality=94)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov(LR,1000,690,.51,.62,1.35,1.25);frame(p,cctv(420,295),550,355,4,10);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"મોરઝર, તા. ધારી, જિ. અમરેલી",F(42,0));small(d,70,1050,"સિંહણ: ફાઇલ ફોટો")
    s="રાતના સાડા ત્રણે";d.text((W/2,1165),s,font=fit(d,s,96,W-90),fill=DK,anchor="mm");s="ગામમાં બે સિંહ!";d.text((W/2,1300),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["ધારીના મોરઝર ગામે સિંહના આંટાફેરા CCTVમાં કેદ","ગ્રામજનોમાં કુતૂહલ","રાત્રે બહાર નીકળો તો સાવચેતી રાખવા અપીલ"]):
        y=1425+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    desk(d,W/2,1662,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in((L_,0,(1220,686)),(Cv,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
