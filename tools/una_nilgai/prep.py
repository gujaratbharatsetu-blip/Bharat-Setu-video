import cv2,numpy as np,subprocess
def blur(im):
    h,w=im.shape[:2];hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H,S,V=[hsv[...,i] for i in range(3)]
    m=(((H<9)|(H>170))&(S>95)&(V>28)&(V<215)).astype(np.uint8)*255;m[:int(h*.24)]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if st[i,4]<w*h*.00004: m[lab==i]=0
    k=max(9,int(w*.035))|1;m=cv2.dilate(m,np.ones((k,k),np.uint8));a=cv2.GaussianBlur(m,(0,0),k/3).astype(np.float32)[...,None]/255
    s=cv2.resize(cv2.resize(im,(w//28,h//28),interpolation=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_CUBIC);s=cv2.GaussianBlur(s,(0,0),w*.012)
    return (im*(1-a)+s*a).astype(np.uint8)
def wide(im,y0=0.,y1=1.):
    h,w=im.shape[:2];bg=cv2.resize(im,(1920,int(1920*h/w)));o=(bg.shape[0]-1080)//2;bg=(cv2.GaussianBlur(bg[o:o+1080],(0,0),30)*.45).astype(np.uint8)
    f=im[int(h*y0):int(h*y1)];fw=int(f.shape[1]*1080/f.shape[0]);f=cv2.resize(f,(fw,1080),interpolation=cv2.INTER_CUBIC);x=(1920-fw)//2;bg[:,x:x+fw]=f;return bg
for i in (2,4,6): cv2.imwrite(f'b{i}.png',blur(cv2.imread(f'p{i}.jpg')))
for i in (1,3,5): cv2.imwrite(f'b{i}.png',cv2.imread(f'p{i}.jpg'))
for i in (1,5): cv2.imwrite(f'w{i}.png',wide(cv2.imread(f'p{i}.jpg'),.07,.74))
raw=subprocess.run(['ffmpeg','-v','error','-i','clip.mp4','-vf','fps=30','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,850,478,3)
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','clip16.mp4'],stdin=subprocess.PIPE)
e2=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','478x850','-r','30','-i','-','-i','clip.mp4','-map','0:v','-map','1:a','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','clipb.mp4'],stdin=subprocess.PIPE)
for f in F:
    b=blur(f);e2.stdin.write(b.tobytes());e.stdin.write(wide(b,.04,.86).tobytes())
for x in(e,e2): x.stdin.close();x.wait()
