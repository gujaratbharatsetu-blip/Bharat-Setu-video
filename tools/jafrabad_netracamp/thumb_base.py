import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
R="/home/claude/repo/";RED=(190,14,28);GR=(75,75,82);DK=(45,45,52)
F=lambda s,b=1:ImageFont.truetype(R+"tools/fonts/"+("NotoGuj900" if b else "Hind700")+".ttf",int(s),layout_engine=ImageFont.Layout.RAQM)
def ld(p): i=Image.open(p);return i.crop(i.getchannel("A").point(lambda q:255 if q>40 else 0).getbbox())
HS,BM=ld('hira.png'),ld('bharat.png');bg0=Image.open('bg.png').convert('RGB')
