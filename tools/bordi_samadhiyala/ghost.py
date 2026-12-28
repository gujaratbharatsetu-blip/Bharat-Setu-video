# ભૂત હાઈલાઈટ નમૂનો, 9:16. python3 hook.py [still t1 t2..]
import sys,math,subprocess,numpy as np,cv2,cairocffi as C
from PIL import Image,ImageDraw,ImageFont
W,H,F=1080,1920,30; DUR=9.6; R='/home/claude/repo/'
rng=np.random.default_rng(5)
def font(n,s): return ImageFont.truetype(R+'tools/fonts/'+n,s,layout_engine=ImageFont.Layout.RAQM)
def text(t,s,col,fn='NotoGuj900.ttf',st=0,sc=(0,0,0)):
    f=font(fn,s); b=f.getbbox(t,stroke_width=st); p=8
    im=Image.new('RGBA',(b[2]-b[0]+2*p,b[3]-b[1]+2*p),(*(sc if st else col),0))
    ImageDraw.Draw(im).text((p-b[0],p-b[1]),t,font=f,fill=col+(255,),stroke_width=st,stroke_fill=sc+(255,)); return np.array(im)
def over(fr,sp,x,y,a=1.):
    x,y=int(round(x)),int(round(y)); h,w=sp.shape[:2]
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or a<=0: return
    s=sp[y0-y:y1-y,x0-x:x1-x]; al=cv2.merge([s[...,3]]*3).astype(np.float32)*(a/255)
    d=fr[y0:y1,x0:x1]; d[:]=(d*(1-al)+s[...,:3]*al+.5).astype(np.uint8)
def shadow(sp,r=14,o=.55):
    p=r*3; q=cv2.copyMakeBorder(sp,p,p,p,p,cv2.BORDER_CONSTANT); s=np.zeros_like(q)
    s[...,3]=(cv2.GaussianBlur(q[...,3],(0,0),r)*o).astype(np.uint8)
    im=Image.alpha_composite(Image.fromarray(s),Image.fromarray(q)); return np.array(im),p
ease=lambda x:1-(1-min(max(x,0),1))**3
RED=(208,18,30);INK=(45,48,56)
# ---------- layers
def noise(w,h,s,oct=4):
    o=np.zeros((h,w),np.float32);a=1
    for k in range(oct):
        n=rng.random((max(2,h//s+2),max(2,w//s+2))).astype(np.float32); o+=a*cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC); a*=.55; s=max(2,s//2)
    return (o-o.min())/(o.max()-o.min())
def surf(): 
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); return s,C.Context(s)
def arr(s): return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).copy()
HX,HY=560,1090   # hole on screen
def scene():
    s,c=surf(); g=C.LinearGradient(0,0,0,800); g.add_color_stop_rgb(0,.015,.03,.07); g.add_color_stop_rgb(1,.10,.23,.28)
    c.set_source(g);c.paint()
    m=C.RadialGradient(250,560,60,250,560,330); m.add_color_stop_rgba(0,.85,.95,.9,.55); m.add_color_stop_rgba(1,.6,.9,.9,0); c.set_source(m); c.paint()
    c.set_source_rgb(.93,.95,.86); c.arc(250,560,78,0,7); c.fill()
    for x,y,r in((228,540,16),(275,585,11),(262,525,8)): c.set_source_rgba(.75,.79,.72,.6); c.arc(x,y,r,0,7); c.fill()
    c.set_source_rgb(.02,.045,.06)
    x=-20
    for w,h,roof in((170,120,0),(120,165,1),(150,105,0),(0,0,0),(140,120,1),(190,175,0),(130,110,1),(200,140,0)):
        if w==0: x=600; continue
        c.rectangle(x,800-h,w,h+20); c.fill()
        if roof: c.move_to(x-12,800-h);c.line_to(x+w/2,745-h);c.line_to(x+w+12,800-h);c.fill()
        x+=w-4
    c.set_source_rgba(.95,.7,.25,.75)
    for a,b in((60,722),(190,690),(790,680),(980,710)): c.rectangle(a,b,22,30); c.fill()
    # bare tree
    c.set_source_rgb(.01,.025,.035); c.set_line_cap(C.LINE_CAP_ROUND)
    def br(x,y,a,l,w):
        if w<1.4: return
        X,Y=x+l*math.cos(a),y+l*math.sin(a); c.set_line_width(w); c.move_to(x,y); c.line_to(X,Y); c.stroke()
        for d in(-.42,.33): br(X,Y,a+d+rng.uniform(-.15,.15),l*rng.uniform(.68,.82),w*.68)
    br(940,870,-math.pi/2-.08,130,30)
    c.set_source_rgb(.035,.06,.055); c.rectangle(0,795,W,H); c.fill()
    bg=arr(s)[...,2::-1].copy()
    # road texture
    tw,th=800,2400; n=noise(tw,th,60,6); fine=rng.normal(0,9,(th,tw))
    t=95+45*n+fine; 
    for y in range(0,th,300): t[y:y+7]*=.45
    t=np.clip(t,0,255).astype(np.uint8); tex=cv2.merge([(t*.72).astype(np.uint8),(t*.86).astype(np.uint8),(t*.9).astype(np.uint8)])
    src=np.float32([[0,0],[tw,0],[tw,th],[0,th]]); dst=np.float32([[485,797],[610,797],[1420,H+40],[-330,H+40]])
    M=cv2.getPerspectiveTransform(src,dst)
    road=cv2.warpPerspective(tex,M,(W,H),flags=cv2.INTER_AREA); mk=cv2.warpPerspective(np.full((th,tw),255,np.uint8),M,(W,H))
    shade=np.interp(np.arange(H),[797,1000,1500,1920],[.45,.95,.85,.5]).astype(np.float32)[:,None,None]
    f=cv2.merge([mk]*3)/255.; bg=(bg*(1-f)+road*shade*f).astype(np.uint8)
    return bg
BG=scene()
def cracks():
    # polylines in screen space radiating from hole, perspective-flattened
    L=[]
    def go(x,y,a,l,w,d0):
        d=d0
        for k in range(int(l)):
            a2=a+rng.uniform(-.6,.6); st=rng.uniform(22,48)*(1+(y-HY)/900)
            X,Y=x+st*math.cos(a2),y+st*.42*math.sin(a2); L.append((x,y,X,Y,w*(1-k/l*.75),d)); d+=st
            if rng.random()<.22 and w>4: go(X,Y,a2+rng.choice([-.9,.9]),l*.45,w*.55,d)
            x,y=X,Y
    for i in range(11):
        a=i/11*2*math.pi+rng.uniform(-.2,.2); go(HX+120*math.cos(a),HY+42*math.sin(a),a,11,11,0)
    return L
CR=cracks()
FOG=noise(W*2,900,260,5); FOG=np.clip((FOG-.42)*2.2,0,1)
fy=np.interp(np.arange(900),[0,250,600,900],[0,1,.7,0]).astype(np.float32)[:,None]
def ghost(t,rise):
    """returns BGRA premult -> (rgb float, alpha) for full frame"""
    s,c=surf(); h=640; top=HY-h*rise+10; sway=14*math.sin(t*2.1); cx=HX+sway; w=168
    c.save(); c.rectangle(0,0,W,HY); c.new_sub_path(); 
    c.save(); c.translate(HX,HY); c.scale(150,50); c.arc(0,0,1,0,7); c.restore(); c.clip()
    def body():
        c.new_path(); c.move_to(cx-w,top+230)
        c.curve_to(cx-w,top-60,cx+w,top-60,cx+w,top+230)
        bx=HX; b=top+h+60
        c.curve_to(cx+w+34,top+400+8*math.sin(t*3),bx+150,b-150,bx+95+14*math.sin(t*4),b)
        c.line_to(bx-95+14*math.sin(t*4+1),b)
        c.curve_to(bx-150,b-150,cx-w-34,top+400+8*math.cos(t*3),cx-w,top+230); c.close_path()
    # arms
    for sg in(-1,1):
        a=math.sin(t*2.6+sg)*18
        c.move_to(cx+sg*(w-30),top+255); c.curve_to(cx+sg*(w+70),top+235,cx+sg*(w+120),top+200+a,cx+sg*(w+128),top+130+a)
        c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(56); c.set_source_rgba(.84,.95,.94,1); c.stroke()
        for q in(-.5,0,.5):
            hx,hy=cx+sg*(w+128),top+125+a; c.move_to(hx,hy); c.line_to(hx+math.sin(q)*62,hy-math.cos(q)*62); c.set_line_width(19); c.stroke()
    body(); g=C.LinearGradient(0,top,0,top+h); g.add_color_stop_rgba(0,.97,1,.99,1); g.add_color_stop_rgba(.55,.76,.92,.92,1); g.add_color_stop_rgba(1,.25,.62,.55,.6); c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    g=C.RadialGradient(cx-60,top+110,30,cx,top+230,330); g.add_color_stop_rgba(0,1,1,1,.35); g.add_color_stop_rgba(.55,.4,.62,.68,.05); g.add_color_stop_rgba(1,.02,.16,.2,.62); c.set_source(g); c.paint()
    for k in(-95,-35,40,100):  # folds
        c.move_to(cx+k,top+330); c.curve_to(cx+k*1.1+10*math.sin(t*3+k),top+430,cx+k*.9,top+520,HX+k*.6,top+h); c.set_line_width(13); c.set_source_rgba(.1,.32,.36,.22); c.stroke()
    c.restore()
    for sg in(-1,1): # eyes
        c.save(); c.translate(cx+sg*62,top+150); c.rotate(sg*.22); c.scale(36,50); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.02,.03,.05); c.fill()
        ex,ey=cx+sg*62+5*math.sin(t*3),top+158; g=C.RadialGradient(ex,ey,1,ex,ey,27); g.add_color_stop_rgba(0,1,.85,.5,1); g.add_color_stop_rgba(.3,1,.15,.05,1); g.add_color_stop_rgba(1,1,0,0,0); c.set_source(g); c.arc(ex,ey,27,0,7); c.fill()
    c.save(); c.translate(cx,top+252); c.scale(40,34+16*abs(math.sin(t*4))); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(.03,.03,.05); c.fill()
    c.restore(); s.flush(); return arr(s)
def addglow(fr,mask,col,sig,k):
    q=cv2.GaussianBlur(cv2.resize(mask,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),sig/4); q=cv2.resize(q,(W,H))
    g=cv2.merge([cv2.convertScaleAbs(q,alpha=k*x) for x in col]); cv2.add(fr,g,fr)
def road(t,rise,spread,zoom,shake):
    fr=BG.copy(); pul=.8+.2*math.sin(t*9)
    s,c=surf(); c.set_line_cap(C.LINE_CAP_ROUND); 
    for x,y,X,Y,w,d in CR:
        if d<spread: c.set_line_width(max(w*min(1,(spread-d)/80),.5)); c.set_source_rgba(1,1,1,1); c.move_to(x,y); c.line_to(X,Y); c.stroke()
    hs=min(1,spread/160)
    if hs>0:
        n=26; 
        for i in range(n):
            a=i/n*2*math.pi; r=1+.13*math.sin(i*2.7)+.08*math.sin(i*5.1); p=(HX+138*hs*r*math.cos(a),HY+46*hs*r*math.sin(a)); (c.move_to if i==0 else c.line_to)(*p)
        c.close_path(); c.fill()
    m=arr(s)[...,3].copy(); addglow(fr,m,(.25,1,.62),46,1.5*pul)
    inv=cv2.merge([255-m]*3); fr=cv2.multiply(fr,inv,scale=1/255.)
    core=cv2.erode(m,np.ones((3,3),np.uint8)); addc=cv2.merge([cv2.convertScaleAbs(core,alpha=x*pul) for x in(.10,.62,.36)]); cv2.add(fr,addc,fr)
    if rise>0:
        g=ghost(t,rise); a=g[...,3]; addglow(fr,a,(.35,.85,.75),70,.75)
        fr=cv2.multiply(fr,cv2.merge([255-a]*3),scale=1/255.); cv2.add(fr,cv2.cvtColor(g,cv2.COLOR_BGRA2RGB),fr)
    for sp,y0,k in((38,560,.34),(-60,800,.42)):
        o=int((t*sp)%W); f=(FOG[:,o:o+W]*fy*k); d=fr[y0:y0+900]; f=f[...,None]; d[:]=(d*(1-f)+np.float32([150,190,190])*f).astype(np.uint8)
    dx,dy=shake*math.sin(t*71),shake*math.cos(t*83)
    M=np.float32([[zoom,0,HX*(1-zoom)+dx],[0,zoom,950*(1-zoom)+dy]])
    return cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VIG=np.clip(1.12-.62*((xx/W-.5)**2*2.2+(yy/H-.52)**2*2.1)*1.5,.35,1); VIG8=cv2.merge([(VIG*255).astype(np.uint8)]*3)
# ---------- footage
def clip(name,ss,n,cx):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i','/mnt/user-data/uploads/'+name,'-an','-vf',f'fps={F},scale=-2:{H}:flags=lanczos,crop={W}:{H}:{cx}:0,eq=saturation=0.72:contrast=1.06','-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,H,W,3)
# ---------- cards
def card(l1,l2,s1=92,s2=54):
    a=text(l1,s1,RED); parts=[text(t,s2,c) for t,c in l2]; gap=4
    w2=sum(p.shape[1] for p in parts)+gap*(len(parts)-1); h2=max(p.shape[0] for p in parts)
    w=max(a.shape[1],w2)+110; w=min(w,1000); h=a.shape[0]+h2+66
    im=Image.new('RGBA',(w,h),(255,255,255,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),26,fill=(255,255,255,250)); d.rounded_rectangle((0,0,44,h-1),26,fill=RED+(255,)); d.rectangle((20,0,44,h-1),fill=(255,255,255,255)); 
    im.alpha_composite(Image.fromarray(a),(62,20)); x=62
    f=font('NotoGuj900.ttf',s2)
    for t,c in l2: d.text((x+8,h-46),t,font=f,fill=c+(255,),anchor='ls'); x+=f.getlength(t)
    return shadow(np.array(im),16,.5)
CARDS=[(0.0,2.95,card('સાવધાન!',[('રોડ નીચે ',INK),('કંઈક છુપાયું છે...',RED)],120,58)),
 (3.05,6.0,card('ઉપવાસ પર બેઠા!',[('પંચાયત કચેરીના ',INK),('આંગણે',RED)],100,58)),
 (6.1,9.6,card('ભૂત કે ભ્રષ્ટાચાર?',[('જુઓ ',INK),('પૂરો અહેવાલ',RED)],100,66))]
PLACE=shadow(text('બોરડી સમઢિયાળા',90,(228,20,32),st=9,sc=(255,255,255)),10,.7)
SUB=shadow(text('તાલુકો જેતપુર, જિલ્લો રાજકોટ',42,(255,255,255),'NotoGuj700.ttf',4,(12,20,40)),8,.7)
GF=text('ગ્રાફિક્સ',34,(255,255,255),'NotoGuj700.ttf',3,(0,0,0))
lg=Image.open(R+'assets/brand/bharat_setu_logo.png').convert('RGBA'); lg=lg.crop(lg.getbbox()); lg.thumbnail((190,190),Image.LANCZOS); LOGO=shadow(np.array(lg),9,.6)
def bar():
    im=Image.new('RGBA',(W,92),(255,255,255,255)); d=ImageDraw.Draw(im); d.rectangle((470,0,W,92),fill=RED+(255,))
    a=text('ભારત સેતુ ન્યૂઝ',44,(20,40,95)); b=text('પૂરો અહેવાલ જુઓ',44,(255,255,255))
    for q,x0,x1 in((a,0,470),(b,470,W)): im.alpha_composite(Image.fromarray(q),(x0+(x1-x0-q.shape[1])//2,(92-q.shape[0])//2))
    return np.array(im)
BAR=bar()
def overlay(fr,t,gfx):
    over(fr,PLACE[0],44-PLACE[1],318-PLACE[1]); over(fr,SUB[0],50-SUB[1],432-SUB[1]); over(fr,LOGO[0],W-44-lg.width-LOGO[1],120-LOGO[1])
    if gfx: over(fr,GF,48,1600-10)
    for a,b,(sp,p) in CARDS:
        if a<=t<b:
            e=1 if a==0 else ease((t-a)/.3); q=1+.03*math.exp(-(t-a)*7)*math.cos((t-a)*30)
            over(fr,sp,44-p+(1-e)*W,1270-p)
    over(fr,BAR,0,1700)
A=B=None
def frame(t):
    global A
    if t<3.0:
        sp=ease(t/2.2)*620; rise=ease((t-1.25)/1.4)*.62 if t>1.25 else 0
        fr=road(t,rise,sp+60,1+.035*t,10*math.exp(-max(t-1.25,0)*5) if t>1.25 else 4*math.exp(-t*4)); g=1
    elif t<6.05:
        if A is None: A=[clip('fdf5bc3e-1000313916.mp4',2,46,900),clip('e3019a65-1000313917.mp4',2,48,1010)]
        i=int(round((t-3)*F)); k=0 if i<45 else 1; j=i-45*k; fr=A[k][min(j,len(A[k])-1)]; z=1.02+.02*j/F
        M=np.float32([[z,0,W/2*(1-z)],[0,z,225]]); fr=cv2.warpAffine(fr,M,(W,H),borderMode=cv2.BORDER_REFLECT); g=0
    else:
        u=t-6.05; rise=.35+.42*ease(u/.9); fr=road(t,rise,900,1.02+.10*ease(u/3.4),16*math.exp(-u*4)); g=1
    if g: fr=cv2.multiply(fr,VIG8,scale=1/255.)
    for c in(3.0,6.05):
        if 0<=t-c<.13: fr=cv2.convertScaleAbs(fr,alpha=1,beta=170*(1-(t-c)/.13))
    if g and (int(t*F)%47 in(0,3)): fr=cv2.convertScaleAbs(fr,alpha=1.35)
    fr=np.ascontiguousarray(fr); overlay(fr,t,g); return fr
def audio():
    sr=48000;n=int(DUR*sr);t=np.arange(n)/sr;o=np.zeros(n)
    def lp(x,a): 
        from scipy.signal import butter,sosfilt; return sosfilt(butter(2,a,'low' if np.isscalar(a) else 'band',fs=sr,output='sos'),x)
    r=np.random.default_rng(3); w=lp(r.normal(size=n),(250,700)); o+=w/abs(w).max()*.20*(.55+.45*np.sin(2*np.pi*.23*t))
    o+=.12*np.sin(2*np.pi*55*t)+.08*np.sin(2*np.pi*58.3*t)+.045*np.sin(2*np.pi*(110+2*np.sin(3*t))*t)
    def put(a,x): i=int(a*sr); x=x[:n-i]; o[i:i+len(x)]+=x
    def boom(l=1.1,g=.6): u=np.arange(int(l*sr))/sr; return g*np.sin(2*np.pi*(46*u+18*(1-np.exp(-u*9))))*np.exp(-u*4)
    def whoosh(g=.35): u=np.arange(int(.45*sr))/sr; x=lp(r.normal(size=len(u)),(500,3500)); return g*x/abs(x).max()*np.sin(np.pi*u/.45)**2
    def ding(): u=np.arange(int(.9*sr))/sr; return .16*(np.sin(2*np.pi*1318*u)+.5*np.sin(2*np.pi*2637*u))*np.exp(-u*6)
    def oooh(l=1.5,g=.2): u=np.arange(int(l*sr))/sr; f=300+150*np.sin(np.pi*u/l)+9*np.sin(2*np.pi*5.5*u); ph=2*np.pi*np.cumsum(f)/sr; return g*(np.sin(ph)+.3*np.sin(2*ph))*np.sin(np.pi*u/l)**1.3
    def crack(): 
        x=np.zeros(int(1.3*sr)); 
        for _ in range(26): i=int(r.random()**1.4*1.2*sr); k=min(900,len(x)-i); x[i:i+k]+=r.normal(size=k)*np.exp(-np.arange(k)/130)*r.uniform(.1,.3)
        return lp(x,3800)
    for a,x in((0,boom()),(0,crack()),(1.25,boom()),(1.3,oooh()),(2.9,whoosh()),(3.05,ding()),(5.9,whoosh(.45)),(6.05,boom(1.6,.75)),(6.15,oooh(2.2,.24)),(6.2,crack())): put(a,x)
    for b in np.arange(3.2,6,.72):
        put(b,boom(.35,.32)); put(b+.2,boom(.35,.22))
    o*=np.minimum(1,(DUR-t)/.3); o=np.tanh(o*1.1); import wave
    with wave.open('a.wav','wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sr);f.writeframes((o/abs(o).max()*.85*32767).astype('<i2').tobytes())
if sys.argv[1:2]==['still']:
    ims=[cv2.resize(frame(float(x)),(432,768),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; Image.fromarray(np.hstack(ims)).save('still.jpg',quality=92)
else:
    audio(); p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i','a.wav','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-movflags','+faststart','-shortest',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(int(DUR*F)): p.stdin.write(frame(i/F).tobytes())
    p.stdin.close(); print(p.wait())
