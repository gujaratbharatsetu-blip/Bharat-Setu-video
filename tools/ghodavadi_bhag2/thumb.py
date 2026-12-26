src=open("/home/claude/repo/tools/rajkot_zoo_dipdo/thumb.py").read().split("DR=Image.open")[0];exec(src)
MAN=Image.open("man_cut.png").convert("RGBA");MAN=MAN.crop(MAN.getbbox())
JEEP="/mnt/user-data/uploads/bd31c3f7-image.jpg"
def man(im,w,x,y):
    p=MAN.resize((w,int(MAN.height*w/MAN.width)),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.05).split(),a));g=Image.new("L",im.size);g.paste(a,(x,y))
    im.paste((20,20,26),mask=g.filter(ImageFilter.GaussianBlur(22)).point(lambda v:int(v*.5)));im.paste("white",mask=g.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.height
def rj(d,x,y,c=0,z=1.):
    n,p="રજાક નાયા","જિલ્લા પત્રકાર, ગીર સોમનાથ";f,g,k=F(44*z,0),F(50*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=136*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=(200,200,206),width=3);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.76),p,font=k,fill=RED,anchor="mm")
def soft(p,b=4,k=.35): return Image.blend(p.filter(ImageFilter.GaussianBlur(b)),Image.new("RGB",p.size,"white"),k)
L_="1_YouTube_Long_Ghodavadi_Bhag2_Thumbnail.jpg";Cv="2_YouTube_Short_Ghodavadi_Bhag2_Cover.jpg";Pl="4_WhatsApp_Plate_Ghodavadi_Bhag2.jpg"
if __name__=="__main__":
    W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(soft(cov(JEEP,1150,H,.36,.5,1.),3,.25),(770,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1080-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    man(im,930,930,95);logo(im,330,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    t(56,125,"ઘોડાવડી નેસ",fit(d,"ઘોડાવડી નેસ",165,800),RED);t(62,250,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",F(54,0),DK);t(56,425,"ચેરમેન",fit(d,"ચેરમેન",200,800),DK);t(56,635,"કોર્ટમાં!",fit(d,"કોર્ટમાં!",240,850),RED);s="પણ બચ્ચાં ક્યાં છે?";t(60,815,s,fit(d,s,88,830),GR);rj(d,60,905);im.save(L_,quality=94)
    W,H=1080,1920;im=Image.new("RGB",(W,H),"white");c=soft(cov(JEEP,W,1300,.36,.5,1.),3,.25);im.paste(c,(0,0));man(im,900,90,455);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,170)),(0,1090));ImageDraw.Draw(fd).rectangle((0,1260,W,H),fill=255);im.paste((255,255,255),mask=fd)
    logo(im,290,-24,205);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
    t(40,265,"ઘોડાવડી નેસ",fit(d,"ઘોડાવડી નેસ",140,690),RED,"lm");t(46,385,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",fit(d,"તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",50,690,0),DK,"lm");s="ચેરમેન કોર્ટમાં!";t(W/2,1345,s,fit(d,s,165,W-80),RED);s="પણ બચ્ચાં ક્યાં છે?";t(W/2,1510,s,fit(d,s,100,W-90),DK);rj(d,W/2,1625,1);im.save(Cv,quality=94)
    im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,340,370,34);p=soft(cov(JEEP,1000,680,.36,.5,1.),3,.25);man(p,700,150,40);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,p.width-1,p.height-1),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"ઘોડાવડી નેસ, તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",F(38,0))
    s="સિંહબાળ કેસ: જામીનનો ફેંસલો";d.text((W/2,1150),s,font=fit(d,s,90,W-90),fill=DK,anchor="mm");s="સોમવાર પર!";d.text((W/2,1285),s,font=fit(d,s,170,W-90),fill=RED,anchor="mm")
    for i,s in enumerate(["બે આરોપી, ત્રણ દિવસના રિમાન્ડ પૂરા","આરોપી ચેરમેન દાનાભાઈ રાતડીયા ફરી કોર્ટમાં","સિંહણ અને બચ્ચાંની હાલત પર વન વિભાગ ચૂપ"]):
        y=1415+i*76;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,W-170,0),fill=GR,anchor="lm")
    rj(d,W/2,1642,1);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(Pl,quality=94)
    o=Image.new("RGB",(2030,700))
    for n,x,s in((L_,0,(1220,686)),(Cv,1232,(393,700)),(Pl,1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
    o.save("tt.jpg",quality=92)
