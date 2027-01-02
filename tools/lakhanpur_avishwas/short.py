import sys
exec(open('long.py').read().split('if len(sys.argv)>1:')[0])
L=open('long.py').read();exec(L[L.index('rms=lambda'):L.index('na=round')])
W,H=1080,1920
def vframes(n,ss,dur):
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',clip(n),'-t',str(dur+.3),'-vf','fps=30,scale=1632:928:flags=lanczos,unsharp=5:5:0.5','-threads','2','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    s=1632*928*3;return [Image.frombytes('RGB',(1632,928),p[i:i+s]) for i in range(0,len(p)-s+1,s)]
LGV=lg(290)
def vc(im): return im if im.width<=1000 else im.resize((1000,int(im.height*1000/im.width)),Image.LANCZOS)
BIG=vc(card('લખણપુર','તા. સુખસર  •  જિ. દાહોદ',bs=140,ss=54));SM=card('લખણપુર, દાહોદ','તા. સુખસર',bs=60,ss=36)
REP=card('રિપોર્ટ: કિશોર ડબગર','દાહોદ',bs=48,ss=34,bc=NAVY)
def bg(src): return ImageOps.fit(src,(135,240)).filter(ImageFilter.GaussianBlur(4)).resize((W,H),Image.BICUBIC).point(lambda v:int(v*.42))
def base(src,z,cx=816):
    fr=bg(src);ch=928/z;cw=ch*W/920;x=min(max(cx-cw/2,0),1632-cw);y=(928-ch)/2
    fr.paste(src.resize((W,920),Image.LANCZOS,box=(x,y,x+cw,y+ch)),(0,560));return fr
def bottom(fr):
    d=ImageDraw.Draw(fr);d.rectangle((0,H-120,560,H),fill=WH);d.rectangle((560,H-120,W,H),fill=RED)
    d.text((280,H-60),'ભારત સેતુ ન્યૂઝ',font=F(52),fill=RED,anchor='mm');d.text((820,H-60),'લખણપુર, દાહોદ',font=F(46),fill=WH,anchor='mm')
hc=load('hl_clean.wav');SUS=cutout(hc[int(10.45*SR):],len(hc)/SR-10.45,len(hc)/SR-10.45) if False else hc[int(10.45*SR):]
HVD=len(HV)/SR;q1=HVD+.15;q2=q1+len(SUS)/SR+.2
segs=[[0,2.15,210,8.0,[('ખુરશી ગઈ...',None,RED,WH),('ને પથ્થર છૂટ્યા!',None,WH,RED)]],
 [2.15,5.65,214,3.0,[('બંદોબસ્ત હતો,',None,RED,WH),('તોય પથ્થર?',None,WH,RED)]],
 [5.65,7.22,221,19.0,[('સળગતો સવાલ!',None,WH,RED)]],
 [7.22,q1,213,6.0,[('જુઓ પૂરો અહેવાલ',None,WH,RED)]],
 [q1,q2,212,1.0,[('પથ્થર વાગ્યો કોને?',None,RED,WH),('સાંભળશો તો કહેશો, હદ થઈ!',None,WH,RED)]]]
th=Image.open('1_Lakhanpur_Thumbnail_16x9.jpg').convert('RGB').resize((900,506),Image.LANCZOS).convert('RGBA')
hsv=hs.resize((int(hs.width*1000/hs.height),1000),Image.LANCZOS)
OUT={'youtube':'2_YouTube_Short_Lakhanpur_9x16.mp4','instagram':'3_Instagram_Lakhanpur_9x16.mp4'}
test=len(sys.argv)>1 and sys.argv[1]=='test'
var=sys.argv[-1] if sys.argv[-1] in OUT else 'youtube';YT=var=='youtube'
cta=load(A_+f'cta_{var}.wav');cta*=rms(HV)/rms(cta);TOT=q2+len(cta)/SR+.25
FR=[vframes(s[2],s[3],s[1]-s[0]) for s in segs]
def cover():
    fr=bg(FR[0][10]);d=ImageDraw.Draw(fr)
    put(fr,hsv,(W-hsv.width)//2,H-120-hsv.height)
    put(fr,BIG,(W-BIG.width)/2,330);put(fr,LGV,W-LGV.width-20,60)
    for k,(t_,bc,f) in enumerate((('ખુરશી ગઈ ને',RED,WH),('પથ્થર છૂટ્યા!',WH,RED))):
        c_=card(t_,bs=104,bc=bc,fill=f);put(fr,c_,(W-c_.width)/2,1400+k*190)
    bottom(fr);return fr
def render(i):
    t=i/30
    if t<.45: return cover()
    if t<q2:
        k=[j for j,s in enumerate(segs) if t>=s[0]][-1];a,b,n,ss,caps=segs[k];j=min(int((t-a)*30),len(FR[k])-1)
        fr=base(FR[k][j],1.03+.07*(t-a)/(b-a));put(fr,LGV,W-LGV.width-20,60)
        if k==0: put(fr,BIG,(W-BIG.width)/2,300)
        else: put(fr,SM,30,150)
        if k==1: put(fr,REP,30,590,ease((t-a-.3)/.3))
        y=1510
        for m,(tx,_,bc,f) in enumerate(caps):
            c_=vc(card(tx,bs=82,bc=bc,fill=f));put(fr,c_,(W-c_.width)/2-(1-ease((t-a-.12*m)/.3))*1000,y);y+=c_.height+14
    else:
        u=t-q2;fr=bg(FR[4][-1]);put(fr,LGV,W-LGV.width-20,60);put(fr,SM,30,150)
        h=card('આખી બબાલ જુઓ',bs=92);put(fr,h,(W-h.width)/2,420)
        put(fr,th,90,640+(1-ease(u/.35))*120,ease(u/.35))
        d=ImageDraw.Draw(fr);r=62+int(7*np.sin(u*7));d.ellipse((540-r,893-r,540+r,893+r),fill=RED,outline=WH,width=6);d.polygon([(522,863),(522,923),(572,893)],fill=WH)
        p=vc(card('નીચેની લિંક પર ક્લિક કરો' if YT else 'લિંક બાયોમાં છે',bs=68,bc=WH,fill=RED));put(fr,p,(W-p.width)/2,1230,ease((u-.2)/.3))
        if YT and u>.5:
            o=13*np.sin(u*9);pts=[(960,1380),(1030,1460),(990,1560),(860,1630),(700,1650)];pts=[(x,y+o*.6) for x,y in pts]
            d.line(pts,fill=WH,width=52,joint='curve');d.polygon([(590,1652+o*.6),(715,1590+o*.6),(720,1710+o*.6)],fill=RED,outline=WH,width=9);d.line(pts,fill=RED,width=34,joint='curve')
    bottom(fr);return fr
if test:
    ts=[0,1.5,4,6.4,8,q1+2,q2+1.5];sh=Image.new('RGB',(1620,1920//2*2))
    for m,t in enumerate(ts): sh.paste(render(int(t*30)).resize((405,720)),((m%4)*405,(m//4)*720))
    sh.crop((0,0,1620,1440)).save('stills_s.jpg');sys.exit()
M=np.zeros((int(TOT*SR),2),np.float32)
add(M,HV,0);add(M,SUS,q1);add(M,cta,q2+.05);add(M,ding(660,.7),0,1.2)
for s in segs[1:]: add(M,whoosh(),s[0]-.1);add(M,ding(),s[0]+.2,.7)
add(M,whoosh(),q2-.1);M=bed(M,0)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af','alimiter=limit=0.85:level=0','mixs.wav'],input=M.astype(np.float32).tobytes(),check=True)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mixs.wav','-c:v','libx264','-preset','veryfast','-crf','20','-threads','2','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest','-movflags','+faststart',OUT[var]],stdin=subprocess.PIPE)
for i in range(int(TOT*30)): e.stdin.write(render(i).tobytes())
e.stdin.close();e.wait();print(OUT[var],TOT)
