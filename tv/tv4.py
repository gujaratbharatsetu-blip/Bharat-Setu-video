"""Look v4: four looks a day (morning, afternoon, evening, night). Two strips, large type, two coming stories."""
import time
import tv3,slot
from tv3 import *
TEAM.pop('indrajit',None)
TEAM.update(kishor=('કિશોરકુમાર ડબગર','જિલ્લા પત્રકાર','દાહોદ'),narsinh=('એન. વિશ્વકર્મા','કચ્છ જિલ્લા પત્રકાર',''))
VH2=811;SY=VH2;SH=139;TY=950;TH=130;LW=430
WHT=(255,255,255);YEL=(255,214,60);DK=(150,0,16);NIGHT=(30,30,38);GOLD=(255,196,20)
# n: name in the corner; m: place label; h: headline strip and its two text colours; t: ticker; c: corner; p: panel, its head and text; left: panel on the left
LOOKS={1:dict(n='સવારના સમાચાર',m=(RED,WHT),h=(WHT,RED,GR),t=(RED,WHT),c=(YEL,DK),p=((247,247,249),NAVY,RED,GR),left=0),
2:dict(n='તાજા સમાચાર',m=(YEL,NAVY),h=(NAVY,WHT,YEL),t=(WHT,NAVY),c=(RED,WHT),p=((234,240,252),RED,NAVY,GR),left=1),
3:dict(n='સાંજના સમાચાર',m=(DK,YEL),h=(GOLD,DK,(40,30,20)),t=(RED,WHT),c=(WHT,RED),p=((255,248,226),DK,DK,(60,48,36)),left=0),
4:dict(n='રાતના સમાચાર',m=(RED,WHT),h=(NIGHT,WHT,YEL),t=(RED,WHT),c=(YEL,DK),p=(NIGHT,RED,YEL,(238,238,242)),left=1)}
REV=1   # raise it to have every story drawn again
def look(t=None):
    h=time.gmtime((t or time.time())+19800).tm_hour
    return 1 if 5<=h<13 else 2 if 13<=h<18 else 3 if 18<=h<20 else 4   # the live runs 16:00-22:30
def pill(t,bg,c,w,h,s,name):
    p=Image.new('RGB',(w,h),bg);ImageDraw.Draw(p).text((w/2,h*.53),t,font=fit(t,HD,s,w-36),fill=c,anchor='mm');p.save(G+name)
def big(t,c,name,bg=WHT):
    p=Image.new('RGB',(W-LW,SH-6),bg);ImageDraw.Draw(p).text((34,72),t,font=fit(t,HD,92,W-LW-70),fill=c,anchor='lm');p.save(G+name)
def ticker4(items,k):
    ft=f(HD,64);x=0;P=[];bg,fg=LOOKS[k]['t']
    for pl,a,b in items:
        t=f'{pn(pl)}: {a}';P.append((x,t));x+=int(ft.getlength(t))+130
    L=x;im=Image.new('RGB',(L+W,TH),bg);d=ImageDraw.Draw(im)
    for q in(0,L):
        for x,t in P:
            if q+x<L+W:d.text((q+x,68),t,font=ft,fill=fg,anchor='lm');z=q+x+ft.getlength(t)+50;d.ellipse((z,53,z+28,81),fill=RED if bg==WHT else YEL)
    im.save(G+'ticker4.png');open(G+'ticker4.len','w').write(str(L));return L
YS=(282,452)
def side4(name,nxt,rep,top,k):
    pb,hd,pc,tc=LOOKS[k]['p'];rule=(80,80,92) if pb==NIGHT else (200,200,208)
    im=Image.new('RGB',(PW,VH2),pb);d=ImageDraw.Draw(im)
    d.rectangle((0,0,PW,62),fill=hd);d.text((194,33),'આ પણ જુઓ' if top else 'હવે પછી',font=f(HD,44),fill='white',anchor='mm');d.rectangle((0,62,PW,274),fill=(20,20,24))
    for i,(q,y) in enumerate(zip(nxt,YS)):
        if i:d.line((16,y-8,368,y-8),fill=rule,width=3)
        d.text((18,y),pn(q[0]),font=fit(pn(q[0]),HD,46,205 if not top else 350),fill=pc);t=q[1]+(' '+q[2] if q[1].endswith(',') else '')
        s=42
        while s>24 and (len(wrap(t,f(HD,s),350))>2 or max(f(HD,s).getlength(l) for l in wrap(t,f(HD,s),350))>352):s-=1
        for j,l in enumerate(wrap(t,f(HD,s),350)[:2]):d.text((18,y+58+j*50),l,font=f(HD,s),fill=tc)
        if not top:d.rounded_rectangle((232,y+4,374,y+48),8,fill=RED if pb==NIGHT else NAVY)
    d.rectangle((0,622,PW,VH2),fill='white');d.rectangle((0,622,PW,628),fill=RED);n,t1,t2=TEAM.get(rep,('ભારત સેતુ','ન્યૂઝ ડેસ્ક',''));ph=HERE+f'rep/{rep}.webp';x=20
    if rep in TEAM and os.path.exists(ph):
        p=Image.open(ph).convert('RGB');s=min(p.size);p=p.crop(((p.width-s)//2,0,(p.width+s)//2,s)).resize((132,132),Image.LANCZOS);m=Image.new('L',(528,528));ImageDraw.Draw(m).ellipse((0,0,527,527),fill=255);m=m.resize((132,132),Image.LANCZOS);d.ellipse((10,649,152,791),fill=RED);im.paste(p,(15,654),m);x=162
    w=PW-x-8;d.text((x,636),'અહેવાલ',font=f(HD,28),fill=NAVY);y=672
    tt=t1+(', '+t2 if t2 else '')
    for a,b in((38,25),(36,25),(34,24),(32,23),(30,22),(28,21),(26,20)):   # all of the name and of the title stays above the strip
        A=wrap(n,f(HD,a),w);B=wrap(tt,f(TX,b),w)
        if len(A)*(a+4)+len(B)*(b+4)<=VH2-10-y and max([f(HD,a).getlength(l) for l in A]+[f(TX,b).getlength(l) for l in B])<=w:break
    for l in A:d.text((x,y),l,font=f(HD,a),fill=RED);y+=a+4
    for l in B:d.text((x,y),l,font=f(TX,b),fill=GR);y+=b+4
    e=PW-5 if LOOKS[k]['left'] else 0;d.rectangle((e,0,e+4,VH2),fill=RED);im.save(G+name+'_side.png')
def cd4(D,gaps,PX,night):
    o=''
    for y,g in zip(YS,gaps):
        r=f'max(0,{D+g:.2f}-t)';o+=f",drawtext=fontfile={F+HD}:fontsize=36:fontcolor={'0xFFFFFF' if night else '0xFFD63C'}:x={PX+303}-tw/2:y={y+11}:text='%{{eif\\:floor({r}/60)\\:d\\:2}}\\:%{{eif\\:mod({r},60)\\:d\\:2}}'"
    return o
def story(name,src,ss,to,lab,a,b,nxt,rep,pipf,T0=0,test=None,gaps=(0,60),no=None,day='',pl='',k=None):
    k=k or look();K=LOOKS[k];VX=PW if K['left'] else 0;PX=0 if K['left'] else VW
    D=round((to-ss)*30)/30;L=int(open(G+'ticker4.len').read());side4(name,nxt,rep,gaps is None,k);fresh=lab[0]=='બ'
    pill(pn(pl) or 'ગુજરાત',*K['m'],LW,SH-6,78,name+'_l1.png');pill(lab if fresh else day,YEL if fresh else NAVY,DK if fresh else 'white',LW,SH-6,66,name+'_l2.png');pill('હવે પછી',RED if k==2 else NAVY,'white',LW,SH-6,72,name+'_l3.png')
    pill('તમે પણ જોડાઓ',*{2:(WHT,RED),4:(NAVY,WHT)}.get(k,(RED,WHT)),LW,SH-6,60,name+'_l4.png')   # beside the call to the chat, never the breaking label
    pill('ભારત સેતુ ન્યૂઝ',*K['c'],LW,TH,60,'tk4.png');pill(K['n'],*K['c'],LW,TH,60,'tk5.png')
    hb,h1,h2=K['h'];ls=[(a,h1),(b,h2),('તમારા ગામનું નામ ચેટમાં લખો',h1)];q=nxt[0]
    for i,(t,c) in enumerate(ls):big(t,c,f'{name}_h{i}.png',hb)
    big(pn(q[0])+': '+q[1],h1,name+'_nx.png',hb);n=len(ls);marks(name,no,day or ' ')
    im=Image.new('RGB',(W,H-VH2),hb);ImageDraw.Draw(im).rectangle((0,0,W,6),fill=RED);im.save(G+'bg4.png')
    ims=[G+name+'_side.png',G+'bg4.png',G+name+'_l1.png',G+name+'_l2.png',G+name+'_l3.png',G+name+'_nx.png',G+'ticker4.png',G+'tk4.png']+[G+f'{name}_h{i}.png' for i in range(n)]+[G+name+'_no.png',G+'tk5.png',G+name+'_l4.png']
    inp=['-ss',f'{ss:.3f}','-t',f'{D:.3f}','-i',src,'-stream_loop','-1','-i',pipf,'-i',os.environ.get('SFX','/home/claude/live/sfx.wav')]
    for p in ims:inp+=['-i',p]
    E=D-8 if gaps else D+99
    fc=f"[0:v]fps=30,crop=1920:1014:0:0,scale={VW}:{VH2}:flags=bilinear,setsar=1,fade=t=in:st=0:d=0.3:color=white,pad={W}:{H}:{VX}:0,format=yuv420p[v];[v][3]overlay={PX}:0[a];[1:v]setpts=PTS-STARTPTS[pp];[a][pp]overlay={PX+4}:62:shortest=0[a1];[a1][4]overlay=0:{VH2}[c0];"
    c='c0'
    for i in range(n):
        fc+=f"[{c}][{11+i}]overlay=x='{LW}+max(0,1-mod(t,5)/0.35)*1500':y={SY+6}:enable='lt(t,{E})*eq(mod(floor(t/5),{n}),{i})'[h{i}];";c=f'h{i}'
    fc+=f"[{c}][{6 if fresh else 5}]overlay=0:{SY+6}:enable='lt(t,{E})*lt(mod(t,15),5)'[l1];[l1][{5 if fresh else 6}]overlay=0:{SY+6}:enable='lt(t,{E})*between(mod(t,15),5,9.999)'[l1b];[l1b][{13+n}]overlay=0:{SY+6}:enable='lt(t,{E})*gte(mod(t,15),10)'[l2];[l2][8]overlay=x='{LW}+max(0,1-(t-{E})/0.35)*1500':y={SY+6}:enable='gte(t,{E})'[l3];[l3][7]overlay=0:{SY+6}:enable='gte(t,{E})'[l4];"
    fc+=f"[l4][9]overlay=x='{LW}-mod(170*(t+{T0}),{L})':y={TY}[t1];[t1][10]overlay=0:{TY}[k0];[k0][{12+n}]overlay=0:{TY}:enable='gte(mod(t,12),6)'[k1];[k1][{11+n}]overlay={VX+VW-168}:{VH2-168}[t2];"
    fc+=f"[t2]drawbox=x={PX+2}:y=60:w=380:h=216:color=0xFFD63C:t=5:enable='gte(t,{E})*lt(mod(t,0.6),0.3)'"+cd4(D,gaps or (),PX,k==4)+",format=yuv420p[vo];"
    fc+=f"[0:a]aresample=44100,aformat=channel_layouts=stereo,afade=t=in:d=0.08,afade=t=out:st={D-0.15:.3f}:d=0.15,apad[a0];[2:a]volume=0.55[s];[a0][s]amix=2:duration=first:normalize=0,alimiter=limit=0.9[ao]"
    go(inp,fc,test or D,name);return D
