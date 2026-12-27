"""Television look: grown-up proportions, thin clean lines, two-tone colour with a sharp shadow edge. Everybody is drawn facing right; flip with d=-1."""
import math,io,cairosvg
S,C=math.sin,math.cos;R=math.radians;LN='#2a1a14';_n=[0]
def dk(c,k=.74,b=(40,20,60)):
    c=c.lstrip('#');v=[int(c[i:i+2],16) for i in(0,2,4)];return '#%02x%02x%02x'%tuple(int(min(255,x*k+y*(1-k)*.45)) for x,y in zip(v,b))
def pa(d,c,dx=-9,dy=-5,w=3.6,sh=None,ln=LN):
    """a part: shadow colour, the light colour moved towards the light, thin line"""
    _n[0]+=1;i=f'c{_n[0]}';return f'<clipPath id="{i}"><path d="{d}"/></clipPath><path d="{d}" fill="{sh or dk(c)}"/><g clip-path="url(#{i})"><path d="{d}" transform="translate({dx},{dy})" fill="{c}"/></g><path d="{d}" fill="none" stroke="{ln}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def ln(d,w=3,c=LN,f='none',x=''):return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" {x}/>'
def fl(d,c,x=''):return f'<path d="{d}" fill="{c}" {x}/>'
def el(x,y,a,b,c,w=0,x_=''):return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a}" ry="{b}" fill="{c}"'+(f' stroke="{LN}" stroke-width="{w}"' if w else '')+f' {x_}/>'
def gr(b,x=0,y=0,s=1,r=0,ox=0,oy=0,d=1):return f'<g transform="translate({x:.1f},{y:.1f}) scale({s*d:.3f},{s:.3f}) rotate({r:.2f} {ox} {oy})">{b}</g>'
def taper(x1,y1,w1,x2,y2,w2):
    a=math.atan2(y2-y1,x2-x1);p,q=S(a),-C(a);return f'M{x1+p*w1:.1f} {y1+q*w1:.1f} L{x2+p*w2:.1f} {y2+q*w2:.1f} A{w2} {w2} 0 0 1 {x2-p*w2:.1f} {y2-q*w2:.1f} L{x1-p*w1:.1f} {y1-q*w1:.1f} A{w1} {w1} 0 0 1 {x1+p*w1:.1f} {y1+q*w1:.1f}Z'
from shapely.geometry import Point,MultiPoint
from shapely.ops import unary_union
def pill(x1,y1,w1,x2,y2,w2):return unary_union([Point(x1,y1).buffer(w1,10),Point(x2,y2).buffer(w2,10)]).convex_hull
def bent(x,y,a,b,l1,l2,w,c):
    """two-part limb drawn as one shape with one outline: returns (svg, end x, end y, direction)"""
    ex,ey=x+l1*C(R(a)),y+l1*S(R(a));hx,hy=ex+l2*C(R(a+b)),ey+l2*S(R(a+b));u=pill(x,y,w[0],ex,ey,w[1]).union(pill(ex,ey,w[1],hx,hy,w[2]) if l2 else Point(ex,ey).buffer(1)).buffer(6).buffer(-6)
    s=pa('M'+' L'.join(f'{p:.1f} {q:.1f}' for p,q in u.exterior.coords)+'Z',c)
    if abs(b)>35 and l2:m=R(a+b/2);k=1 if b<0 else -1;s+=ln(f'M{ex-k*S(m)*w[1]*.75:.1f} {ey+k*C(m)*w[1]*.75:.1f} l{k*S(m)*w[1]*.7:.1f} {-k*C(m)*w[1]*.7:.1f}',2.6,dk(c,.5))
    return s,hx,hy,a+b
def hand(x,y,a,sk,kind='open',item=''):
    o={'open':pa('M-9 -11 Q6 -14 16 -11 L38 -9 Q44 -6 38 -3 L41 0 Q45 4 38 6 L36 9 Q30 14 18 12 Q2 14 -9 10Z',sk,-3,-3,3)+ln('M22 -4 L38 -3 M22 3 L38 5',2)+pa('M4 -9 Q14 -24 22 -21 Q26 -16 14 -7Z',sk,-3,-2,3),
     'fist':pa('M-9 -11 Q8 -17 22 -11 Q29 0 22 11 Q8 16 -9 10Z',sk,-3,-3,3)+ln('M20 -5 L10 -4 M22 2 L11 3',2),
     'point':pa('M8 -11 L46 -10 Q51 -6 46 -2 L18 0Z',sk,-2,-2,3)+pa('M-9 -11 Q8 -15 20 -5 Q28 4 20 11 Q8 15 -9 10Z',sk,-3,-3,3)+ln('M19 3 L10 4',2)}[kind];return f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.1f})">{item}{o}</g>'
def lid(t,k):return .06 if (t+k)%3.7<.13 else 1
def face(sk,t,mood='ok',talk=0,look=0,k=0,fem=0,old=0,brow='#241610'):
    b=lid(t,k);s=pa('M-34 -52 C-50 -66 -58 -98 -52 -120 C-44 -158 36 -160 48 -118 L51 -92 C49 -84 54 -78 55 -66 C57 -46 46 -20 26 -11 C10 -5 -6 -10 -18 -22 Z',sk,-8,-3,3.6)
    s+=el(41,-54,9,6,'#e8654e',0,'opacity=".25"')+el(2,-50,11,7,'#e8654e',0,'opacity=".25"')
    for x,w in((7,13.5),(39,9.5)):
        y=-82
        if b<.5 or mood=='smile':s+=ln(f'M{x-w} {y+2} Q{x} {y-9 if mood=="smile" else y+9} {x+w} {y+2}',4)
        else:
            h=15 if mood=='wow' else 11.5;s+=fl(f'M{x-w} {y+3} Q{x-w*.5} {y-h} {x+w*.25} {y-h} Q{x+w} {y-h*.8} {x+w} {y+4} Q{x} {y+h*.95} {x-w} {y+3}Z','#fffdf8')+el(x+2+look*4,y,w*.5,h*.72,'#4a2a18')+el(x+2+look*4,y,w*.27,h*.42,'#140a06')+el(x-1+look*4,y-h*.3,w*.17,w*.17,'#fff')+ln(f'M{x-w-1} {y+3} Q{x-w*.5} {y-h} {x+w*.25} {y-h} Q{x+w} {y-h*.8} {x+w+1} {y+3}',4.6)+(ln(f'M{x-w-1} {y+2} l-6 -4',3.4) if fem else '')+ln(f'M{x-w*.6} {y+h*.72} Q{x} {y+h} {x+w*.6} {y+h*.7}',1.8)
    u={'ok':(0,0),'angry':(9,-5),'wow':(-8,-8),'sad':(-6,5),'smile':(-3,-3)}[mood];W=4.4 if fem else 7.5
    s+=ln(f'M-9 {-103+u[1]} Q6 {-112+u[1]*.6} 20 {-103+u[0]}',W,brow)+ln(f'M31 {-103+u[0]} Q40 {-110+u[1]*.6} 49 {-102+u[1]}',W,brow)
    s+=ln('M28 -80 Q40 -62 36 -57 Q30 -52 24 -56',3)
    m=max(talk,.75 if mood=='wow' else 0)
    if m<.12:s+=ln('M12 -35 Q26 -25 40 -36' if mood in('smile','ok') else 'M14 -30 Q26 -37 38 -31',3.6)
    else:
        h=5+19*m;s+=f'<path d="M13 -39 Q26 -35 40 -40 Q41 {-39+h:.1f} 27 {-37+h:.1f} Q14 {-38+h:.1f} 13 -39Z" fill="#6e1019" stroke="{LN}" stroke-width="3.2" stroke-linejoin="round"/><path d="M16 -38 Q26 -35 38 -39 L37 -34 Q26 -30 17 -33Z" fill="#fff"/>'+el(27,-39+h*.8,6.5,h*.17,'#e2626a')
    if old:s+=ln('M-7 -66 Q2 -62 10 -66 M46 -68 l7 2 M8 -124 Q24 -128 40 -122',2.2,dk(sk,.7))
    s+=pa('M-30 -92 Q-44 -98 -46 -80 Q-46 -58 -32 -58 Q-24 -60 -24 -74Z',sk,-3,-2,3)+ln('M-34 -84 Q-40 -76 -33 -68',2.2);return s
def neck(sk):return pa('M-22 -36 L-22 14 Q0 26 20 12 L16 -14Z',dk(sk,.88),-4,0,3.4)
HM='M-44 -62 C-70 -96 -66 -152 -20 -168 C16 -182 62 -164 60 -122 C58 -112 52 -108 50 -112 C46 -128 34 -134 18 -130 C0 -126 -14 -130 -20 -112 C-22 -100 -28 -96 -32 -92 C-44 -96 -48 -78 -40 -62Z'
def h_man(t,**k):return pa('M-44 -62 C-62 -92 -60 -140 -20 -150 L10 -140 L-20 -60Z','#2a1c18')+face('#c98a5a',t,**k)+pa(HM,'#33231d',-7,-5)+ln('M-30 -148 Q-4 -164 28 -152 M-40 -128 Q-30 -144 -14 -150',3,'#6a4c40')+pa('M8 -47 Q18 -54 27 -49 Q38 -54 47 -47 Q38 -41 27 -44 Q16 -40 8 -47Z','#2a1c18',-1,-1,2.4)
def h_kaka(t,**k):
    s=face('#bd8350',t,old=1,brow='#eeeae2',**k);s+=pa('M-36 -60 C-50 -74 -50 -92 -46 -108 L-26 -104 L-26 -84 Q-32 -92 -40 -86 Q-44 -70 -36 -60Z','#e8e4dc',-2,-2,2.6)
    m=k.get('talk',0)*2;s+=pa(f'M27 -52 Q14 -60 2 -50 Q-10 {-42+m} -20 {-52+m} Q-14 {-34+m} 4 -38 Q18 -40 27 -46 Q38 -40 48 -40 Q62 {-38+m} 66 {-54+m} Q58 {-44+m} 50 -52 Q38 -60 27 -52Z','#f7f4ee',-2,-3,2.8)
    s+=f'<g fill="#dff2ff" fill-opacity=".18" stroke="#3b3b44" stroke-width="3.6"><rect x="-10" y="-97" width="33" height="28" rx="11"/><rect x="29" y="-97" width="24" height="28" rx="10"/></g>'+ln('M23 -86 L29 -86 M-10 -88 L-34 -90',3.6,'#3b3b44')
    s+=pa('M-56 -104 C-78 -160 -40 -196 6 -196 C54 -196 74 -156 56 -110 C40 -128 -20 -134 -56 -104Z','#e4431f',-8,-6)+ln('M-60 -124 C-24 -158 30 -158 62 -136 M-60 -142 C-20 -178 34 -176 62 -152 M-46 -166 C-14 -188 24 -188 46 -176',3.2,'#8f2210')+ln('M-62 -132 C-24 -168 32 -167 63 -144',4,'#ffc93c')
    return pa('M-54 -112 Q-84 -96 -86 -40 Q-88 -14 -72 -2 Q-58 -30 -52 -58 Q-46 -84 -40 -100Z','#e4431f',-5,-3)+s+pa('M-20 -190 Q-34 -218 -8 -222 Q18 -222 14 -192Z','#e4431f',-3,-3)
def h_wife(t,c='#d81b60',**k):
    s=pa('M-20 -20 C-74 -14 -84 -80 -74 -122 C-62 -176 26 -190 54 -146 L40 -120 L-20 -40Z',c)+pa('M-40 -56 C-62 -90 -60 -140 -20 -152 L16 -144 L-16 -56Z','#1f1512')+face('#d99b6c',t,fem=1,**k)
    s+=pa('M-40 -58 C-60 -92 -58 -146 -8 -158 C36 -166 60 -142 53 -110 C46 -128 34 -136 24 -140 C4 -132 -16 -122 -24 -94 C-36 -96 -44 -76 -40 -58Z','#2a1a16',-6,-4)+ln('M26 -141 L18 -154',4,'#d4122a')+el(27,-112,4.6,4.6,'#c4001e')+el(-32,-48,5,7,'#ffc93c',2.4)
    return s+pa('M-20 -18 C-60 -18 -76 -70 -68 -116 C-58 -168 14 -188 46 -156 C22 -164 -14 -154 -32 -124 C-46 -96 -44 -50 -20 -18Z',c,-6,-4)+ln('M44 -157 C20 -165 -14 -155 -33 -125 C-47 -97 -45 -51 -22 -19',5,'#ffc93c')
def h_sahib(t,**k):return pa('M-42 -60 C-62 -84 -60 -124 -44 -136 L-20 -120 L-20 -60Z','#3a2c26')+face('#cf9563',t,**k)+pa('M-42 -62 C-64 -92 -60 -140 -38 -148 C-30 -126 -30 -110 -26 -94 C-40 -98 -46 -78 -42 -62Z','#3a2c26',-4,-3)+ln('M-20 -154 Q8 -168 36 -152 M-14 -150 Q10 -160 30 -148',3.4,'#3a2c26')+pa('M12 -47 Q20 -53 27 -49 Q36 -53 43 -47 Q36 -43 27 -45 Q19 -43 12 -47Z','#3a2c26',-1,-1,2.2)+f'<g fill="#dff2ff" fill-opacity=".2" stroke="#1c1c22" stroke-width="3.4"><rect x="-9" y="-95" width="32" height="25" rx="5"/><rect x="29" y="-95" width="23" height="25" rx="5"/></g>'+ln('M23 -86 L29 -86 M-9 -88 L-34 -90',3.4,'#1c1c22')
def shoe(x,y,a,c='#6b3a1c'):return f'<g transform="translate({x:.1f},{y:.1f}) rotate({a:.1f})">'+pa('M-16 -10 Q-20 14 -14 16 L46 16 Q54 6 40 0 Q22 -4 16 -14Z',c,-3,-3,3.2)+'</g>'
def walkleg(ph):   # thigh and shin angles
    th=90-26*S(ph);kn=8+44*max(0,C(ph));return th,kn
def man(x,y,s,t,ph=None,d=1,head=h_man,shirt='#3f8fd0',pant='#4b5568',armL=(100,-14),armR=(82,-20),hL='open',hR='open',itL='',itR='',sit=0,hr=0,lean=0,**k):
    wk=ph is not None;br=S(t*2.2)*1.5;b=0;g=''
    if wk:b=-abs(S(ph))*8+4;q=24*S(ph);armL=(90+q,-16);armR=(90-q,-22) if armR is None or not itR else armR
    hy=-292
    def L(o,c,dz):
        if sit:return leg_(dz,hy,8+o*4,78,c)
        a,kn=walkleg(ph+o*math.pi) if wk else (92-(4 if o else -3),3);return leg_(dz,hy,a,kn,c)
    def leg_(dx,yy,a,kn,c):
        z,fx,fy,q=bent(dx,yy,a,kn,140,128,(31,25,19),c);return shoe(fx-1,fy+4,(q-90)*.75)+z
    sk={'h_man':'#c98a5a','h_sahib':'#cf9563','h_kaka':'#bd8350'}.get(head.__name__,'#c98a5a')
    def A(a,dx,h,it,c):
        z,hx,hy_,q=bent(dx,-468+br,a[0],a[1],62,20,(25,21,19),c);fx,fy=dx+62*C(R(a[0])),-468+br+62*S(R(a[0]));w,ex,ey,q=bent(fx,fy,a[0]+a[1]*.0+a[1],0,46,60,(16,14,11),sk);z2,_,_,_=bent(dx,-468+br,a[0],a[1],66,34,(25,21,19),c);return w+hand(ex,ey,q,sk,h,it)+z2
    g+=A(armL,-34,hL,itL,dk(shirt,.86))+L(1,dk(pant,.84),-12)+L(0,pant,12)
    g+=pa(f'M-46 {-478+br} Q-20 {-498+br} 4 {-496+br} Q34 {-496+br} 46 {-474+br} Q58 -400 48 -330 L50 -268 Q0 -256 -48 -270 L-46 -340 Q-60 -400 -46 {-478+br}Z',shirt,-10,-4)+ln(f'M12 {-486+br} L10 -266 M16 -440 l0 1 M15 -400 l0 1 M14 -356 l0 1 M13 -312 l0 1',3)+ln('M22 -430 h20 v26 h-20Z',2.4)+ln('M-34 -300 Q-20 -310 -8 -300',2.4,dk(shirt,.6))
    g+=gr(neck(sk)+gr(head(t,**k),0,0,1,hr+(S(t*2.6)*1.2 if not wk else 2*S(ph*2)),0,0),2,-484+br)+pa(f'M-26 {-486+br} L4 {-464+br} L16 {-486+br} L34 {-484+br} L26 {-456+br} L8 {-470+br} L-10 {-454+br}Z',shirt,-4,-3,3)
    g+=A(armR,32,hR,itR,shirt);return gr((el(0,2,96,13,'#1a0e30',0,'opacity=".25"') if not sit else '')+gr(g,0,b-(0 if not wk else 0),1,lean),x,y+(0 if not sit else 0),s,0,0,0,d)
def kaka(x,y,s,t,ph=None,d=1,armL=(104,-20),armR=(70,-30),hR='fist',hL='fist',stick=1,hr=0,**k):
    wk=ph is not None;br=S(t*2)*1.5;b=0;sk='#bd8350';W='#f7f3e8'
    if wk:b=-abs(S(ph))*7+4;q=22*S(ph);armL=(92+q,-18);armR=(84-q*.6,-30)
    def leg_(dx,o,c):
        a,kn=walkleg(ph+o*math.pi) if wk else (92-(5 if o else -4),4);z,fx,fy,q=bent(dx,-292,a,kn,140,124,(40,33,20),c);return shoe(fx-1,fy+8,(q-90)*.75,'#7a4420')+z
    def A(a,dx,h,it,c):z,ex,ey,q=bent(dx,-466+br,a[0],a[1],98,86,(26,23,19),c);return hand(ex,ey,q,sk,h,it)+z
    w=S(ph)*9 if wk else S(t*1.7)*2;g=A(armL,-36,hL,'',dk(W,.9))+leg_(-14,1,dk(W,.9))+leg_(12,0,W)
    g+=pa(f'M-48 {-476+br} Q-20 {-498+br} 4 {-496+br} Q34 {-496+br} 48 {-472+br} Q58 -400 52 -350 Q{70+w} -270 {72+w} -206 Q{w} -188 {-72+w} -206 Q{-68+w} -270 -52 -350 Q-60 -410 -48 {-476+br}Z',W,-11,-4)+''.join(ln(f'M{q} -346 Q{q*1.15+w*.6} -280 {q*1.35+w} -204',2.6,'#c9bfa8') for q in(-34,-12,12,34))+pa('M-55 -362 Q0 -344 55 -362 L55 -336 Q0 -318 -55 -336Z','#c4122a',-6,-4,3)
    g+=pa(f'M-40 {-484+br} Q-20 {-500+br} -4 {-490+br} Q26 -410 52 -350 L30 -336 Q-10 -400 -40 {-484+br}Z','#2f7d4a',-5,-3,3)+pa(f'M34 {-486+br} Q50 {-476+br} 46 -430 L48 -300 L22 -302 L24 -440 Q24 {-470+br} 14 {-488+br}Z','#2f7d4a',-5,-3,3)
    st=pa('M-7 -46 Q-6 -58 6 -58 Q22 -56 22 -40 L12 -38 Q12 -48 6 -48 L5 236 L-7 236Z','#9a5a2a',-3,0,3) if stick else ''
    g+=gr(neck(sk)+gr(h_kaka(t,**k),0,0,1,hr+(S(t*2.3)*1.2 if not wk else 2*S(ph*2))),2,-482+br);z,ex,ey,q=bent(34,-466+br,armR[0],armR[1],98,86,(26,23,19),W);g+=(f'<g transform="translate({ex:.1f},{ey:.1f}) rotate({4 if not wk else -10*S(ph):.1f})">{st}</g>' if stick else '')+hand(ex,ey,q,sk,hR)+z
    return gr(el(0,2,100,13,'#1a0e30',0,'opacity=".25"')+gr(g,0,b),x,y,s,0,0,0,d)
def wife(x,y,s,t,d=1,armL=(80,-30),armR=(50,-40),hr=0,hR='open',itR='',c='#d81b60',**k):
    br=S(t*2.4)*1.5;sk='#d99b6c';BL='#2a9d6e'
    def A(a,dx,h,it,z0):
        w,ex,ey,q=bent(dx,-452+br,a[0],a[1],84,76,(17,14,10),sk);z,_,_,_=bent(dx,-452+br,a[0],0,30,22,(20,20,18),BL);bx,by=ex-16*C(R(q)),ey-16*S(R(q));return hand(ex,ey,q,sk,h,it)+w+gr(ln('M0 -12 V12 M6 -12 V12',4.5,'#ffc93c'),bx,by,1,q)+z
    g=A(armL,-28,'open','',0)+pa('M-46 -330 Q0 -316 44 -330 Q60 -220 66 -20 Q0 6 -74 -18 Q-66 -210 -46 -330Z',c,-13,-3)+ln('M6 -316 Q14 -180 10 -8 M20 -318 Q34 -180 34 -10 M-8 -318 Q-10 -180 -16 -6',2.8,dk(c,.6))+ln('M-73 -30 Q0 -8 65 -32',9,'#ffc93c')
    g+=pa(f'M-38 {-462+br} Q-16 {-480+br} 6 {-478+br} Q30 {-476+br} 38 {-458+br} Q46 -400 38 -372 L42 -324 Q0 -310 -44 -326 L-38 -376 Q-48 -410 -38 {-462+br}Z',BL,-8,-4)+pa(f'M-42 {-466+br} Q-18 {-486+br} 0 {-474+br} Q34 -400 46 -330 Q6 -312 -46 -328 Q-34 -390 -42 {-466+br}Z',c,-8,-4)+ln(f'M0 {-474+br} Q34 -400 46 -330',6,'#ffc93c')
    g+=gr(neck(sk)+gr(h_wife(t,c,**k),0,0,1,hr+S(t*2.1)*1.2),0,-466+br)+A(armR,30,hR,itR,1);return gr(el(0,2,84,12,'#1a0e30',0,'opacity=".25"')+g,x,y,s,0,0,0,d)
def leaf(x,y,s,c,k):return gr(pa('M-120 10 Q-150 -40 -96 -62 Q-84 -110 -30 -96 Q10 -130 52 -96 Q108 -104 112 -56 Q154 -30 118 14 Q80 46 40 24 Q0 52 -40 26 Q-90 46 -120 10Z',c,-14,-12,3)+''.join(fl(f'M{a} {b} q14 -14 28 0 q-14 10 -28 0Z',k) for a,b in((-86,-40),(-40,-66),(10,-84),(52,-60),(-60,-8),(-6,-30),(40,-14),(80,-26))),x,y,s)
def yard(t):
    s='<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4aa8e8"/><stop offset="1" stop-color="#d6f0fb"/></linearGradient><linearGradient id="gd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9b07c"/><stop offset="1" stop-color="#c39258"/></linearGradient><linearGradient id="wl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f7dfae"/><stop offset="1" stop-color="#eac98c"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#sk)"/>'
    for x,y,z in((260,120,1.1),(560,210,.7)):s+=gr(fl('M-120 20 Q-140 -20 -96 -28 Q-80 -74 -30 -56 Q10 -92 54 -52 Q104 -60 108 -18 Q140 0 112 22Z','#fff')+fl('M-120 20 Q-60 4 0 14 Q60 2 112 22Z','#cfe6f3'),x+t*5,y,z)
    s+=fl('M0 560 Q160 500 330 540 Q480 490 640 540 V700 H0Z','#8fbf8a')+fl('M0 600 Q200 560 420 590 L640 580 V720 H0Z','#6fa85c')
    s+=pa('M40 640 V470 L150 390 L262 470 V640Z','#e8c08a',-8,-4,3)+pa('M20 480 L150 376 L284 480 L262 492 L150 408 L40 492Z','#b5532e',-4,-4,3)+pa('M126 640 V540 H176 V640Z','#6b4226',-4,0,3)
    s+=pa('M352 700 Q372 560 340 420 L392 420 Q384 560 420 700Z','#8a5f3c',-12,0)+leaf(300,380,1.15,'#4f9a3c','#7cc058')+leaf(440,330,1.25,'#58a742','#8bcf62')+leaf(370,240,1.1,'#62b34a','#9bda70')
    s+=pa('M0 650 H700 V716 H0Z','#cf9e66',0,-14,3)+''.join(ln(f'M{x} 652 V700',2.4,'#a87848') for x in range(40,700,64))
    # house
    s+='<rect x="700" y="250" width="1220" height="470" fill="url(#wl)" stroke="#2a1a14" stroke-width="4"/>'+fl('M700 400 H1920 V462 H700Z','#7a4a24','opacity=".22"')+fl('M700 640 H1920 V720 H700Z','#b5563a')+''.join(ln(f'M{x} 672 l16 -20 l16 20 l-16 20Z',2.6,'#ffe2b0') for x in range(716,1910,48))
    s+=pa('M640 262 L760 90 H1920 V262Z','#c65a34',-10,-8)+''.join(ln(f'M{x} 96 L{x-46} 258',2.6,'#8f3b1f') for x in range(790,1960,44))+''.join(ln(f'M{760-i*30} {90+i*43} H1920',3,'#8f3b1f') for i in range(1,4))+pa('M632 258 H1920 V286 H632Z','#8a5230',0,-8,3.4)
    s+=pa('M960 700 V390 H1150 V700Z','#8c5228',-8,0)+pa('M976 700 V406 H1050 V700Z M1060 700 V406 H1134 V700Z','#a9682f',-6,-4,3)+''.join(ln(f'M{x} 430 h46 v104 h-46Z M{x} 556 h46 v112 h-46Z',2.8,'#6b3c1a') for x in(990,1074))+el(1044,556,5,5,'#ffd23c',2)+el(1066,556,5,5,'#ffd23c',2)+pa('M944 372 H1166 V394 H944Z','#7a4420',0,-6,3)
    s+=ln('M950 396 Q1056 428 1160 396',4,'#2f7d3a')+''.join(pa(f'M{x} {402+12*S((x-950)/210*3.14):.0f} q-9 18 0 30 q9 -12 0 -30Z',('#ffb81c','#3f9b45')[i%2],-2,-1,2) for i,x in enumerate(range(962,1156,17)))
    s+=pa('M1330 390 H1530 V570 H1330Z','#8c5228',-6,-4)+fl('M1344 404 H1424 V556 H1344Z M1436 404 H1516 V556 H1436Z','#5a7f94')+''.join(ln(f'M{x} 404 V556',5,'#d9e4ea') for x in(1364,1384,1404,1456,1476,1496))+pa('M1316 568 H1544 V588 H1316Z','#d9a860',0,-6,3)
    for x in(820,1240,1640):s+=pa(f'M{x} 286 H{x+44} V716 H{x}Z','#4f86a8',-10,0)+pa(f'M{x-10} 286 H{x+54} V316 H{x-10}Z M{x-10} 690 H{x+54} V722 H{x-10}Z','#e9ddc4',-6,-4,3)
    s+=pa('M660 716 H1920 V760 H660Z','#dcc7a0',0,-16,3.4)+'<path d="M0 712 H700 L640 758 H1920 V1080 H0Z" fill="url(#gd)"/>'+ln('M0 712 H662 M640 760 H1920',3.4)+fl('M640 760 H1920 V800 Q1300 776 600 812Z','#8d6238','opacity=".45"')
    s+=''.join(ln(f'M{x} {y} q14 -5 30 0',2.6,'#a3763f') for x,y in((90,840),(300,930),(560,1010),(860,870),(1180,980),(1500,900),(1760,1020),(420,800),(1010,1040)))
    # tulsi and pots
    s+=pa('M560 880 L574 760 H676 L690 880Z','#e9dcc0',-10,-4)+pa('M556 742 H694 V764 H556Z M548 878 H702 V904 H548Z','#d9563a',-6,-4,3)+el(625,824,18,18,'#d9563a',2.6)+gr(ln('M0 0 Q-4 -50 -20 -84 M0 -10 Q6 -60 24 -96 M0 0 V-104',5,'#5b7a2c')+''.join(leaf(a,b,.27,'#4f9a3c','#7cc058') for a,b in((-26,-86),(24,-98),(0,-122),(-10,-58),(18,-60))),624,744,1,S(t*1.4)*1.5)
    s+=pa('M1716 800 Q1690 750 1734 716 V696 H1790 V716 Q1836 750 1810 800 Q1762 826 1716 800Z','#c9693c',-10,-6)+el(1762,696,30,7,'#7a3718',3)+pa('M1810 838 Q1790 800 1822 776 V762 H1862 V776 Q1896 800 1878 838 Q1844 856 1810 838Z','#d8a13a',-8,-5)+el(1842,762,21,5,'#7a5214',3);return s
def cot(x,y):
    s=pa(f'M{x} {y} h26 v96 h-26Z M{x+430} {y} h26 v96 h-26Z',dk('#a5652e',.8),-6,0)
    return s+pa(f'M{x-14} {y-24} L{x+28} {y-64} H{x+430} L{x+470} {y-24}Z','#f0e4c8',-6,-4)+''.join(ln(f'M{x+20+i*33} {y-26} L{x+50+i*30} {y-62}',2.4,'#c9b080') for i in range(13))+''.join(ln(f'M{x+2+i*13} {y-32-i*12} H{x+452-i*8}',2.4,'#c9b080') for i in range(3))+pa(f'M{x-20} {y-28} H{x+476} V{y+2} H{x-20}Z','#b8743a',-4,-9)
def cradle(x,y,t):
    a=S(t*1.9)*9;s=pa(f'M{x-150} {y} L{x-128} {y-330} h16 L{x-98} {y} h-16 L{x-120} {y-250} L{x-134} {y}Z M{x+114} {y} L{x+112} {y-330} h16 L{x+166} {y} h-16 L{x+122} {y-250} L{x+130} {y}Z','#b8743a',-4,0)+pa(f'M{x-136} {y-344} H{x+140} V{y-322} H{x-136}Z','#c98444',0,-7)
    b=el(-46,-32,25,22,'#dca070',3.2)+ln('M-58 -34 q6 5 12 0 M-40 -34 q5 5 10 0 M-50 -23 q5 4 10 0',2.6)+fl('M-70 -38 Q-66 -58 -44 -55 Q-26 -54 -22 -38 Q-44 -50 -70 -38Z','#2a1a16')
    s+=gr(ln('M-104 -8 L-6 -212 M104 -8 L6 -212',5,'#e8d9b0')+ln('M-104 -8 L-6 -212 M104 -8 L6 -212',2,'#a88a50')+b+pa('M-112 -14 Q0 -30 112 -14 Q104 66 0 70 Q-104 66 -112 -14Z','#f59ab8',-10,-7)+ln('M-108 10 Q0 -6 108 10',6,'#fff')+pa('M-24 -30 Q30 -46 96 -18 Q60 4 -14 -8Z','#fff3d0',-4,-3,3),x,y-120,1,a,0,-212);return s

def monitor(x,y,t):return pa(f'M{x-20} {y-30} h40 v30 h-40Z','#55596a',-3,0,3)+pa(f'M{x-50} {y-8} h100 v12 h-100Z','#6a6f82',0,-3,3)+pa(f'M{x-88} {y-158} h176 v130 h-176Z','#3b3f4e',-6,-5)
def hall(t):
    s='<defs><linearGradient id="w2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3ead2"/><stop offset="1" stop-color="#e6d6b0"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#w2)"/>'+fl('M0 520 H1920 V800 H0Z','#5b9a8b')+fl('M0 512 H1920 V526 H0Z','#2f6b5e')+fl('M0 800 H1920 V1080 H0Z','#b9a68c')+''.join(ln(f'M{x} 800 L{960+(x-960)*1.7:.0f} 1080',2.4,'#94826a') for x in range(-200,2200,150))+ln('M0 880 H1920 M0 980 H1920',2.4,'#94826a')+pa('M0 784 H1920 V806 H0Z','#8c6a48',0,-6,3)
    s+=pa('M90 150 H470 V470 H90Z','#8c5228',-6,-5)+fl('M108 168 H272 V452 H108Z M288 168 H452 V452 H288Z','#9fd9f2')+fl('M108 380 Q200 330 272 372 V452 H108Z M288 366 Q380 330 452 380 V452 H288Z','#7dbb62')+fl('M120 180 L190 180 L130 300 L120 300Z M300 180 L340 180 L300 260Z','#fff','opacity=".45"')+''.join(ln(f'M{x} 168 V452',4,'#6b3c1a') for x in(163,217,343,397))
    # shelf with files
    s+=pa('M560 120 H900 V500 H560Z','#a9682f',-8,-6)+fl('M578 138 H882 V482 H578Z','#6b3f1e');q=0
    for y in(250,362,474):
        x=584
        while x<862:
            w=(20,26,17,23,30)[q%5];h=(92,84,96,78,88)[(q*3)%5];s+=pa(f'M{x} {y} v-{h} h{w} v{h}Z',('#c4483a','#3d7fb5','#d9a23a','#4f9a5b','#8a5fb0','#d8cfb8')[(q*5)%6],-4,0,2.4)+fl(f'M{x+4} {y-h+14} h{w-8} v16 h-{w-8}Z','#fff');x+=w+1;q+=1
        s+=pa(f'M570 {y} H890 V{y+12} H570Z','#b8743a',0,-4,3)
    s+=pa('M1010 130 H1420 V420 H1010Z','#b8743a',-6,-5)+fl('M1028 148 H1402 V402 H1028Z','#2f5f4a')+pa('M1500 140 H1660 V380 H1500Z','#fffdf4',-5,-4,3)+fl('M1500 140 H1660 V186 H1500Z','#c4122a')+''.join(fl(f'M{1512+(i%7)*20} {204+(i//7)*32} h13 v16 h-13Z','#c9c2b2' if i%7 else '#e2584a') for i in range(35))
    s+=el(1780,370,62,62,'#fff',7)+''.join(ln(f'M{1780+50*C(R(i*30)):.0f} {370+50*S(R(i*30)):.0f} L{1780+55*C(R(i*30)):.0f} {370+55*S(R(i*30)):.0f}',4) for i in range(12))+ln(f'M1780 370 L1780 336',5)+ln(f'M1780 370 L{1780+44*C(t*.4):.0f} {370+44*S(t*.4):.0f}',3.4,'#c4122a')
    a=t*9;s+=ln('M1180 0 V60',8)+gr(''.join(pa(f'M0 -9 L{230*C(a+i*2.094):.0f} {20*S(a+i*2.094)-12:.0f} L{230*C(a+i*2.094):.0f} {20*S(a+i*2.094)+8:.0f} L0 9Z','#e6e0d0',0,-4,2.6) for i in range(3))+el(0,0,28,17,'#cfc6b0',3),1180,72);return s
def counter(t):return pa('M880 720 H1860 V762 H880Z','#c98444',0,-12)+pa('M910 762 H1830 V1010 H910Z','#a9682f',-10,-6)+''.join(pa(f'M{x} 790 h270 v190 h-270Z','#b8743a',-6,-6,3) for x in(940,1236,1532))+pa('M1700 716 v-20 h110 v20Z M1706 696 v-18 h104 v18Z M1696 678 v-16 h112 v16Z','#e8dfc8',-4,-3,3)+ln('M1706 700 h96 M1712 682 h90 M1704 666 h96',2.4,'#c4483a')+pa('M1010 718 q-4 -44 0 -48 h44 q4 4 0 48Z','#d9563a',-5,-3,3)+ln('M1022 670 L1014 622 M1034 670 V616 M1044 670 L1052 626',4,'#2f5fb0')
