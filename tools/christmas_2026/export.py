import numpy as np,subprocess
B=np.load('bug/bug.npy').astype('f4');n,h,w,_=B.shape;print(B.shape)
def ff(a,out,pf):return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt',pf,'-s',f'{w}x{h}','-r','30','-i','-',*a,out],stdin=subprocess.PIPE)
m=ff(['-c:v','prores_ks','-profile:v','4444','-pix_fmt','yuva444p10le','-qscale:v','11'],'BharatSetu_SantaLogo_NoBackground.mov','rgba')
W,H=1080,int(h*1080/w)//2*2
g=ff(['-vf',f'scale={W}:{H}:flags=lanczos:out_color_matrix=bt709,pad=1080:1080:0:(oh-ih)/2:0x00FF00','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart'],'BharatSetu_SantaLogo_GreenScreen.mp4','rgb24')
for r in range(4):
    for f in B:
        a=f[:,:,3:]/255
        if r<3:m.stdin.write(np.dstack([np.where(a>0,f[:,:,:3]/np.maximum(a,1e-3),0),f[:,:,3:]]).clip(0,255).astype('u1').tobytes())
        g.stdin.write((f[:,:,:3]+np.array([0,255,0])*(1-a)).clip(0,255).astype('u1').tobytes())
for p in(m,g):p.stdin.close();p.wait()
