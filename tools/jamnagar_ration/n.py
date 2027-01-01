from faster_whisper import WhisperModel
m=WhisperModel('medium',compute_type='int8')
print([s.text for s in m.transcribe('/dev/stdin' if False else __import__('numpy').frombuffer(__import__('subprocess').check_output(['ffmpeg','-v','error','-i','n.wav','-ac','1','-ar','16000','-f','f32le','-']),'float32'),language='gu')[0]])
