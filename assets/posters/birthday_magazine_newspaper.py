from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
import random
R='/home/claude/bharat-setu-video/'
W,H=1080,1920
def S(s,w=700):
    f=ImageFont.truetype('fonts/Rasa.ttf',s,layout_engine=ImageFont.Layout.RAQM);f.set_variation_by_axes([w]);return f
def N(s,w=700): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def fit(fn,s,size,maxw,*a):
    f=fn(size,*a)
    while f.getlength(s)>maxw: size-=2;f=fn(size,*a)
    return f
WHITE=(255,255,255);GOLD=(255,196,90);INK=(24,22,20);RED=(150,22,26)
logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox())
def lg(w): return logo.resize((w,int(logo.height*w/logo.width)),Image.LANCZOS)
def shade(bg,y0,y1,a0,a1):
    l=Image.new('RGBA',(W,y1-y0));d=ImageDraw.Draw(l)
    for y in range(y1-y0): d.line([(0,y),(W,y)],fill=(0,0,0,int(a0+(a1-a0)*y/(y1-y0))))
    bg.alpha_composite(l,(0,y0))
def magazine(kind,name,post,lines,out):
    if kind=='rj':
        im=Image.open('rj.jpg').convert('RGB').crop((304,0,1204,1600)).resize((W,H),Image.LANCZOS)
        bg=ImageEnhance.Sharpness(im).enhance(1.2).convert('RGBA')
    else:
        s=Image.radial_gradient('L').resize((2400,2400)).crop((560,500,1640,2420))
        bg=Image.composite(Image.new('RGB',(W,H),(16,10,6)),Image.new('RGB',(W,H),(196,120,48)),s).convert('RGBA')
        bk=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(bk);random.seed(4)
        for _ in range(90):
            x,y,r=random.randrange(W),random.randrange(H),random.randrange(10,46)
            d.ellipse([x-r,y-r,x+r,y+r],fill=(255,random.randrange(170,230),110,random.randrange(30,110)))
        bg.alpha_composite(bk.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(bg)
    shade(bg,0,520,170,0)
    d=ImageDraw.Draw(bg)
    f=fit(S,'જન્મદિવસ',400,1010,700)
    d.text((540,300),'જન્મદિવસ',font=f,fill=WHITE,anchor='mm')
    if kind=='vk':
        c=Image.open('vk_cut.png').convert('RGBA');k=1060/c.width
        c=c.resize((1060,int(c.height*k)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,70,2))
        bg.alpha_composite(c.crop((0,0,1060,min(c.height,H-470))),(10,H-min(c.height,H-470)))
    shade(bg,1180,H,0,235)
    d=ImageDraw.Draw(bg)
    def t(x,y,s,font,fill=WHITE,a='la'):
        d.text((x+2,y+3),s,font=font,fill=(0,0,0),anchor=a);d.text((x,y),s,font=font,fill=fill,anchor=a)
    t(52,42,'1 જાન્યુઆરી 2027',N(36,700)); t(1028,42,'ભારત સેતુ ખાસ અંક',N(36,700),a='ra')
    y=520
    for i,(big,small) in enumerate(lines):
        yy=[520,800,1080][i]
        t(52,yy,big[0],S(78,700),GOLD if i==1 else WHITE);t(52,yy+84,big[1],S(78,700),GOLD if i==1 else WHITE)
        t(54,yy+184,small,N(32,700))
    t(52,1470,'ખાસ વ્યક્તિ',N(40,900),GOLD)
    t(48,1520,name,fit(S,name,180,990,700))
    t(52,1712,post,N(42,700))
    t(52,1780,'હાર્દિક શુભેચ્છાઓ!',S(78,600),GOLD)
    g=lg(250);bg.alpha_composite(g,(W-g.width-30,H-g.height-24))
    bg.convert('RGB').save(out,quality=95)
def paper(src,box,name,post,genitive,out):
    random.seed(9)
    base=Image.new('RGB',(W,H),(240,232,214))
    noise=Image.effect_noise((W,H),14).convert('L')
    bg=Image.blend(base,Image.merge('RGB',[noise]*3),0.07).convert('RGBA')
    d=ImageDraw.Draw(bg)
    def c(y,s,font,fill=INK,x=540): d.text((x,y),s,font=font,fill=fill,anchor='mm')
    def rule(y,w=3): d.line([(40,y),(1040,y)],fill=INK,width=w)
    g=lg(300);bg.alpha_composite(g,((W-g.width)//2,18));d=ImageDraw.Draw(bg)
    c(338,'બર્થડે સમાચાર',fit(S,'બર્થડે સમાચાર',150,980,700))
    rule(405,6);c(437,'ખાસ આવૃત્તિ   •   શુક્રવાર, 1 જાન્યુઆરી 2027   •   ભારત સેતુ',fit(N,'ખાસ આવૃત્તિ   •   શુક્રવાર, 1 જાન્યુઆરી 2027   •   ભારત સેતુ',30,980,700));rule(468)
    d.rectangle([40,490,1040,600],fill=RED);c(543,'આજનો સૌથી મોટો સમાચાર',fit(N,'આજનો સૌથી મોટો સમાચાર',66,940,900),(250,244,230))
    c(668,genitive,fit(S,genitive,130,990,700))
    c(778,'જન્મદિવસ!',S(130,700))
    c(868,'ભારત સેતુ પરિવારમાં ખુશીનો માહોલ',fit(S,'ભારત સેતુ પરિવારમાં ખુશીનો માહોલ',52,980,500),RED)
    rule(908)
    im=Image.open(src).convert('RGB').crop(box).resize((650,740),Image.LANCZOS)
    bg.paste(ImageEnhance.Sharpness(im).enhance(1.2),(390,932));d=ImageDraw.Draw(bg)
    d.rectangle([390,932,1040,1672],outline=INK,width=3)
    d.line([(368,930),(368,1700)],fill=INK,width=2)
    c(1697,f'{name}, {post}',fit(N,f'{name}, {post}',28,640,700),x=715)
    def block(y,title,body):
        d.rectangle([40,y,348,y+56],fill=INK);c(y+29,title,fit(N,title,32,292,900),(250,244,230),194)
        for i,l in enumerate(body): c(y+90+i*42,l,fit(S,l,36,308,500),x=194)
    block(936,'આજની આગાહી',['100% ખુશી,','શુભેચ્છાઓનો','ભારે વરસાદ'])
    block(1186,'તાજા અપડેટ',['• ફોન સતત','રણકતો રહેશે','• કેક કપાવાની','પૂરી શક્યતા'])
    block(1482,'સૂત્રો કહે છે',['પાર્ટી ક્યારે?','જવાબ હજી','બાકી છે!'])
    rule(1724,5)
    c(1762,'જાહેર નોંધ',N(36,900),RED,400)
    c(1814,'સ્વસ્થ રહો, ખુશ રહો, આગળ વધો.',S(44,600),x=400)
    c(1866,'— ભારત સેતુ ન્યુઝ પરિવાર',N(32,700),x=400)
    cake=Image.open('cake.png');cake=cake.resize((int(cake.width*165/cake.height),165),Image.LANCZOS)
    bg.alpha_composite(cake,(860,1735))
    bg.convert('RGB').save(out,quality=95)
magazine('rj','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ',[(('નવું વર્ષ,','નવી સફર'),'સપનાં મોટાં, હિંમત પાકી'),(('ગામનો','અવાજ'),'ગીર સોમનાથથી ભારત સેતુ'),(('આજે','ઉજવણી'),'કેક, શુભેચ્છા અને ખુશી')],'Magazine_Rajak_Naya.jpg')
magazine('vk','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)',[(('નવું વર્ષ,','નવી સફર'),'સપનાં મોટાં, હિંમત પાકી'),(('કચ્છનો','અવાજ'),'ભચાઉથી ભારત સેતુ'),(('આજે','ઉજવણી'),'કેક, શુભેચ્છા અને ખુશી')],'Magazine_N_Vishwakarma.jpg')
paper('rj.jpg',(650,420,1204,1051),'રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','આજે રજાક નાયાનો','Newspaper_Rajak_Naya.jpg')
paper('ref.jpg',(38,370,636,1050),'એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','આજે એન. વિશ્વકર્માનો','Newspaper_N_Vishwakarma.jpg')
c=Image.new('RGB',(2190,3860),(60,60,60))
for i,n in enumerate(['Magazine_Rajak_Naya','Magazine_N_Vishwakarma','Newspaper_Rajak_Naya','Newspaper_N_Vishwakarma']):
    c.paste(Image.open(n+'.jpg'),((i%2)*1110,(i//2)*1940))
c.resize((1095,1930)).save('both.jpg')
