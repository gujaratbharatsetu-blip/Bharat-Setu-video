src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read().split("DR=Image.open")[0].replace("BharatSetu_Logo_MerryChristmas_SantaHat.png","bharat_setu_logo.png");exec(src)
def desk(d,x,y,c=0,z=1.):
    n,p="ઇન્દ્રજીત સાયરીયા","રિપોર્ટર";f,g,k=F(44*z,0),F(52*z),F(38*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+60*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.77),p,font=k,fill=RED,anchor="mm")
L_="1_YouTube_Long_Dhoraji_King_Thumbnail.jpg";Cy="2_YouTube_Short_Dhoraji_King_Cover.jpg";Ci="3_Instagram_Dhoraji_King_Cover.jpg";Pl="4_WhatsApp_Plate_Dhoraji_King.jpg"
_s=Image.open("srk.png").convert("RGBA");_a=_s.getchannel("A").point(lambda v:0 if v<40 else min(255,int((v-40)*1.19)));_c=en(_s.convert("RGB"),1.22);_c.putalpha(_a)
def srk(h,fade=0):
    q=_c.resize((int(_c.width*h/_c.height),h),Image.LANCZOS)
    if fade: a=np.array(q.getchannel("A")).astype(float)*np.clip(np.arange(h)/(h*.13),0,1)[:,None]**.8;q.putalpha(Image.fromarray(a.astype(np.uint8)))
    return q
def cl(n,box,w,b=1.5): p=Image.open(n).convert("RGB").crop(box);return en(p.resize((w,int(w*p.height/p.width)),Image.LANCZOS),b)
FT=("f1.png",(290,150,720,434))
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");p=srk(1090);im.paste(p,(W-p.width+390,-6),p)
    m=np.zeros((H,W),np.uint8);m[:]=np.clip((900-np.arange(W))/170,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m));logo(im,330,-20,14)
    d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(50,120,"ધોરાજી",fit(d,"ધોરાજી",190,640),RED);t(700,140,"જિ. રાજકોટ",F(56,0),DK);t(50,325,"'KING' પોસ્ટર",fit(d,"'KING' પોસ્ટર",130,860),DK);t(50,535,"પગ નીચે!",fit(d,"પગ નીચે!",240,880),RED)
    frame(im,cl(*FT,560),50,665,-2);d=ImageDraw.Draw(im);t(640,740,"શાહરૂખે",F(100),DK);t(640,865,"શું કર્યું?",F(100),RED);desk(d,650,925,0,.95);im.save(L_,quality=94)
    for fn in(Cy,Ci):
        W,H=1080,1920;im=Image.new("RGB",(W,H),"white");p=srk(900,1);im.paste(p,((W-p.width)//2+20,430),p);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,130)),(0,1090));ImageDraw.Draw(fd).rectangle((0,1220,W,H),fill=255);im.paste((255,255,255),mask=fd)
        logo(im,300,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
        t(40,270,"ધોરાજી",fit(d,"ધોરાજી",190,680),RED,"lm");t(46,395,"જિ. રાજકોટ",F(56,0),DK,"lm");s="'KING' પોસ્ટર";t(W/2,1245,s,fit(d,s,130,W-90),DK);s="પગ નીચે!";t(W/2,1450,s,fit(d,s,230,W-90),RED);t(W/2,1600,"શાહરૂખે શું કર્યું?",F(100),GR);desk(d,W/2,1700,1);im.save(fn,quality=94)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,340,365,36)
    p=srk(640,1);im.paste(p,(210,370),p);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,60)),(0,955));ImageDraw.Draw(fd).rectangle((0,1010,W,H),fill=255);im.paste((255,255,255),mask=fd);frame(im,cl(*FT,470),24,600,-3);d=ImageDraw.Draw(im);pill(d,50,345,78,"ધોરાજી, જિ. રાજકોટ",F(42,0))
    s="'KING' સામે ધોરાજીમાં વિરોધ";d.text((W/2,1080),s,font=fit(d,s,86,W-80),fill=DK,anchor="mm");s="વિવાદિત દૃશ્ય હટાવાયું!";d.text((W/2,1220),s,font=fit(d,s,140,W-80),fill=RED,anchor="mm")
    for i,s in enumerate(["બજરંગ દળ અને VHPએ બહિષ્કારનું એલાન કર્યું","આક્ષેપ: દુર્ગાપૂજાના દૃશ્યથી લાગણી દુભાઈ","એડવોકેટ અમિતા સચદેવાની કાનૂની નોટિસ","શાહરૂખ ખાન: દૃશ્ય હટાવી દીધું છે"]):
        y=1350+i*72;d.ellipse((60,y-11,82,y+11),fill=RED);d.text((106,y+3),s,font=fit(d,s,50,W-160,0),fill=GR,anchor="lm")
    desk(d,W/2,1645,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in((L_,0,(1220,686)),(Cy,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
