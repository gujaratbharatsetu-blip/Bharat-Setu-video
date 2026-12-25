import cv2,subprocess,numpy as np
J={'b1':[(323,325,397,391),(397,325,464,401)],'b2':[(672,508,802,615)]}
for b,boxes in J.items():
    c=cv2.VideoCapture(b+'.mp4');fps=c.get(5);W,H=int(c.get(3)),int(c.get(4))
    fr=[]
    while True:
        ok,f=c.read()
        if not ok:break
        fr.append(f)
    tracks=[];
    for (x0,y0,x1,y1) in boxes:
        t=fr[0][y0:y1,x0:x1];x,y=x0,y0;P=[];S=[];r=int(.06*W);h,w=t.shape[:2]
        for f in fr:
            a,bb=max(0,x-r),max(0,y-r);roi=f[bb:min(H,y+h+r),a:min(W,x+w+r)]
            m=cv2.matchTemplate(roi,t,cv2.TM_CCOEFF_NORMED);_,s,_,l=cv2.minMaxLoc(m)
            if s>.45:x,y=a+l[0],bb+l[1]
            P.append((x,y));S.append(s)
        P=np.array(P,float);print(b,(x0,y0),'min',round(min(S),2),'mean',round(float(np.mean(S)),2),'low',sum(q<.5 for q in S),'range',P.min(0),P.max(0),'maxstep',np.abs(np.diff(P,axis=0)).max())
        tracks.append((P,w,h))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-crf','14','-pix_fmt','yuv420p',b+'_blur.mp4'],stdin=subprocess.PIPE)
    for i,f in enumerate(fr):
        k=int(W*.045)|1
        small=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA);bl=cv2.resize(cv2.GaussianBlur(small,(0,0),W*.011/ 1.0),(W,H))
        M=np.zeros((H,W),np.uint8)
        for P,w,h in tracks:
            x,y=map(int,P[i]);g=int(w*.07);cv2.rectangle(M,(x-g,y-g),(x+w+g,y+h+g),255,-1)
        M=cv2.GaussianBlur(M,(9,9),0)[...,None].astype(np.uint16)
        p.stdin.write(((f*(255-M)+bl*M)//255).astype(np.uint8).tobytes())
    p.stdin.close();p.wait()
