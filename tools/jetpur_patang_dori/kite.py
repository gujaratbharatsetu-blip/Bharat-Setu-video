# illustrated scene: boy walking home, a loose kite string drops onto his hand. frame(t,T0,HIT)
import cairocffi as ca,numpy as np,cv2,math
def c(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
class Kite:
    def __init__(s,T):
        s.V=T.V;s.W,s.H=T.W,T.H;s.gy=1240 if s.V else 735;s.u=5.4 if s.V else 4.1;W,H=s.W,s.H
        im=ca.ImageSurface(ca.FORMAT_RGB24,W,H);x=ca.Context(im);g=ca.LinearGradient(0,0,0,s.gy);g.add_color_stop_rgb(0,*c("5fa8dd"));g.add_color_stop_rgb(1,*c("fde6c4"));x.set_source(g);x.paint()
        r=np.random.default_rng(4)
        for k,(col,hh) in enumerate((("d9c3b0",.34),("c49f86",.24))):
            X=-40
            while X<W:
                w=r.uniform(.12,.2)*max(W,1300);h=r.uniform(.6,1)*hh*s.gy;x.set_source_rgb(*c(col));x.rectangle(X,s.gy-h,w,h);x.fill()
                x.rectangle(X-8,s.gy-h-12,w+16,14);x.set_source_rgb(*c("b0866c" if k else "cbb29d"));x.fill()
                n=int(w//70)
                for i in range(n):
                    for j in range(int(h//95)): x.rectangle(X+22+i*(w-30)/n,s.gy-h+30+j*95,32,46);x.set_source_rgb(*c("7f6a63" if k else "b8a496"));x.fill()
                X+=w+(8 if k else 30)
        x.rectangle(0,s.gy,W,H);x.set_source_rgb(*c("5b5d66"));x.fill();x.rectangle(0,s.gy,W,18);x.set_source_rgb(*c("c9c3ba"));x.fill()
        for X in range(0,W,190): x.rectangle(X,s.gy+110,110,12)
        x.set_source_rgb(*c("f2efe6"));x.fill();s.bg=np.frombuffer(im.get_data(),np.uint8).reshape(H,W,4).copy()
    def boy(s,x,X,ph,mv,arm,sad):
        """drawn in units: feet at 0, head top about -100"""
        x.save();x.translate(X,s.gy+34);x.scale(s.u,s.u);x.set_line_cap(ca.LINE_CAP_ROUND);x.set_line_join(ca.LINE_JOIN_ROUND)
        x.save();x.scale(1,.18);x.arc(0,8,24,0,7);x.set_source_rgba(0,0,0,.25);x.fill();x.restore()
        sw=math.sin(ph)*mv;bob=-abs(math.cos(ph))*1.6*mv;x.translate(0,bob)
        def limb(p,w,col): x.set_line_width(w);x.set_source_rgb(*c(col));x.move_to(*p[0]);[x.line_to(*q) for q in p[1:]];x.stroke()
        for d,col in((-1,"23242c"),(1,"31333d")):
            a=sw*d*.5;kx,ky=math.sin(a)*19,-36+math.cos(a)*18;b=a-(max(0,-sw*d)*.75);fx,fy=kx+math.sin(b)*17,ky+math.cos(b)*17
            limb([(0,-36),(kx,ky),(fx,fy)],8.5,col);limb([(fx-1,fy+1),(fx+5,fy+1)],5,"f4f4f4")
        a=-sw*.6;limb([(-1,-61),(-1+math.sin(a)*13,-49),(3+math.sin(a)*20,-38)],6.5,"b94577")
        x.set_source_rgb(*c("1f4e9c"));x.move_to(-6,-67);x.curve_to(-25,-67,-25,-40,-8,-38);x.close_path();x.fill();x.set_source_rgb(*c("17407f"));x.rectangle(-20,-52,11,9);x.fill()
        x.set_source_rgb(*c("dd5c93"));x.move_to(-8,-66);x.curve_to(-4,-71,6,-71,9,-65);x.line_to(9,-34);x.line_to(-8,-34);x.close_path();x.fill()
        limb([(-4,-68),(-2,-48),(-7,-42)],2.4,"163a72")
        limb([(1,-69),(1,-73)],6,"8a5a3c")
        x.arc(2.5,-83,11.5,0,7);x.set_source_rgb(*c("9b6846"));x.fill();x.arc(-3,-82,2.7,0,7);x.set_source_rgb(*c("8a5a3c"));x.fill()
        x.set_source_rgb(*c("1c1715"));x.move_to(13,-88);x.curve_to(9,-99,-9,-99,-10,-84);x.line_to(-8,-77);x.curve_to(-6,-85,-2,-88,3,-88.5);x.curve_to(8,-89,10,-88,13,-88);x.fill()
        x.arc(9,-84,1.5,0,7);x.fill();x.set_line_width(1.3)
        if sad: x.arc(10,-74.5,2.4,3.4,6.0);x.stroke();x.move_to(5.5,-88);x.line_to(11,-86.6);x.stroke()
        else: x.arc(9.3,-79,2.6,.5,2.2);x.stroke()
        aa=sw*.6;e0=(3+math.sin(aa)*13,-50);h0=(8+math.sin(aa)*21,-40);e1=(13,-52);h1=(28,-60);mix=lambda p,q:(p[0]+(q[0]-p[0])*arm,p[1]+(q[1]-p[1])*arm)
        e,h=mix(e0,e1),mix(h0,h1);limb([(3,-62),e],7,"c94f84");limb([e,h],5.6,"9b6846");x.arc(*h,3.6,0,7);x.set_source_rgb(*c("9b6846"));x.fill()
        wx,wy=e[0]+(h[0]-e[0])*.72,e[1]+(h[1]-e[1])*.72;P=x.user_to_device(wx,wy);x.restore();return P
    def frame(s,t,T0,HIT,T1):
        W,H=s.W,s.H;a=s.bg.copy();im=ca.ImageSurface(ca.FORMAT_RGB24,W,H,a,W*4);x=ca.Context(im);u=t-T0;ht=HIT-T0;e=lambda v:max(0,min(1,v))**2*(3-2*max(0,min(1,v)))
        z=1+.16*e((u-ht+1.6)/1.8);cx,cy=(W*.55,s.gy-65*s.u);x.translate(cx*(1-z),cy*(1-z));x.scale(z,z)
        if z>1:
            q=ca.SurfacePattern(ca.ImageSurface(ca.FORMAT_RGB24,W,H,s.bg.copy(),W*4));q.set_filter(ca.FILTER_BILINEAR);x.set_source(q);x.paint()
        k=e(u/(ht-.5)) if u<ht-.5 else 1;k=.5*k+.5*min(1,u/(ht-.5));mv=e((ht-.45-u)/.35);X=W*(.10+.40*k);arm=e((u-ht+.75)/.5)
        KX,KY=(W*.22+40*math.sin(u*1.7),(560 if s.V else 170)+26*math.sin(u*2.3))
        px,py=s.boy(x,X,u*7.2,mv,arm,u>ht);px,py=x.device_to_user(px,py)
        dr=e((u-ht+1.7)/1.7);EX,EY=W*1.05,H*(.30 if s.V else .10)+(s.gy-75*s.u-H*(.30 if s.V else .10))*dr
        mx,my=((KX+EX)/2,(KY+EY)/2+60+40*math.sin(u*3))
        for w,col,al in((7,"ffffff",.55),(3.2,"c0101f",1)):
            x.set_line_width(w);x.set_source_rgba(*c(col),al);x.move_to(KX,KY)
            # string sags towards the wrist as it drops
            tx,ty=mx+(px-mx)*dr,my+(py-my)*dr
            x.curve_to(KX+(tx-KX)*.5,KY+(ty-KY)*.62,tx-60,ty-40*(1-dr)-14,tx,ty);x.curve_to(tx+60,ty+6,EX-(EX-tx)*.4,EY+30,EX,EY);x.stroke()
        x.save();x.translate(KX,KY);x.rotate(.35+.12*math.sin(u*2.6));S=95 if s.V else 78
        for p,col in(([(0,-S),(S*.8,0),(0,0)],"e23b2e"),([(0,-S),(-S*.8,0),(0,0)],"ffc629"),([(0,S),(S*.8,0),(0,0)],"ffc629"),([(0,S),(-S*.8,0),(0,0)],"e23b2e")): x.move_to(*p[0]);[x.line_to(*q) for q in p[1:]];x.close_path();x.set_source_rgb(*c(col));x.fill()
        x.set_source_rgb(.2,.15,.1);x.set_line_width(3);x.move_to(0,-S);x.line_to(0,S);x.move_to(-S*.8,0);x.curve_to(-S*.3,-S*.5,S*.3,-S*.5,S*.8,0);x.stroke();x.move_to(0,S);x.line_to(-16,S+30);x.line_to(16,S+30);x.close_path();x.set_source_rgb(*c("1f4e9c"));x.fill();x.restore()
        v=u-ht
        if v>0:
            for j in range(3):
                f=((v+j*.35)%1.05)/1.05;x.arc(px,py,14+90*f,0,7);x.set_line_width(8);x.set_source_rgba(.75,.05,.1,1-f);x.stroke()
            x.arc(px,py,58,-1.6,-1.6+6.3*min(1,v/.35));x.set_line_width(10);x.set_source_rgb(.8,.05,.1);x.stroke()
        im.flush();fr=np.frombuffer(im.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
        if 0<=v<.18: fr=cv2.addWeighted(fr,1-.7*(1-v/.18),np.full_like(fr,255),.7*(1-v/.18),0)
        return fr
if __name__=="__main__":
    from jb import Theme
    r=[]
    for V in(0,1):
        k=Kite(Theme(V,"x"));r.append(np.hstack([cv2.resize(k.frame(t,0,4.6,6.4),(int(k.W*640/k.H),640) if V else (560,315),interpolation=cv2.INTER_AREA) for t in((.6,2.4,4.0,4.75,5.6) if V else (1,3.6,5.2))]))
    m=max(q.shape[1] for q in r);cv2.imwrite("kt.jpg",np.vstack([np.pad(q,((0,0),(0,m-q.shape[1]),(0,0))) for q in r]))
