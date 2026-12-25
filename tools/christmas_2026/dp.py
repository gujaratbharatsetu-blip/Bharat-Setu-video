src=open('bug.py').read().split("tag=np.array(L)")[0]
exec(src)
C=base.copy();h=big.rotate(-17,Image.BICUBIC,center=(750,750)).resize((600,600),Image.LANCZOS);lay=Image.new('RGBA',C.size);lay.paste(h,(int(bx-300),int(by-300)))
a=np.array(lay.split()[3]);sh=cv2.GaussianBlur(np.roll(a,14,0),(0,0),9)*.7*(np.array(C.split()[3])/255);z=np.zeros((*a.shape,4),'u1');z[:,:,3]=sh.astype('u1');C.alpha_composite(Image.fromarray(z));C.alpha_composite(lay)
t=Image.fromarray(S[0]).resize((int((x1-x0)*K),SH),Image.LANCZOS);lay=Image.new('RGBA',C.size);lay.paste(t,(int(foot[0]-(360-x0)*K),foot[1]-SH));C.alpha_composite(lay);C=C.crop(C.getbbox())
N=1600;yy,xx=np.mgrid[0:N,0:N].astype('f4');r=np.hypot(xx-N/2+.5,yy-N/2+.5)/(N/2)
def mix(a,b,t):return np.array(a,'f4')*(1-t[...,None])+np.array(b,'f4')*t[...,None]
bg=mix((255,255,255),(255,236,196),np.clip((r-.25)/.65,0,1)**1.5)
rng=np.random.default_rng(8);bk=np.zeros((N,N),'f4')
for i in range(70):
    an=rng.uniform(0,6.28);d=rng.uniform(.5,.9)*N/2;cv2.circle(bk,(int(N/2+d*np.cos(an)),int(N/2+d*np.sin(an))),int(rng.uniform(8,34)),float(rng.uniform(.15,.5)),-1,cv2.LINE_AA)
bk=cv2.GaussianBlur(bk,(0,0),3);bg=bg*(1-bk[...,None]*.55)+np.array([255,196,70])*bk[...,None]*.55
def ring(a,b,w=.004):return np.clip((r-a)/w,0,1)*np.clip((b-r)/w,0,1)
ang=np.arctan2(yy-N/2,xx-N/2);shine=.5+.5*np.cos(ang*4+.8)
gold=mix((186,118,14),(255,232,140),shine);red=mix((150,6,14),(224,18,28),.5+.5*np.cos(ang*2-1))
out=np.clip((r-.952)/.004,0,1)[...,None];bg=bg*(1-out)+red*out
for a,b in((.934,.952),(.988,1.5)):
    m=ring(a,b)[...,None];bg=bg*(1-m)+gold*m
B=Image.fromarray(bg.clip(0,255).astype('u1')).convert('RGBA')
al=np.array(C.split()[3])>40;ys,xs=np.where(al);best=None
for w in range(1400,900,-10):   # largest logo whose pixels all stay inside the ring
    k=w/C.width;px=xs[::37]*k;py=ys[::37]*k
    for dy in range(-120,121,10):
        for dx in range(-60,61,10):
            q=np.hypot(px-w/2+dx,py-C.height*k/2+dy).max()
            if q<.905*N/2:best=(w,dx,dy);break
        if best:break
    if best:break
w,dx,dy=best;print(best);l=C.resize((w,int(C.height*w/C.width)),Image.LANCZOS);X,Y=int(N/2-w/2+dx),int(N/2-l.height/2+dy)
s=np.zeros((N,N),'u1');s[Y:Y+l.height,X:X+w]=np.array(l.split()[3]);k=np.zeros((N,N,4),'u1');k[:,:,3]=(cv2.GaussianBlur(np.roll(s,12,0),(0,0),14)*.35).astype('u1');B.alpha_composite(Image.fromarray(k));B.alpha_composite(l,(X,Y))
B=B.convert('RGB').resize((1080,1080),Image.LANCZOS);B.save('BharatSetu_WhatsApp_DP_Christmas.jpg',quality=96)
m=Image.new('L',(1080,1080));ImageDraw=__import__('PIL.ImageDraw',fromlist=['x']);ImageDraw.Draw(m).ellipse((0,0,1079,1079),fill=255)
v=Image.new('RGB',(2260,1080),(17,27,33));v.paste(B,(0,0));v.paste(B,(1100,0),m);v.paste(B.resize((70,70),Image.LANCZOS),(2185,20),m.resize((70,70)));v.save('v.jpg')
