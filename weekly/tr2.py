from faster_whisper import WhisperModel
import subprocess,numpy as np
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=2)
def go(n,a,d):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f'src/{n}.mp4','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    s,_=m.transcribe(x,language='hi',condition_on_previous_text=False,word_timestamps=True)
    print('==',n,' '.join(f'{w.word.strip()}[{a+w.start:.2f}-{a+w.end:.2f}]' for y in s for w in y.words),flush=True)
for n in 'cub ig zoo chhata dungar water'.split():go(n,0,11)
