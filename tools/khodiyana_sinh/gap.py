from com import *
f='1_YouTube_Long_Khodiyana_Sinh_16x9.mp4'
x=load(f);a,b=int(9.5*SR),int(11.0*SR)
m=bed(np.zeros((b-a,2),np.float32),off=int(9.5*SR),g=.025)
env=np.minimum(1,np.minimum(np.arange(b-a),np.arange(b-a)[::-1])/(SR*.25))[:,None]
x[a:b]+=m*env;wav('fix.wav',x)
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-i','fix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart','fixed.mp4'],check=True)
