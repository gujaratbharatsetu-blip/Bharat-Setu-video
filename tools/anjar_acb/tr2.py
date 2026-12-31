from faster_whisper import WhisperModel
import subprocess,numpy as np
m=WhisperModel("small",compute_type="int8")
for a,b in((30.9,40.9),(41.2,54.6)):
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i","voice.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(x,language="gu",word_timestamps=True,condition_on_previous_text=False)
    print(" | ".join(f"{a+w.start:.2f}{w.word}" for g in s for w in g.words))
