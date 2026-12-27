from tb import *
import cv2
N="Fatepura_Road"
c=cv2.VideoCapture("c118.mp4");c.set(1,60);cv2.imwrite("w1.png",cv2.resize(c.read()[1],None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4))
G0=Image.open("grp.png");G0=G0.crop((0,0,int(G0.width*.757),G0.height));G0=G0.crop(G0.getbbox());cv=G0
def man(im,h,x,y,src=None):
    s=src or G0;p=s.resize((int(s.width*h/s.height),h),Image.LANCZOS);a=p.getchannel("A");p=Image.merge("RGBA",(*en(p.convert("RGB"),1.15).split(),a));G=Image.new("L",im.size);G.paste(a,(x,y));im.paste("white",mask=G.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(2)));im.paste(p,(x,y),p);return p.width
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",1300,H,.5,.5,1.05),(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1060-np.arange(W))/230,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
man(im,760,880,H-760);logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
t(50,130,"ફતેપુરા",fit(d,"ફતેપુરા",190,800),RED);t(56,268,"તા. ફતેપુરા, જિ. દાહોદ",F(54,0),DK);s="₹8 કરોડનો રોડ";t(50,430,s,fit(d,s,122,780),DK);s="કે કાદવનો";t(50,590,s,fit(d,s,165,800),RED);s="શીરો?";t(50,765,s,fit(d,s,185,800),RED);rep(d,50,890)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov("w1.png",W,1000,.5,.5,1.0),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((520-y)/160,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
man(im,720,-20,540);fd[:]=np.clip((y-1180)/80,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(fd));logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
t(40,280,"ફતેપુરા",F(150),RED,"lm");t(46,405,"તા. ફતેપુરા, જિ. દાહોદ",F(54,0),DK,"lm");s="₹8 કરોડનો રોડ";t(W/2,1335,s,fit(d,s,125,W-110),DK);s="કે કાદવનો શીરો?";t(W/2,1505,s,fit(d,s,180,W-80),RED);rep(d,W/2,1640,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov("w1.png",1000,700,.5,.5,1.0,1.08);man(p,560,1010-int(G0.width*560/G0.height),140);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"ફતેપુરા, જિ. દાહોદ",F(42,0))
s="₹8 કરોડનો રોડ";d.text((W/2,1155),s,font=fit(d,s,100,W-90),fill=DK,anchor="mm");s="કે કાદવનો શીરો?";d.text((W/2,1300),s,font=fit(d,s,150,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["ઝાલોદ રોડ ચોકડીથી આઈ.કે. દેસાઈ હાઈસ્કૂલનો રોડ","હલકું મટીરિયલ, એન્જિનિયર ગેરહાજર: ગ્રામજનોનો આક્ષેપ","માંગ: નમૂના ચકાસો, કોન્ટ્રાક્ટર સામે પગલાં લો"]):
    y=1430+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
