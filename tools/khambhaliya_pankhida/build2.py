V=29.937979; C=5.300000
exec(open('build.py').read().split("E,A,B,C,D='97'")[0])
import subprocess
A,B,C_,D,E='1000319095','1000319096','1000319098','1000319100','1000319097'
ID=round(V+0.7,2)
# intro shots
base=[(D,6,8),(C_,6,4),(B,13,5),(C_,27,7),(D,0,5),(A,3,6),(C_,0,5)]
shots=[];left=ID
for s,ss,d in base:
    if left<=0.01: break
    d=min(d,left); shots.append((s,ss,round(d,2))); left-=d
assert left<0.05,left
def part(out,shots):
    l=[]
    for k,(s,ss,d) in enumerate(shots):
        p=f'{out}_{k}.mp4'; seg(p,s,ss,d,False); l.append(f"file '{p}'")
    open(out+'.txt','w').write('\n'.join(l))
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',out+'.txt','-c','copy',out+'.mp4'],check=True)
song=[(E,13,4),(A,14,3.8),(B,0,4.5),(C_,6.8,2.9),(D,0,5.8),(A,0,5),(A,7,8),(B,8,7),(A,21,5),(D,8,9),(C_,30,4.6),(B,12,5),(E,0,5),(A,17,5.4)]
OD=round(C+1.2,2)
part('pi',shots); part('ps',song); part('po',[(E,13,4),(A,0,OD-4)])
layer(1920,1080,'l_end2.png',lambda i,d:(d.rectangle((0,0,1920,1080),fill=(0,0,0,120)),text(d,960,330,'પંખીડાં રે, પાછાં આવજો',110,GOLD),text(d,960,560,'ફોલો કરો: ભારત સેતુ ન્યૂઝ',66)))
SD=75
T=ID+SD+OD
ms=int((ID+SD+0.4)*1000)
fc=(f"[0:v][1:v][2:v]concat=n=3:v=1:a=0[c];"
    f"[c][3:v]overlay[o0];"
    f"[4:v]format=rgba,fade=in:st=0.3:d=0.5:alpha=1,fade=out:st=7:d=0.5:alpha=1[t];[o0][t]overlay=enable='between(t,0,7.6)'[o1];"
    f"[o1][5:v]overlay=enable='gte(t,{ID+SD})'[v];"
    f"[7:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{ID},volume=0.07,afade=out:st={ID-0.8}:d=0.8[bed];"
    f"[6:a]aresample=48000,aformat=channel_layouts=stereo,adelay=300:all=1,apad,atrim=0:{ID}[vo];"
    f"[vo][bed]amix=inputs=2:normalize=0[intro];"
    f"[8:a]loudnorm=I=-14:TP=-1.5,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{SD},afade=out:st={SD-1.5}:d=1.5[sg];"
    f"[9:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-1.5,aresample=48000,adelay=400:all=1,apad,atrim=0:{OD}[cl];"
    f"[intro][sg][cl]concat=n=3:v=0:a=1[a]")
cmd=['ffmpeg','-v','error','-y','-i','pi.mp4','-i','ps.mp4','-i','po.mp4']
for p in ('l_logo.png','l_title.png','l_end2.png'): cmd+=['-loop','1','-framerate','30','-t',str(T),'-i',p]
cmd+=['-i','intro.wav','-stream_loop','-1','-i','/home/claude/repo/assets/brand/BharatSetu_Dhun_Vansali.mp3','-i','song.mp3','-i','/home/claude/repo/assets/brand/closing_voice.wav']
subprocess.run(cmd+['-filter_complex',fc,'-map','[v]','-map','[a]','-t',str(T),'-r','30','-c:v','libx264','-preset','medium','-b:v','2200k','-maxrate','3000k','-bufsize','5000k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','out/1_YouTube_Long_Pankhida.mp4'],check=True)
print(ID,OD,T)
