import cv2,numpy as np,subprocess
from PIL import Image,ImageFilter
V="/mnt/user-data/uploads/10f1c179-1000311005.mp4";EN="fps=30,hqdn3d=3:3:6:6,eq=gamma=1.45:contrast=1.06:saturation=1.1"
def cut(o,a,d,src=V,vf=EN): subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(d),"-i",src,"-vf",vf,"-an","-c:v","libx264","-crf","14","-preset","fast",f"raw/{o}.mp4"],check=True)
cut("bik",37.9,5.0);cut("tor",33,3.3);cut("cr_",56.5,10.0)
cut("pol",0,9.9,"/mnt/user-data/uploads/480b76f1-1000311004.mp4","fps=30");cut("pow",0,10,"/mnt/user-data/uploads/a6389ec1-1000311003.mp4","fps=30,eq=saturation=1.15:contrast=1.08")
cut("rod",69.0,2.75,"../bag.mp4","fps=30,crop=1300:731:0:0");cut("ro2",60.05,1.8,"../bag.mp4","fps=30,crop=1240:697:60:0")
K=[(310,46),(245,50),(158,73),(142,73),(140,93),(120,116),(145,102),(145,84),(145,86),(160,80),(165,112),(135,129),(110,130),(83,125),(48,134),(30,118),(3,148),(-40,150)]
T=np.arange(len(K))*.2;kx=np.array([k[0] for k in K])*1.328;ky=np.array([k[1] for k in K])*1.328
c=cv2.VideoCapture("raw/cr_.mp4");w,h=int(c.get(3)),int(c.get(4));o=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{w}x{h}","-r","30","-i","-","-c:v","libx264","-crf","14","-pix_fmt","yuv420p","raw/car.mp4"],stdin=subprocess.PIPE);i=0
while 1:
    ok,f=c.read()
    if not ok: break
    t=i/30
    if t<3.4:
        x,y=int(np.interp(t,T,kx)),int(np.interp(t,T,ky));x0,x1,y0,y1=max(0,x-52),min(w,max(1,x+52)),max(0,y-28),y+28;f[y0:y1,x0:x1]=cv2.GaussianBlur(f[y0:y1,x0:x1],(0,0),11)
    o.stdin.write(f.tobytes());i+=1
o.stdin.close();o.wait()
def still(t,n,box=None,g=1.35):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",V,"-frames:v","1","-vf",f"hqdn3d=2:2:0:0,eq=gamma={g}:saturation=1.1",n],check=True)
    p=Image.open(n).convert("RGB")
    if box: p.paste(p.crop(box).filter(ImageFilter.GaussianBlur(14)),box)
    p.save(n)
still(71,"pl_hide.png",(192,528,400,602),1.2);still(71,"pl_show.png",(276,528,400,602),1.2)
still(67.8,"glass.png",(400,640,478,850),1.15);still(65.8,"front.png");still(40,"bike.png",None,1.6)
