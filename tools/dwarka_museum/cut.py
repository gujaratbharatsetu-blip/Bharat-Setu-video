import cv2,numpy as np,onnxruntime as ort
from huggingface_hub import hf_hub_download
s=ort.InferenceSession(hf_hub_download('Xenova/modnet','onnx/model.onnx'))
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    a=cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h));return np.dstack([im,(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8)])
o=[]
for n,p,(x0,y0,x1,y1) in(("a","p3.jpg",(1970,230,2350,800)),("b","p1.jpg",(1890,220,2280,760)),("c","p5.jpg",(1970,200,2330,800))):
    f=cv2.imread(p)[y0:y1,x0:x1];f=cv2.resize(f,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4);q=cut(f);cv2.imwrite(f"c_{n}.png",q);a=q[...,3:]/255.;z=(q[...,:3]*a+np.array([80,200,80])*(1-a)).astype('u1');o+=[cv2.resize(x,(500,740)) for x in(f,z)]
cv2.imwrite("cuts.jpg",np.hstack(o))
