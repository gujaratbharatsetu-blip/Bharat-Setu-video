import cv2,numpy as np,onnxruntime as ort,glob,subprocess
s=ort.InferenceSession(glob.glob('/root/.cache/huggingface/hub/models--Xenova--modnet/snapshots/*/onnx/model.onnx')[0])
def alpha(im,sz=512):
    h,w=im.shape[:2];k=sz/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    return cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h))
def fr(n,t):
    c=cv2.VideoCapture(f'c{n}.mp4');c.set(0,t*1000);return c.read()[1]
r=[]
for nm,n,t,(a,b,c,d) in(('lady',570,6,(560,170,1090,720)),('duo',570,6,(250,60,930,720)),('trio',598,4,(320,60,960,720)),('pot',576,2,(480,60,960,720)),('priest',591,5.2,(500,60,980,720)),('close',595,4,(200,100,830,720))):
    q=fr(n,t)[b:d,a:c];o=alpha(q);m=(np.clip((o-.15)/.75,0,1)*255).astype(np.uint8);cv2.imwrite(nm+'_c.png',np.dstack([q,m]))
    al=m[...,None]/255.;v=(q*al+np.array([80,200,80])*(1-al)).astype(np.uint8);r.append(cv2.resize(v,(int(v.shape[1]*420/v.shape[0]),420)))
cv2.imwrite('cuts.jpg',np.hstack(r))
