from jb import *
RED=(190,14,28);P=Image.open("cut.png")
def cover(im,W,H,cx=.5,cy=.5):
    r=max(W/im.width,H/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=int((im.width-W)*cx);y=int((im.height-H)*cy);return im.crop((x,y,x+W,y+H))
s=open(R+"tools/vijpadi_hatya/thumb.py").read();exec(s[s.index("class K:"):s.index("def mk(")].replace("વીજપડી, સાવરકુંડલા","ટીંબી, જાફરાબાદ").replace("રસીદ સુમરા","ભારત સેતુ ન્યૂઝ ડેસ્ક"))
W,H=1920,1080;S=Image.open("src/scrub.jpg");im=Image.blend(cover(S,W,H,.5,.7),Image.new("RGB",(W,H),"white"),.80)
h=1010;p=P.resize((int(P.width*h/P.height),h),Image.LANCZOS);x,y=W-p.width-10,H-h
g=Image.new("L",(W,H));g.paste(p.getchannel("A"),(x,y));im.paste((80,80,88),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*.6)));im.paste(p,(x,y),p)
k=K(im);k.tag(60,56,88,50);k.logo(W-300,14,280)
def t(y,s,z,mw,c,b=1): k.t(56,y,s,k.fit(s,z,mw,b),c)
t(300,"ગૌચર ગાયનું,",190,1080,DK);t(535,"રાજ બાવળનું!",225,1120,RED);t(750,"પત્ર કોણે લખવો પડ્યો?",92,1000,GR);k.rp(60,890)
im.save("BharatSetu_Timbi_Gauchar_thumbnail_16x9.jpg",quality=93)
