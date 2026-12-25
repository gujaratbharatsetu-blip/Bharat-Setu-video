import numpy as np
from PIL import Image,ImageDraw,ImageFont
L=Image.open('/home/claude/bharat-setu-video/assets/brand/bharat_setu_logo.png').convert('RGBA')
# strip text
px=np.array(L);w=tuple(int(v) for v in np.median(px[1040:1048,300:1100].reshape(-1,4),0));d=ImageDraw.Draw(L);d.polygon([(168,948),(1292,948),(1262,1046),(146,1046)],fill=w)
f=ImageFont.truetype('/home/claude/bharat-setu-video/tools/fonts/NotoGuj900.ttf',104,layout_engine=ImageFont.Layout.RAQM);T=Image.new('RGBA',(1100,180));t=ImageDraw.Draw(T)
a='મેરી ';b='ક્રિસમસ';wa=t.textlength(a,font=f);wb=t.textlength(b,font=f);x0=550-(wa+wb)/2
t.text((x0,90),a,font=f,fill=(214,8,14,255),anchor='lm');t.text((x0+wa,90),b,font=f,fill=(10,14,140,255),anchor='lm')
T=T.transform(T.size,Image.AFFINE,(1,.17,-15,0,1,0),Image.BICUBIC);bb=T.getbbox();T=T.crop(bb);cx,cy=704,997
L.alpha_composite(T,(cx-T.width//2,cy-T.height//2))
for s0,s1 in((cx-T.width//2-230,cx-T.width//2-40),(cx+T.width//2+40,cx+T.width//2+230)):d.polygon([(s0+2,991),(s1+2,991),(s1,1003),(s0,1003)],fill=(214,8,14,255))
L.save('BharatSetu_Logo_MerryChristmas_NoBackground.png')
o=Image.new('RGB',(2000,760))
for k,c in enumerate([(255,255,255,255),(70,110,90,255)]):
    b=Image.new('RGBA',(1000,760),c);b.alpha_composite(L.resize((980,742),Image.LANCZOS),(10,9));o.paste(b.convert('RGB'),(k*1000,0))
o.save('v.jpg')
