import sys,re
src=open('build.py').read().split("os.makedirs('parts'")[0]
exec(src)
exec(open('offset.py').read().split('BASE=')[0].replace('from items import I',''))
from items import NEW,OLD
exec('\n'.join(re.findall(r'^def (?:dur|st).*$',open('offset.py').read(),re.M)))
def put(s,name,at):
    o=f'off/{name}.ts';subprocess.run(['ffmpeg','-v','error','-y','-i',s,'-map','0:v','-map','0:a','-c','copy','-muxdelay','0','-muxpreload','0','-output_ts_offset',f'{at:.3f}','-f','mpegts',o],check=True)
for x in NEW: seg(99,x[0],x[1])
seg(0,'opening',None)
t=36000.0
for x in reversed(NEW):
    p=f'parts/99_{x[0]}.ts';t-=dur(p);put(p,x[0],t)
put('parts/00_opening.ts','opening_2612_1',t-dur('parts/00_opening.ts'))
open('off/list.txt','w').write('\n'.join(f'{k}.ts' for k in ['opening_2612_1']+[x[0] for x in NEW+OLD])+'\n')
