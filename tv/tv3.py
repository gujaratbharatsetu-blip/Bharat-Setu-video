"""Look v3: next story as a small moving picture, reporter box, full-screen breaking splash."""
import re,subprocess,os,wave
import numpy as np
from slot import *
import slot
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
TEAM={'rasid':('રસીદ સુમરા','જિલ્લાના મુખ્ય પત્રકાર','અમરેલી'),'nayan':('નયન રાવરાણી','જિલ્લાના મુખ્ય પત્રકાર','રાજકોટ'),'indrajit':('ઇન્દ્રજીત સાયરીયા','સહયોગી પત્રકાર','રાજકોટ'),'chirag':('ચિરાગ સોલંકી','જેતપુર તાલુકાના પત્રકાર','રાજકોટ'),'rajak':('રજાક નાયા','જિલ્લાના મુખ્ય પત્રકાર','ગીર સોમનાથ'),'abbas':('અબ્બાસ રવજાણી','મહુવા તાલુકાના પત્રકાર','ભાવનગર'),'kishor':('કિશોરકુમાર ડબગર','જિલ્લા પત્રકાર','દાહોદ'),'narsinh':('એન. વિશ્વકર્મા','કચ્છ જિલ્લા પત્રકાર','')}
PW=384
def rname(r):return TEAM[r][0] if r in TEAM else 'ન્યૂઝ ડેસ્ક'
def side(name,nxt,rep,top=False):
    """nxt=[(place,a,b,reporter),...] up to three coming stories"""
    im=Image.new('RGB',(PW,VH),(247,247,249));d=ImageDraw.Draw(im)
    d.rectangle((0,0,PW,60),fill=RED);d.text((192,32),'આ સમાચાર પણ જુઓ' if top else 'હવે પછી જુઓ',font=f(HD,38),fill='white',anchor='mm')
    d.rectangle((0,60,PW,276),fill=(20,20,24))
    full=lambda q:q[1]+(' '+q[2] if q[1].endswith(',') else '')
    q=nxt[0];d.text((16,278),pn(q[0]),font=fit(pn(q[0]),HD,38,205),fill=RED);y=328
    for l in wrap(full(q),f(HD,32),354)[:2]:d.text((16,y),l,font=f(HD,32),fill=GR);y+=42
    d.text((16,414),'અહેવાલ: '+rname(q[3]),font=fit('અહેવાલ: '+rname(q[3]),TX,27,354),fill=NAVY)
    for i,q in enumerate(nxt[1:3]):
        y=452+i*110;d.line((14,y,370,y),fill=(205,205,212),width=2)
        d.text((16,y+2),pn(q[0]),font=fit(pn(q[0]),HD,31,205),fill=RED)
        d.text((16,y+42),full(q),font=fit(full(q),HD,29,354),fill=GR);d.text((16,y+76),'અહેવાલ: '+rname(q[3]),font=f(TX,25),fill=NAVY)
    if not top:
        for y in(284,458,568):d.rounded_rectangle((232,y,374,y+38),8,fill=NAVY)
    d.rectangle((0,676,PW,VH),fill=(255,255,255));d.rectangle((0,676,PW,720),fill=RED);d.text((192,699),'આ સમાચારના પત્રકાર' if rep in TEAM else 'અહેવાલ',font=f(TX,33),fill='white',anchor='mm')
    n,t1,t2=TEAM.get(rep,('ભારત સેતુ','ન્યૂઝ ડેસ્ક',''))
    ph=HERE+f'rep/{rep}.webp';x=18
    if rep and os.path.exists(ph):
        p=Image.open(ph).convert('RGB');s=min(p.size);p=p.crop(((p.width-s)//2,0,(p.width+s)//2,s)).resize((120,120),Image.LANCZOS)
        m=Image.new('L',(480,480));ImageDraw.Draw(m).ellipse((0,0,479,479),fill=255);m=m.resize((120,120),Image.LANCZOS)
        d.ellipse((9,729,139,859),fill=RED);im.paste(p,(14,734),m);x=150
    w=PW-x-8;L=wrap(n,f(HD,34),w);y=722 if len(L)>1 else 742
    for l in L[:2]:d.text((x,y),l,font=fit(l,HD,34,w),fill=RED);y+=42
    for l in wrap(t1,f(TX,24),w)[:2]:d.text((x,y),l,font=f(TX,24),fill=GR);y+=28
    if t2 and y<838:d.text((x,y),t2,font=f(TX,24),fill=GR)
    d.rectangle((0,0,4,VH),fill=RED);im.save(G+name+'_side.png')
def marks(name,no,day):
    """the number of the story, and the programme name and the day of the news for the corner of the ticker"""
    im=Image.new('RGBA',(150,150));d=ImageDraw.Draw(im)
    if no:
        d.ellipse((3,3,146,146),fill=(255,255,255,255));d.ellipse((10,10,139,139),fill=RED+(255,));d.text((75,42),'સમાચાર',font=f(TX,25),fill='white',anchor='mm');d.text((75,90),str(no),font=f(HD,74 if no<10 else 64),fill=(255,226,80),anchor='mm')
    im.save(G+name+'_no.png')
    for k,(t,bg,c) in enumerate((('ગામડાં સુપરફાસ્ટ',(255,214,60),(170,0,16)),(day,NAVY,(255,255,255)))):
        p=Image.new('RGB',(330,96),bg);ImageDraw.Draw(p).text((165,50),t,font=fit(t,HD,46,306),fill=c,anchor='mm');p.save(G+f'{name}_tk{k}.png')
def pip(src,ss,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t','12','-i',src,'-an','-vf','fps=30,scale=376:212,setsar=1','-c:v','libx264','-preset','veryfast','-crf','24','-g','30',out],check=True)
def base():
    im=Image.new('RGB',(W,216),(255,255,255));d=ImageDraw.Draw(im);d.rectangle((0,0,W,5),fill=RED);d.rectangle((0,120,W,216),fill=RED);im.save(G+'bgb.png')
def cd(D,gaps):
    o=''
    for y,g in zip((284,458,568),gaps):
        r=f'max(0,{D+g:.2f}-t)';o+=f",drawtext=fontfile={F+HD}:fontsize=32:fontcolor=0xFFD63C:x={VW+303}-tw/2:y={y+7}:text='%{{eif\\:floor({r}/60)\\:d\\:2}}\\:%{{eif\\:mod({r},60)\\:d\\:2}}'"
    return o
def story(name,src,ss,to,lab,a,b,nxt,rep,pipf,T0=0,test=None,gaps=(0,60,120),no=None,day='ભારત સેતુ ન્યૂઝ'):
    """one story with the v3 side panel; last 8 s announce the next one"""
    D=round((to-ss)*30)/30;L=int(open(G+'ticker.len').read());side(name,nxt,rep,gaps is None)
    label(lab,RED,name+'_l1.png');label(lab,NAVY,name+'_l2.png');label('હવે પછી',NAVY,name+'_l3.png')
    rn=TEAM.get(rep);ls=[(a,RED),(b,GR)]+([('અહેવાલ: '+rn[0]+', '+rn[2],NAVY)] if rn else [])+[('તમારા ગામનું નામ ચેટમાં લખો',NAVY)]
    q=nxt[0];nt=pn(q[0])+': '+q[1]+(' '+q[2] if q[1].endswith(',') else '')
    for i,(t,c) in enumerate(ls):line(t,c,f'{name}_h{i}.png')
    line(nt,RED,name+'_nx.png');n=len(ls)
    ims=[G+name+'_side.png',G+'bgb.png',G+name+'_l1.png',G+name+'_l2.png',G+name+'_l3.png',G+name+'_nx.png',G+'ticker.png',G+'tk.png']+[G+f'{name}_h{i}.png' for i in range(n)]+[G+name+'_no.png',G+name+'_tk0.png',G+name+'_tk1.png']
    marks(name,no,day)
    inp=['-ss',f'{ss:.3f}','-t',f'{D:.3f}','-i',src,'-stream_loop','-1','-i',pipf,'-i',os.environ.get('SFX','/home/claude/live/sfx.wav')]
    for p in ims:inp+=['-i',p]
    E=D-8 if gaps else D+99   # without times nothing is announced as next
    fc=f"[0:v]fps=30,scale={VW}:{VH}:flags=bilinear,setsar=1,fade=t=in:st=0:d=0.3:color=white,pad={W}:{H}:0:0,format=yuv420p[v];[v][3]overlay={VW}:0[a];[1:v]setpts=PTS-STARTPTS[pp];[a][pp]overlay={VW+6}:62:shortest=0[a1];[a1][4]overlay=0:{VH}[c0];"
    c='c0'
    for i in range(n):
        fc+=f"[{c}][{11+i}]overlay=x='392+max(0,1-mod(t,5)/0.35)*1528':y=869:enable='lt(t,{E})*eq(mod(floor(t/5),{n}),{i})'[h{i}];";c=f'h{i}'
    fc+=f"[{c}][5]overlay=0:869:enable='lt(t,{E})*lt(mod(t,1.6),0.8)'[l1];[l1][6]overlay=0:869:enable='lt(t,{E})*gte(mod(t,1.6),0.8)'[l2];[l2][8]overlay=x='392+max(0,1-(t-{E})/0.35)*1528':y=869:enable='gte(t,{E})'[l3];[l3][7]overlay=0:869:enable='gte(t,{E})'[l4];"
    fc+=f"[l4][9]overlay=x='330-mod(170*(t+{T0}),{L})':y=986[t1];[t1][10]overlay=0:984[k0];[k0][{12+n}]overlay=0:984:enable='between(mod(t,12),4,8)'[k1];[k1][{13+n}]overlay=0:984:enable='gte(mod(t,12),8)'[k2];[k2][{11+n}]overlay={VW-172}:{VH-206}[t2];"
    fc+=f"[t2]drawbox=x={VW+4}:y=60:w=380:h=216:color=0xFFD63C:t=5:enable='gte(t,{E})*lt(mod(t,0.6),0.3)'"+cd(D,gaps or ())+f",format=yuv420p[vo];"
    fc+=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={D-0.15:.3f}:d=0.15,apad[a0];[2:a]volume=0.55[s];[a0][s]amix=2:duration=first:normalize=0,alimiter=limit=0.9[ao]"
    go(inp,fc,test or D,name)
    return D
def go(inp,fc,D,name):
    o=S+name+'.ts';subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{D:.3f}']+ENC+['-muxdelay','0','-muxpreload','0','-f','mpegts',o+'.tmp'],check=True);os.replace(o+'.tmp',o)
BIG='highpass=f=70,equalizer=f=140:t=q:w=1:g=4,equalizer=f=320:t=q:w=1:g=-3,equalizer=f=2900:t=q:w=1:g=5,acompressor=threshold=-24dB:ratio=6:attack=4:release=90:makeup=5,aecho=0.85:0.6:38|75:0.22|0.12,loudnorm=I=-10:TP=-1:LRA=5'
def alarm(path,T,v0,v1):
    """deep drums, siren and brass, no explosions; quieter between v0 and v1 while the anchor speaks"""
    r=44100;N=int(T*r);o=np.zeros(N);bed=np.zeros(N);rs=np.random.default_rng(7)
    def add(b,x,at,g):
        i=int(at*r);n=min(len(x),N-i)
        if n>0:b[i:i+n]+=x[:n]*g
    def lp(x,k):
        w=np.hanning(k);return np.convolve(x,w/w.sum(),'same')
    def boom(d=1.6):
        """deep drum hit, no explosion noise"""
        u=np.arange(int(d*r))/r;ph=2*np.pi*np.cumsum(48+60*np.exp(-u*18))/r
        return np.sin(ph)*np.exp(-u*3.6)+lp(rs.standard_normal(len(u)),14)*.5*np.exp(-u*45)
    def crash():
        u=np.arange(int(1.6*r))/r;return (rs.standard_normal(len(u))-lp(rs.standard_normal(len(u)),9))*np.exp(-u*3.4)
    def drum(f=70):
        u=np.arange(int(.45*r))/r;return np.sin(2*np.pi*(f*u+3.2*(1-np.exp(-u*26))))*np.exp(-u*8)+.35*rs.standard_normal(len(u))*np.exp(-u*60)
    def brass(fs,d,dec=2.4):
        z=np.arange(int(d*r))/r;x=sum(((q*k*z)%1-.5) for q in fs for k in(.997,1,1.004));x=lp(x,26);return x/np.abs(x).max()*np.minimum(z/.012,1)*np.exp(-z*dec)
    hits=[0,.6,1.2,1.8]
    for h in hits:add(o,boom(),h,.9);add(o,crash(),h,.07)
    m=[(73.4,146.8,220,293.7),(73.4,146.8,220,293.7),(77.8,155.6,233.1,311.1),(77.8,155.6,233.1,311.1),(87.3,174.6,261.6,349.2)]
    for h,c in zip(hits,m):add(o,brass(c,1.3),h,.55)
    e=v1+.05
    for h in(e,e+.32,e+.64):add(o,boom(),h,1.0);add(o,crash(),h,.09)
    add(o,brass((73.4,146.8,220,293.7,440),2.0,1.5),e+.64,.7)
    t=np.arange(N)/r;sir=np.sin(2*np.pi*np.cumsum(760+330*np.sin(2*np.pi*1.7*t))/r);sir=np.tanh(2*sir)*.16*np.clip(t/.3,0,1);bed+=sir*np.where(t<2.3,1,.35)
    b=60/150
    for k in range(int((T-.1)/(b/2))):
        x=k*b/2;add(bed,drum(62 if k%8 in(0,3,6) else 96),x,.62 if k%8 in(0,3,6) else .26)
    for q in range(int(max(0,v0-.1)),int(T)+1,2):add(bed,brass((73.4,110,146.8),1.9,1.0),q,.20)
    n=np.arange(int(1.0*r))/r;ris=rs.standard_normal(len(n))*n**3
    add(o,ris,max(0,e-1.0),.12)
    duck=np.interp(t,[0,v0-.1,v0+.08,v1-.05,v1+.05,T],[1,1,.40,.40,1,1])
    x=np.tanh((o+bed)*1.15*duck);x*=.95/np.abs(x).max();x[-4000:]*=np.linspace(1,0,4000)
    with wave.open(path,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes((x*32767).astype('<i2').tobytes())
    return hits+[e,e+.32,e+.64]
def burst(path,R,seed):
    im=Image.new('RGBA',(W//2,H//2));d=ImageDraw.Draw(im);rs=np.random.default_rng(seed)
    for sc,c in((1,(255,120,20,235)),(.72,(255,205,50,245)),(.42,(255,255,235,255))):
        p=[]
        for i in range(56):
            a=i/56*2*np.pi;q=R*sc*(1 if i%2 else .55)*(.75+.5*rs.random());p.append((W/4+np.cos(a)*q*1.35,H/4+np.sin(a)*q))
        d.polygon(p,fill=c)
    im.resize((W,H),Image.LANCZOS).save(path)
def splash(name,place,dist,a,voice=None):
    v0=2.35;vd=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',voice])) if voice else 2.6
    v1=v0+vd;T=round((v1+2.3)*30)/30;hits=alarm(G+'alarm.wav',T,v0,v1)
    st=Image.new('RGB',(W+400,H),(190,12,28));d=ImageDraw.Draw(st)
    for x in range(-1200,W+1600,400):d.polygon([(x,H),(x+200,H),(x+820,0),(x+620,0)],fill=(212,20,38))
    st.save(G+name+'_bg.png')
    for k,(bgc,fc) in enumerate((((255,255,255),RED),((255,214,60),(150,0,14)))):
        p=Image.new('RGBA',(W,H));d=ImageDraw.Draw(p);d.rectangle((0,300,W,740),fill=bgc+(255,));d.text((960,530),'બ્રેકિંગ ન્યૂઝ',font=fit('બ્રેકિંગ ન્યૂઝ',HD,330,1780),fill=fc,anchor='mm');p.save(G+f'{name}_b{k}.png')
    p=Image.new('RGBA',(W,H));d=ImageDraw.Draw(p)
    d.rectangle((0,60,W,220),fill=(255,255,255,255));d.text((960,145),'બ્રેકિંગ ન્યૂઝ',font=f(HD,120),fill=RED,anchor='mm')
    t=place+'થી';d.text((960,420),t,font=fit(t,HD,270,1760),fill=(255,226,80),anchor='mm',stroke_width=6,stroke_fill=(110,0,10))
    d.text((960,640),'મોટા સમાચાર આવી રહ્યા છે!',font=fit('મોટા સમાચાર આવી રહ્યા છે!',HD,130,1760),fill='white',anchor='mm')
    if dist:
        q='જિલ્લો: '+dist;ft=f(HD,64);w=ft.getlength(q);d.rounded_rectangle((960-w/2-40,735,960+w/2+40,835),16,fill=NAVY);d.text((960,787),q,font=ft,fill='white',anchor='mm')
    p.save(G+name+'_p.png')
    p=Image.new('RGBA',(W,H));d=ImageDraw.Draw(p);d.rectangle((0,870,W,1050),fill=(255,255,255,255));d.text((960,963),a,font=fit(a,HD,110,1820),fill=RED,anchor='mm');p.save(G+name+'_a.png')
    for i,R in enumerate((190,330,470)):burst(G+f'x{i}.png',R,i)
    inp=[]
    for q in('_bg','_b0','_b1','_p','_a'):inp+=['-i',G+name+q+'.png']
    for i in range(3):inp+=['-i',G+f'x{i}.png']
    inp+=['-f','lavfi','-t',str(T),'-i',f'color=black:s={W}x{H}:r=30','-i',G+'alarm.wav']+(['-i',voice] if voice else [])
    en=lambda lo,hi:'+'.join(f'between(t,{h+lo:.3f},{h+hi:.3f})' for h in hits)
    S='+'.join(f'gte(t,{h:.3f})*exp(-7*max(0,t-{h:.3f}))' for h in hits)
    fc=f"[8][0]overlay=x='-mod(t*220,400)':y=0,format=yuv420p[b];[b][1]overlay=0:0:enable='lt(t,2.2)*lt(mod(t,1.2),0.6)'[c];[c][2]overlay=0:0:enable='lt(t,2.2)*gte(mod(t,1.2),0.6)'[d];[d][3]overlay=x='-{W}*pow(max(0,1-(t-2.2)/0.25),2)':y=0:enable='gte(t,2.2)'[e];[e][4]overlay=x=0:y='220*pow(max(0,1-(t-{v1:.2f})/0.22),2)':enable='gte(t,{v1:.2f})'[g];"
    fc+=f"[g][5]overlay=0:0:enable='{en(0,.066)}'[g1];[g1][6]overlay=0:0:enable='{en(.067,.133)}'[g2];[g2][7]overlay=0:0:enable='{en(.134,.2)}'[g3];"
    fc+=f"[g3]scale=1996:1123,crop={W}:{H}:x='38+34*sin(t*83)*min(1,{S})':y='21+19*cos(t*97)*min(1,{S})',format=yuv420p[vo];"
    fc+=(f"[10]aresample=44100,volume=1.25,adelay={int(v0*1000)}:all=1,apad[vv];[9]volume=0.9[m];[m][vv]amix=2:duration=first:normalize=0,alimiter=limit=0.8:level=0,aformat=channel_layouts=stereo[ao]" if voice else "[9]volume=0.8,aformat=channel_layouts=stereo[ao]")
    go(inp,fc,T,name);return T
