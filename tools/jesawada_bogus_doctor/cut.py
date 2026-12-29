# cut-outs with MODNet: the accused (police photo) and the health minister
import cv2,numpy as np,onnxruntime as ort
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('Xenova/modnet','onnx/model.onnx'));U='/mnt/user-data/uploads/'
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    a=cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h));return np.dstack([im,(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8)])
p=cv2.imread(U+'280c3bf8-image.jpg');print(p.shape);k=p.shape[1]/626
a=p[int(625*k):int(955*k),int(130*k):int(425*k)];a=cv2.resize(a,None,fx=1100/a.shape[0],fy=1100/a.shape[0],interpolation=cv2.INTER_LANCZOS4)
c=cv2.VideoCapture('vclinic.mp4');c.set(1,30);f=c.read()[1];c.set(1,152);g=c.read()[1];cv2.imwrite('f1.png',f);cv2.imwrite('f5.png',g)
m=cv2.imread(U+'59d9ecdf-image.jpg')[930:2000,250:1365]
o=[]
for n,f in(('acc',a),('min',m)):
    q=cut(f);cv2.imwrite(f'c_{n}.png',q);A=q[...,3:]/255.;v=(q[...,:3]*A+np.array([80,200,80])*(1-A)).astype('u1')
    for z in(f,v): o.append(cv2.resize(z,(int(z.shape[1]*600/z.shape[0]),600)))
cv2.imwrite('cuts.jpg',np.hstack(o))
