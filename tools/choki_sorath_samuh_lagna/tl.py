import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52);N="Choki_Sorath"
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
crop=lambda n:(lambda p:p.crop(p.getchannel("A").point(lambda q:255 if q>90 else 0).getbbox()))(Image.open(n))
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
