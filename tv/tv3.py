"""Look v3: next story as a small moving picture, reporter box, full-screen breaking splash."""
import re,subprocess,os,wave
import numpy as np
from slot import *
import slot
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
TEAM={'rasid':('રસીદ સુમરા','જિલ્લાના મુખ્ય પત્રકાર','અમરેલી'),'nayan':('નયન રાવરાણી','જિલ્લાના મુખ્ય પત્રકાર','રાજકોટ'),'indrajit':('ઇન્દ્રજીત સાયરીયા','સહયોગી પત્રકાર','રાજકોટ'),'chirag':('ચિરાગ સોલંકી','જેતપુર તાલુકાના પત્રકાર','રાજકોટ'),'rajak':('રજાક નાયા','જિલ્લાના મુખ્ય પત્રકાર','ગીર સોમનાથ'),'abbas':('અબ્બાસ રવજાણી','મહુવા તાલુકાના પત્રકાર','ભાવનગર')}
PW=384
def rname(r):return TEAM[r][0] if r in TEAM else 'ન્યૂઝ ડેસ્ક'
def side(name,nxt,rep):
    """nxt=[(place,a,b,reporter),...] up to three coming stories"""
    im=Image.new('RGB',(PW,VH),(247,247,249));d=ImageDraw.Draw(im)
    d.rectangle((0,0,PW,60),fill=RED);d.text((192,32),'હવે પછી જુઓ',font=f(HD,38),fill='white',anchor='mm')
    d.rectangle((0,60,PW,276),fill=(20,20,24))
    full=lambda q:q[1]+(' '+q[2] if q[1].endswith(',') else '')
    q=nxt[0];d.text((16,278),pn(q[0]),font=fit(pn(q[0]),HD,38,205),fill=RED);y=328
    for l in wrap(full(q),f(HD,32),354)[:2]:d.text((16,y),l,font=f(HD,32),fill=GR);y+=42
    d.text((16,414),'અહેવાલ: '+rname(q[3]),font=fit('અહેવાલ: '+rname(q[3]),TX,27,354),fill=NAVY)
    for i,q in enumerate(nxt[1:3]):
        y=452+i*110;d.line((14,y,370,y),fill=(205,205,212),width=2)
        d.text((16,y+2),pn(q[0]),font=fit(pn(q[0]),HD,31,205),fill=RED)
        d.text((16,y+42),full(q),font=fit(full(q),HD,29,354),fill=GR);d.text((16,y+76),'અહેવાલ: '+rname(q[3]),font=f(TX,25),fill=NAVY)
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
def pip(src,ss,out):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t','12','-i',src,'-an','-vf','fps=30,scale=376:212,setsar=1','-c:v','libx264','-preset','veryfast','-crf','24','-g','30',out],check=True)
def base():
    im=Image.new('RGB',(W,216),(255,255,255));d=ImageDraw.Draw(im);d.rectangle((0,0,W,5),fill=RED);d.rectangle((0,120,W,216),fill=RED);im.save(G+'bgb.png')
def cd(D,gaps):
    o=''
    for y,g in zip((284,458,568),gaps):
        r=f'max(0,{D+g:.2f}-t)';o+=f",drawtext=fontfile={F+HD}:fontsize=32:fontcolor=0xFFD63C:x={VW+303}-tw/2:y={y+7}:text='%{{eif\\:floor({r}/60)\\:d\\:2}}\\:%{{eif\\:mod({r},60)\\:d\\:2}}'"
    return o
def story(name,src,ss,to,lab,a,b,nxt,rep,pipf,T0=0,test=None,gaps=(0,60,120)):
    """one story with the v3 side panel; last 8 s announce the next one"""
    D=round((to-ss)*30)/30;L=int(open(G+'ticker.len').read());side(name,nxt,rep)
    label(lab,RED,name+'_l1.png');label(lab,NAVY,name+'_l2.png');label('હવે પછી',NAVY,name+'_l3.png')
    rn=TEAM.get(rep);ls=[(a,RED),(b,GR)]+([('અહેવાલ: '+rn[0]+', '+rn[2],NAVY)] if rn else [])+[('તમારા ગામનું નામ ચેટમાં લખો',NAVY)]
    q=nxt[0];nt=pn(q[0])+': '+q[1]+(' '+q[2] if q[1].endswith(',') else '')
    for i,(t,c) in enumerate(ls):line(t,c,f'{name}_h{i}.png')
    line(nt,RED,name+'_nx.png');n=len(ls)
    ims=[G+name+'_side.png',G+'bgb.png',G+name+'_l1.png',G+name+'_l2.png',G+name+'_l3.png',G+name+'_nx.png',G+'ticker.png',G+'tk.png']+[G+f'{name}_h{i}.png' for i in range(n)]
    inp=['-ss',f'{ss:.3f}','-t',f'{D:.3f}','-i',src,'-stream_loop','-1','-i',pipf,'-i',os.environ.get('SFX','/home/claude/live/sfx.wav')]
    for p in ims:inp+=['-i',p]
    E=D-8
    fc=f"[0:v]fps=30,scale={VW}:{VH}:flags=bilinear,setsar=1,fade=t=in:st=0:d=0.3:color=white,pad={W}:{H}:0:0,format=yuv420p[v];[v][3]overlay={VW}:0[a];[1:v]setpts=PTS-STARTPTS[pp];[a][pp]overlay={VW+6}:62:shortest=0[a1];[a1][4]overlay=0:{VH}[c0];"
    c='c0'
    for i in range(n):
        fc+=f"[{c}][{11+i}]overlay=x='392+max(0,1-mod(t,5)/0.35)*1528':y=869:enable='lt(t,{E})*eq(mod(floor(t/5),{n}),{i})'[h{i}];";c=f'h{i}'
    fc+=f"[{c}][5]overlay=0:869:enable='lt(t,{E})*lt(mod(t,1.6),0.8)'[l1];[l1][6]overlay=0:869:enable='lt(t,{E})*gte(mod(t,1.6),0.8)'[l2];[l2][8]overlay=x='392+max(0,1-(t-{E})/0.35)*1528':y=869:enable='gte(t,{E})'[l3];[l3][7]overlay=0:869:enable='gte(t,{E})'[l4];"
    fc+=f"[l4][9]overlay=x='330-mod(170*(t+{T0}),{L})':y=986[t1];[t1][10]overlay=0:984[t2];"
    fc+=f"[t2]drawbox=x={VW+4}:y=60:w=380:h=216:color=0xFFD63C:t=5:enable='gte(t,{E})*lt(mod(t,0.6),0.3)'"+cd(D,gaps)+f",format=yuv420p[vo];"
    fc+=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={D-0.15:.3f}:d=0.15,apad[a0];[2:a]volume=0.55[s];[a0][s]amix=2:duration=first:normalize=0,alimiter=limit=0.9[ao]"
    go(inp,fc,test or D,name)
    return D
def go(inp,fc,D,name):
    o=S+name+'.ts';subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',fc,'-map','[vo]','-map','[ao]','-t',f'{D:.3f}']+ENC+['-muxdelay','0','-muxpreload','0','-f','mpegts',o+'.tmp'],check=True);os.replace(o+'.tmp',o)
def alarm(path,T=7):
    r=44100;t=np.arange(int(T*r))/r;o=np.zeros_like(t);rs=np.random.default_rng(3)
    def add(x,at,g):
        i=int(at*r);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]*g
    u=np.arange(int(1.4*r))/r
    hit=np.sin(2*np.pi*(48*u+38*(1-np.exp(-u*18))/18*2))*np.exp(-u*3.2)+0.45*rs.standard_normal(len(u))*np.exp(-u*16)
    def stab(fr,d):
        z=np.arange(int(d*r))/r;s=sum(np.sign(np.sin(2*np.pi*q*z*k))*0.25+np.sin(2*np.pi*q*z*k)*.6 for q in fr for k in(1,1.004));e=np.minimum(z/0.008,1)*np.exp(-z*3.5);x=s*e/len(fr)
        k=np.exp(-np.arange(200)/14);k/=k.sum();return np.convolve(x,k)[:len(x)]
    for a in(0,.38,.76):add(hit,a,.95)
    A=(146.8,220,293.7,349.2);B=(116.5,174.6,233.1,293.7)
    for i,a in enumerate((0,.38,.76,1.14)):add(stab(A if i<3 else B,.9),a,.42)
    for a in(2.0,4.6):add(hit,a,1.0);add(stab(B,1.3),a,.42)
    n=np.arange(int(.9*r))/r;ris=rs.standard_normal(len(n))*(n/.9)**2;add(ris,1.1,.22);add(ris,3.7,.22)
    for k in range(int((T-2.2)/.2)):
        z=np.arange(int(.08*r))/r;add(np.sin(2*np.pi*(1174 if k%4==0 else 880)*z)*np.exp(-z*45),2.2+k*.2,.10)
    o=np.tanh(o*1.25);o*=.92/np.abs(o).max();o[-3000:]*=np.linspace(1,0,3000)
    with wave.open(path,'wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes((o*32767).astype('<i2').tobytes())
def splash(name,place,dist,a,voice=None):
    T=7;st=Image.new('RGB',(W+400,H),(190,12,28));d=ImageDraw.Draw(st)
    for x in range(-1200,W+1600,400):d.polygon([(x,H),(x+200,H),(x+200+620,0),(x+620,0)],fill=(212,20,38))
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
    alarm(G+'alarm.wav',T)
    inp=[]
    for q in('_bg','_b0','_b1','_p','_a'):inp+=['-loop','1','-framerate','30','-t',str(T),'-i',G+name+q+'.png']
    inp+=['-i',G+'alarm.wav']+(['-i',voice] if voice else [])
    fc=f"[0]crop={W}:{H}:x='mod(t*220,400)':y=0,format=yuv420p[b];[b][1]overlay=0:0:enable='lt(t,2)*lt(mod(t,0.38),0.19)'[c];[c][2]overlay=0:0:enable='lt(t,2)*gte(mod(t,0.38),0.19)'[d];[d][3]overlay=x='-{W}*pow(max(0,1-(t-2)/0.3),2)':y=0:enable='gte(t,2)'[e];[e][4]overlay=x=0:y='220*pow(max(0,1-(t-4.6)/0.25),2)':enable='gte(t,4.6)'[g];[g]fade=t=in:st=0:d=0.1:color=white,fade=t=in:st=2:d=0.12:color=white:enable='between(t,2,2.2)',format=yuv420p[vo];"
    fc+=("[6]aresample=44100,volume=1.5,adelay=2150:all=1,apad[vv];[5]volume='if(gte(t,2.1)*lt(t,5.5),0.28,0.95)':eval=frame[m];[m][vv]amix=2:duration=first:normalize=0,alimiter=limit=0.95,aformat=channel_layouts=stereo[ao]" if voice else "[5]volume=0.95,aformat=channel_layouts=stereo[ao]")
    go(inp,fc,T,name);return T
