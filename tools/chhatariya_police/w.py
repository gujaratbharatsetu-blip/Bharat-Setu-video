import subprocess,numpy as np
from faster_whisper import WhisperModel
a=np.frombuffer(subprocess.run("ffmpeg -v error -i voice.wav -f s16le -ac 1 -ar 16000 -".split(),capture_output=True).stdout,np.int16).astype(np.float32)/32768
s,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(a,language='hi',condition_on_previous_text=False,word_timestamps=True)
for x in s: print(' '.join(f'{w.word.strip()}@{w.start:.2f}' for w in x.words),flush=True)
