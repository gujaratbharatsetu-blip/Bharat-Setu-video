import json
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
import numpy as np,subprocess
aud=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
s,_=m.transcribe(aud,language='gu',word_timestamps=True,condition_on_previous_text=False)
W=[(round(w.start,2),round(w.end,2),w.word) for x in s for w in x.words]
json.dump(W,open('words.json','w'),ensure_ascii=False)
print(" | ".join(f"{a}:{w.strip()}" for a,b,w in W))
