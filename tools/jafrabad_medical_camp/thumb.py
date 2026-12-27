from tb import *
import cv2
N="Jafrabad_Medical_Camp";DOC="doc.jpg"
# portrait from the camp banner: enlarge the reporter's own frame
f=cv2.imread("ban.png");k=f.shape[1]/1500;c=f[int(28*k):int(228*k),int(178*k):int(378*k)]
c=cv2.fastNlMeansDenoisingColored(c,None,4,4,5,15);c=cv2.resize(c,(640,640),interpolation=cv2.INTER_LANCZOS4);c=cv2.addWeighted(c,1.5,cv2.GaussianBlur(c,(0,0),5),-.5,0);FACE=Image.fromarray(c[...,::-1])
def circ(im,cx,cy,r):
    m=Image.new("L",im.size);ImageDraw.Draw(m).ellipse((cx-r-14,cy-r-4,cx+r+14,cy+r+24),fill=120);im.paste((20,20,26),mask=m.filter(ImageFilter.GaussianBlur(14)));d=ImageDraw.Draw(im);d.ellipse((cx-r-14,cy-r-14,cx+r+14,cy+r+14),fill="white");d.ellipse((cx-r-7,cy-r-7,cx+r+7,cy+r+7),fill=RED)
    p=FACE.resize((2*r,2*r),Image.LANCZOS);q=Image.new("L",(8*r,8*r));ImageDraw.Draw(q).ellipse((0,0,8*r-1,8*r-1),fill=255);im.paste(p,(cx-r,cy-r),q.resize((2*r,2*r),Image.LANCZOS))
def plate(im,cx,y,z=1.):
    d=ImageDraw.Draw(im);f,g=F(42*z),F(32*z,0);a,b="સ્વ. કરણભાઈ બારૈયા","સ્મૃતિમાં મેડિકલ કેમ્પ";w=max(d.textlength(a,f),d.textlength(b,g))+44;h=112*z;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill="white",outline=RED,width=4);d.text((cx,y+h*.33),a,font=f,fill=RED,anchor="mm");d.text((cx,y+h*.75),b,font=g,fill=DK,anchor="mm")
W,H=1920,1080;im=Image.new("RGB",(W,H),"white");im.paste(cov(DOC,1300,H,.53,.5,1.0,1.1),(620,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1010-np.arange(W))/260,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
logo(im,300,-14,10);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
s="જાફરાબાદ";t(50,125,s,fit(d,s,190,860),RED);t(56,260,"તા. જાફરાબાદ, જિ. અમરેલી",F(58,0),DK);s="6 ડોક્ટર, લેબ, ECG!";t(50,430,s,fit(d,s,125,900),DK);s="બિલ";t(50,640,s,F(230),RED);t(50+d.textlength("બિલ ",F(230)),640,"કેટલું?",fit(d,"કેટલું?",200,560),RED);s="આંકડો ચોંકાવશે!";t(54,815,s,fit(d,s,92,820),DK);rep(d,50,905)
circ(im,1700,745,150);plate(im,1690,915)
im.save(f"1_YouTube_Long_{N}_Thumbnail.jpg",quality=94)
W,H=1080,1920;im=Image.new("RGB",(W,H),"white");im.paste(cov(DOC,W,1000,.50,.5,1.0,1.1),(0,330));fd=np.zeros((H,W),np.uint8);y=np.arange(H)[:,None];fd[:]=np.maximum(np.clip((470-y)/110,0,1),np.clip((y-1150)/170,0,1))*255;im.paste((255,255,255),mask=Image.fromarray(fd))
logo(im,290,-26,200);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="mm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
s="જાફરાબાદ";t(40,280,s,fit(d,s,165,710),RED,"lm");t(46,405,"તા. જાફરાબાદ, જિ. અમરેલી",F(52,0),DK,"lm");circ(im,185,1035,125);plate(im,235,1172,.86);s="6 ડોક્ટર, લેબ, ECG!";t(W/2,1375,s,fit(d,s,120,W-110),DK);s="બિલ કેટલું?";t(W/2,1535,s,fit(d,s,200,W-80),RED);rep(d,W/2,1650,1);im.save(f"2_YouTube_Short_{N}_Cover.jpg",quality=93);im.save(f"3_Instagram_{N}_Cover.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");d=ImageDraw.Draw(im);d.rectangle((0,0,W,16),fill=RED);logo(im,350,365,36);p=cov(DOC,1000,700,.49,.5,1.0,1.1);m=Image.new("L",p.size);ImageDraw.Draw(m).rounded_rectangle((0,0,999,699),26,fill=255);im.paste(p,(40,390),m);d=ImageDraw.Draw(im);pill(d,60,352,78,"જાફરાબાદ, જિ. અમરેલી",F(42,0));circ(im,200,860,115);plate(im,250,975,.86);d=ImageDraw.Draw(im)
s="6 નિષ્ણાત ડોક્ટર, એક જ સ્થળે!";d.text((W/2,1165),s,font=fit(d,s,92,W-90),fill=DK,anchor="mm");s="કુલ બિલ: ₹0";d.text((W/2,1305),s,font=fit(d,s,165,W-90),fill=RED,anchor="mm")
for i,s in enumerate(["સ્વ. કરણભાઈ બારૈયાની સ્મૃતિમાં મેડિકલ નિદાન કેમ્પ","લેબોરેટરી, બ્લડ સુગર અને ECG તપાસ નિઃશુલ્ક","આયોજક: જનસેવા ટ્રસ્ટ અને સદ્વિચાર હોસ્પિટલ, રાજુલા"]):
    y=1430+i*74;d.ellipse((70,y-11,92,y+11),fill=RED);d.text((116,y+3),s,font=fit(d,s,50,W-170,0),fill=GR,anchor="lm")
rep(d,W/2,1645,1,.95);d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";d.text((W/2,H-58),s,font=fit(d,s,50,W-80,0),fill="white",anchor="mm");im.save(f"4_WhatsApp_Plate_{N}.jpg",quality=94)
o=Image.new("RGB",(2030,700))
for n,x,s in((f"1_YouTube_Long_{N}_Thumbnail.jpg",0,(1220,686)),(f"3_Instagram_{N}_Cover.jpg",1232,(393,700)),(f"4_WhatsApp_Plate_{N}.jpg",1635,(393,700))): o.paste(Image.open(n).resize(s,Image.LANCZOS),(x,0))
o.save("tt.jpg",quality=92)
