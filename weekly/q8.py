import subprocess,sys
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/repo/';F=R+'tools/fonts/NotoGuj900.ttf';W,H=1920,1080;RED=(196,18,34);DK=(140,0,16);Y=(255,206,40);NAVY=(18,36,84);GR=(38,38,46);WH=(255,255,255);GN=(18,138,66);A,B,C=656,1264,960
f=lambda s:ImageFont.truetype(F,s)
def fit(t,s,w):
    while f(s).getlength(t)>w:s-=1
    return f(s)
def wrap(t,s,w):
    L=['']
    for x in t.split():
        if f(s).getlength((L[-1]+' '+x).strip())<=w:L[-1]=(L[-1]+' '+x).strip()
        else:L.append(x)
    return L
def grad(w,h,a,b,vert=True):
    g=Image.linear_gradient('L').resize((w,h)) if vert else Image.linear_gradient('L').rotate(90).resize((w,h));return Image.composite(Image.new('RGB',(w,h),b),Image.new('RGB',(w,h),a),g)
def rr(w,h,r):
    m=Image.new('L',(w*3,h*3));ImageDraw.Draw(m).rounded_rectangle((0,0,w*3-1,h*3-1),r*3,fill=255);return m.resize((w,h),Image.LANCZOS)
def box(im,x,y,w,h,r,a,b=None,sh=0):
    if sh:
        s=Image.new('L',(w+80,h+80));s.paste(rr(w,h,r),(40,40));s=s.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.45));im.paste((0,0,0),(x-40,y-40+sh),s)
    im.paste(grad(w,h,a,b or a),(x,y),rr(w,h,r))
def shell(fr):
    """the whole running picture is made smaller, so nothing of it is covered or cut"""
    im=Image.new('RGB',(W,H));im.paste(grad(W,H,WH,(232,236,245)),(0,0));nw,nh=1258,708;x=(W-nw)//2
    im.paste(grad(x,H,RED,DK),(0,0));im.paste(grad(x,H,NAVY,(8,18,48)),(W-x,0));im.paste(fr.resize((nw,nh),Image.LANCZOS),(x,0));d=ImageDraw.Draw(im);d.rectangle((x,nh,W-x,nh+7),fill=RED)
    cx=x//2;l=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA');l=l.crop(l.getbbox());l.thumbnail((250,190));box(im,cx-145,40,290,230,30,WH);im.paste(l,(cx-l.width//2,155-l.height//2),l);d=ImageDraw.Draw(im)
    d.text((cx,400),'ગામડાંની',font=f(74),fill=WH,anchor='mm');d.text((cx,510),'ગુગલી',font=fit('ગુગલી',122,280),fill=Y,anchor='mm');box(im,cx-142,640,284,250,26,WH);d=ImageDraw.Draw(im)
    for i,t in enumerate(('પહેલો','સાચો જવાબ','જીતે!')):d.text((cx,700+i*68),t,font=fit(t,52,250),fill=RED,anchor='mm')
    return im,x
def panel(fr,q,opts,sec):
    im,x=shell(fr);T=708;d=ImageDraw.Draw(im);cx=W-x//2;d.text((cx,120),'ચેટમાં',font=f(84),fill=Y,anchor='mm');d.text((cx,215),'લખો',font=f(84),fill=Y,anchor='mm')
    for i,(n,t) in enumerate((('1','જવાબ નંબર'),('2','પૂરું નામ'),('3','ગામનું નામ'))):
        y=310+i*130;box(im,cx-146,y,292,104,20,WH);d=ImageDraw.Draw(im);d.text((cx,y+56),t,font=fit(t,52,264),fill=NAVY,anchor='mm')
    d.ellipse((cx-105,740,cx+105,950),fill=WH);d.ellipse((cx-92,753,cx+92,937),fill=RED);d.text((cx,850),str(sec),font=f(110),fill=WH,anchor='mm');d.text((cx,1005),'સેકન્ડ',font=f(46),fill=WH,anchor='mm')
    w=B-A-16;s=54
    while len(wrap(q,s,w))>2:s-=1
    L=wrap(q,s,w);h=int(s*1.16)
    for i,l in enumerate(L):d.text((C,T+82+(i-(len(L)-1)/2)*h),l,font=f(s),fill=GR,anchor='mm')
    ow=(B-A-24)//2;oh=88
    for i,o in enumerate(opts):
        X=A+6+(i%2)*(ow+12);y=T+158+(i//2)*(oh+14);box(im,X,y,ow,oh,18,WH,(240,242,248),4);d=ImageDraw.Draw(im);d.rounded_rectangle((X,y,X+ow-1,y+oh-1),18,outline=(205,210,224),width=2)
        box(im,X+9,y+10,66,68,14,RED,DK);d=ImageDraw.Draw(im);d.text((X+42,y+47),str(i+1),font=f(48),fill=WH,anchor='mm');d.text((X+88,y+47),o,font=fit(o,44,ow-100),fill=NAVY,anchor='lm')
    return im
def winner(fr,no,an,name,gam):
    im,x=shell(fr);T=708;d=ImageDraw.Draw(im);cx=W-x//2
    for y,t in((300,'અભિ'),(410,'નંદન!')):pass
    d.text((cx,330),'અભિનંદન!',font=fit('અભિનંદન!',90,270),fill=Y,anchor='mm')
    for i,t in enumerate(('હવે પછીનો','સવાલ','થોડી વારમાં')):d.text((cx,500+i*72),t,font=f(52),fill=WH,anchor='mm')
    t=f'સાચો જવાબ: {no}) {an}';box(im,A+20,T+28,B-A-40,72,34,GN,(10,110,50));d=ImageDraw.Draw(im);d.text((C,T+67),t,font=fit(t,46,520),fill=WH,anchor='mm')
    d.text((C,T+138),'પહેલો સાચો જવાબ આપનાર',font=f(40),fill=GR,anchor='mm');d.text((C,T+218),name,font=fit(name,88,B-A-20),fill=RED,anchor='mm');box(im,C-180,T+284,360,72,36,NAVY);d=ImageDraw.Draw(im);d.text((C,T+323),gam,font=fit(gam,52,320),fill=Y,anchor='mm');return im
if __name__=='__main__':
    q='ગુજરાતનો સૌથી ઊંચો પર્વત કયો?';o=['પાવાગઢ','ગિરનાર','ચોટીલા','શેત્રુંજય']
    b=Image.open('d/k1.jpg').convert('RGB').resize((W,H));a1=panel(b.copy(),q,o,18);a1.save('d/p1.png')
    q2='"જય જય ગરવી ગુજરાત" કોણે લખ્યું?';o2=['નર્મદ','ઝવેરચંદ મેઘાણી','કલાપી','ઉમાશંકર જોશી'];a3=panel(b.copy(),q2,o2,12)
    v=winner(b.copy(),2,'ગિરનાર','તમારું પૂરું નામ','તમારું ગામ')
    S=Image.new('RGB',(1080,1920),(236,238,243));d=ImageDraw.Draw(S);d.text((540,42),'1. સવાલ (20 સેકન્ડ)',font=f(46),fill=RED,anchor='mm');S.paste(a1.resize((1040,585),Image.LANCZOS),(20,84))
    d.text((540,716),'2. દસ મિનિટ પછી જીતનારનું નામ',font=f(46),fill=GN,anchor='mm');S.paste(v.resize((1040,585),Image.LANCZOS),(20,758))
    S=S.crop((0,0,1080,1365))
    S.save('/home/claude/out/Gamdani_Googly_Namuno.png')
    a3.save('d/p3.png')
