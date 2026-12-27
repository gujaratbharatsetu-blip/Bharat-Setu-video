import subprocess,sys,base64;sys.path.insert(0,'/home/claude/pub/tv')
import googly as g,numpy as np
from tv import *
from toon import big,LG,pop,f
from long import bubble as bub0
from PIL import Image,ImageDraw
from multiprocessing import Pool
FPS=25;NV=(22,42,96);RED=(196,18,34);GN=(18,128,62)
def T(t,s,c,w,h,al='mm'):
    k=Image.new('RGBA',(w*2,h*2),(0,0,0,0));ImageDraw.Draw(k).text((w if al=='mm' else 0,h+6),t,font=f(s*2),fill=c,anchor=al);b=io.BytesIO();k.save(b,'PNG');return lambda x,y,o='':f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="data:image/png;base64,{base64.b64encode(b.getvalue()).decode()}" {o}/>'
BD=[T('વ્હાલી દીકરી યોજના',38,(255,226,120),370,60),T('જન્મના 1 વર્ષમાં',44,(255,255,255),370,60),T('જ અરજી કરો!',44,(255,255,255),370,60)]
W=900;PN=dict(h=T('વ્હાલી દીકરી યોજના',74,(255,255,255),W,110),r=[(T(a,54,NV,460,90,'lm'),T(b,72,c,380,90)) for a,b,c in(('પહેલું ધોરણ','₹4,000',NV),('નવમું ધોરણ','₹6,000',NV),('18 વર્ષે','₹1,00,000',GN))],t=T('કુલ ₹1,10,000',92,(255,255,255),W,120))
B=dict(a=bub0('રમેશ! દીકરીનું ફોર્મ ભર્યું?',620,'l'),b=bub0('કયું ફોર્મ, કાકા?',620,'r'),c=bub0('મોબાઈલમાં આખી દુનિયા જુએ છે, ને લાખ રૂપિયાનું ફોર્મ નથી ખબર?',860,'l'),d=bub0('દીકરી કેટલા મહિનાની થઈ?',620,'r'),e=bub0('ચાર મહિનાની, સાહેબ!',620,'l'),h=bub0('તો બચી ગયા! વર્ષ થઈ જાત, તો લાખ ગયા હોત!',760,'r'),z=big('તમારા હકનું',RED,170),z2=big('સરકારી સહાય, સહેલી ભાષામાં',NV,74))
def ease(p):p=min(1,max(0,p));return p*p*(3-2*p)
PH='<rect x="4" y="-34" width="34" height="58" rx="6" fill="#1b1d26" stroke="#2a1a14" stroke-width="3"/><rect x="33" y="-30" width="4" height="50" fill="#9fd9ff"/>'
FORM='<g transform="translate(20,-10) rotate(-70)"><rect x="-10" y="-62" width="78" height="104" fill="#fffdf4" stroke="#2a1a14" stroke-width="3"/><path d="M2 -46 h54 M2 -32 h54 M2 -18 h40 M2 -4 h54 M2 10 h36" stroke="#7a8aa8" stroke-width="3.4" fill="none"/></g>'
talk=lambda t,a,b:max(0,.5*abs(S(t*9.7))+.35*S(t*5.9)) if a+.1<t<b-.5 else 0
SC=[('walk',2.9),('kaka',2.5),('ram',2.3),('two',4.6),('info',6.8),('hall',3.4),('sah',2.6),('fam',2.3),('sah2',3.6),('end',3.0)];ST=[sum(d for _,d in SC[:i]) for i in range(len(SC))];D=sum(d for _,d in SC)
def view(z,x,y):w,h=1920/z,1080/z;return min(max(0,x-w/2),1920-w),min(max(0,y-h/2),1080-h),w,h
def svg(b,v):return Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{v[0]:.2f} {v[1]:.2f} {v[2]:.2f} {v[3]:.2f}">{b}</svg>'.encode(),output_width=1920,output_height=1080))).convert('RGBA')
def court(T_,kx,ph,ram,kk,wf):
    return yard(T_)+cradle(1420,900,T_)+wife(1640,920,.98,T_,-1,armR=(38+S(T_*1.9)*5,-20),**wf)+cot(840,900)+man(1050,1090,.95,T_,sit=1,shirt='#e0a030',**ram)+kaka(kx,1000,1.08,T_,ph,**kk)
def fr(i):
    TT=i/FPS;j=max(q for q,s in enumerate(ST) if TT>=s-1e-6);n,dd=SC[j];t=TT-ST[j];o=[];ph_=dict(armR=(62,-86+S(TT*3)*3),armL=(70,-80),hR='fist',itR=PH,look=.6,mood='ok')
    if n=='walk':im=svg(court(TT,-150+630*min(1,t/2.7),t*7.4 if t<2.7 else None,ph_,dict(mood='smile',armR=(66,-40)),dict(mood='smile')),view(1+.05*t/2.9,900,560))
    elif n=='kaka':im=svg(court(TT,480,None,ph_,dict(armR=(66,-40),armL=(20-10*S(t*6),-50),hL='open',talk=talk(t,0,2.5)),dict(mood='ok')),view(1.75+.06*t,640,520));o=[('a',1220,170,.15)]
    elif n=='ram':im=svg(court(TT,480,None,dict(d=-1,armR=(60,-70),armL=(40,-90),hR='fist',itR=PH,hL='open',mood='wow' if t<.9 else 'sad',talk=talk(t,.2,2.3),hr=-4),dict(armR=(66,-40)),dict(mood='wow')),view(1.8+.06*t,1010,700));o=[('b',760,170,.2)]
    elif n=='two':im=svg(court(TT,480,None,dict(d=-1,armR=(74,-30),armL=(70,-60),hR='fist',itR=PH,hL='open',mood='sad' if t>1 else 'ok',hr=5*ease(t-1.5)),dict(armR=(66,-40),armL=(-18+14*S(t*7),-22),hL='point',mood='angry',talk=talk(t,0,4.6),hr=2*S(t*6)),dict(mood='smile')),view(1.28+.03*t,800,600));o=[('c',1080,170,.15)]
    elif n=='info':
        s='<defs><linearGradient id="zz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1d4f9c"/><stop offset="1" stop-color="#0f2b5e"/></linearGradient></defs><rect width="1920" height="1080" fill="url(#zz)"/>'+''.join(fl(f'M{(q*330+t*26)%2300-330:.0f} 0 h120 l-420 1080 h-120Z','#fff','opacity=".05"') for q in range(7))+fl('M0 930 H1920 V1080 H0Z','#0b2350')
        p=ease(t/.45);X=720;s+=f'<g transform="translate(0,{(1-p)*-1000:.0f})">'+pa(f'M{X-30} 90 H{X+W+50} V800 H{X-30}Z','#fffdf6',0,-10,5)+pa(f'M{X-30} 90 H{X+W+50} V220 H{X-30}Z','#c4122a',0,-8,5)+PN['h'](X+10,100)
        for q,(a,b) in enumerate(PN['r']):
            u=ease((t-.7-q*1.25)/.3)
            if u>0:y=250+q*128;s+=f'<g opacity="{u:.2f}" transform="translate({(1-u)*60:.0f},0)">'+(pa(f'M{X} {y} H{X+W+20} V{y+110} H{X}Z','#e9f1fb' if q<2 else '#e2f5e6',0,0,2.6))+el(X+54,y+55,26,26,('#3d7fb5','#d9822a','#2f9e4f')[q])+ln(f'M{X+43} {y+55} l9 10 l16 -20',6,'#fff')+a(X+104,y+10)+b(X+W-370,y+10)+'</g>'
        u=ease((t-4.5)/.3)
        if u>0:s+=gr(pa(f'M{-W/2-10} -66 H{W/2+30} V70 H{-W/2-10}Z','#1f9150',0,-8,5)+PN['t'](-W/2+10,-60),X+W/2,716,(1+.35*(1-u))*(1+.015*S(t*7)))
        s+='</g>'+kaka(362,1040,1.25,TT,armR=(-6+8*S(t*2.4),-14) if t>.6 else (66,-40),stick=0 if t>.6 else 1,hR='point' if t>.6 else 'fist',talk=talk(t,.3,6.6),mood='ok');im=svg(s,(0,0,1920,1080))
    else:
        bd=BD[0](1030,170)+ln('M1060 238 H1370',3,'#ffe278')+BD[1](1030,248)+BD[2](1030,310);w=n=='hall' and t<2.3;rx=250+450*min(1,t/2.3) if n=='hall' else 700;ap=t*7.6 if w else None
        sm={'hall':'ok','sah':'ok','fam':'smile','sah2':'smile','end':'smile'}[n];rt=dict(itR=FORM,hR='fist',armR=(38,-30)) if n in('hall','sah','fam') else dict(armR=(62,-60),armL=(74,-66),hR='open')
        give=dict(itL='',hL='open',armL=(70,-60),armR=(58,-70)) if n!='sah2' else dict(armR=(40+4*S(t*3),-60),itR=FORM,hR='fist',armL=(20+12*S(t*6),-60))
        s=hall(TT)+(bd if n in('hall','end') else '')+man(1420,1010,1.0,TT,d=-1,head=h_sahib,shirt='#e8eef6',pant='#3a4152',mood='ok' if n in('hall','sah') else 'smile',talk=talk(t,0,2.6) if n=='sah' else talk(t,0,3.6) if n=='sah2' else 0,**give)+monitor(1620,722,TT)+counter(TT)
        s+=wife(200 if not w else 200-250*(1-t/2.3),1040,1.02,TT,mood='smile' if n!='sah' else 'ok',armR=(70,-100),armL=(75,-110))+kaka(410-(260*(1-t/2.3) if w else 0),1040,1.08,TT+1,t*7.2+1 if w else None,mood=sm,armR=(66,-40))+man(rx,1030,1.05,TT,ap,shirt='#e0a030',mood='smile' if n!='sah' else 'ok',talk=talk(t,.1,2.3) if n=='fam' else 0,**rt)
        im=svg(s,{'hall':view(1+.03*t,960,540),'sah':view(1.6+.05*t,1330,470),'fam':view(1.62+.05*t,560,470),'sah2':view(1.35+.04*t,1180,500),'end':view(1.0,960,540)}[n]);o={'sah':[('d',760,190,.15)],'fam':[('e',1180,190,.15)],'sah2':[('h',620,190,.15)]}.get(n,[])
        if n=='end':im=Image.alpha_composite(im,Image.new('RGBA',im.size,(12,26,72,int(150*ease(t/.4)))));o=[('z',960,430,.2),('z2',960,620,.7)]
    for q,x,y,a in o:
        if t>=a:pop(im,B[q],x,y,(t-a)/.24)
    im.alpha_composite(LG,(1920-LG.width-28,24));return im.convert('RGB').tobytes()
if __name__=='__main__':
    if len(sys.argv)>1:
        for q,x in enumerate((1.3,4.2,6.2,9.5,17.8,20.2,23.8,26.3,29,32.5)):Image.frombytes('RGB',(1920,1080),fr(int(x*FPS))).resize((960,540)).save(f'e{q}.jpg')
        sys.exit()
    SR=g.SR;s=np.zeros((int(D*SR),2),'f4');w=g.pcm(g.Q+'win.mp3',0,None);a=D-13.45;st=lambda x:np.stack([x,x],1).astype('f4');rn=np.random.default_rng(3)
    for z in range(4):
        at=a-z*12.4
        if at<-12.4:break
        x=g.ramp(w if z==0 else w[:int(12.7*SR)],.3 if at>0 else .01,.3);c=max(0,int(-at*SR));x=x[c:];at=max(0,at);k=int(at*SR);n=min(len(x),len(s)-k);s[k:k+n]+=x[:n]*.38
    def step():v=np.arange(int(.07*SR))/SR;return st(np.convolve(rn.standard_normal(len(v)),np.ones(14)/14,'same')*np.exp(-v*55))
    for q in range(6):g.put(s,step(),.1+q*.425,1);g.put(s,step(),ST[5]+.05+q*.4,1) if q<6 else 0
    for q in(ST[1]+.15,ST[2]+.2,ST[3]+.15,ST[6]+.15,ST[7]+.15,ST[8]+.15):g.put(s,g.ding(900),q,.45)
    for q in range(3):g.put(s,g.ding(1000+140*q),ST[4]+.75+q*1.25,.9)
    g.put(s,g.whoosh(),ST[4]+.05,1);g.put(s,g.ding(1500),ST[4]+4.55,1);g.put(s,g.whoosh(),ST[9],1)
    s.tofile('e.raw');p=subprocess.Popen(['ffmpeg','-v','quiet','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(FPS),'-i','-','-f','f32le','-ar',str(SR),'-ac','2','-i','e.raw','-af','loudnorm=I=-16:TP=-1.5','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-shortest','-movflags','+faststart','/home/claude/out/Tamara_Haknu_TV_Namuno.mp4'],stdin=subprocess.PIPE)
    with Pool(2) as q:
        for b in q.imap(fr,range(int(D*FPS)),5):p.stdin.write(b)
    p.stdin.close();print(p.wait(),D)
