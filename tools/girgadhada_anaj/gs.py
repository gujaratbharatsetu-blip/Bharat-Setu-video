# Gir Gadhada ration short-weight complaint (29 Dec 2026): full-screen graphics for the 16:9 long video
from gs_old import *
import jb,cv2
from PIL import ImageOps
A_=jb.R+"assets/"
def photo(im,path,x,y,w,h,r=24,c=(.5,.5)):
    p=ImageOps.fit(Image.open(path).convert("RGB"),(w,h),Image.LANCZOS,centering=c);sh=shadowed(w,h,30,r,110,14);im.paste(sh,(x-30,y-30),sh)
    m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255);im.paste(p,(x,y),m)
def phone(im,x,y,k):
    d=ImageDraw.Draw(im);w,h=470,700;sh=shadowed(w,h,30,50,120,16);im.paste(sh,(x-30,y-30),sh);d.rounded_rectangle((x,y,x+w,y+h),50,fill=(30,31,38));d.rounded_rectangle((x+18,y+18,x+w-18,y+h-18),36,fill=(238,241,246))
    d.rounded_rectangle((x+18,y+18,x+w-18,y+110),36,fill=(16,66,140));d.rectangle((x+18,y+80,x+w-18,y+110),fill=(16,66,140));tx(d,x+w/2,y+66,"મેસેજ",50,"white")
    if k>=1:
        d.rounded_rectangle((x+40,y+150,x+w-40,y+520),26,fill="white",outline=(205,210,220),width=3);tx(d,x+w/2,y+200,"અનાજ વિતરણ",40,GR,0);tx(d,x+w/2,y+320,"25",190,(16,66,140));tx(d,x+w/2,y+450,"કિલો",70,DK);em(im,"✅",64,x+w/2,y+556)
    tx(d,x+w/2,y+630,"મેસેજ મુજબ",40,GR,0)
def scale(im,x,y,k):
    d=ImageDraw.Draw(im);w,h=560,700;box(im,x,y,w,h);d=ImageDraw.Draw(im);em(im,"⚖️",210,x+w/2,y+140)
    if k>=2: tx(d,x+w/2,y+380,"20",230,RED);tx(d,x+w/2,y+520,"કિલો",70,DK)
    tx(d,x+w/2,y+620,"હાથમાં આવ્યું (ફરિયાદ મુજબ)",38,GR,0,"mm",520)
def sms():
    out=[]
    for k in range(4):
        im,d=cv();title(d,"મેસેજ એક, થેલો બીજો!","ગ્રાહકની ફરિયાદ મુજબ");phone(im,230,290,min(k,1) if k else 0)
        if k>=2: scale(im,1130,290,2);d=ImageDraw.Draw(im);[d.rounded_rectangle((850,y_,1000,y_+34),12,fill=RED) for y_ in (590,660)];d.line((880,740,970,545),fill=RED,width=26)
        if k==3: stamp(im,"5 કિલો ક્યાં?",925,880,96,-4)
        out.append(bgr(im))
    return out
JL=["મેસેજમાં પચ્ચીસ,","થેલામાં વીસ,","બાકીના પાંચ...","કોની બક્ષિસ?"]
def jing():
    out=[]
    for k in range(5):
        im=Image.new("RGB",(W,H),(255,246,228));d=ImageDraw.Draw(im);d.rectangle((0,0,W,14),fill=RED);tx(d,860,118,"અનાજનું ગીત",100,RED);d.rounded_rectangle((560,186,1160,194),4,fill=RED);em(im,"🎤",120,330,118);em(im,"🌾",120,1390,118)
        for i in range(k):
            y=290+i*165;hot=i==k-1;last=i==3;box(im,330,y,1260,135,fill=RED if (hot or (last and k==4)) else "white");d=ImageDraw.Draw(im);tx(d,960,y+70,JL[i],84,"white" if (hot or (last and k==4)) else DK,1,"mm",1180)
        out.append(bgr(im))
    return out
def prov():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"કહેવત બદલાઈ ગઈ?")
        tx(d,960,330,"જૂની કહેવત",48,GR,0);box(im,210,390,1500,170);d=ImageDraw.Draw(im);tx(d,960,478,"દાણે દાણે પર લખ્યું છે ખાનારનું નામ",82,DK,1,"mm",1420)
        if k>=1: tx(d,960,640,"ગીર ગઢડાનો સવાલ",48,GR,0);box(im,210,700,1500,190,fill=RED);d=ImageDraw.Draw(im);tx(d,960,798,"5 કિલો દાણા પર કોનું નામ?",104,"white",1,"mm",1420)
        if k==2: em(im,"🌾",150,1740,330);em(im,"🤔",150,180,640)
        out.append(bgr(im))
    return out
def sysm():
    out=[];R=[("👆","અંગૂઠો લેવા","મશીન","✅"),("📩","મેસેજ મોકલવા","સર્વર","✅"),("⚖️","ત્રાજવા પર","નજર રાખનાર","❌")]
    for k in range(5):
        im,d=cv();title(d,"સરકારી વ્યવસ્થા","બધું ડિજિટલ, બસ એક ચીજ બાકી?")
        for i in range(min(k,3)):
            x=130+i*570;hot=i==2;box(im,x,300,520,540,outline=RED if hot else None,ow=10 if hot else 0);d=ImageDraw.Draw(im);em(im,R[i][0],170,x+260,410);tx(d,x+260,560,R[i][1],56,GR,0,"mm",480);tx(d,x+260,650,R[i][2],88,RED if hot else DK,1,"mm",480)
            if not hot or k>=4: em(im,R[i][3],110,x+260,768)
        if k==4: stamp(im,"એ મૂકવાનું રહી ગયું?",960,940,84,-3)
        out.append(bgr(im))
    return out
def check():
    out=[];R=[("📦","સ્ટોક"),("📒","વિતરણ રજિસ્ટર"),("🖥️","ઈ-પોસ રેકોર્ડ"),("⚖️","વજનકાંટો")]
    for k in range(5):
        im,d=cv();title(d,"કાગળ પર નહીં, સ્થળ પર તપાસો","લોકોની માંગ")
        for i in range(k):
            x=110+i*435;hot=i==k-1;box(im,x,330,400,480,outline=RED if hot else None,ow=10 if hot else 0);d=ImageDraw.Draw(im);d.ellipse((x+20,y0:=350,x+100,y0+80),fill=RED);tx(d,x+60,y0+43,str(i+1),52,"white");em(im,R[i][0],190,x+200,520);tx(d,x+200,720,R[i][1],70,RED if hot else DK,1,"mm",370)
        out.append(bgr(im))
    return out
def helpl():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"ઓછું અનાજ મળે તો?","ફરિયાદ કરો, ચૂપ ન રહો");box(im,260,300,1400,400);d=ImageDraw.Draw(im);d.rounded_rectangle((260,300,284,700),10,fill=RED);em(im,"📞",200,470,500)
        if k>=1: tx(d,1080,440,"હેલ્પલાઈન",80,DK);tx(d,1080,590,"1967",250,RED)
        if k==2: box(im,460,750,1000,150,fill=RED);d=ImageDraw.Draw(im);tx(d,960,828,"ટોલ ફ્રી: 1800 233 5500",84,"white",1,"mm",920)
        tx(d,960,965,"અન્ન, નાગરિક પુરવઠા વિભાગ, ગુજરાત",36,GR,0);out.append(bgr(im))
    return out
def minister():
    out=[];m=Image.open(A_+"people/ramanbhai_solanki_minister_cutout.png").convert("RGBA");m=m.crop(m.getbbox())
    for k in range(5):
        im,d=cv();title(d,"પુરવઠા મંત્રીને એક જ સવાલ");box(im,120,290,520,600);p=m.resize((int(m.width*470/m.height),470),Image.LANCZOS);im.paste(p,(120+260-p.width//2,300),p);d=ImageDraw.Draw(im);d.rounded_rectangle((120,770,640,890),24,fill=RED);d.rectangle((120,770,640,800),fill=RED)
        tx(d,380,812,"રમણભાઈ સોલંકી",56,"white",1,"mm",490);tx(d,380,862,"અન્ન અને નાગરિક પુરવઠા મંત્રી",30,"white",0,"mm",490)
        if k>=1: box(im,720,300,1080,150);d=ImageDraw.Draw(im);tx(d,1260,378,"ઘટેલા 5 કિલોનો હિસાબ",80,DK,1,"mm",1000)
        if k>=2: box(im,720,490,510,180);d=ImageDraw.Draw(im);em(im,"🗂️",100,810,580);tx(d,1060,582,"ફાઈલમાં?",80,DK,1,"mm",300)
        if k>=3: box(im,1290,490,510,180,outline=RED,ow=8);d=ImageDraw.Draw(im);em(im,"⚖️",100,1380,580);tx(d,1630,582,"ત્રાજવા પર?",76,RED,1,"mm",310)
        if k==4: stamp(im,"હક છે, મહેરબાની નહીં!",1260,800,96,-3)
        out.append(bgr(im))
    return out
def comment():
    out=[]
    for k in range(2):
        im,d=cv();title(d,"કોમેન્ટમાં લખજો");em(im,"💬",220,960,420);box(im,210,580,1500,200,fill=RED if k else "white");d=ImageDraw.Draw(im);tx(d,960,682,"તમારા ગામમાં અનાજ પૂરું મળે છે?",100,"white" if k else DK,1,"mm",1420)
        out.append(bgr(im))
    return out
if __name__=="__main__":
    S=[sms()[1],sms()[-1],jing()[-1],prov()[-1],sysm()[-1],check()[-1],helpl()[-1],minister()[-1],comment()[-1]]
    r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in S];cv2.imwrite("gs_prev.jpg",np.vstack([np.hstack(r[i:i+3]) for i in range(0,9,3)]),[cv2.IMWRITE_JPEG_QUALITY,85])
