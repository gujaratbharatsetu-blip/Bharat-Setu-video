import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
q=cv2.imread("couple_cut.png",-1);c=Image.fromarray(cv2.cvtColor(q,cv2.COLOR_BGRA2RGBA));LG=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");gv=Image.open("src/gavel.jpg").convert("RGB")
def halo(im,a,x,y,r,k): g=Image.new("L",im.size);g.paste(a,(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(r)).point(lambda t:min(255,int(t*k))))
def person(im,x,y,w):
    p=c.resize((w,int(w*c.height/c.width)),Image.LANCZOS);halo(im,p.getchannel("A"),x,y,16,1.5);im.paste(p,(x,y),p);return y+p.height
def logo(im,x,y,m): l=LG.copy();l.thumbnail(m,Image.LANCZOS);halo(im,l.getchannel("A"),x,y,9,1.6);im.paste(l,(x,y),l)
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw:z-=2
    return F(z,b)
def tx(d,x,y,s,z,mw,col,an,b=1): d.text((x,y),s,font=fit(d,s,z,mw,b),fill=col,anchor=an,stroke_width=10,stroke_fill="white")
def tag(d,x,y,h,fs,s="રાજકોટ",col=RED): f=F(fs,0);w=d.textlength(s,f)+50;d.rounded_rectangle((x,y,x+w,y+h),12,fill=col);d.text((x+w/2,y+h/2+3),s,font=f,fill="white",anchor="mm")
def rep(d,x,y,cen=None,h=100):
    s="ઇન્દ્રજીત સાયરીયા";f=F(46);w=d.textlength(s,f)+50;x=(cen-w-150)/2 if cen else x
    d.rounded_rectangle((x,y,x+150+w,y+h),14,fill="white",outline=(205,205,210),width=3);d.rounded_rectangle((x,y,x+150,y+h),14,fill=RED);d.text((x+75,y+h/2+3),"અહેવાલ",font=F(38,0),fill="white",anchor="mm");d.text((x+150+w/2,y+h/2+2),s,font=f,fill=DK,anchor="mm")
def bg(W,H):
    im=Image.new("RGB",(W,H),"white");g=np.linspace(0,1,H)[:,None,None];a=(np.array((255,255,255))*(1-g)+np.array((255,226,232))*g)*np.ones((1,W,1));return Image.fromarray(a.astype(np.uint8))
def heart(im,x,y,s):
    f=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109);h=Image.new("RGBA",(140,140));ImageDraw.Draw(h).text((70,70),"❤️",font=f,embedded_color=True,anchor="mm");h=h.resize((s,s),Image.LANCZOS);im.paste(h,(x,y),h)
A=bg(1920,1080);person(A,1025,1080-980,895);logo(A,1920-245,8,(235,178));d=ImageDraw.Draw(A);tag(d,60,50,88,50);tag(d,60+225,50,88,50,"હાઈકોર્ટ",(20,40,110))
tx(d,56,285,"બંધ બારણે",170,860,DK,"lm");tx(d,56,500,"ભક્તિએ શું",230,900,RED,"lm");tx(d,56,705,"કહ્યું?",225,900,RED,"lm");tx(d,60,900,"આખી બાજી પલટાઈ ગઈ!",92,860,GR,"lm");rep(d,60,965);heart(A,620,640,190);A.save("BharatSetu_Rajkot_Manthan_Bhakti_thumbnail_16x9.jpg",quality=93)
B=bg(1080,1920);b=person(B,30,270,1020);
g=np.clip(np.arange(260)/200,0,1)[:,None]*np.ones((1,1080))*255;B.paste((255,240,243),(0,1190,1080,1450),Image.fromarray(g.astype(np.uint8)));B.paste((255,240,243),(0,1450,1080,1920));logo(B,760,205,(290,220));d=ImageDraw.Draw(B);tag(d,50,230,82,44);tag(d,50,325,82,44,"હાઈકોર્ટ",(20,40,110))
tx(d,540,1360,"બંધ બારણે ભક્તિએ",125,1000,DK,"mm");tx(d,540,1510,"શું કહ્યું?",180,1000,RED,"mm");tx(d,540,1668,"આખી બાજી પલટાઈ ગઈ!",84,960,GR,"mm");rep(d,0,1750,1080);B.save("BharatSetu_Rajkot_Manthan_Bhakti_cover_9x16.jpg",quality=93)
P=Image.new("RGB",(1080,1920),"white");d=ImageDraw.Draw(P);d.rectangle((0,0,1080,16),fill=RED);l=LG.copy();l.thumbnail((360,275),Image.LANCZOS);P.paste(l,((1080-l.width)//2,40),l)
ph=Image.open("couple.jpg").convert("RGB");p=ImageOps.fit(ph,(1000,760),centering=(.5,.12));m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,759),26,fill=255);P.paste(p,(40,350),m);tag(d,60,312,76,40)
tx(d,540,1205,"“મંથન સાથે જ",130,990,DK,"mm");tx(d,540,1345,"રહેવું છે!”",150,990,RED,"mm")
for i,s in enumerate(["હાઈકોર્ટમાં ભક્તિએ ઇચ્છા સ્પષ્ટ કરી","સાથે રહેવાની મંજૂરી, પોલીસ રક્ષણનો આદેશ","દબાણ કરાયાનો આક્ષેપ, સાબિત થવાનો બાકી"]):
    y=1462+i*72;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,52,900,0),fill=GR,anchor="lm")
rep(d,0,1682,1080);d.rectangle((0,1810,1080,1920),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((540,1867),s,font=fit(d,s,50,1000,0),fill="white",anchor="mm");P.save("BharatSetu_Rajkot_Manthan_Bhakti_WhatsApp_plate.jpg",quality=94)
o=Image.new("RGB",(2070,700),"white");o.paste(A.resize((1244,700)),(0,0));o.paste(B.resize((394,700)),(1256,0));o.paste(P.resize((394,700)),(1664,0));o.save("tt.jpg")
