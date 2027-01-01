import subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run("ffmpeg -v error -i long_clean.wav -ac 1 -ar 16000 -f s16le -".split(),capture_output=True).stdout,np.int16).astype(np.float32)/32768
for s in WhisperModel("small",compute_type="int8").transcribe(a,language="gu",word_timestamps=True,condition_on_previous_text=False)[0]:
    print(f"{s.start:.2f}-{s.end:.2f} {s.text}",flush=True)
