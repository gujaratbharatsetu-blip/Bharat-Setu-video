from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
for f in ('p_28.7.mp3','p_39.5.mp3','p_50.2.mp3'):
    import subprocess,numpy as np
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(a,language='gu',word_timestamps=True,condition_on_previous_text=False)
    print('==',f)
    for x in s:
        for w in x.words: print(f'{w.start:.2f}-{w.end:.2f} {w.word}',end=' | ')
    print()
