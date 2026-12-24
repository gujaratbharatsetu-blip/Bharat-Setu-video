exec(open("tl.py").read())
P=Image.open("bapu_cut.png");m=P.getchannel("A");ImageDraw.Draw(m).polygon([(1060,635),(1106,730),(1146,850),(1178,950),(1212,1052),(1260,1052),(1260,600)],fill=0);P.putalpha(m);P=P.crop(P.getbbox());P=ImageEnhance.Contrast(ImageEnhance.Color(P).enhance(1.08)).enhance(1.05)
BG=Image.open("bg.png").convert("RGB")
def bg(W,H,al,b=2): r=max(W/BG.width,H/BG.height);q=BG.resize((int(BG.width*r)+1,int(BG.height*r)+1),Image.LANCZOS);x=(q.width-W)//2;return Image.blend(q.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(b)),Image.new("RGB",(W,H),"white"),al)
REP="નયનભાઈ રાવરાણી"
def strip(d,x,y,h=100):
    f=F(46);w=d.textlength(REP,f)+50
    if x<0: x=(d.im.size[0]-150-w)/2
    d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),REP,font=f,fill=DK,anchor="mm")
if __name__=="__main__":
    W,H=1920,1080;im=bg(W,H,.18);m=np.zeros((H,W),np.uint8);m[:]=np.clip((1330-np.arange(W))/520,0,1)*244;im.paste((255,255,255),mask=Image.fromarray(m))
    w=930;h=int(P.height*w/P.width);paste(im,P,W-w+10,H-h+20,w);logo(im,290,220,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    s="ચોકી સોરઠ";t(54,170,s,fit(d,s,240,960),RED);s="તાલુકો અને જિલ્લો: જૂનાગઢ";t(60,335,s,fit(d,s,62,900,0),GR)
    s="લગ્ન બાકી,";t(56,500,s,fit(d,s,170,900),DK);s="કરિયાવર હાજર!";t(56,680,s,fit(d,s,170,950),RED)
    f=F(74);s="દીકરીઓ કેટલી?";pill(d,58+(d.textlength(s,f)+54)/2,800,116,s,f,RED);strip(d,58,950);im.save(f"BharatSetu_{N}_thumbnail_16x9.jpg",quality=93)
    W,H=1080,1920;im=bg(W,H,.25);w=1040;h=int(P.height*w/P.width);paste(im,P,20,460,w);fade(im,(0,1130,W,1330));d=ImageDraw.Draw(im);d.rectangle((0,1330,W,H),fill="white")
    m=np.zeros((H,W),np.uint8);m[:]=(np.clip((620-np.arange(H))/180,0,1)*225)[:,None];q=Image.new("RGB",(W,H),"white");mm=Image.fromarray(m);pa=Image.new("L",(W,H));pa.paste(P.resize((w,h)).getchannel("A"),(20,460));im.paste(q,mask=Image.composite(Image.new("L",(W,H)),mm,pa));logo(im,280,212,-24,205);d=ImageDraw.Draw(im)
    s="ચોકી સોરઠ";d.text((40,300),s,font=fit(d,s,170,710),fill=RED,anchor="lm",stroke_width=8,stroke_fill="white");s="તાલુકો અને જિલ્લો: જૂનાગઢ";d.text((44,410),s,font=fit(d,s,54,700,0),fill=GR,anchor="lm",stroke_width=6,stroke_fill="white")
    s="લગ્ન બાકી,";d.text((W/2,1345),s,font=fit(d,s,150,W-90),fill=DK,anchor="mm",stroke_width=9,stroke_fill="white");s="કરિયાવર હાજર!";d.text((W/2,1505),s,font=fit(d,s,170,W-80),fill=RED,anchor="mm");s="દીકરીઓ કેટલી?";d.text((W/2,1640),s,font=fit(d,s,86,W-110),fill=GR,anchor="mm");strip(d,-1,1715);im.save(f"BharatSetu_{N}_cover_9x16.jpg",quality=93)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((340,260),Image.LANCZOS);im.paste(L,((W-L.width)//2,36),L)
    w,h=1000,640;r=max(w/BG.width,h/BG.height);b=BG.resize((int(BG.width*r)+1,int(BG.height*r)+1),Image.LANCZOS);x=(b.width-w)//2;ph=Image.blend(b.crop((x,0,x+w,h)),Image.new("RGB",(w,h),"white"),.1);paste(ph,P,390,60,620);m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),26,fill=255);im.paste(ph,(40,340),m);d=ImageDraw.Draw(im)
    s="ચોકી સોરઠ";d.text((W/2,1098),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm");s="તાલુકો અને જિલ્લો: જૂનાગઢ";d.text((W/2,1212),s,font=fit(d,s,54,W-90,0),fill=GR,anchor="mm");s="લગ્ન બાકી, કરિયાવર હાજર!";d.text((W/2,1315),s,font=fit(d,s,120,W-80),fill=DK,anchor="mm")
    for i,s in enumerate(["શ્રી ભક્તિધામ આશ્રમ: પાંચમો સમૂહ લગ્નોત્સવ","1 જાન્યુઆરી: લોકડાયરો","2 જાન્યુઆરી, શનિવાર: સમૂહ લગ્ન"]):
        y=1425+i*78;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,54,W-170,0),fill=GR,anchor="lm")
    strip(d,-1,1660);d.rectangle((0,H-110,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-53),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"BharatSetu_{N}_WhatsApp_plate.jpg",quality=94)
    o=Image.new("RGB",(2060,700),"white");x=0
    for n,w in(("thumbnail_16x9",1244),("cover_9x16",394),("WhatsApp_plate",394)): o.paste(Image.open(f"BharatSetu_{N}_{n}.jpg").resize((w,700)),(x,0));x+=w+12
    o.save("tt.jpg",quality=92)
