from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import re,json
R='/home/claude/bharat-setu-video/'
W,H=1080,1920
def F(s,w=900): return ImageFont.truetype(R+f'tools/fonts/NotoGuj{w}.ttf',s,layout_engine=ImageFont.Layout.RAQM)
RED=(224,28,40);NAVY=(22,40,110);YEL=(255,214,40);WHITE=(255,255,255);INK=(26,28,40)
src=open(R+'website/map.js').read()
DIST=re.findall(r'\["([^"]+)",\s*\d+,\s*\d+,\s*"(M[^"]+)"',src)
def polys(p):
    return [[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+)[ ,]+(-?[\d.]+)',part)] for part in p.split('M') if part.strip()]
ALL=[pt for _,p in DIST for q in polys(p) for pt in q]
mnx,mny=min(x for x,y in ALL),min(y for x,y in ALL);mxx,mxy=max(x for x,y in ALL),max(y for x,y in ALL)
def gmap(hl,width=1020,y0=610):
    k=width/(mxx-mnx)*3;l=Image.new('RGBA',(W*3,H*3),(0,0,0,0));d=ImageDraw.Draw(l)
    T=lambda q:[((30*3)+(x-mnx)*k,y0*3+(y-mny)*k) for x,y in q]
    for name,p in DIST:
        for q in polys(p):
            if len(q)>2: d.polygon(T(q),fill=(255,214,40,150) if name==hl else (255,255,255,14),outline=(255,255,255,95),width=4)
    return l.resize((W,H),Image.LANCZOS)
def bgr():
    s=Image.radial_gradient('L').resize((2600,2600)).crop((760,460,1840,2380))
    return Image.composite(Image.new('RGB',(W,H),(100,4,16)),Image.new('RGB',(W,H),(230,34,45)),s).convert('RGBA')
def poly(bg,pts,fill,shadow=True):
    if shadow:
        sh=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(sh).polygon([(x+8,y+12) for x,y in pts],fill=(0,0,0,110));bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    l=Image.new('RGBA',(W*2,H*2),(0,0,0,0));ImageDraw.Draw(l).polygon([(x*2,y*2) for x,y in pts],fill=fill);bg.alpha_composite(l.resize((W,H),Image.LANCZOS))
def make(cutf,ph,dist,name,post,out,dx=0,cx=818):
    bg=bgr();bg.alpha_composite(gmap(dist))
    d=ImageDraw.Draw(bg)
    def text(x,y,s,size,fill,maxw,w=900,anchor='mm',sh=False):
        f=F(size,w)
        while f.getlength(s)>maxw: size-=2;f=F(size,w)
        if sh: d.text((x+4,y+6),s,font=f,fill=(70,0,8),anchor=anchor)
        d.text((x,y),s,font=f,fill=fill,anchor=anchor)
    logo=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');logo=logo.crop(logo.getbbox());logo=logo.resize((590,int(logo.height*590/logo.width)),Image.LANCZOS)
    lx,ly=(W-logo.width)//2,30
    a=Image.new('L',(W,H),0);a.paste(logo.getchannel('A'),(lx,ly+10))
    sh=Image.new('RGBA',(W,H),(40,0,6,0));sh.putalpha(a.filter(ImageFilter.GaussianBlur(18)).point(lambda v:int(v*0.75)));bg.alpha_composite(sh)
    bg.alpha_composite(logo,(lx,ly))
    d=ImageDraw.Draw(bg)
    # headline
    text(540,545,'જન્મદિવસની',100,WHITE,900,sh=True)
    poly(bg,[(0,630),(1080,602),(1080,740),(0,768)],NAVY)
    d=ImageDraw.Draw(bg);d.line([(0,630),(1080,602)],fill=WHITE,width=4)
    text(540,687,'હાર્દિક શુભેચ્છાઓ',100,YEL,980)
    # person
    c=Image.open(cutf).convert('RGBA');k=ph/c.height;c=c.resize((int(c.width*k),ph),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,60,2))
    y0=780;c=c.crop((0,0,c.width,min(c.height,1500-y0)))
    x=(W-c.width)//2+dx
    a=Image.new('L',(W,H),0);a.paste(c.getchannel('A'),(x,y0))
    glow=Image.new('RGBA',(W,H),(255,255,255,0));glow.putalpha(a.filter(ImageFilter.GaussianBlur(22)).point(lambda v:min(255,int(v*0.9))));bg.alpha_composite(glow)
    bg.alpha_composite(c,(x,y0))
    cake=Image.open('cake.png');cake=cake.resize((250,int(cake.height*250/cake.width)),Image.LANCZOS)
    bg.alpha_composite(cake,(cx,1060 if cx<300 else 1150))
    # date tag
    poly(bg,[(34,1372),(330,1372),(310,1446),(14,1446)],YEL)
    d=ImageDraw.Draw(bg);text(172,1409,'1 જાન્યુઆરી',46,INK,260)
    # lower third
    poly(bg,[(40,1462),(1062,1462),(1036,1600),(14,1600)],WHITE)
    d=ImageDraw.Draw(bg);d.polygon([(40,1462),(68,1462),(42,1600),(14,1600)],fill=RED)
    text(545,1531,name,92,RED,900)
    poly(bg,[(90,1600),(990,1600),(975,1682),(75,1682)],NAVY)
    d=ImageDraw.Draw(bg);text(532,1640,post,46,WHITE,840)
    text(540,1742,'સ્વસ્થ રહો, ખુશ રહો, આગળ વધતા રહો!',48,WHITE,1000,700,sh=True)
    d.rectangle([0,1808,W,1920],fill=NAVY);d.rectangle([0,1800,W,1808],fill=YEL)
    text(540,1862,'ભારત સેતુ ન્યુઝ પરિવાર તરફથી',52,WHITE,1000)
    bg.convert('RGB').save(out,quality=95)
names=[n for n,_ in DIST]
print([n for n in names if 'ગીર' in n or 'કચ્છ' in n])
make('rj_cut.png',1050,'ગીર સોમનાથ','રજાક નાયા','જિલ્લા પત્રકાર, ગીર સોમનાથ','BharatSetu_Birthday_Rajak_Naya.jpg',dx=230,cx=40)
make('vk_cut.png',730,'કચ્છ','એન. વિશ્વકર્મા','પત્રકાર, ભચાઉ (કચ્છ)','BharatSetu_Birthday_N_Vishwakarma.jpg')
a=Image.open('BharatSetu_Birthday_Rajak_Naya.jpg');b=Image.open('BharatSetu_Birthday_N_Vishwakarma.jpg')
c=Image.new('RGB',(2180,1920),(80,80,80));c.paste(a,(0,0));c.paste(b,(1100,0));c.resize((1308,1152)).save('both.jpg')
