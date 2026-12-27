import sys,cv2,numpy as np,onnxruntime as ort
from huggingface_hub import hf_hub_download,list_repo_files
p=hf_hub_download('Xenova/modnet','onnx/model.onnx')
s=ort.InferenceSession(p)
def cut(im):
    h,w=im.shape[:2];k=512/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    o=s.run(None,{s.get_inputs()[0].name:x})[0][0,0]
    a=cv2.resize(o,(w,h));a=(np.clip((a-.15)/.75,0,1)*255).astype(np.uint8);return np.dstack([im,a])
c=cv2.VideoCapture('c137.mp4');c.set(1,int(24.2*30));_,f=c.read();cv2.imwrite('g137.png',f)
F=cv2.resize(f,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4)
cv2.imwrite('grp.png',cut(F))
one=F[:,int(280*3):int(610*3)];cv2.imwrite('one.png',cut(one))
for n in('m129.webp','mp.jpg'):
    i=cv2.imread(n);i=cv2.resize(i,None,fx=3,fy=3,interpolation=cv2.INTER_LANCZOS4) if i.shape[0]<400 else i
    cv2.imwrite(n.split('.')[0]+'_c.png',cut(i))
r=[]
for n in('grp.png','one.png','m129_c.png','mp_c.png'):
    i=cv2.imread(n,-1);a=i[...,3:]/255.;q=(i[...,:3]*a+np.array([80,200,80])*(1-a)).astype(np.uint8);r.append(cv2.resize(q,(int(q.shape[1]*500/q.shape[0]),500)))
cv2.imwrite('segs.jpg',np.hstack(r))
