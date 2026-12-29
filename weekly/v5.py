import subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/repo/';F=R+'tools/fonts/NotoGuj900.ttf';W,H=1920,1080;RED=(196,18,34);Y=(255,214,60);NAVY=(22,42,96);GR=(50,50,58);DK=(150,0,16);WH=(255,255,255);A,B=656,1264;C=960
f=lambda s:ImageFont.truetype(F,s)
def fit(t,s,w):
    while f(s).getlength(t)>w:s-=2
    return f(s)
def wrap(t,s,w):
    L=['']
    for x in t.split():
        if f(s).getlength((L[-1]+' '+x).strip())<=w:L[-1]=(L[-1]+' '+x).strip()
        else:L.append(x)
    return L
def two(d,t,cx,cy,w,s,c):
    while len(wrap(t,s,w))>2:s-=2
    L=wrap(t,s,w);h=int(s*1.12)
    for i,l in enumerate(L):d.text((cx,cy+(i-(len(L)-1)/2)*h+4),l,font=f(s),fill=c,anchor='mm')
def logo(im,w,x,y):
    l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((w,w));im.paste(l,(int(x-l.width/2),y),l);return l.height
def face(n,s):
    p=Image.open('/home/claude/pub/tv/rep/'+n+'.webp').convert('RGB');m=min(p.size);p=p.crop(((p.width-m)//2,0,(p.width+m)//2,m)).resize((s,s),Image.LANCZOS);a=Image.new('L',(s*4,s*4));ImageDraw.Draw(a).ellipse((0,0,s*4-1,s*4-1),fill=255);return p,a.resize((s,s),Image.LANCZOS)
def base(src,t,place,no,nxt,cnt):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',src,'-frames:v','1','d/v5.png'],check=True)
    im=Image.new('RGB',(W,H),(247,247,249));im.paste(Image.open('d/v5.png').convert('RGB').resize((1536,864),Image.LANCZOS),(192,0));d=ImageDraw.Draw(im)
    d.rectangle((0,0,188,864),fill=NAVY);d.text((94,70),'સમાચાર',font=f(40),fill=WH,anchor='mm');d.ellipse((34,110,154,230),fill=RED);d.text((94,174),str(no),font=f(80),fill=Y,anchor='mm')
    two(d,place,94,330,176,46,Y);d.text((94,430),'28 ડિસેમ્બર',font=f(27),fill=WH,anchor='mm')
    d.rectangle((1732,0,W,864),fill=WH);d.rectangle((1732,0,W,74),fill=RED);d.text((1826,40),'હવે પછી',font=f(42),fill=WH,anchor='mm');y=100
    for p,h,c in nxt:
        d.text((1826,y+14),p,font=fit(p,36,176),fill=RED,anchor='mm');yy=y+52
        for l in wrap(h,29,176)[:4]:d.text((1826,yy),l,font=f(29),fill=GR,anchor='mm');yy+=36
        d.rounded_rectangle((1766,yy,1886,yy+46),10,fill=NAVY);d.text((1826,yy+25),c,font=f(32),fill=Y,anchor='mm');y=yy+76
    d.rectangle((0,864,W,870),fill=RED);return im,d
def story(im,d,head,place,q,rep=None):
    d.rectangle((0,870,W,1000),fill=WH);d.rectangle((0,870,A-20,1000),fill=RED);d.text(((A-20)/2,938),place,font=fit(place,72,A-80),fill=WH,anchor='mm');d.rectangle((B+20,870,W,1000),fill=NAVY)
    d.text(((B+20+W)/2,908),'આગળ શું?',font=f(40),fill=Y,anchor='mm');two(d,q,(B+20+W)/2,960,W-B-60,38,WH)
    if rep:
        n,a,b=rep;p,m=face(n,116);d.ellipse((A+4,875,A+126,997),fill=RED);im.paste(p,(A+7,878),m);d.text((A+142,906),a,font=fit(a,46,B-A-150),fill=RED,anchor='lm');d.text((A+142,962),b,font=fit(b,32,B-A-150),fill=GR,anchor='lm')
    else:two(d,head,C,936,B-A-12,58,RED)
    d.rectangle((0,1000,W,H),fill=RED);d.text((C,1042),'ધોરાજી: સુશાસન એટલે શું?   |   લાઠી: ઠંડીનો કર્ફ્યુ, ગાર્ડન ખાલી!   |   જેતપુર: મરનાર હજી જીવે છે?   |   કચ્છ: તલવાર કેમ ઉપાડી?',font=f(46),fill=WH,anchor='mm')
S=R+'videos/2026-12-27-fatepura-road/1_YouTube_Long_Fatepura_Road_16x9.mp4';N=[('અમરેલી','મોબાઈલ જોઈને માફિયા ભાગ્યા!','00:20'),('કચ્છ','દીકરીએ તલવાર કેમ ઉપાડી?','02:26'),('લાઠી','ઠંડીનો કર્ફ્યુ!','03:47')]
im,d=base(S,45,'ફતેપુરા, દાહોદ',6,N,'');story(im,d,'₹8 કરોડનો રોડ કે કાદવનો શીરો?','ફતેપુરા, દાહોદ','મોબાઈલ જોઈને માફિયા કેમ ભાગ્યા?');im.save('d/s1.png')
im,d=base(S,62,'ફતેપુરા, દાહોદ',6,N,'');story(im,d,'','ફતેપુરા, દાહોદ','મોબાઈલ જોઈને માફિયા કેમ ભાગ્યા?',('kishor','કિશોરકુમાર ડબગર','જિલ્લા પત્રકાર, દાહોદ'));im.save('d/s2.png')
def quiz(q,opts,foot,out,ans=None):
    im=Image.new('RGB',(W,H),RED);d=ImageDraw.Draw(im);d.polygon([(0,0),(420,0),(200,H),(0,H)],fill=DK);d.polygon([(W,0),(1500,0),(1720,H),(W,H)],fill=NAVY)
    for x,t in((255,('આજનો','સવાલ')),(1665,('નામ','કમાઓ'))):
        for i,l in enumerate(t):d.text((x+40*(1 if x<900 else -1),440+i*170),l,font=f(120),fill=Y,anchor='mm')
    d.rounded_rectangle((A+4,24,B-4,H-24),34,fill=WH);h=logo(im,215,C,40);y=40+h+22
    d.rounded_rectangle((A+34,y,B-34,y+92),20,fill=RED);d.text((C,y+50),'ગામડાંની ગુગલી',font=fit('ગામડાંની ગુગલી',62,500),fill=Y,anchor='mm');y+=122
    L=wrap(q,52,540)
    for l in L:d.text((C,y+30),l,font=f(52),fill=GR,anchor='mm');y+=64
    y+=16
    for i,o in enumerate(opts):
        g=ans==i;d.rounded_rectangle((A+34,y,B-34,y+84),18,fill=(20,130,60) if g else (238,240,246));d.ellipse((A+46,y+9,A+112,y+75),fill=WH if g else NAVY);d.text((A+79,y+45),str(i+1),font=f(46),fill=(20,130,60) if g else WH,anchor='mm');d.text((A+132,y+45),o,font=fit(o,48,B-A-190),fill=WH if g else NAVY,anchor='lm');y+=98
    d.rounded_rectangle((A+34,H-162,B-34,H-52),18,fill=Y);two(d,foot,C,H-110,B-A-90,40,DK);im.save(out)
quiz('ઉદ્ઘાટનમાં ચમકું, પહેલા વરસાદે તૂટું. કાગળ પર પાકો, ગામમાં ખાડો. હું કોણ?',['નેતાનું વચન','ગામનો રોડ','સરકારી ફાઈલ'],'જવાબ અને ગામનું નામ ચેટમાં લખો!','d/q1.png')
quiz('લીમડીમાં પકડાયેલા પોષડોડાની કિંમત કેટલી?',['₹64,875','₹2,64,875','₹6,64,875'],'જવાબ આ જ લાઈવમાં છે, જોતા રહો!','d/q2.png')
# sheet: wide picture and what an upright phone shows
o=Image.new('RGB',(1080,1900),(232,234,240));d=ImageDraw.Draw(o)
def ph(p,x,y,h):
    c=Image.open(p).crop((A,0,B,H)).resize((int(h*608/1080),h),Image.LANCZOS);d.rounded_rectangle((x-12,y-26,x+c.width+12,y+h+26),30,fill=(20,20,24));o.paste(c,(x,y))
d.text((540,42),'લાઈવનો નવો દેખાવ (નમૂનો)',font=f(50),fill=RED,anchor='mm');o.paste(Image.open('d/s1.png').resize((1040,585),Image.LANCZOS),(20,86))
d.text((540,712),'ઊભા ફોનમાં આવું દેખાશે',font=f(46),fill=NAVY,anchor='mm')
for i,p in enumerate(('s1','s2')):ph(f'd/{p}.png',70+i*510,790,760//1)if 0 else None
hh=500;ww=int(hh*608/1080)
xs=[(1080-3*ww-2*60)//2+i*(ww+60) for i in range(3)]
for x,p in zip(xs,('s1','s2','q1')):ph(f'd/{p}.png',x,780,hh)
o.paste(Image.open('d/q2.png').resize((1000,562),Image.LANCZOS),(40,1325));o.save('d/sheet.png')
