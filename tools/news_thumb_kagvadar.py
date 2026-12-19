import sys; sys.argv=["x","169","A"]
exec(open("/home/claude/kagvadar/build.py").read().split("# ---------- timeline")[0])
from PIL import ImageOps
def make(fmt):
    global W,H,V
    V = fmt=="916"; W,H = (1080,1920) if V else (1280,720)
    bgp = Image.open("/mnt/user-data/uploads/11ff594b-image.jpg"); bgp = bgp.crop((0,0,bgp.width,int(bgp.height*0.885)))
    bg = ImageOps.fit(bgp,(W,H),centering=(0.35,0.5)).filter(ImageFilter.GaussianBlur(1))
    im = bg.convert("RGBA"); ov = Image.new("RGBA",(W,H),(0,0,0,0)); d = ImageDraw.Draw(ov)
    for y in range(H): d.line([0,y,W,y],fill=(0,0,0,int(170*max(0,(y-H*0.35)/(H*0.65)))))
    im.alpha_composite(ov)
    # face circle
    f = Image.open(K+"work/face.jpg"); fw,fh = f.size
    f = f.crop((int(fw*0.04),int(fh*0.0),int(fw*0.04)+int(fh*0.95),int(fh*0.95)))
    R = 420 if V else 300
    f = f.resize((R,R),Image.LANCZOS); m = Image.new("L",(R,R),0); ImageDraw.Draw(m).ellipse([0,0,R-1,R-1],fill=255)
    ring = Image.new("RGBA",(R+24,R+24),(0,0,0,0)); ImageDraw.Draw(ring).ellipse([0,0,R+23,R+23],fill=RED)
    ring.paste(f,(12,12),m)
    fx,fy = (W-R-60, 560) if V else (W-R-50, 110)
    im.alpha_composite(shadow(ring,12,6,120),(fx-24,fy-24))
    np_ = pill("સ્થાનિક રહીશ", H700, 40 if V else 30, NAVY, WHITE, 18, 8, 8)
    im.alpha_composite(np_,(fx+(R+24-np_.width)//2, fy+R+10))
    # tags
    im.alpha_composite(pill("કાગવદર, રાજુલા", H700, 46 if V else 34, RED, WHITE, 18, 8, 8),(30,30))
    lw = 250 if V else 190; lg = LOGO.resize((lw,int(LOGO.height*lw/LOGO.width)),Image.LANCZOS); im.alpha_composite(lg,(W-lw-20,16))
    # number contrast
    nb = hstack([pill("૪ મહિના", F900, 60 if V else 46, NAVY, YEL, 20, 8, 10), text_img("=", F900, 60 if V else 46, WHITE, 3), pill("૪ મોર", F900, 60 if V else 46, RED, YEL, 20, 8, 10)], 12)
    # headline
    s = 92 if V else 70
    l1 = pill("પવનચક્કીની લાઈનમાં", F900, s, NAVY, YEL, 26, 10, 0); l2 = pill("ચોથા મોરનું મોત!", F900, int(s*1.12), RED, YEL, 26, 10, 0)
    mx = W-40
    for i,l in enumerate([l1,l2]):
        if l.width>mx: l=l.resize((mx,int(l.height*mx/l.width)),Image.LANCZOS)
        if i==0: l1=l
        else: l2=l
    y0 = (H-l1.height-l2.height-140) if V else (H-l1.height-l2.height-40)
    im.alpha_composite(shadow(l1,8,4,120),(30-16,y0-16)); im.alpha_composite(shadow(l2,8,4,120),(30-16,y0+l1.height-16))
    nx,ny = (30, y0-nb.height-30) if V else (40, 120)
    im.alpha_composite(shadow(nb,8,3,120),(nx-16,ny-16))
    q = text_img("જવાબદાર કોણ?", F900, 70 if V else 48, WHITE, 4)
    if V: im.alpha_composite(q,(30,y0+l1.height+l2.height+20))
    else: im.alpha_composite(q,(40,120+nb.height+20))
    return im.convert("RGB")
make("169").save(K+"work/thumb_16x9.jpg",quality=92)
make("916").save(K+"work/cover_9x16.jpg",quality=92)
