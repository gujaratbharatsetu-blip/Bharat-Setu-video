import glob,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
for f in sorted(glob.glob('/mnt/user-data/uploads/*10003209[34]*.mp4')):
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']),np.float32)
    s,_=m.transcribe(a,language='hi',condition_on_previous_text=False,vad_filter=True)
    print(f[-14:],' '.join(x.text for x in s))
