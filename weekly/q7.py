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
def panel(im,q,opts,sec,ans=None):
    """question inside the running news: the bottom 372 px; all of it readable in the middle 608 px"""
    T=708;s=Image.new('L',(W,H));ImageDraw.Draw(s).rectangle((0,T-6,W,H),fill=190);s=s.filter(ImageFilter.GaussianBlur(18));im.paste((0,0,0),(0,0),s)
    im.paste(grad(W,H-T,WH,(232,236,245)),(0,T));d=ImageDraw.Draw(im);d.rectangle((0,T,W,T+7),fill=RED)
    # sides: seen on a wide screen
    im.paste(grad(A-44,H-T-7,RED,DK),(0,T+7));im.paste(grad(W-B-44,H-T-7,NAVY,(8,18,48)),(B+44,T+7));d=ImageDraw.Draw(im)
    d.polygon([(A-44,T+7),(A-4,T+7),(A-44,H)],fill=RED);d.polygon([(B+44,T+7),(B+4,T+7),(B+44,H)],fill=NAVY)
    cx=(A-44)//2;d.text((cx,T+92),'ગામડાંની',font=f(84),fill=WH,anchor='mm');d.text((cx,T+196),'ગુગલી',font=f(124),fill=Y,anchor='mm');box(im,cx-190,T+282,380,56,28,WH);d=ImageDraw.Draw(im);d.text((cx,T+313),'પહેલો સાચો જવાબ જીતે!',font=fit('પહેલો સાચો જવાબ જીતે!',34,340),fill=RED,anchor='mm')
    cx=(B+44+W)//2
    if ans is None:
        d.text((cx,T+66),'ચેટમાં લખો',font=f(66),fill=Y,anchor='mm')
        for i,t in enumerate(('જવાબનો નંબર','તમારું પૂરું નામ','તમારા ગામનું નામ')):
            y=T+118+i*78;box(im,cx-215,y,430,66,16,WH);d=ImageDraw.Draw(im);d.text((cx,y+36),t,font=f(44),fill=NAVY,anchor='mm')
    else:
        d.text((cx,T+74),'સાચો જવાબ',font=f(74),fill=Y,anchor='mm');box(im,cx-230,T+130,460,110,18,GN);d=ImageDraw.Draw(im);d.text((cx,T+188),opts[ans],font=fit(opts[ans],70,420),fill=WH,anchor='mm');d.text((cx,T+294),'તમારો સાચો પડ્યો?',font=f(44),fill=WH,anchor='mm')
    # middle: question, four answers, foot
    w=B-A-20;s=50
    while len(wrap(q,s,w))>2:s-=1
    L=wrap(q,s,w);h=int(s*1.16)
    for i,l in enumerate(L):d.text((C,T+72+(i-(len(L)-1)/2)*h),l,font=f(s),fill=GR,anchor='mm')
    ow=(B-A-28)//2;oh=74
    for i,o in enumerate(opts):
        x=A+8+(i%2)*(ow+12);y=T+136+(i//2)*(oh+12);g=ans==i;dim=ans is not None and not g
        box(im,x,y,ow,oh,16,GN if g else WH,(10,110,50) if g else (240,242,248),4);d=ImageDraw.Draw(im)
        if not g:d.rounded_rectangle((x,y,x+ow-1,y+oh-1),16,outline=(205,210,224),width=2)
        box(im,x+8,y+8,58,58,12,(WH if g else (170,174,186) if dim else RED),(WH if g else (150,154,168) if dim else DK));d=ImageDraw.Draw(im)
        d.text((x+37,y+40),str(i+1),font=f(42),fill=GN if g else WH,anchor='mm');d.text((x+78,y+40),o,font=fit(o,40,ow-92),fill=WH if g else (150,154,166) if dim else NAVY,anchor='lm')
    if ans is None:
        d.text((A+12,H-34),'જવાબ, પૂરું નામ, ગામ લખો',font=f(33),fill=RED,anchor='lm');d.rounded_rectangle((B-138,H-58,B-10,H-12),23,fill=NAVY);d.text((B-74,H-33),f'00:{sec:02d}',font=f(34),fill=Y,anchor='mm')
    else:
        t='સાચો જવાબ: '+opts[ans];d.text((C,H-34),t,font=fit(t,40,w),fill=GN,anchor='mm')
    return im
def winner(im,ansno,anst,name,gam):
    """the first right answer, 10 minutes after the question"""
    im=panel(im,' ',['']*4,0);d=ImageDraw.Draw(im);T=708;im.paste(grad(B-A+8,H-T-7,WH,(232,236,245)),(A-4,T+7));d=ImageDraw.Draw(im)
    box(im,A+34,T+24,B-A-68,60,30,GN,(10,110,50));d=ImageDraw.Draw(im);d.text((C,T+57),f'સાચો જવાબ: {ansno}) {anst}',font=fit(f'સાચો જવાબ: {ansno}) {anst}',42,500),fill=WH,anchor='mm')
    d.text((C,T+118),'પહેલો સાચો જવાબ આપનાર',font=f(38),fill=GR,anchor='mm');d.text((C,T+196),name,font=fit(name,86,B-A-30),fill=RED,anchor='mm');box(im,C-170,T+262,340,72,36,NAVY);d=ImageDraw.Draw(im);d.text((C,T+301),gam,font=fit(gam,50,300),fill=Y,anchor='mm')
    im.paste(grad(W-B-44,H-T-7,NAVY,(8,18,48)),(B+44,T+7));d=ImageDraw.Draw(im);cx=(B+44+W)//2;d.text((cx,T+130),'અભિનંદન!',font=f(104),fill=Y,anchor='mm');d.text((cx,T+240),'હવે પછીનો સવાલ',font=f(46),fill=WH,anchor='mm');d.text((cx,T+300),'થોડી વારમાં',font=f(46),fill=WH,anchor='mm');return im
if __name__=='__main__':
    q='ગુજરાતનો સૌથી ઊંચો પર્વત કયો?';o=['પાવાગઢ','ગિરનાર','ચોટીલા','શેત્રુંજય']
    b=Image.open('d/k1.jpg').convert('RGB').resize((W,H));a1=panel(b.copy(),q,o,18);a2=panel(b.copy(),q,o,0,1);a1.save('d/p1.png')
    q2='"જય જય ગરવી ગુજરાત" કોણે લખ્યું?';o2=['નર્મદ','ઝવેરચંદ મેઘાણી','કલાપી','ઉમાશંકર જોશી'];a3=panel(b.copy(),q2,o2,12)
    v=winner(b.copy(),2,'ગિરનાર','તમારું પૂરું નામ','તમારું ગામ')
    S=Image.new('RGB',(1080,1920),(236,238,243));d=ImageDraw.Draw(S);d.text((540,42),'1. સવાલ (20 સેકન્ડ)',font=f(46),fill=RED,anchor='mm');S.paste(a1.resize((1040,585),Image.LANCZOS),(20,84))
    d.text((540,716),'2. દસ મિનિટ પછી જીતનારનું નામ',font=f(46),fill=GN,anchor='mm');S.paste(v.resize((1040,585),Image.LANCZOS),(20,758))
    d.text((540,1386),'ઊભા ફોનમાં',font=f(42),fill=NAVY,anchor='mm')
    for x,p in((200,a1),(620,v)):S.paste(p.crop((A,0,B,H)).resize((270,480),Image.LANCZOS),(x,1420))
    S.save('/home/claude/out/Gamdani_Googly_Namuno.png')
