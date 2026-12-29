from faster_whisper import WhisperModel
import subprocess,numpy as np,glob,os
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
for n in 'water zoo chhata vahan dungar ig cub cub2'.split():
    p=f'/home/claude/week/src/{n}.mp4'
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    s,_=m.transcribe(a,language='gu',condition_on_previous_text=False,beam_size=1)
    print('==',n,flush=True)
    for x in s:print(f'{x.start:.1f}-{x.end:.1f}',x.text,flush=True)
