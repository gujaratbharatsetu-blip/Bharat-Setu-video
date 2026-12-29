import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'/home/claude/live')
from items import I
C='cards/'
def run(a):subprocess.run(['ffmpeg','-v','error','-y']+a,check=True)
# soft whoosh then ding
run(['-f','lavfi','-i',"anoisesrc=d=4:c=pink:r=44100:a=0.5",'-f','lavfi','-i',"aevalsrc='0.22*(sin(2*PI*880*t)+0.5*sin(2*PI*1320*t))*exp(-5*(t-0.75))*gte(t,0.75)':d=4:s=44100",'-filter_complex',"[0]bandpass=f=1400:w=1600,volume='if(lt(t,0.7),1.2*sin(PI*t/0.7),0)':eval=frame[a];[a][1]amix=2:normalize=0,aformat=channel_layouts=stereo[o]",'-map','[o]','-t','4','sfx.wav'])
def card(k):
    run(['-loop','1','-framerate','30','-i',f'{C}{k}_bg.png','-loop','1','-framerate','30','-i',f'{C}{k}_t.png','-i','sfx.wav','-filter_complex',"[0][1]overlay=x='if(lt(t,0.7),-W*pow(1-t/0.7,3),0)':y=0:eval=frame,format=yuv420p[v]",'-map','[v]','-map','2:a','-t','4','-c:v','libx264','-preset','veryfast','-crf','18','-profile:v','high','-g','60','-r','30','-c:a','aac','-b:a','192k','-ar','44100','-ac','2',f'seg/{k}_card.mp4'])
def seg(n,k,p):
    card(k); fs=[f'seg/{k}_card.mp4']+([p] if p else [])
    ts=[]
    for j,f in enumerate(fs):
        t=f'seg/{k}_{j}.ts';ts.append(t)
        run(['-i',f,'-map','0:v:0','-map','0:a:0','-c','copy','-bsf:v','h264_mp4toannexb,dump_extra=freq=keyframe','-f','mpegts',t])
    open(f'seg/{k}.txt','w').write(''.join(f"file '{os.path.basename(t)}'\n" for t in ts))
    run(['-f','concat','-safe','0','-i',f'seg/{k}.txt','-c','copy','-f','mpegts',f'parts/{n:02d}_{k}.ts'])
os.makedirs('parts',exist_ok=True)
J=[(0,'opening',None)]+[(i+1,x[0],x[1]) for i,x in enumerate(I)]
with ThreadPoolExecutor(2) as e:list(e.map(lambda a:seg(*a),J))
open('all.txt','w').write(''.join(f"file 'parts/{n:02d}_{k}.ts'\n" for n,k,_ in J))
run(['-f','concat','-safe','0','-i','all.txt','-c','copy','-f','mpegts','bulletin.ts'])
