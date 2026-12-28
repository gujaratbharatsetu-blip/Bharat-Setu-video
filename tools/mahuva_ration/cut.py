import cv2,numpy as np,onnxruntime as ort
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('Xenova/modnet','onnx/model.onnx'))
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    a=cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h));return np.dstack([im,(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8)])
def fr(t): c=cv2.VideoCapture('v119.mp4');c.set(1,int(t*30));return c.read()[1]
def g(q,h=560): a=q[...,3:]/255.;z=(q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1');return cv2.resize(z,(int(z.shape[1]*h/z.shape[0]),h))
o=[]
for n,f in(('n2',cv2.imread('n2.jpg')),('n1',cv2.imread('n1.jpg')[:,165:577]),('L',cv2.imread('m2.jpg')[150:620,470:820])):
    f=cv2.resize(f,None,fx=2.5,fy=2.5,interpolation=cv2.INTER_LANCZOS4);q=cut(f);cv2.imwrite(f'c_{n}.png',q);o.append(g(q))
o.append(cv2.resize(cv2.imread('m2.jpg')[150:620,470:820],(417,560)))
cv2.imwrite('cuts.jpg',np.hstack(o))
z=[]
for t in(2,12,20,30,45,64): f=fr(t);z.append(cv2.resize(f,(640,360)))
cv2.imwrite('f.jpg',np.vstack([np.hstack(z[:3]),np.hstack(z[3:])]))
