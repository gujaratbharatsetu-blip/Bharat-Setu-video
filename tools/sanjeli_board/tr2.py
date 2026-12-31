from faster_whisper import WhisperModel
import numpy as np,subprocess
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","voice.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
m=WhisperModel("small",compute_type="int8")
c=[12.45,15.75,18.3,19.8,23.15,27.85,33.75,37.15,40.05]
for a,b in zip(c,c[1:]):
    s,_=m.transcribe(x[int(a*16000):int(b*16000)],language="hi",condition_on_previous_text=False)
    print(a,b,"".join(g.text for g in s))
