import re
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
src=open("/home/claude/repo/tools/babra_truck_scooter/thumb.py").read();exec(src.split("P=crop(")[0]);exec("def fit("+src.split("def fit(")[1].split("def bgd(")[0])
PU=Image.open("p_pull.png").convert("RGB");WA=Image.open("p_water.png").convert("RGB");JP=Image.open("jpc.png");JP=JP.crop(JP.getchannel("A").point(lambda q:255 if q>90 else 0).getbbox())
r_,g_,b_,al=JP.split();JP=Image.merge("RGB",(r_,g_,b_)).point(lambda v:min(255,int(255*(v/255)**.78)));JP.putalpha(al.point(lambda q:max(0,min(255,int((q-90)*1.7)))))
def en(i): return ImageEnhance.Color(ImageEnhance.Contrast(i.point(lambda v:min(255,int(255*(v/255)**.85)))).enhance(1.12)).enhance(1.15)
def cut(i,x0,y0,w,h,W_,H_): return en(i.crop((x0,y0,x0+w,y0+h)).resize((W_,H_),Image.LANCZOS))
def put(im,p,h,x,bot):
    p=p.resize((int(p.width*h/p.height),h),Image.LANCZOS);y=bot-h;g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));w=g.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(2));im.paste((60,60,68),mask=g.filter(ImageFilter.GaussianBlur(22)).point(lambda q:int(q*.6)));im.paste("white",mask=w);im.paste(p,(x,y),p);return p.width
def tx(d): return lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=12,stroke_fill="white")
def rep(d,x,y,z=1.,c=0):
    n,p="રસીદ સુમરા","પત્રકાર";f,g,k=F(44*z,0),F(48*z),F(34*z,0);a=d.textlength("અહેવાલ",f)+46*z;w=a+max(d.textlength(n,g),d.textlength(p,k))+54*z;h=132*z;x=x-w/2 if c else x
    d.rounded_rectangle((x,y,x+w,y+h),14,fill="white",outline=RED,width=4);d.rounded_rectangle((x,y,x+a,y+h),14,fill=RED);d.text((x+a/2,y+h/2+3),"અહેવાલ",font=f,fill="white",anchor="mm");m=x+a+(w-a)/2;d.text((m,y+h*.36),n,font=g,fill=DK,anchor="mm");d.text((m,y+h*.77),p,font=k,fill=RED,anchor="mm")
def nm(d,cx,y,fs):
    s,r="જૈમિન પાઠક","એડવોકેટે શું કહ્યું?";f,g=F(fs),F(fs*.7,0);w=max(d.textlength(s,f),d.textlength(r,g))+46;h=fs*2.4;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill="white",outline=(205,205,210),width=3);d.rectangle((cx-w/2,y+8,cx-w/2+9,y+h-8),fill=RED);d.text((cx+4,y+h*.34),s,font=f,fill=RED,anchor="mm");d.text((cx+4,y+h*.75),r,font=g,fill=DK,anchor="mm")
W,H=1920,1080
def long():
    im=Image.new("RGB",(W,H),"white");im.paste(cut(PU,0,390,1472,2120,750,1080),(1170,0));m=np.zeros((H,W),np.uint8);m[:]=np.clip((1330-np.arange(W))/160,0,1)*255;im.paste((255,255,255),mask=Image.fromarray(m))
    w=put(im,JP,700,690,H);logo(im,300,240,-18,12);d=ImageDraw.Draw(im);t=tx(d)
    t(50,140,"લીલીયા",F(200),RED);t(56,285,"જિ. અમરેલી",F(64,0),DK);s="ખાડો કોનો?";t(50,470,s,fit(d,s,150,720),DK);s="ભોગ કોનો?";t(50,650,s,fit(d,s,190,770),RED);s="બાઈક સાથે બે જણા અંદર!";t(54,800,s,fit(d,s,80,650),DK)
    rep(d,56,900);nm(d,690+w/2,930,50);im.save("1_YouTube_Long_Thumbnail_Liliya_Khado.jpg",quality=93);return im
if __name__=="__main__": long()
