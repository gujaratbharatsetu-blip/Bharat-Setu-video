import subprocess,os,sys
sys.path.insert(0,'.')
from items import I
BASE=36000.0
order=[l[0] for l in I]
os.makedirs('off',exist_ok=True)
def dur(f):return max(float(x) for x in subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=duration','-of','csv=p=0',f],text=True).split() if x[0].isdigit())
def st(f):return min(float(x) for x in subprocess.check_output(['ffprobe','-v','error','-show_entries','stream=start_time','-of','csv=p=0',f],text=True).split() if x[0].isdigit())
def put(src,k,at):
    o=f'off/{k}.ts'
    subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-map','0:v','-map','0:a','-c','copy','-muxdelay','0','-muxpreload','0','-output_ts_offset',f'{at:.3f}','-f','mpegts',o],check=True)
    return dur(o)
t=BASE
import glob
for k in order:
    s=glob.glob(f'parts/*_{k}.ts')[0]; t+=put(s,k,t)
d0=dur(glob.glob('parts/*_opening.ts')[0]); put('parts/00_opening.ts','opening',BASE-d0)
open('off/list.txt','w').write('\n'.join(['opening.ts']+[k+'.ts' for k in order])+'\n')
