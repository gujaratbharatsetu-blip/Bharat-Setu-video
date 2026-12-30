import numpy as np,subprocess,jb
SR=jb.SR;f="1_YouTube_Long_Dushkal_Sahay_16x9.mp4"
M=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","mix.wav","-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
b=jb.bed(2.6).copy();n=int(.35*SR);b[:n]*=np.linspace(0,1,n)[:,None];b[-n:]*=np.linspace(1,0,n)[:,None]
g=10**(-34/20)/max(1e-6,np.sqrt((b**2).mean()));i=int(114.8*SR);M[i:i+len(b)]+=b*g
subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ac","2","-ar",str(SR),"-i","-","-af","alimiter=limit=0.85:level=0","mix2.wav"],input=M.tobytes(),check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-i","mix2.wav","-map","0:v","-map","1:a","-c:v","copy","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart","fx.mp4"],check=True)
