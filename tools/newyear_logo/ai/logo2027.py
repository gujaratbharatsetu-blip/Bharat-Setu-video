# BHARAT SETU New Year logo, FINAL builder (30 Dec 2026). Original logo untouched + big hanging board + Tiku and Jeet (duo2.mp4, AI clip on green).
# corner(c, mode, chars) -> RGBA frame of the 30 s corner cycle: actors come for 10 s, then only logo and board, right-aligned.
# mode "both" until 31 Dec, "welcome" from 1 to 7 Jan 2027; from 8 Jan the plain logo. Never on accident or death stories.
# 9:16 videos: chars=False in the corner. python3 logo2027.py [test]
import sys,os,subprocess,numpy as np,cv2
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,'..');sys.argv,ARGS=[sys.argv[0]],sys.argv[1:]
src=open('big.py').read().replace('-i duo.mp4','-i duo2.mp4');exec(src[:src.index('if __name__')])
P,Q=ny.PW,ny.PH
def pg(a,b,bg,ca,cb,k):
    im=Image.new("RGBA",(P,Q));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,P-1,Q-1),30,fill=bg+(255,),outline=((255,255,255) if bg!=(255,255,255) else ny.NAVY)+(255,),width=9);f=ny.F(k);wa,wb=d.textlength(a,font=f),d.textlength(b,font=f);g=k*.2;x=(P-wa-wb-g)/2;y=Q/2+k*.40
    d.text((x,y),a,font=f,fill=ca,anchor="ls");d.text((x+wa+g,y),b,font=f,fill=cb,anchor="ls");return im
_d=ImageDraw.Draw(Image.new("L",(9,9)));KS=230
while _d.textlength("બાય બાય",font=ny.F(KS))+_d.textlength("2026",font=ny.F(KS))+KS*.2>P-50:KS-=2
ny.BYE=pg("બાય બાય","2026",(255,255,255),ny.NAVY,ny.RED,KS);ny.WEL=pg("વેલકમ","2027",ny.RED,(255,255,255),ny.Y,KS)
W,H=1770,1070;BX=342
def comp(brd,i,e,dx):  # brd = time inside ny.frame, i = clip frame, e = 0..1 actors present, dx = shift of the logo
    F=np.zeros((H,W,4),np.float32)
    if e>0:
        q,ls=key(raw[i%240]);L,R,ok=split(q,ls)
        for p in(place(L,-30+(1-e)*150),place(R,680-(1-e)*150)): p=p*e;F=p+F*(1-p[...,3:])
    im=Image.new("RGBA",(W,H));im.alpha_composite(ny.frame(brd),(BX+int(dx),0));a=np.array(im).astype(np.float32)/255;a[...,:3]*=a[...,3:];F=a+F*(1-a[...,3:])
    A=F[...,3:];return (np.clip(np.dstack([np.where(A>0,F[...,:3]/np.maximum(A,1e-4),0),A]),0,1)*255).astype(np.uint8)
def bt(t,a,b,end): return 0 if t<a else 2.5+t-a if t<a+.8 else 5.2+t-b if t>=b and t<b+.8 else 0 if t>=b+.8 else 3.3+(t-a-.8)%.952 if t<end else 3.3
def big(t,mode="both"): return comp(bt(t,3.9,9.2,99) if mode=="both" else 3.3+t%.952,int(t*24),1,0)
def corner(c,mode="both",chars=True):
    c%=30;e=es(c/.5)*(1-es((c-10.5)/.5)) if chars else 0
    return comp(bt(c,4.4,20,11) if mode=="both" else 3.3+(c%.952 if c<11 else 0),max(0,min(239,int((c-.5)*24))),e,(1-e)*(W-BX-1040))
def j(a): k,t,m,c=a;return big(t,m) if k=="big" else corner(t,m,c)
def jb(i): return Image.fromarray(big(i/24)).resize((1720,1040),Image.LANCZOS).tobytes()
def jc(a): return Image.fromarray(corner(a[0]/24,a[1])).resize((980,592),Image.LANCZOS).tobytes()
if __name__=="__main__":
    if ARGS:
        T=[("big",0,"both",1),("big",3.1,"both",1),("big",4.3,"both",1),("big",6,"both",1),("c",25,"both",1),("c",.25,"both",1),("c",7,"welcome",1),("c",14,"welcome",1)]
        c=Image.new("RGB",(1770,535*4),(60,75,90))
        for n,x in enumerate(T): q=Image.fromarray(j(x)).resize((885,535),Image.LANCZOS);c.paste(q,(n%2*885,n//2*535),q)
        c.save("k.jpg");sys.exit()
    from multiprocessing import Pool
    b=Image.open(ny.R+"assets/places/gujarat/court_building_lawn_from_owner.jpg").convert("RGB");k=max(1920/b.width,1080/b.height);b=b.resize((int(b.width*k)+1,int(b.height*k)+1),Image.LANCZOS).crop((0,0,1920,1080))
    yy=np.linspace(0,1,1080)[:,None,None];bg=Image.fromarray(np.uint8(np.broadcast_to((np.array([.97,.98,1])*(1-yy)+np.array([.82,.87,.94])*yy)*255,(1080,1920,3))))
    def v(sz,pf,o): return subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt",pf,"-s",sz,"-r","24","-i","-"]+o,stdin=subprocess.PIPE)
    CW,CH=490,296
    s=v("1920x1080","rgb24",["-c:v","libx264","-crf","17","-pix_fmt","yuv420p","-movflags","+faststart","../out/Final_NewYear_Logo_silent.mp4"])
    Image.fromarray(big(20/24)).save("../out/Final_Logo_ByeBye2026.png");Image.fromarray(big(135/24)).save("../out/Final_Logo_Welcome2027.png")
    small={}
    with Pool(3) as p:   # imap keeps memory low
        for f in p.imap(jb,range(240),2): x=bg.copy();q=Image.frombytes("RGBA",(1720,1040),f);x.paste(q,(100,20),q);s.stdin.write(x.tobytes())
        for n,md in(("Both_30-31Dec","both"),("Welcome_1-7Jan","welcome")):
            m=v("980x592","rgba",["-c:v","prores_ks","-profile:v","4444","-qscale:v","16","-pix_fmt","yuva444p10le",f"../out/Corner30s_{n}.mov"])
            for i,f in enumerate(p.imap(jc,[(i,md) for i in range(720)],2)):
                m.stdin.write(f)
                if md=="both" and (i<360 or i>=672): small[i]=Image.frombytes("RGBA",(980,592),f).resize((CW,CH),Image.LANCZOS)
            m.stdin.close();m.wait()
    for i in range(24*17): x=b.copy();q=small[(i-48)%720];x.paste(q,(1920-CW-8,8),q);s.stdin.write(x.tobytes())
    s.stdin.close();s.wait()
