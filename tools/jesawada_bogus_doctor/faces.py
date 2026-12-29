# blur the faces of the two bystanders/patients in the clinic clip, never the accused
import cv2,numpy as np,subprocess
K=478/300;P=[[(0,150,213),(.25,99,210),(.5,51,213),(.75,-20,248),(.85,-45,250)],[(.9,320,30),(1.0,305,34),(1.5,248,38),(2,220,50),(2.5,190,65),(3,180,50),(3.5,200,40),(4,240,30),(4.5,290,28),(5,318,25)],[(5.8,-40,315),(6,-15,307),(6.25,16,290),(6.5,28,267),(6.75,52,247),(7.2,66,236)]]
c=cv2.VideoCapture('vclinic.mp4');W,H=478,850;e=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 14 -preset veryfast -pix_fmt yuv420p vcl.mp4".split(),stdin=subprocess.PIPE)
def run(sink):
    i=0
    while 1:
        ok,f=c.read()
        if not ok:break
        t=i/30;b=None
        for p in P:
            if not p[0][0]<=t<=p[-1][0]: continue
            x,y=[np.interp(t,[q[0] for q in p],[q[j] for q in p])*K for j in(1,2)]
            if b is None: b=cv2.resize(cv2.resize(f,(W//22,H//22),interpolation=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_LINEAR)
            m=np.zeros((H,W),np.float32);cv2.ellipse(m,(int(x),int(y)),(62,84),0,0,360,1,-1);m=cv2.GaussianBlur(m,(0,0),6)[...,None];f=(f*(1-m)+b*m).astype('u1')
        sink(f);i+=1
run(lambda f:e.stdin.write(f.tobytes()));e.stdin.close();e.wait()
