import jb,numpy as np
from PIL import Image,ImageFilter
def mk(z):
    def logo0(w):
        l=Image.open(jb.R+"assets/brand/bharat_setu_logo.png").convert("RGBA");l=l.crop(l.getbbox());w=int(w*z);l=l.resize((w,int(l.height*w/l.width)),Image.LANCZOS)
        im=Image.new("RGBA",(l.width+30,l.height+30));s=Image.new("RGBA",im.size);s.paste((0,0,0,150),(15,18),l.getchannel("A"));im=s.filter(ImageFilter.GaussianBlur(7));im.alpha_composite(l,(15,15));return [np.array(im)]
    jb.santa=logo0
