from gfx import *
RED=(190,14,28);U=Image.open
O=U("src/officer.png");b=O.getbbox();O=O.crop(b);S=U("src/sign2.png").convert("RGB");P=U("src/sign1.png").convert("RGB");N=U("BIG.png") if 0 else None
def cover(im,W,H,cx=.5,cy=.5):
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=int((im.width-W)*cx);y=int((im.height-H)*cy);return im.crop((x,y,x+W,y+H))
class K:
    def __init__(s,im): s.im=im;s.d=ImageDraw.Draw(im)
    def fit(s,t,z,mw,b=1):
        while tl(t,F(z,b))>mw: z-=2
        return F(z,b)
    def t(s,x,y,t,z,mw,c,an="lm",w=9,b=1): s.d.text((x,y),t,font=s.fit(t,z,mw,b),fill=c,anchor=an,stroke_width=w,stroke_fill="white")
    def logo(s,x,y,w):
        L=U(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((w,w),Image.LANCZOS);g=Image.new("L",s.im.size);g.paste(L.getchannel("A"),(x,y));s.im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));s.im.paste(L,(x,y),L);s.d=ImageDraw.Draw(s.im)
    def tag(s,x,y,h,fs,t="આજીડેમ, રાજકોટ",c=RED,b=0):
        f=F(fs,b);w=tl(t,f)+50;s.d.rounded_rectangle((x,y,x+w,y+h),12,fill=c);s.d.text((x+w/2,y+h/2+3),t,font=f,fill="white",anchor="mm");return w
    def person(s,h,x,y):
        p=O.resize((int(O.width*h/O.height),h),Image.LANCZOS);g=Image.new("L",s.im.size);g.paste(p.getchannel("A"),(x,y));s.im.paste((80,80,88),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.6)));s.im.paste(p,(x,y),p);s.d=ImageDraw.Draw(s.im);return p.width
def bgw(W,H,a=.86): return Image.blend(cover(S,W,H).convert("L").convert("RGB").filter(ImageFilter.GaussianBlur(9)),Image.new("RGB",(W,H),"white"),a)
def sign(im,w,x,y):
    q=S.crop((0,20,739,370));q=q.resize((w,int(q.height*w/q.width)),Image.LANCZOS);g=shadowed(q.width+16,q.height+16,24,14,130,10);im.paste(g,(x-32,y-32),g);d=ImageDraw.Draw(im);d.rounded_rectangle((x-8,y-8,x+q.width+8,y+q.height+8),12,fill="white");im.paste(q,(x,y));return q.height
Q1,Q2,Q3="કલમ ન લગાડવાના","₹5 લાખ?","પોલીસ કર્મચારી ક્યાં?";SY="પ્રતીકાત્મક ફોટો"
im=bgw(1920,1080);k=K(im);k.person(1010,1150,75);k.logo(1610,14,290);k.tag(60,56,88,50);k.t(56,290,Q1,170,1090,DK);k.t(56,540,Q2,300,1090,RED,w=12);k.t(60,765,Q3,104,1000,GR);k.d.text((1660,610),"?",font=F(440),fill=RED,anchor="mm",stroke_width=14,stroke_fill="white");k.tag(60,880,110,66,"ACBનું છટકું",DK,1);k.tag(1610,1005,52,30,SY,(40,40,46));im.save("BharatSetu_Ajidem_Lanch_thumbnail_16x9.jpg",quality=93)
W,H=1080,1920;im=bgw(W,H);k=K(im);k.person(940,90,430);fd=Image.new("L",(W,H));fd.paste(Image.linear_gradient("L").resize((W,180)),(0,1090));ImageDraw.Draw(fd).rectangle((0,1270,W,H),fill=255);im.paste((255,255,255),mask=fd);k=K(im);k.logo(W-320,205,300);k.tag(50,230,82,44);k.d.text((860,820),"?",font=F(460),fill=RED,anchor="mm",stroke_width=14,stroke_fill="white");k.t(W/2,1300,Q1,130,W-90,DK,"mm");k.t(W/2,1485,Q2,240,W-90,RED,"mm");k.t(W/2,1645,Q3,92,W-110,GR,"mm");k.tag(W/2-90,1730,48,28,SY,(40,40,46));im.save("BharatSetu_Ajidem_Lanch_cover_9x16.jpg",quality=93)
im=Image.new("RGB",(W,H),"white");k=K(im);d=k.d;d.rectangle((0,0,W,16),fill=RED);k.logo(W//2-180,44,360);h=sign(im,980,50,372);k=K(im);k.tag(50+980-tl("આજીડેમ, રાજકોટ",F(40,0))-50,338,74,40)
k.t(W/2,960,"લાંચ ₹5 લાખની,",128,W-90,DK,"mm",0);k.t(W/2,1120,"કર્મચારી ક્યાં?",150,W-90,RED,"mm",0)
for i,s in enumerate(["ઉંટવડ (બાબરા) પાસે ACBનું છટકું","વચેટિયો અફઝલ કાણીયા ઝડપાયો","પોલીસ કર્મચારી હિતેશ પરમાર પર આરોપ","ACB: ધરપકડ હજી બાકી"]):
    y=1270+i*88;k.d.ellipse((70,y-11,92,y+11),fill=RED);k.d.text((116,y+3),s,font=k.fit(s,54,W-170,0),fill=GR,anchor="lm")
k.d.rounded_rectangle((60,1622,W-60,1742),18,outline=RED,width=5);k.d.text((W/2,1684),"લાંચ માંગે તો ડાયલ કરો: 1064",font=k.fit("લાંચ માંગે તો ડાયલ કરો: 1064",60,W-170),fill=RED,anchor="mm")
k.d.rectangle((0,H-120,W,H),fill=RED);s="પૂરો અહેવાલ YouTube પર: ભારત સેતુ ન્યૂઝ";k.d.text((W/2,H-58),s,font=k.fit(s,50,W-80,0),fill="white",anchor="mm");im.save("BharatSetu_Ajidem_Lanch_WhatsApp_plate.jpg",quality=94)
a=[U(f"BharatSetu_Ajidem_Lanch_{n}.jpg") for n in("thumbnail_16x9","cover_9x16","WhatsApp_plate")];o=Image.new("RGB",(2230,900));x=0
for q in a: q=q.resize((1200,675) if q.width>q.height else (506,900));o.paste(q,(x,0));x+=q.width+8
o.save("tt.jpg",quality=92)
