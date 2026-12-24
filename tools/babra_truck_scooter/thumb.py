import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52);N="Babra_Truck_Scooter"
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
crop=lambda n:(lambda p:p.crop(p.getchannel("A").point(lambda q:255 if q>90 else 0).getbbox()))(Image.open(n))
P=crop("cut_w.png");TR=ImageEnhance.Brightness(crop("cut_t.png")).enhance(1.08);BG=Image.open("d.jpg").convert("RGB")
def paste(im,p,x,y,w,sh=.6):
    p=p.resize((w,int(p.height*w/p.width)),Image.LANCZOS);g=Image.new("L",im.size);g.paste(p.getchannel("A"),(x,y));im.paste((60,60,68),mask=g.filter(ImageFilter.GaussianBlur(20)).point(lambda q:int(q*sh)));im.paste(p,(x,y),p);return p
def fade(im,box,rev=0):
    m=Image.linear_gradient("L").resize((box[2]-box[0],box[3]-box[1]));im.paste((255,255,255),box[:2]+box[2:],m)
def fit(d,s,z,mw,b=1):
    while d.textlength(s,F(z,b))>mw: z-=2
    return F(z,b)
def pill(d,cx,y,h,s,f,fill): w=d.textlength(s,f)+54;d.rounded_rectangle((cx-w/2,y,cx+w/2,y+h),12,fill=fill);d.text((cx,y+h/2+3),s,font=f,fill="white",anchor="mm")
def logo(im,mw,mh,x,y):
    L=Image.open(R+"assets/brand/bharat_setu_logo.png").convert("RGBA");L.thumbnail((mw,mh),Image.LANCZOS);x=x if x>=0 else im.width-L.width+x
    g=Image.new("L",im.size);g.paste(L.getchannel("A"),(x,y));im.paste((255,255,255),mask=g.filter(ImageFilter.GaussianBlur(9)).point(lambda q:min(255,int(q*1.6))));im.paste(L,(x,y),L)
def bgd(W,H,al): r=max(W/BG.width,H/BG.height);b=BG.resize((int(BG.width*r)+1,int(BG.height*r)+1),Image.LANCZOS);x=(b.width-W)*7//10;return Image.blend(b.crop((x,0,x+W,H)).filter(ImageFilter.GaussianBlur(5)),Image.new("RGB",(W,H),"white"),al)
if __name__=="__main__":
    W,H=1920,1080;im=bgd(W,H,.72);paste(im,TR,790,130,1180)
    m=np.zeros((H,W),np.uint8);m[:]=np.clip((960-np.arange(W))/220,0,1)*235;im.paste((255,255,255),mask=Image.fromarray(m))
    paste(im,P,1210,H-650,740);logo(im,310,235,-20,14);d=ImageDraw.Draw(im);t=lambda x,y,s,f,c,an="lm":d.text((x,y),s,font=f,fill=c,anchor=an,stroke_width=10,stroke_fill="white")
    f=F(50,0);s="બાબરા, અમરેલી";pill(d,60+(d.textlength(s,f)+54)/2,52,88,s,f,RED)
    t(56,310,"વળાંકમાં",fit(d,"વળાંકમાં",230,880),DK);t(56,555,"ટક્કર!",fit(d,"ટક્કર!",300,880),RED);s="સ્કૂટર પર કોણ હતું?";t(60,775,s,fit(d,s,96,880),GR)
    f=F(52,0);s="દયારામ સર્કલ: ટ્રક અને સ્કૂટર";pill(d,60+(d.textlength(s,f)+54)/2,890,104,s,f,RED);im.save(f"BharatSetu_{N}_thumbnail_16x9.jpg",quality=93)
    W,H=1080,1920;im=bgd(W,H,.62);paste(im,TR,-60,400,1180);p=paste(im,P,300,640,780);fade(im,(0,1090,W,1300));d=ImageDraw.Draw(im);d.rectangle((0,1300,W,H),fill="white");logo(im,300,230,-30,205);d=ImageDraw.Draw(im)
    f=F(46,0);s="બાબરા, અમરેલી";pill(d,50+(d.textlength(s,f)+54)/2,230,84,s,f,RED);s="વળાંકમાં ટક્કર!";d.text((W/2,1400),s,font=fit(d,s,190,W-90),fill=RED,anchor="mm",stroke_width=9,stroke_fill="white");s="સ્કૂટર પર કોણ હતું?";d.text((W/2,1550),s,font=fit(d,s,92,W-110),fill=GR,anchor="mm")
    pill(d,W/2,1640,100,"દયારામ સર્કલ: ટ્રક અને સ્કૂટર",F(48,0),RED);im.save(f"BharatSetu_{N}_cover_9x16.jpg",quality=93)
