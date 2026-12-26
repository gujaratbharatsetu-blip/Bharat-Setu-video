import cv2,numpy as np,subprocess
U="/mnt/user-data/uploads/"
def bl(a,x0,y0,x1,y1):
    r=a[y0:y1,x0:x1];s=cv2.GaussianBlur(cv2.resize(cv2.resize(r,(4,4),interpolation=cv2.INTER_AREA),(r.shape[1],r.shape[0])),(0,0),6)
    m=np.zeros(r.shape[:2],np.uint8);cv2.rectangle(m,(6,6),(r.shape[1]-7,r.shape[0]-7),255,-1);m=cv2.GaussianBlur(m,(0,0),3)[...,None]/255.;a[y0:y1,x0:x1]=(r*(1-m)+s*m).astype(np.uint8)
for n,f,b in [("water","534886a9",(425,772,535,900)),("out","957a1244",(332,785,388,905)),("street","7aaeef60",(452,842,550,940)),("tape","2c4e113e",(620,695,722,812)),("warn","25da0445",(645,865,755,985)),("pull","d1565986",None),("pit1","3d50bba1",None),("pit2","b3e36067",None)]:
    a=cv2.imread(U+f+"-image.jpg")
    if b: bl(a,*b)
    if a.shape[1]<1000: a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4)
    elif a.shape[1]>2300 or a.shape[0]>2300: a=cv2.resize(a,None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA)
    cv2.imwrite(f"p_{n}.png",a);print(n,a.shape)
# night clip: gentle lift
subprocess.run("ffmpeg -v error -y -ss 20 -t 33 -i raw/inc.mp4 -vf hqdn3d=3:3:4:4,eq=gamma=1.35:contrast=1.05:saturation=1.05,scale=956:-2:flags=lanczos,fps=30 -c:v libx264 -crf 15 -an raw/nig.mp4",shell=True)
subprocess.run("ffmpeg -v error -y -ss 113.72 -to 115.2 -i /home/claude/repo/tools/amreli_police_hq_gadi/voice.mp3 rep.mp3 && bash /home/claude/repo/tools/voice_clean.sh rep.mp3 rep.wav",shell=True)
