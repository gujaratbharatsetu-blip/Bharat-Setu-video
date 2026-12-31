from PIL import Image,ImageFilter,ImageEnhance
def cut(n):
    p=Image.open(n+".png").convert("RGBA");p=p.crop(p.getbbox());p=p.crop((0,0,p.width,int(p.height*.66)));p.save(n+"_c.png");return p
m,z=cut("mamad"),cut("zahir")
def rs(p,h): return p.resize((int(p.width*h/p.height),h),Image.LANCZOS)
a,b=rs(z,900),rs(m,900)
duo=Image.new("RGBA",(a.width+b.width+20,900));duo.alpha_composite(a,(0,0));duo.alpha_composite(b,(a.width+20,0));duo.save("duo.png");print(duo.size)
bg=Image.open("st2.jpg").convert("RGB").resize((1600,1200),Image.LANCZOS).crop((0,150,1600,1050));bg=ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(9))).enhance(.6)
x=duo.copy();x.thumbnail((1060,860),Image.LANCZOS);bg.paste(x,((1600-x.width)//2,900-x.height),x);bg.save("acc.jpg",quality=95)
