import cv2,numpy as np,onnxruntime as ort,sys
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('Xenova/modnet','onnx/model.onnx'))
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    a=cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h));return np.dstack([im,(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8)])
r=[]
for n,sp,bx in(('a',('v692.mp4',4.0),(330,60,640,464)),('b',('v692.mp4',5.0),(330,60,660,464)),('c',('v860.mp4',38,),(540,230,740,700)),('d',('v733.mp4',5.5),(560,100,832,464)),('e',('v739.mp4',10),(400,80,640,464))):
    c=cv2.VideoCapture(sp[0]);c.set(1,int(sp[1]*30));f=c.read()[1];x0,y0,x1,y1=bx;f=cv2.resize(f[y0:y1,x0:x1],None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);q=cut(f);cv2.imwrite(f'p_{n}.png',q)
    a=q[...,3:]/255.;r.append(cv2.resize((q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1'),(int(q.shape[1]*420/q.shape[0]),420)));r.append(cv2.resize(f,(int(f.shape[1]*420/f.shape[0]),420)))
i=cv2.imread('../n_m109.webp');i=cv2.resize(i,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4);q=cut(i);cv2.imwrite('p_min.png',q);a=q[...,3:]/255.;r.append(cv2.resize((q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1'),(420,420)))
cv2.imwrite('segs.jpg',np.hstack(r))
