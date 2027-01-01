import subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8')
for n in ['short','long']:
    f=f'a/{n}.mp3'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-af','highpass=f=80,equalizer=f=250:t=q:w=1:g=-2.5,equalizer=f=3200:t=q:w=1:g=3,equalizer=f=9000:t=q:w=1:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5','-ar','48000',f'a/{n}.wav'],check=True)
    a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f'a/{n}.wav','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
    print('==',n,len(a)/16000)
    for s in m.transcribe(a,language='gu',condition_on_previous_text=False,word_timestamps=True)[0]:
        print(round(s.start,2),round(s.end,2),s.text)
    print(subprocess.run(['ffmpeg','-i',f'a/{n}.wav','-af','silencedetect=noise=-38dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr.split('silencedetect')[1:].__str__().count('silence_end'))
    import re
    e=subprocess.run(['ffmpeg','-i',f'a/{n}.wav','-af','silencedetect=noise=-38dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
    print(list(zip(re.findall(r'silence_start: ([\d.]+)',e),re.findall(r'silence_end: ([\d.]+)',e))))
