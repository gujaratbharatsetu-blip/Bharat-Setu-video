"""Moving cast: walk, run, jump, turn, feelings. ph: step angle; turn -1 left .. 1 right; arms: (left, right) = (angle, bend) in degrees, 90 hangs down"""
from toon import *
S,C=math.sin,math.cos;R=math.radians
def P(d,f='none',w=6,st=INK,x=''):return f'<path d="{d}" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def E(x,y,a,b,f,w=0,x_=''):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a}" ry="{b}" fill="{f}"'+(f' stroke="{INK}" stroke-width="{w}"' if w else '')+f' {x_}/>'
def G(b,x=0,y=0,s=1,r=0,ox=0,oy=0,sx=None):return f'<g transform="translate({x:.1f},{y:.1f}) scale({(sx if sx is not None else s):.3f},{s:.3f}) rotate({r:.2f} {ox} {oy})">{b}</g>'
def arm(x,y,a,b,l1,l2,c,w,sk,r,hold=''):
    ex,ey=x+l1*C(R(a)),y+l1*S(R(a));hx,hy=ex+l2*C(R(a+b)),ey+l2*S(R(a+b));cx,cy=2*ex-(x+hx)/2,2*ey-(y+hy)/2;cx,cy=(cx+ex)/2,(cy+ey)/2
    return limb(x,y,cx,cy,hx,hy,c,w)+(f'<g transform="translate({hx:.1f},{hy:.1f}) rotate({a+b-90:.1f})">{hold}</g>' if hold else '')+E(hx+r*.5*C(R(a+b)),hy+r*.5*S(R(a+b)),r,r,sk,4.5)
def leg(x,y,L,ph,amp,lift,c,w,shoe,d,air=0):
    fx=x+amp*S(ph)*d;fy=-max(0,C(ph))*lift-air;k=max(0,C(ph));kx=(x+fx)/2+d*(10+k*34);ky=(y+fy)/2-6-k*10;return limb(x,y,kx,ky,fx,fy-24,c,w)+G(shoe,fx,fy,1,d*(-S(ph)*14+k*22) if amp else 0,0,0,d)
JUTI=P('M-22 -26 L24 -26 Q50 -14 58 -20 Q56 0 40 2 L-20 2 Q-30 -8 -22 -26Z','#8a4a22',5)
SHOE=P('M-16 -24 h26 q22 6 26 24 h-50 q-8 -12 -2 -24Z','#23232b',4)+P('M-16 -36 h26 v14 h-26Z','#fff',4)
def eyes(u,mood,t,dx,y,sep,rx,ry,k=0):
    b=blink(t,k);s=''
    if mood=='sleep':b=0
    for q in(-1,1):
        x=dx+q*sep;w=rx*(1-.18*max(0,q*u))
        if mood=='joy':s+=P(f'M{x-w} {y+6} Q{x} {y-ry} {x+w} {y+6}',w=7)
        elif mood=='shock':s+=E(x,y,w*1.25,ry*1.25,'#fff',4)+E(x+u*4,y,rx*.3,rx*.3,'#2b1810')
        else:s+=eye(x,y,w,ry,b,(u*rx*.38,1))
    return s
def kaka2(x,y,s,t,ph=None,turn=.7,talk=0,arms=((100,20),(80,-20)),mood='ok',lean=0,stick=1,run=0,air=0):
    d=1 if turn>=0 else -1;u=abs(turn);wk=ph is not None;ph=ph or 0;SK='#d99a63';am=(84 if run else 58) if wk else 0;b=-abs(S(ph))*(16 if run else 9) if wk else S(t*2.6)*3
    if wk:q=(38 if run else 26)*S(ph);arms=((90+q-(0 if not run else 0),-50 if run else -18),(90-q,-60 if run else -24))
    st=P('M0 -46 V176',w=19)+P('M0 -46 V174',w=11,st='#a8652f') if stick else ''
    g=arm(-70,-338,*arms[0],62,60,'#f1ecdd',42,SK,23)
    g+=leg(-24,-150,150,ph+math.pi,am,60 if run else 34,'#e9e2d2',46,JUTI,1,air)+leg(24,-150,150,ph,am,60 if run else 34,'#fffaf0',46,JUTI,1,air)
    w=S(ph)*12 if wk else S(t*2)*3
    g+=P(f'M-84 -352 Q-56 -380 0 -382 Q56 -380 84 -352 Q98 -290 90 -250 Q{122+w} -190 {126+w} -150 Q{60+w} -116 {w} -120 Q{-70+w} -116 {-130+w} -150 Q{-122+w} -190 -90 -250 Q-98 -290 -84 -352Z','#fffdf6')+P('M-92 -250 Q0 -226 92 -250',w=13,st='#c4122a')+''.join(P(f'M{q} -238 Q{q*1.2+w*.6} -190 {q*1.3+w} -140',w=5,st='#dccdb4') for q in(-74,-44,-14,16,46,74))
    fl=S(t*9)*14 if wk else 0;g+=P('M-62 -374 Q-8 -300 62 -228 L92 -246 Q40 -330 -26 -382Z','#c4122a',5)+P('M-46 -374 Q10 -300 74 -234',w=6,st='#ffce28')+P(f'M62 -228 Q{40-fl} -190 {64-fl*1.6} -150 L{100-fl*1.6} -160 Q{84-fl} -200 92 -246Z','#c4122a',5)
    g+=arm(74,-338,*arms[1],62,60,'#fffdf6',42,SK,24,st)
    e=u*20;h=P('M-26 -400 h52 v36 q-26 20 -52 0Z','#c28450',5)+E(-98+e*.5,-462,20*(1+u*.1),27,SK,5)+(E(98-e*1.2,-462,max(4,20*(1-u)),27,SK,5) if u<.9 else '')
    h+=P('M-96 -500 Q-104 -400 -52 -376 Q0 -356 52 -376 Q104 -400 96 -500 Q92 -560 0 -562 Q-92 -560 -96 -500Z',SK)+E(-58+e,-428,19,12,'#e8755a',0,'opacity=".45"')+E(60+e*.7,-428,17,12,'#e8755a',0,'opacity=".45"')
    h+=eyes(u,mood,t,e,-474,37,19,22)+f'<g fill="#fff" fill-opacity=".12" stroke="#2b2b33" stroke-width="7"><circle cx="{-38+e}" cy="-472" r="33"/><circle cx="{38+e}" cy="-472" r="{33-u*3}"/></g>'+P(f'M{-6+e} -474 q6 -8 12 0 M{-71+e} -476 L-94 -484',w=7,st='#2b2b33')
    br={'angry':(16,-14),'shock':(-16,-16)}.get(mood,(0,0));h+=P(f'M{-64+e} {-520+(-10 if mood=="angry" else br[1])} Q{-40+e} {-536+br[0]*.3} {-16+e} {-518+br[0]}',w=12,st='#f4f1ea')+P(f'M{16+e} {-518+br[0]} Q{40+e} {-536+br[0]*.3} {62+e} {-520+(-10 if mood=="angry" else br[1])}',w=12,st='#f4f1ea')
    m=u*24;mv=talk*4*S(t*20);h+=mouth(m,-408,21,.9 if mood=='shock' else max(talk,.45 if mood=='joy' else 0))+P(f'M{m} -424 Q{m-22} -440 {m-48} -424 Q{m-78} {-404-mv} {m-104+e*.4} {-430-mv} Q{m-92} -384 {m-52} -392 Q{m-18} -396 {m} -414 Q{m+18} -396 {m+50} -392 Q{m+84} -384 {m+94} {-430+mv} Q{m+72} {-404+mv} {m+46} -424 Q{m+22} -440 {m} -424Z','#fbf9f4',5)
    n=u*30;h+=P(f'M{n} -468 Q{n-22} -438 {n-13} -428 Q{n} -418 {n+13} -428 Q{n+26} -438 {n+6} -462Z','#cd8a52',5)
    h+=P('M-110 -508 Q-134 -600 -40 -624 Q30 -660 92 -612 Q138 -580 110 -508 Q0 -556 -110 -508Z','#f08a1c')+P('M-112 -524 Q-40 -592 104 -590 M-104 -560 Q-20 -626 70 -622 M-60 -536 Q30 -566 112 -540',w=7,st='#c4600c')+P('M-106 -548 Q-30 -610 90 -606',w=7,st='#ffd23c')
    fw=S(t*11)*12 if wk else S(t*3)*4;h+=P(f'M-84 -606 Q{-150} {-660+fw} {-206} {-620+fw*1.5} Q{-160} {-612+fw} -104 -566Z','#f08a1c')
    g+=G(h,0,0,1,(4*S(ph*2) if wk else 2*S(t*3))+(S(t*40)*3 if mood=='angry' else 0),0,-380)
    a=E(0,4,150-air*.3,20,'#000',0,'opacity=".2"');return G(a+G(g,0,b-air,1,lean+(8 if run else 3 if wk else 0),0,-150),x,y,s,0,0,0,s*d)
def girl2(x,y,s,t,ph=None,turn=.7,talk=0,arms=((105,20),(75,-20)),mood='ok',lean=0,run=0,air=0,frock='#2f6fd6',dark='#1f4fa3',bag=1):
    d=1 if turn>=0 else -1;u=abs(turn);wk=ph is not None;ph=ph or 0;SK='#e3a671';am=(56 if run else 36) if wk else 0;b=-abs(S(ph))*(20 if run else 11) if wk else S(t*2.4)*2
    if wk:q=(46 if run else 30)*S(ph);arms=((90+q,-70 if run else -20),(90-q,-70 if run else -20))
    g=arm(-40,-222,*arms[0],38,38,'#e9e9f2',25,SK,14)+leg(-20,-92,92,ph+math.pi,am,48 if run else 26,'#c98d5a',20,SHOE,1,air)+leg(20,-92,92,ph,am,48 if run else 26,SK,20,SHOE,1,air)
    j=S(ph*2)*6 if wk else 0
    if bag:g+=G(P('M-104 -226 h60 v112 h-60 q-22 -56 0 -112Z','#ffb81c',5)+P('M-112 -170 h66',w=5),0,j)
    w=S(ph)*12 if wk else S(t*2.2)*3
    g+=P(f'M-46 -236 Q0 -250 46 -236 L54 -168 Q{84+w} -110 {90+w} -84 Q{w} -60 {-90+w} -84 Q{-84+w} -110 -54 -168Z',frock,5.5)+P(f'M-28 -156 L{-48+w} -80 M0 -152 L{w} -74 M28 -156 L{48+w} -80',w=5,st=dark)+P('M-55 -170 Q0 -152 55 -170',w=12,st=dark)+P('M-38 -240 L6 -206 L40 -240 L26 -250 H-26Z','#fff',4.5)+(P('M-34 -238 Q-10 -190 -44 -130',w=12,st='#e08a00') if bag else '')
    g+=arm(42,-222,*arms[1],38,38,'#fff',25,SK,15)
    e=u*18;z=(-S(ph*1)*16-10 if wk else S(t*2)*4);lf=abs(S(ph))*26 if wk else 0;h=''
    def plait(q):
        Y=lf if q<0 else lf*.8;return P(f'M{q*78} -320 Q{q*124+z} {-290-Y*.4} {q*116+z} {-226-Y} Q{q*100+z} {-212-Y} {q*92+z} {-232-Y} Q{q*96} {-282-Y*.3} {q*68} -300Z','#26170f',5)+P(f'M{q*106+z} {-238-Y} l{q*28} -14 l{q*-4} 28Z M{q*106+z} {-238-Y} l{q*-26} -10 l{q*4} 28Z','#e3192f',4)
    h+=plait(1)+plait(-1)+P('M-90 -340 Q-96 -256 -44 -240 Q0 -228 44 -240 Q96 -256 90 -340 Q84 -400 0 -402 Q-84 -400 -90 -340Z',SK,5.5)+P(f'M-94 -318 Q-108 -424 0 -432 Q108 -424 94 -322 Q{82+e*.3} -374 {10+e*1.6} -390 Q{-60+e} -384 -94 -318Z','#26170f',5.5)+P(f'M-50 -406 Q-24 -420 0 -418',w=7,st='#6b4a36')
    h+=eyes(u,mood,t,e,-316,36,18,23,1.3)+E(e*1.35,-354,6,6,'#d4122a')+E(-56+e,-284,16,10,'#f0645a',0,'opacity=".5"')+E(56+e*.8,-284,15,10,'#f0645a',0,'opacity=".5"')
    up=-10 if mood in('shock','joy') else 0;h+=P(f'M{-56+e} {-350+up} q18 -12 36 -3 M{20+e} {-353+up} q18 -9 34 3')+P(f'M{-5+e*1.3} -296 q5 7 11 0',w=5)+mouth(e*1.15,-272,17,.9 if mood=='shock' else max(talk,.55 if mood=='joy' else 0))
    g+=G(h,0,0,1,4*S(ph*2+1) if wk else 3*S(t*2.8),0,-250);return G(E(0,3,92-air*.2,14,'#000',0,'opacity=".2"')+G(g,0,b-air,1,lean+(9 if run else 0),0,-90),x,y,s,0,0,0,s*d)
def sahib(x,y,s,t,mood='sleep',talk=0,air=0,arms=((60,60),(120,-60))):
    """the officer behind his desk"""
    SK='#dfa877';r=S(t*2)*5 if mood=='sleep' else 0;g=arm(-92,-150,*arms[0],60,56,'#cfe0f2',42,SK,23)+P(f'M-104 0 Q-140 {-150-r} -84 -196 Q0 -224 84 -196 Q140 {-150-r} 104 0Z','#dcebfb')+P('M-22 -204 L0 -170 L22 -204 M0 -170 L-17 -150 L0 -40 L17 -150Z','#b01628',5)+arm(92,-150,*arms[1],60,56,'#dcebfb',42,SK,24)
    h=E(-84,-290,17,24,SK,5)+E(84,-290,17,24,SK,5)+P('M-84 -310 Q-92 -214 -40 -200 Q0 -190 40 -200 Q92 -214 84 -310 Q80 -384 0 -386 Q-80 -384 -84 -310Z',SK)+P('M-88 -304 Q-96 -372 -52 -376 Q-70 -340 -74 -300Z M88 -304 Q96 -372 52 -376 Q70 -340 74 -300Z','#2b2420',5)+P('M-20 -392 q10 -22 24 -4 M2 -390 q12 -16 22 2',w=5)
    h+=eyes(0,mood,t,0,-296,33,17,20)+P('M-12 -270 Q0 -258 12 -270',w=5)+(P('M-26 -246 Q0 -262 26 -246 Q14 -236 0 -242 Q-14 -236 -26 -246Z','#2b2420',4))+(E(0,-226,9,7+4*S(t*2),'#7a1420',4) if mood=='sleep' else mouth(0,-228,18,.95 if mood=='shock' else talk))
    g+=G(h,0,0,1,9+S(t*2)*3 if mood=='sleep' else S(t*30)*3 if mood=='shock' else 2*S(t*3),0,-200);return G(g,x,y-air,s)
def dog(x,y,s,t,ph,d=1,air=0):
    c='#c98546';g=''
    for lx,o in((-52,0),(-34,3.1),(40,1.6),(58,4.7)):g+=limb(lx,-50,lx+S(ph+o)*14,-26,lx+S(ph+o)*30,-8-max(0,C(ph+o))*16,'#b5743a' if o>2 else c,15)
    g+=P(f'M-70 -76 Q-104 {-110} {-108+S(t*22)*14} -136',w=24)+P(f'M-70 -76 Q-104 {-110} {-108+S(t*22)*14} -136',w=14,st=c)+P('M-78 -84 Q-70 -112 0 -108 Q70 -112 78 -78 Q70 -36 0 -40 Q-74 -36 -78 -84Z',c)
    f=S(ph*2)*8;g+=G(P('M36 -132 Q40 -178 88 -176 Q128 -174 130 -142 Q160 -138 158 -116 Q150 -98 116 -100 Q50 -92 36 -132Z',c)+E(156,-126,10,8,'#26170f')+P('M112 -100 q10 26 26 2','#ef6a72',4)+E(102,-144,8,10,'#2b1810')+E(104,-148,3,3,'#fff')+P(f'M52 -168 Q{18} {-176-f} {14} {-128-f} Q36 -118 56 -138Z','#8a5226',5),0,0,1,f*.6,40,-110)+P('M34 -104 Q48 -84 70 -92',w=10,st='#d4122a')
    return G(E(0,2,86,11,'#000',0,'opacity=".2"')+G(g,0,-abs(S(ph))*12-air,1,S(ph)*5,0,-60),x,y,s,0,0,0,s*d)
def cow(x,y,s,t):
    g=''.join(limb(q,-90,q,-50,q,-10,'#f4efe6',22) for q in(-90,-58,56,90))+P('M-126 -160 Q-120 -214 0 -208 Q116 -216 124 -160 Q124 -84 0 -84 Q-124 -84 -126 -160Z','#fbf7ef')+P('M-70 -200 Q-20 -204 -24 -160 Q-60 -130 -88 -160Z M30 -130 Q70 -140 80 -100 Q50 -86 26 -96Z','#8a5a3a',0)+P(f'M-124 -160 Q-160 -130 {-150+S(t*3)*14} -70',w=8)
    return G(g+G(P('M100 -250 Q96 -290 130 -292 Q170 -296 178 -250 Q196 -214 176 -200 Q140 -190 120 -204 Q100 -220 100 -250Z','#fbf7ef')+E(168,-216,24,16,'#f0b8a8',5)+E(132,-254,7,9,'#2b1810')+P('M110 -286 q-18 -30 4 -44 M154 -292 q18 -26 0 -44',w=9)+P('M100 -262 q-34 -10 -40 10 q20 16 42 4Z','#e8d9c8',5),0,0,1,S(t*2)*5,110,-210),x,y,s)
