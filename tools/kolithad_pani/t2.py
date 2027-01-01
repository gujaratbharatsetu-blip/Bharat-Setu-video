import subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8")
def tr(f,s,e):
    a=np.frombuffer(subprocess.run(f"ffmpeg -v error -ss {s} -t {e-s} -i {f} -ac 1 -ar 16000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(np.float32)/32768
    print(s,e," ".join(x.text for x in m.transcribe(a,language="gu",condition_on_previous_text=False)[0]),flush=True)
for s,e in [(46.5,54),(54,60),(60,64.3),(64.3,70.2),(70.2,76),(76,79.4)]: tr("long_clean.wav",s,e)
