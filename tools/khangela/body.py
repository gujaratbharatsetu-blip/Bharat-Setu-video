
W2=lambda s,c=DK:layer(lambda im,d:txt(d,715,130,s,92,c,mw=1320))
def multi(head,ps,note=None,y=590):
    n=len(ps);xs={1:(960,),2:(540,1380),3:(330,960,1590)}[n]
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,head,0,0,min(1,(t-a)/.25))
        for (im,tt),cx in zip(ps,xs): pop(fr,im,cx,y,t-tt)
        if note is not None: T.blit(fr,note,(W-note.shape[1])//2,930,ease((t-a-.3)/.3))
        return fr
    return f
def pan(e,a_,b_,hot=0,w=560,z=82): return box(w,560,lambda im,d,p:(im.alpha_composite(emoji(e,210),(int(p+w/2-105),p+40)),txt(d,p+w/2,p+355,a_,z,"white" if hot else DK,mw=w-50),txt(d,p+w/2,p+470,b_,54,"white" if hot else GR,0,mw=w-50)),hot)
def bar(s,w=1300,h=150,z=76,hot=0): return box(w,h,lambda im,d,p:txt(d,p+w/2,p+h/2+4,s,z,"white" if hot else DK,mw=w-60),hot)
MapScene.PIN=(1372,478);MS=MapScene(T)
def klbox(a,b_,w=620): return box(w,170,lambda im,d,p:(txt(d,p+w/2,p+62,a,88,RED,mw=w-50),txt(d,p+w/2,p+136,b_,40,GR,0,mw=w-50)))
KL=klbox("ખંગેલા","દાહોદ • MP સરહદ");RJ=bar("રાજસ્થાન",420,110,56);MP=bar("મધ્યપ્રદેશ",420,110,56,1)
def MAP(t,a,b):
    fr=MS.frame(t,a-.3,b);pop(fr,KL,W/2-520,H*.46-60,t-a-.6);pop(fr,RJ,W/2+80,190,t-B(14.6));pop(fr,MP,W/2+520,H*.46-20,t-B(16.0));return fr
Z1=bar("દારૂની હેરાફેરીનો ગુનો",1100,190,88);Z2=box(1100,330,lambda im,d,p:txt(d,p+550,p+175,"કોના પર???",170,"white",mw=1040),1)
def QZ(t,a,b):
    fr=WB.copy();pop(fr,Z1,830,330,t-a);pop(fr,Z2,960,700,t-a-.6);return fr
EQ=multi(W2("નાકા પર શું-શું?"),[(pan("📹","બૉડીવૉર્ન","કૅમેરા",0,520,76),B(25.8)),(pan("🎥","CCTV","સતત નજર",0,520),B(27.1)),(pan("🧰","આધુનિક","સાધનો",1,520),B(28.1))])
SAL=box(1300,620,lambda im,d,p:(im.alpha_composite(emoji("🫡",200),(p+550,p+35)),txt(d,p+650,p+300,"પી.આઈ. ઉમેશ ગાવિત",90,RED),txt(d,p+650,p+420,"ગયા વર્ષે ખંગેલામાં હુમલામાં એક આંખ ગુમાવી",52,DK,0,mw=1220),txt(d,p+650,p+530,"હિંમતને સલામ",80,DK)))
def SALUTE(t,a,b):
    fr=WB.copy();pop(fr,SAL,960,560,t-a);return fr
def cnt(title,note,big,word,emo,sub,t0,t1):
    N=layer(lambda im,d:txt(d,715,130,title,80,DK,mw=1330));NT=tag(note)
    C1=box(1300,560,lambda im,d,p:txt(d,p+650,p+410,word,64,DK,mw=1240));E=np.array(emoji(emo,190));S2=bar(sub,1300,140,72,1)
    def f(t,a,b):
        fr=WB.copy();T.blit(fr,N,0,0,min(1,(t-a)/.25));pop(fr,C1,960,530,t-a-.1)
        if t>=t0:
            u=min(1,(t-t0)/1.1);im=Image.new("RGBA",(1200,300));ImageDraw.Draw(im).text((600,160),f"{int(round(big*ease(u))):,}",font=F(230),fill=RED,anchor="mm");T.blit(fr,np.array(im),360,290)
        else: pop(fr,E,960,440,t-a-.3)
        pop(fr,S2,960,875,t-t1);T.blit(fr,NT,(W-NT.shape[1])//2,948);return fr
    return f
NUM=cnt("ઑક્ટોબર 2026, ખંગેલા ચેકપોસ્ટ","સ્ત્રોત: ETV Bharat, ગુજરાત ફર્સ્ટ",37632,"બોટલ એક ટ્રકમાંથી પકડાઈ","🚛","દારૂની કિંમત: આશરે ₹1.20 કરોડ",B(48.6),B(51.3))
NUM2=cnt("ડિસેમ્બર 2026, દાહોદ-ગોધરા હાઇવે","સ્ત્રોત: સંદેશ",14202,"બોટલ પકડી","🍾","પકડી: સ્ટેટ મોનિટરિંગ સેલે",B(56.7),B(59.4))
ASKQ=multi(W2("સંદેશના અહેવાલમાં સવાલ",RED),[(pan("🔦","સ્થાનિક ચેકિંગ","સામે સવાલ",0,720,76),B(62.5)),(pan("🚛","એ ટ્રક","ક્યાંથી સરકી આવી?",1,720,82),B(65.9))])
SG1=bar("“નાકે નાકે પોલીસ ઊભી, કૅમેરા છે ચાર,",1500,170,72);SG2=bar("તોય બાટલી કેમ કરીને પહોંચે ઘરને દ્વાર?”",1500,170,72,1)
def SONG(t,a,b):
    fr=WB.copy()
    for i,(e,x) in enumerate((("👮",330),("📹",750),("📹",1170),("🚛",1590))): pop(fr,np.array(emoji(e,230)),x,330+18*math.sin(t*7+i*1.6),t-a-i*.25)
    pop(fr,SG1,960,660,t-a-.1);pop(fr,SG2,960,870,t-B(71.6));return fr
TZ=box(1400,330,lambda im,d,p:txt(d,p+700,p+175,"અસલી વાત હજી બાકી છે!",120,"white",mw=1320),1)
def TEASE(t,a,b):
    fr=WB.copy();pop(fr,TZ,960,560,t-a);return fr
CH=multi(W2("જાન્યુઆરી 2026: ચાકલિયા પોલીસ મથક",RED),[(pan("👮","3 કર્મચારી","સામે ગુનો નોંધાયો",1,520),B(83.9)),(pan("🚗","એકની ગાડી","માં દારૂ, આરોપ",0,520),B(89.3)),(pan("🚦","બે આગળ","પાયલોટિંગમાં, આરોપ",0,520,76),B(90.9))])
CHN=tag("આરોપ • કોર્ટમાં સાબિત થવાનો બાકી • સ્ત્રોત: ETV Bharat, સંદેશ, GSTV")
KH=box(1100,170,lambda im,d,p:txt(d,p+550,p+90,"ચોકીદાર જ ખેપિયો?",100,"white",mw=1040),1)
def CH2(t,a,b):
    fr=CH(t,a,b);pop(fr,KH,960,915,t-B(92.4));T.blit(fr,CHN,(W-CHN.shape[1])//2,200);return fr
def person(path,name,who):
    p=Image.open(path).convert("RGBA");p=p.crop(p.getbbox());k=640/p.height;p=p.resize((int(p.width*k),640),Image.LANCZOS)
    if p.width>640: p=p.crop(((p.width-640)//2,0,(p.width+640)//2,640))
    def f(im,d,pd):
        d.rounded_rectangle((pd+30,pd+24,pd+670,pd+670),18,fill=(232,234,238));im.alpha_composite(p,(int(pd+350-p.width/2),pd+30))
        d.rectangle((pd+30,pd+670,pd+670,pd+676),fill=RED);txt(d,pd+350,pd+725,name,56,RED,mw=640);txt(d,pd+350,pd+795,who,40,DK,0,mw=640)
    return box(700,840,f)
def q2(a,b_): return [box(940,220,lambda im,d,p:txt(d,p+470,p+115,a,76,DK,mw=890)),box(940,220,lambda im,d,p:txt(d,p+470,p+115,b_,76,"white",mw=890),1)]
def who(card,q,t2):
    def f(t,a,b):
        fr=WB.copy();pop(fr,card,470,560,t-a);pop(fr,q[0],1350,420,t-a-.5);pop(fr,q[1],1350,700,t-t2);return fr
    return f
SPQ=who(person("sp.png","રવિરાજસિંહ જાડેજા","પોલીસ અધીક્ષક, દાહોદ"),q2("સસ્પેન્ડ કર્યા, એ બરાબર","એક કૅમેરો ખાખી પર પણ!"),B(97.6))
SNG=who(person("hs.png","હર્ષ સંઘવી","નાયબ મુખ્યમંત્રી • ગૃહ વિભાગ"),q2("ડ્રાઇવર તો પકડાય છે...","મંગાવનાર મોટાં માથાં ક્યારે?"),B(103.3))
ASK=multi(layer(lambda im,d:txt(d,715,205,"દાહોદવાળા, તમે કહો!",84,RED,mw=1320)),[(pan("⏳","31મી પૂરતી","કડકાઈ?",0,720),B(107.0)),(pan("🔒","કે કાયમી","નાકાબંધી?",1,720),B(108.6))],None,540)
CMT=bar("કોમેન્ટમાં લખજો",800,120,62,1)
def ASK2(t,a,b):
    fr=ASK(t,a,b);pop(fr,CMT,960,950,t-B(109.6));return fr
fn=dict(MAP=MAP,QZ=QZ,EQ=EQ,SALUTE=SALUTE,NUM=NUM,NUM2=NUM2,ASKQ=ASKQ,SONG=SONG,TEASE=TEASE,CH=CH2,SPQ=SPQ,SNG=SNG,ASK=ASK2)
v=lambda c,ss,a,b,sp=1.0:("v",(c,ss,sp),a,b);g=lambda n,a,b:(n,None,a,b)
V=lambda c,ss,a,b,sp=1.0:v(c,ss,B(a),B(b),sp);G=lambda n,a,b:g(n,B(a),B(b))
SA=[v("bar",0,0,3.2),v("ina",3.0,3.2,5.3),g("QZ",5.3,9.7),v("bus",1.2,9.7,11.9),v("suv",2.0,11.9,AL)]
SB=[G("MAP",13.3,18.1),V("ina",0,18.1,25.7),G("EQ",25.7,29.2),V("bus",2.0,29.2,31.1),G("SALUTE",31.1,39.0),V("bar",0,39.0,45.3,.62),
G("NUM",45.3,54.0),G("NUM2",54.0,61.2),G("ASKQ",61.2,67.7),G("SONG",67.7,74.7),G("TEASE",74.7,76.9),
V("sp",155.5,76.9,76.95),V("suv",0,76.95,80.7),G("CH",80.7,94.6),G("SPQ",94.6,99.6),G("SNG",99.6,105.4),G("ASK",105.4,110.55)]
c=lambda a,b,l,p,q:(a,b,C_(l,[(p,0),(q,1)]))
LA=[c(.05,3.2,"31મીએ નાકાબંધી!","સરહદે કૅમેરા, સામે ","ખાખી"),c(3.3,5.3,"વચ્ચે ચેકપોસ્ટ!","ખંગેલા, ","દાહોદ"),c(9.7,11.9,"ગુનો કોના પર?","જવાબ સાંભળીને ","ચોંકી જશો"),c(12.0,AL,"જુઓ પૂરો અહેવાલ","ભારત સેતુ ","ન્યૂઝ")]
cb=lambda a,b,l,p,q:c(B(a),B(b),l,p,q)
LB=[cb(18.3,25.6,"ચેકપોસ્ટનો શુભારંભ","એસ.પી. ","રવિરાજસિંહ જાડેજા"),cb(29.3,31.0,"બસમાં ચડીને ચેકિંગ","ખંગેલા ","ચેકપોસ્ટ"),cb(39.2,41.3,"સવાલ તો પૂછવા પડશે!","સાહેબ, ","સાંભળો"),cb(41.5,45.2,"બાટલી પહેલાં નાકું!","પાણી પહેલાં ","પાળ"),
(B(76.9)+.3,B(76.9)+7,C_("એસ.પી. દાહોદ",[("બાઈટ: ",1),("રવિરાજસિંહ જાડેજા",0)])),cb(77.2,80.6,"કાફલો: 1000+","સારી વાત! ","હવે સાંભળો")]
