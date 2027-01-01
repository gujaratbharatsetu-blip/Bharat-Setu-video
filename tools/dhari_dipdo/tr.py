import subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','long_clean.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
m=WhisperModel('small',compute_type='int8')
for s in m.transcribe(a,language='gu',condition_on_previous_text=False,word_timestamps=True)[0]: print(round(s.start,2),round(s.end,2),s.text)
