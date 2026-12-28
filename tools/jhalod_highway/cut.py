import cv2,numpy as np,onnxruntime as ort
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('Xenova/modnet','onnx/model.onnx'))
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    a=cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h));return np.dstack([im,(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8)])
def fr(p,t): c=cv2.VideoCapture(p);c.set(1,int(t*30));return c.read()[1]
o=[]
import subprocess,sys
subprocess.run("ffmpeg -v error -y -ss 113.2 -i /mnt/user-data/uploads/98e65275-1000314258.mp4 -frames:v 1 fa.png; ffmpeg -v error -y -ss 118.4 -i /mnt/user-data/uploads/98e65275-1000314258.mp4 -frames:v 1 fb.png",shell=True)
L=[("a",cv2.imread("fa.png")[40:480,330:790]),("b",cv2.imread("fb.png")[40:480,330:790]),("c",fr("v262.mp4",42)[110:720,330:930]),("d",fr("v262.mp4",36)[110:720,330:930])]
for n,f in L:
    f=cv2.resize(f,None,fx=1100/f.shape[0],fy=1100/f.shape[0],interpolation=cv2.INTER_LANCZOS4);q=cut(f);cv2.imwrite(f"c_{n}.png",q);a=q[...,3:]/255.
    for z in(f,(q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1')): o.append(cv2.resize(z,(int(z.shape[1]*420/1100),420)))
W=max(sum(x.shape[1] for x in o[i:i+4]) for i in(0,4));cv2.imwrite("cuts.jpg",np.vstack([cv2.copyMakeBorder(r,0,0,0,W-r.shape[1],0) for r in(np.hstack(o[:4]),np.hstack(o[4:]))]))
