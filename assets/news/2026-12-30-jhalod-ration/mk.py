src=open('/home/claude/Bharat-Setu-video/tools/dushkal_sahay/k.py').read()
head=src[:src.index("# map of the four districts")]
tail=src[src.index("def rep():"):]
head=head.replace('"દેવભૂમિ દ્વારકા • જામનગર • પોરબંદર • કચ્છ"','"ઝાલોદ • લીમડી • દાહોદ"').replace('NAME="Dushkal_Sahay";REP="અસ્લમ ગાહા"','NAME="Jhalod_Ration";REP="કિશોર ડબગર, દાહોદ જિલ્લા પત્રકાર"')
head=head.replace('AL,IN,V0,VE=8.6,4.3,9.05,104.15;VB=55.0;BA,BZ=0,8.5','AL,IN,V0,VE=7.95,4.3,8.2,112.66;VB=70.3;BA,BZ=37.6,51.7')
story=r'''
M0=Image.open("gujmap.png").convert("RGBA");k=940/M0.height;M0=M0.resize((int(M0.width*k),940),Image.LANCZOS)
def mapbase():
    im=Image.new("RGBA",(W,H));al=M0.getchannel("A");col=Image.new("RGBA",M0.size,(228,225,222,255));ed=al.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))
    im.paste(col,(60,60),al);im.paste(Image.new("RGBA",M0.size,RED+(255,)),(60,60),ed);return np.array(im)
MB=mapbase()
def lab(s,z=54):
    f=F(z);w=int(tl(s,f))+50;im=Image.new("RGBA",(w,90));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,89),16,fill=RED);d.text((w/2,49),s,font=f,fill="white",anchor="mm");return np.array(im)
PIN=em("📍",130);JL=lab("ઝાલોદ • લીમડી")
M1=CH("દાહોદ જિલ્લો",110,RED,430,1520,740);M2=CH("સસ્તા અનાજના",80,DK,600,1520,740);M3=CH("દુકાનદારો",100,DK,730,1520,740)
def MAP(t,a,b):
    fr=W_();T.blit(fr,MB,0,0);X,Y=60+1173*k,60+396*k;pop(fr,PIN,X,Y-60,t-a-.5);pop(fr,JL,X-60,Y+50,t-a-.7)
    for L,v in((M1,8.5),(M2,11.4),(M3,12.3)): T.blit(fr,L,0,0,ease((t-B(v))/.3))
    return fr
DEM=seq([(H1("દુકાનદારોની માંગ શું?",RED),19.9,None),(chip("કમિશન","વધારો",560,250),21.2,(360,470)),(chip("97% શરત","રદ કરો",560,250,1),22.2,(960,470)),(chip("સહાયક","વૃદ્ધ-બીમાર માટે",560,250),24.6,(1560,470)),(chip("વજન ઘટ","મંજૂર કરો",560,250),27.7,(660,765)),(chip("CBDC","દબાણ બંધ કરો",560,250,1),30.1,(1260,765))])
OLD=seq([(H1("જૂનો હિસાબ: નવેમ્બર 2025",DK),35.3,None),(em("✊",200),35.6,(960,330)),(CH("આશરે 17 હજાર દુકાનદારોની હડતાળ",90,DK,500),38.1,None),(chip("₹20,000","લઘુત્તમ કમિશન",600,300),43.3,(500,750)),(em("➡️",170),44.8,(960,750)),(chip("₹30,000","ત્યારની માંગ",600,300,1),45.5,(1420,750))])
SAME=seq([(H1("એક વર્ષ વીત્યું...",DK),46.95,None),(CH("માંગ ત્યાં ને ત્યાં!",150,RED,450),47.9,None),(CH("“ધીરજનાં ફળ મીઠાં”",96,DK,700),51.7,None),(CH("...પણ ફાઈલો માટે, દુકાનદાર માટે નહીં!",76,RED,870),54.2,None)])
SON=seq([(em("🎵",200),57.2,(300,300)),(em("🗂️",340),57.4,(960,310)),(em("🎶",200),57.8,(1620,300)),(CH("“ફાઈલ ફરે, ફાઈલ ફરે,",116,DK,660),57.5,None),(CH("ગાંધીનગરમાં ગોળ ગોળ ફરે!”",116,RED,850),59.9,None)])
NXT=seq([(em("✋",300),62.7,(960,380)),(CH("પણ અસલી વાત હજી બાકી છે!",120,RED,750),62.8,None)])
MEET=seq([(H1("28 ડિસેમ્બરની બેઠક",RED),71.3,None),(CH("સંગઠનો અને પુરવઠા સચિવ",90,DK,330),72.5,None),(chip("ઉકેલ નહીં","અહેવાલ મુજબ",620,300,1),75.6,(960,560)),(CH("CBDC: અઠવાડિયામાં પરિપત્રની વાત",70,DK,800),77.6,None),(CH("કમિશન: તાત્કાલિક નિર્ણય નહીં",82,RED,920),80.7,None),(tag("સ્ત્રોત: ગુજરાત સમાચાર"),71.6,(1750,1000-20))])
ULT=seq([(H1("દુકાનદારોની ચીમકી",RED),83.4,None),(chip("31 ડિસેમ્બર","ઉકેલની છેલ્લી તારીખ",640,330),85.4,(470,520)),(em("➡️",170),87.0,(960,520)),(chip("1 જાન્યુઆરી","2027થી",640,330,1),87.6,(1450,520)),(CH("અસહકાર આંદોલન!",140,RED,850),88.8,None)])
def face():
    im,d,p=base(520,660);q=Image.open(R+"assets/people/ramanbhai_solanki_minister_cutout.png").convert("RGBA");q=q.crop(q.getbbox());q.thumbnail((460,470),Image.LANCZOS);im.alpha_composite(q,(p+260-q.width//2,p+490-q.height));txt(d,p+260,p+540,"રમણભાઈ સોલંકી",58,DK,mw=490);txt(d,p+260,p+612,"અન્ન અને પુરવઠા મંત્રી",40,RED,0,mw=490);return np.array(im)
MIN=seq([(H1("મંત્રી સાહેબ, જવાબ આપો!",RED),95.85,None),(face(),96.0,(470,590)),(CH("નવા વર્ષની મીઠાઈ પછી!",76,DK,450,1330,1050),98.0,None),(CH("1 તારીખે ગરીબનું",92,RED,660,1330,1050),100.2,None),(CH("રેશન કોણ આપશે?",108,RED,800,1330,1050),101.4,None)])
fn=dict(MAP=MAP,DEM=DEM,OLD=OLD,SAME=SAME,SON=SON,NXT=NXT,MEET=MEET,ULT=ULT,MIN=MIN)
CL={x:x+".mp4" for x in("give","give2","read","bite","grp")}
s=lambda a,b,c,st,cx=.5,cy=.5,z=1.:("s",(c,st,cx,cy,z),a,b);g=lambda n,a,b:(n,None,a,b)
def G(n,a,b): return g(n,B(a),B(b))
def S(a,b,c,st,cx=.5,cy=.5,z=1.): return s(B(a),B(b),c,st,cx,cy,z)
SA=[s(0,3.0,"give",1.0,.55,.5,1.1),s(3.0,5.9,"bite",2.0,.45,.45,1.05),s(5.9,AL,"give2",5.0,.6,.45,1.25)]
SB=[g("MAP",0,B(13.5)),S(13.5,17.4,"grp",0,.5,.55,1.0),S(17.4,19.8,"give",.5,.55,.45,1.3),G("DEM",19.8,33.5),G("OLD",33.5,46.9),G("SAME",46.9,57.1),G("SON",57.1,62.6),G("NXT",62.6,64.75),
s(B(64.75),BS,"bite",4.0,.45,.45,1.05),s(BS,BS+BZ-BA+.3,"bite",BA,.5,.45,1.),
G("MEET",71.1,83.3),G("ULT",83.3,90.6),S(90.6,95.6,"read",1.0,.6,.45,1.15),G("MIN",95.6,103.55),S(103.55,109.4,"read",0,.62,.4,1.3),s(B(109.4),END,"grp",0,.5,.55,1.0)]
CHIP="ઝાલોદ-લીમડી, દાહોદ"
LA=[(0,2.8,C_("હાથમાં અરજી!",[("ગરીબને અનાજ ",0),("આપનારા",1)],CHIP)),(3.0,5.8,C_("સમય કેટલો બાકી?",[("સરકાર પાસે ",0),("હવે",1)],CHIP)),(5.95,AL+1,C_("જુઓ પૂરો અહેવાલ",[("જવાબ ",0),("અંદર છે",1)],CHIP))]
LB=[(B(13.8),B(19.6),C_("ધારાસભ્યને આવેદન",[("મહેશ ભુરીયા, ",0),("130-ઝાલોદ",1)])),(B(64.9),BS-.05,C_("મહેન્દ્રભાઈ કતીજા",[("પ્રમુખ, ",0),("ઝાલોદ તાલુકા એસોસિએશન",1)])),(BS+.2,BS+BZ-BA,C_("“કમિશન વધારો”",[("પ્રમુખ મહેન્દ્રભાઈ કતીજાની ",0),("માંગ",1)])),(B(90.8),B(95.5),C_("“દબાણ-ધમકી નહીં”",[("ધારાસભ્યને દુકાનદારોની ",0),("વિનંતી",1)])),(B(103.7),B(109.3),C_("આવેદન પહોંચશે?",[("કે ટેબલ પર જ ",0),("આરામ?",1)]))]
'''
tail=tail.replace("RT=B(102.45)","RT=B(109.5)").replace("BA+BZ","BA+BZ")
tail=tail.replace("BS<=t<BS+BZ+.3","BS<=t<BS+BZ-BA+.3")
tail=tail.replace('put(vs(0,8.55),0)','put(vs(0,AL-.05),0)')
tail=tail.replace('put(fade(bt,.05,.12),O+BS','put(fade(bt,.05,.12),O+BS').replace("put(fade(bed(END-(BS+BZ)),.4,.6),O+BS+BZ)","put(fade(bed(END-(BS+BZ-BA)),.4,.6),O+BS+BZ-BA)")
a=tail.index("    for v in(13.4,");b=tail.index("M=M[:int(TOT*SR)]")
tail=tail[:a]+'''    for v in(21.2,22.2,24.6,27.7,30.1,38.1,43.3,45.5,47.9,57.5,59.9,62.8,75.6,77.6,80.7,85.4,87.6,88.8,96.0,100.2): put(S["whoosh"],O+B(v)-.1,.5);put(S["stamp"],O+B(v)+.1,.6)
    put(S["whoosh"],O+RT);'''+tail[b:]
open('k.py','w').write(head+story+tail)
