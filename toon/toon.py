"""Own cartoon cast of Bharat Setu, drawn in code (no picture credits). Everything takes the time, so it can move and speak."""
import cairosvg,io,math,numpy as np
from PIL import Image,ImageDraw,ImageFont
F='/home/claude/repo/tools/fonts/NotoGuj900.ttf';INK='#3a2418'
f=lambda s:ImageFont.truetype(F,s)
def blink(t,k=0):return .08 if (t+k)%3.1<.12 else 1
def limb(x1,y1,x2,y2,x3,y3,c,w):   # arm or leg with an outline
    d=f'M{x1:.1f} {y1:.1f} Q{x2:.1f} {y2:.1f} {x3:.1f} {y3:.1f}';return f'<path d="{d}" stroke="{INK}" stroke-width="{w+9}" fill="none" stroke-linecap="round"/><path d="{d}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
def hand(x,y,r,c,point=None):
    s=''
    if point is not None:
        a=math.radians(point);s=limb(x,y,x+r*.8*math.cos(a),y+r*.8*math.sin(a),x+r*1.9*math.cos(a),y+r*1.9*math.sin(a),c,r*.62)
    return s+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" stroke="{INK}" stroke-width="4.5"/>'
def mouth(x,y,w,o):
    if o<.12:return f'<path d="M{x-w} {y} Q{x} {y+w*.7} {x+w} {y}" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    h=w*(.5+1.1*o);return f'<path d="M{x-w} {y-3} Q{x} {y+4} {x+w} {y-3} Q{x+w*.8} {y+h} {x} {y+h} Q{x-w*.8} {y+h} {x-w} {y-3}Z" fill="#7a1420" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{x-w*.75} {y} Q{x} {y+7} {x+w*.75} {y} L{x+w*.65} {y+8} Q{x} {y+14} {x-w*.65} {y+8}Z" fill="#fff"/><ellipse cx="{x}" cy="{y+h*.8}" rx="{w*.5}" ry="{h*.2}" fill="#ef6a72"/>'
def eye(x,y,rx,ry,b,look=(0,0)):
    if b<.3:return f'<path d="M{x-rx} {y} Q{x} {y+rx*.6} {x+rx} {y}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" stroke="{INK}" stroke-width="4"/><circle cx="{x+look[0]}" cy="{y+look[1]}" r="{rx*.56}" fill="#2b1810"/><circle cx="{x+look[0]-rx*.18}" cy="{y+look[1]-rx*.22}" r="{rx*.2}" fill="#fff"/>'
def kaka(x,y,s,t,talk=0,arm=0):
    """Khabar Kaka: big saffron turban, white moustache, round glasses, kediyu, stick. arm 0..1 raises the pointing hand"""
    b=math.sin(t*2.6)*4;h=math.sin(t*3.1)*2.2+talk*2*math.sin(t*17);SK='#d99a63';g=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="170" ry="24" fill="#000" opacity=".2"/>'
    g+=f'<path d="M-62 -190 Q-96 -90 -74 -18 L-22 -18 Q-8 -90 0 -130 Q8 -90 22 -18 L74 -18 Q96 -90 62 -190Z" fill="#fffaf0" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M-50 -150 Q-60 -80 -48 -24 M-28 -140 Q-34 -80 -32 -24 M50 -150 Q60 -80 48 -24 M28 -140 Q34 -80 32 -24" stroke="#dccdb4" stroke-width="5" fill="none"/>'
    for q in(-1,1):g+=f'<path d="M{q*16} -18 L{q*84} -18 Q{q*108} -2 {q*96} 6 L{q*20} 6 Q{q*10} -4 {q*16} -18Z" fill="#8a4a22" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{q*90} -4 q{q*22} -4 {q*16} -22" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g+=f'<g transform="translate(0,{b})">'+limb(-84,-330,-150,-270,-136,-214,'#fffdf6',44)+f'<path d="M-140 -250 L-152 8" stroke="{INK}" stroke-width="19" stroke-linecap="round"/><path d="M-140 -250 L-152 6" stroke="#a8652f" stroke-width="11" stroke-linecap="round"/>'+hand(-139,-206,24,SK)
    g+=f'<path d="M-88 -350 Q-60 -378 0 -380 Q60 -378 88 -350 Q100 -290 92 -250 Q128 -190 136 -156 Q70 -122 0 -122 Q-70 -122 -136 -156 Q-128 -190 -92 -250 Q-100 -290 -88 -350Z" fill="#fffdf6" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    g+=f'<path d="M-94 -250 Q0 -226 94 -250" stroke="#c4122a" stroke-width="13" fill="none"/>'+''.join(f'<path d="M{q} -238 Q{q*1.25} -190 {q*1.34} -140" stroke="#dccdb4" stroke-width="5" fill="none"/>' for q in(-78,-46,-15,15,46,78))
    g+=f'<path d="M-66 -372 Q-10 -300 60 -226 L92 -244 Q40 -330 -28 -380Z" fill="#c4122a" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M-50 -372 Q8 -300 72 -232" stroke="#ffce28" stroke-width="6" fill="none"/>'
    ax,ay=150+arm*26,-250-arm*150;g+=limb(84,-332,150+arm*20,-300+arm*20,ax,ay,'#fffdf6',44)+hand(ax+4,ay-8,25,SK,-90+38*(1-arm)+6*math.sin(t*5))
    g+=f'<g transform="rotate({h:.2f} 0 -380)"><path d="M-26 -400 h52 v36 q-26 20 -52 0Z" fill="#c28450" stroke="{INK}" stroke-width="5"/>'
    for q in(-1,1):g+=f'<ellipse cx="{q*98}" cy="-462" rx="20" ry="27" fill="{SK}" stroke="{INK}" stroke-width="5"/><circle cx="{q*101}" cy="-438" r="7" fill="#ffce28" stroke="{INK}" stroke-width="3"/>'
    g+=f'<path d="M-96 -500 Q-104 -400 -52 -376 Q0 -356 52 -376 Q104 -400 96 -500 Q92 -560 0 -562 Q-92 -560 -96 -500Z" fill="{SK}" stroke="{INK}" stroke-width="6"/><ellipse cx="-62" cy="-428" rx="20" ry="13" fill="#e8755a" opacity=".45"/><ellipse cx="62" cy="-428" rx="20" ry="13" fill="#e8755a" opacity=".45"/>'
    bl=blink(t);l=(4*math.sin(t*.9),2);g+=eye(-37,-474,19,22,bl,l)+eye(37,-474,19,22,bl,l)
    g+=f'<g fill="#fff" fill-opacity=".12" stroke="#2b2b33" stroke-width="7"><circle cx="-38" cy="-472" r="33"/><circle cx="38" cy="-472" r="33"/></g><path d="M-6 -474 q6 -8 12 0 M-71 -476 L-92 -484 M71 -476 L92 -484" stroke="#2b2b33" stroke-width="7" fill="none"/><path d="M-62 {-518-talk*5} Q-40 {-534-talk*6} -16 -518 M16 -518 Q40 {-534-talk*6} 62 {-518-talk*5}" stroke="#f4f1ea" stroke-width="12" fill="none" stroke-linecap="round"/>'
    g+=mouth(0,-408,21,talk)+f'<path d="M0 -424 Q-22 -440 -48 -424 Q-78 -404 -104 -430 Q-92 -384 -52 -392 Q-18 -396 0 -414 Q18 -396 52 -392 Q92 -384 104 -430 Q78 -404 48 -424 Q22 -440 0 -424Z" fill="#fbf9f4" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M0 -468 Q-24 -438 -13 -428 Q0 -418 13 -428 Q24 -438 6 -462Z" fill="#cd8a52" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
    g+=f'<path d="M-110 -508 Q-134 -600 -40 -624 Q30 -660 92 -612 Q138 -580 110 -508 Q0 -556 -110 -508Z" fill="#f08a1c" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M-112 -524 Q-40 -592 104 -590 M-104 -560 Q-20 -626 70 -622 M-60 -536 Q30 -566 112 -540" stroke="#c4600c" stroke-width="7" fill="none" stroke-linecap="round"/><path d="M-106 -548 Q-30 -610 90 -606" stroke="#ffd23c" stroke-width="7" fill="none" stroke-linecap="round"/>'
    g+=f'<path d="M82 -622 Q104 {-690+4*math.sin(t*4)} 146 {-676+5*math.sin(t*4)} Q132 -640 100 -606Z" fill="#f08a1c" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
    return g+'</g></g></g>'
def dikri(x,y,s,t,talk=0,wave=1):
    """schoolgirl: two plaits with red ribbons, blue frock, school bag"""
    b=abs(math.sin(t*3.4))*-9;SK='#e3a671';g=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="4" rx="96" ry="16" fill="#000" opacity=".2"/><g transform="translate(0,{b:.1f})">'
    for q in(-1,1):g+=limb(q*24,-90,q*25,-50,q*26,-22,SK,20)+f'<path d="M{q*26-18} -30 h36 v16 h-36Z" fill="#fff" stroke="{INK}" stroke-width="4"/><path d="M{q*26-20} -16 h40 q{q*14} 8 {q*8} 18 h-46 q-8 -8 -2 -18Z" fill="#23232b" stroke="{INK}" stroke-width="4"/>'
    g+=f'<rect x="-76" y="-232" width="152" height="118" rx="26" fill="#ffb81c" stroke="{INK}" stroke-width="5"/>'
    w=math.sin(t*9)*14*wave;g+=limb(-46,-214,-88,-180,-76,-136,'#fff',26)+hand(-76,-130,15,SK)
    g+=f'<path d="M-48 -236 Q0 -250 48 -236 L56 -168 Q86 -110 90 -84 Q0 -62 -90 -84 Q-86 -110 -56 -168Z" fill="#2f6fd6" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/><path d="M-30 -156 L-48 -80 M0 -152 V-74 M30 -156 L48 -80" stroke="#1f4fa3" stroke-width="5"/><path d="M-57 -170 Q0 -152 57 -170" stroke="#1f4fa3" stroke-width="12" fill="none"/><path d="M-40 -240 L0 -206 L40 -240 L26 -250 H-26Z" fill="#fff" stroke="{INK}" stroke-width="4.5" stroke-linejoin="round"/><path d="M-38 -236 L-44 -120 M38 -236 L44 -120" stroke="#e08a00" stroke-width="13"/>'
    g+=limb(46,-216,96,-226,104+w,-286,'#fff',26)+hand(105+w,-298,16,SK,-90+w)
    g+=f'<g transform="rotate({math.sin(t*2.8)*3:.2f} 0 -250)">'
    for q in(-1,1):
        z=q*(8*math.sin(t*3.4));g+=f'<path d="M{q*80} -320 Q{q*128+z} -290 {q*118+z} -226 Q{q*100+z} -214 {q*92+z} -232 Q{q*98} -282 {q*70} -300Z" fill="#26170f" stroke="{INK}" stroke-width="5"/><path d="M{q*108+z} -238 l{q*28} -14 l{q*-4} 28Z M{q*108+z} -238 l{q*-26} -10 l{q*4} 28Z" fill="#e3192f" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>'
    g+=f'<path d="M-90 -340 Q-96 -256 -44 -240 Q0 -228 44 -240 Q96 -256 90 -340 Q84 -400 0 -402 Q-84 -400 -90 -340Z" fill="{SK}" stroke="{INK}" stroke-width="5.5"/><path d="M-94 -322 Q-108 -424 0 -432 Q108 -424 94 -322 Q82 -374 10 -390 Q-60 -384 -94 -322Z" fill="#26170f" stroke="{INK}" stroke-width="5.5" stroke-linejoin="round"/><path d="M4 -430 L6 -392" stroke="#5b3a28" stroke-width="4"/><path d="M-60 -404 Q-30 -420 -8 -418" stroke="#6b4a36" stroke-width="7" fill="none" stroke-linecap="round"/>'
    bl=blink(t,1.3);g+=eye(-36,-316,18,23,bl,(2,1))+eye(36,-316,18,23,bl,(2,1))+f'<path d="M-56 -350 q18 -12 36 -3 M20 -353 q18 -9 36 3" stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="0" cy="-354" r="6" fill="#d4122a"/><ellipse cx="-58" cy="-284" rx="17" ry="11" fill="#f0645a" opacity=".5"/><ellipse cx="58" cy="-284" rx="17" ry="11" fill="#f0645a" opacity=".5"/><path d="M-5 -296 q5 7 11 0" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'+mouth(0,-272,17,talk)
    return g+'</g></g></g>'
def tree(x,y,s,t):
    w=math.sin(t*1.1)*5;return f'<g transform="translate({x},{y}) scale({s})"><path d="M-24 0 Q-10 -90 -20 -190 L24 -190 Q12 -90 30 0Z" fill="#8a5a34" stroke="{INK}" stroke-width="6"/><g transform="translate({w:.1f},0)" stroke="{INK}" stroke-width="6"><path d="M-150 -200 Q-190 -290 -110 -320 Q-100 -410 0 -404 Q100 -416 116 -324 Q190 -290 150 -206 Q90 -160 0 -176 Q-90 -160 -150 -200Z" fill="#3f9b45"/></g><g transform="translate({w:.1f},0)" fill="#62bb55"><ellipse cx="-50" cy="-320" rx="54" ry="32"/><ellipse cx="60" cy="-286" rx="42" ry="24"/><ellipse cx="-80" cy="-242" rx="36" ry="18"/></g></g>'
def scene(t):
    g='<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#58b9f0"/><stop offset="1" stop-color="#fff0cf"/></linearGradient><linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecc68a"/><stop offset="1" stop-color="#d09a56"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#s)"/><circle cx="300" cy="170" r="74" fill="#ffe36a"/><circle cx="300" cy="170" r="104" fill="#ffe36a" opacity=".28"/>'
    for i,(x,y,s) in enumerate(((620,150,1),(1280,110,1.25),(1720,210,.8))):
        x+=(t*9)%60;g+=f'<g transform="translate({x:.1f},{y}) scale({s})" fill="#fff" opacity=".92"><ellipse rx="90" ry="28"/><circle cx="-34" cy="-18" r="34"/><circle cx="22" cy="-28" r="42"/></g>'
    g+='<path d="M0 640 Q260 520 560 610 Q900 500 1240 600 Q1560 510 1920 620 V1080 H0Z" fill="#9cc96a"/><path d="M0 720 Q500 640 1000 700 Q1500 640 1920 710 V1080 H0Z" fill="#79b553"/>'
    # panchayat office
    g+=f'<g stroke="{INK}" stroke-width="7" stroke-linejoin="round"><rect x="690" y="470" width="560" height="310" fill="#ffe2a6"/><path d="M650 474 L970 350 L1290 474Z" fill="#d2502c"/><rect x="730" y="492" width="480" height="66" fill="#1d3a7c"/><rect x="908" y="600" width="124" height="180" fill="#7a4524"/><path d="M970 600 V780" /><rect x="748" y="604" width="104" height="96" fill="#bfe6ff"/><rect x="1088" y="604" width="104" height="96" fill="#bfe6ff"/><path d="M800 604 V700 M748 652 H852 M1140 604 V700 M1088 652 H1192" stroke-width="5"/><path d="M670 780 H1270 V806 H670Z" fill="#c9b08a"/></g><circle cx="956" cy="694" r="6" fill="#ffce28"/><circle cx="984" cy="694" r="6" fill="#ffce28"/>'
    g+=tree(1500,790,1.05,t)+tree(110,800,.9,t+2)
    g+='<path d="M0 800 Q960 760 1920 800 V1080 H0Z" fill="url(#r)"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*.3}" fill="#b9813f" opacity=".5"/>' for x,y,r in((240,930,34),(760,990,26),(1180,900,30),(1640,1000,36),(980,1050,22)))
    return g
def big(t,c,s,o='#fff',w=14):
    ft=f(s);b=ft.getbbox(t,stroke_width=w);k=Image.new('RGBA',(b[2]-b[0]+30,b[3]-b[1]+40),(0,0,0,0));d=ImageDraw.Draw(k);d.text((15-b[0],22-b[1]),t,font=ft,fill=(40,20,10,150),stroke_width=w,stroke_fill=(40,20,10,150));d.text((15-b[0],12-b[1]),t,font=ft,fill=c,stroke_width=w,stroke_fill=o);return k
def sign():
    k=Image.new('RGBA',(480,66),(0,0,0,0));ImageDraw.Draw(k).text((240,36),'ગ્રામ પંચાયત',font=f(46),fill='#ffd23c',anchor='mm');return k
SG=sign();LG=Image.open('/home/claude/repo/assets/brand/bharat_setu_logo.png').convert('RGBA');LG=LG.crop(LG.getbbox());LG.thumbnail((230,150))
def pop(im,k,cx,cy,p):
    if p<=0:return
    q=min(1,p);z=1+2.2*(q-1)**3+1.2*(q-1)**2 if q<1 else 1;w,h=max(1,int(k.width*z)),max(1,int(k.height*z));im.alpha_composite(k.resize((w,h),Image.LANCZOS) if z!=1 else k,(max(0,int(cx-w/2)),max(0,int(cy-h/2))))
def frame(t,talk_k,talk_d,arm,W=1920):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080">{scene(t)}{kaka(430,1010,1.05,t,talk_k,arm)}{dikri(1500,1010,1.25,t,talk_d)}</svg>'
    im=Image.open(io.BytesIO(cairosvg.svg2png(s.encode(),output_width=1920))).convert('RGBA');im.alpha_composite(SG,(730,492));im.alpha_composite(LG,(1920-LG.width-28,24));return im
if __name__=='__main__':
    im=frame(1.0,.6,.2,1);pop(im,big('દીકરી જન્મી?',(196,18,34),104),1000,120,1);pop(im,big('₹1,10,000',(18,138,66),170),1000,280,1);im.convert('RGB').save('a.jpg',quality=92)
