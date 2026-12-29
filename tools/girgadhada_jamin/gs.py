# Gir Gadhada lion cubs case part 3 (bail rejected, 29 Dec 2026): full-screen graphics for the 16:9 long video
from gs_old import *
import jb,cv2
from PIL import ImageOps
def photo(im,path,x,y,w,h,r=24,c=(.5,.5)):
    p=ImageOps.fit(Image.open(path).convert("RGB"),(w,h),Image.LANCZOS,centering=c);sh=shadowed(w,h,30,r,110,14);im.paste(sh,(x-30,y-30),sh)
    m=Image.new("L",(w,h));ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),r,fill=255);im.paste(p,(x,y),m)
def prev():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"ભાગ 2માં પૂછ્યું હતું...","ઘોડાવડી નેસ સિંહબાળ કેસ");photo(im,jb.R+"assets/thumbnails/ghodavadi_bhag2_thumbnail_16x9.jpg",110,300,900,506);d=ImageDraw.Draw(im)
        if k>=1: tx(d,1440,470,"જામીન",150,DK);tx(d,1440,640,"મળશે?",170,RED)
        if k==2: stamp(im,"આજે જવાબ આવી ગયો!",960,925,80,-3)
        out.append(bgr(im))
    return out
def order():
    out=[];N=["દાનાભાઈ દેવાભાઈ રાતડીયા","ઘુઘાભાઈ પુનાભાઈ રાતડીયા"]
    for k in range(4):
        im,d=cv();title(d,"જામીન અરજી પર હુકમ","જ્યુડિશિયલ મેજિસ્ટ્રેટ ફર્સ્ટ ક્લાસ કોર્ટ, ગીર ગઢડા | અરજી નં. 182/2026 | 29-12-2026")
        box(im,210,290,1500,600);d=ImageDraw.Draw(im);d.rounded_rectangle((210,290,234,890),10,fill=RED);tx(d,290,360,"અરજદાર (આરોપી)",44,GR,0,"lm")
        for i in range(min(k,2)):
            y=450+i*150;d.ellipse((290,y-42,374,y+42),fill=RED);tx(d,332,y+3,str(i+1),54,"white");tx(d,410,y+3,N[i],84,DK,1,"lm",1250)
        if k>=2: tx(d,290,790,"બંને રહે. ઘોડાવડી, તા. ગીર ગઢડા, જિ. ગીર સોમનાથ",44,GR,0,"lm",1380)
        if k==3: stamp(im,"જામીન નામંજૂર!",1200,800,130,-5)
        out.append(bgr(im))
    return out
def timeline():
    out=[];E=[("22","ડિસેમ્બર","વીડિયો વાયરલ","📱"),("23","ડિસેમ્બર","ધરપકડ","⛓️"),("26","ડિસેમ્બર સુધી","વન વિભાગના રિમાન્ડ","⏳")]
    for k in range(3):
        im,d=cv();title(d,"અત્યાર સુધી શું થયું?");d.line((200,560,1720,560),fill=LG,width=12)
        for i in range(k+1):
            x=120+i*580;hot=i==k;box(im,x,330,520,500,outline=RED if hot else None,ow=10 if hot else 0);d=ImageDraw.Draw(im);d.rounded_rectangle((x,330,x+520,470),24,fill=RED);d.rectangle((x,440,x+520,470),fill=RED)
            tx(d,x+150,402,E[i][0],120,"white");tx(d,x+360,404,E[i][1],46,"white",0,"mm",260);em(im,E[i][3],130,x+260,590);tx(d,x+260,745,E[i][2],66,RED if hot else DK,1,"mm",480)
        out.append(bgr(im))
    return out
def arg():
    out=[];O=[("સાચો?",DK),("બનાવટી?",DK),("એ.આઈ.નો?",RED)]
    for k in range(4):
        im,d=cv();title(d,"બચાવ પક્ષની દલીલ","કોર્ટના હુકમમાં નોંધાયા મુજબ");box(im,310,290,1300,200);d=ImageDraw.Draw(im);d.rounded_rectangle((310,290,334,490),10,fill=RED);tx(d,972,392,"FSL રિપોર્ટ નથી!",120,RED,1,"mm",1200)
        if k: tx(d,960,585,"તો પછી વીડિયો...",60,GR,0)
        for i in range(k):
            x=160+i*550;hot=i==2;box(im,x,660,500,230,fill=RED if hot else "white");d=ImageDraw.Draw(im);tx(d,x+250,778,O[i][0],110,"white" if hot else DK,1,"mm",450)
        if k==3: em(im,"🤖",150,1700,650)
        out.append(bgr(im))
    return out
def aiq():
    out=rows("એ.આઈ. આટલું બધું જાણે?","વાયરલ વીડિયોમાં બોલનાર પોતે...",[("પોતાનું નામ",None,"બોલે છે"),("નેસનું નામ",None,"બોલે છે"),("\"આ એક રીલ છે\"",None,"કહે છે")])
    im=Image.fromarray(out[-1][...,::-1].copy());em(im,"🤖",170,330,880);stamp(im,"એ.આઈ.ને સરનામું પણ આવડે?",1060,890,84,-3);out.append(bgr(im));return out
DU=["વીડિયોમાં નામ બોલે, બોલે આખું ગામ,","કોરટમાં કહે 'એ.આઈ. હશે', વાહ રે તારાં કામ!","હુકમ પૂછે 'બચ્ચાં ક્યાં?', વન ખાતું ખંજવાળે માથું,","રિમાન્ડ મળ્યા, આરોપી મળ્યા... બચ્ચાંનું ન મળે પગેરું!"]
def duha():
    out=[]
    for k in range(5):
        im=Image.new("RGB",(W,H),(255,246,228));d=ImageDraw.Draw(im);d.rectangle((0,0,W,14),fill=RED);tx(d,860,118,"ડાયરાનો દુહો",100,RED);d.rounded_rectangle((560,186,1160,194),4,fill=RED);em(im,"🎤",120,330,118);em(im,"🪘",120,1390,118)
        for i in range(k):
            y=300+i*165;hot=i==k-1;box(im,130,y,1660,135,fill=RED if hot else "white");d=ImageDraw.Draw(im);tx(d,960,y+70,DU[i],66,"white" if hot else DK,1,"mm",1580)
        out.append(bgr(im))
    return out
def crt(): return rows("કોર્ટે શું કહ્યું?","29-12-2026ના હુકમ મુજબ",[("FSL રિપોર્ટ નથી, એટલે વીડિયો ખોટો સાબિત થતો નથી",None,None),("શિકાર એટલે માત્ર મારવું નહીં",None,None),("પકડવું પણ શિકાર!","વન્યજીવ સંરક્ષણ અધિનિયમ 1972, કલમ 2(16)",None)],None,True)
def law():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"ગુનો સાબિત થાય તો?","સિંહ: શેડ્યુલ 1નું પ્રાણી")
        if k>=1: box(im,260,300,1400,330);d=ImageDraw.Draw(im);d.rounded_rectangle((260,300,284,630),10,fill=RED);tx(d,860,465,"3 થી 7 વર્ષ",230,RED,1,"mm",900);tx(d,1480,480,"કેદ",130,DK)
        if k==2: box(im,360,680,1200,170,fill=RED);d=ImageDraw.Draw(im);tx(d,960,768,"+ ઓછામાં ઓછો ₹25,000 દંડ",96,"white",1,"mm",1120)
        tx(d,960,925,"વન્યજીવ સંરક્ષણ અધિનિયમ 1972, કલમ 51. હાલ આ માત્ર આરોપ છે, ગુનો સાબિત થયો નથી.",36,GR,0,"mm",1750);out.append(bgr(im))
    return out
def prov():
    out=[]
    for k in range(3):
        im,d=cv();title(d,"કહેવત સાચી પડી?")
        if k==0: tx(d,960,400,"જૂની કહેવત",50,GR,0);tx(d,960,560,"વાડ ચીભડાં ગળે",190,DK);em(im,"🥒",150,960,800)
        else:
            tx(d,960,262,"વાડ ચીભડાં ગળે...",64,GR,0);photo(im,"aropi_photo.jpg",150,330,420,560,24,(.5,.3));photo(im,"taluka_seva_sadan_girgadhada.jpg",1330,330,470,300,20,(.5,.3));d=ImageDraw.Draw(im)
            tx(d,1565,668,"તાલુકા સેવા સદન, ગીર ગઢડા",34,GR,0,"mm",470);tx(d,620,400,"દાનાભાઈ દેવાભાઈ રાતડીયા",70,DK,1,"lm",680);tx(d,620,500,"ચેરમેન,",58,GR,0,"lm");tx(d,620,590,"સામાજિક ન્યાય સમિતિ",80,RED,1,"lm",680);tx(d,620,690,"ગીર ગઢડા તાલુકા પંચાયત",50,GR,0,"lm",680)
            if k==2: stamp(im,"પોતે આરોપીના પાંજરામાં!",1130,830,88,-4)
        out.append(bgr(im))
    return out
def ask(): return rows("વન વિભાગ, હવે તમારો વારો","કોર્ટના હુકમમાં જ લખ્યું છે",[("વીડિયો કોણે ઉતાર્યો?",None,"તપાસ બાકી"),("બીજા કોણ સામેલ?",None,"તપાસ બાકી"),("બે સિંહબાળ અત્યારે ક્યાં છે?",None,"એ પણ બાકી!")],None,True)
def minister():
    out=[];m=Image.open("arjun_modhwadia.png").convert("RGBA")
    for k in range(4):
        im,d=cv();title(d,"વન મંત્રીને એક જ સવાલ");box(im,120,290,520,600);p=m.resize((int(m.width*590/m.height),590),Image.LANCZOS);im.paste(p,(120+260-p.width//2,300),p);d=ImageDraw.Draw(im);d.rounded_rectangle((120,770,640,890),24,fill=RED);d.rectangle((120,770,640,800),fill=RED)
        tx(d,380,812,"અર્જુન મોઢવાડિયા",56,"white",1,"mm",490);tx(d,380,862,"વન અને પર્યાવરણ મંત્રી, ગુજરાત",30,"white",0,"mm",490)
        if k>=1: box(im,720,310,1080,170);d=ImageDraw.Draw(im);tx(d,760,397,"આરોપી",70,DK,1,"lm");f=F(58);pw=int(tl("કોર્ટમાં હાજર",f))+70;d.rounded_rectangle((1770-pw,335,1770,455),20,fill=(34,139,58));d.text((1770-pw/2,398),"કોર્ટમાં હાજર",font=f,fill="white",anchor="mm")
        if k>=2: box(im,720,520,1080,170,outline=RED,ow=8);d=ImageDraw.Draw(im);tx(d,760,607,"બે સિંહબાળ",70,RED,1,"lm");f=F(58);pw=int(tl("ક્યાં હાજર?",f))+70;d.rounded_rectangle((1770-pw,545,1770,665),20,fill=RED);d.text((1770-pw/2,608),"ક્યાં હાજર?",font=f,fill="white",anchor="mm");em(im,"🦁",110,1180,605)
        if k==3: stamp(im,"કોમેન્ટમાં લખજો",1260,810,84,-3)
        out.append(bgr(im))
    return out
if __name__=="__main__":
    S=[prev()[-1],order()[-1],timeline()[-1],arg()[-1],aiq()[-1],duha()[-1],crt()[-1],law()[-1],prov()[0],prov()[-1],ask()[-1],minister()[-1]]
    r=[cv2.resize(x,(640,360),interpolation=cv2.INTER_AREA) for x in S];cv2.imwrite("gs_prev.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,12,4)]),[cv2.IMWRITE_JPEG_QUALITY,85])
