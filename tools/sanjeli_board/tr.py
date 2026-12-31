from faster_whisper import WhisperModel
import numpy as np,subprocess
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","voice.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
m=WhisperModel("small",compute_type="int8")
s,_=m.transcribe(x,language="gu",word_timestamps=True,condition_on_previous_text=False)
for g in s:
    for w in g.words: print(f"{w.start:.2f}-{w.end:.2f} {w.word}",end=" | ")
    print()
