import cv2,numpy as np,onnxruntime as ort,glob
s=ort.InferenceSession(glob.glob('/root/.cache/huggingface/hub/models--Xenova--modnet/snapshots/*/onnx/model.onnx')[0])
def alpha(im,sz=512):
    h,w=im.shape[:2];k=sz/min(h,w);W,H=[int(round(v*k/32))*32 for v in(w,h)]
    x=(cv2.resize(im[...,::-1],(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/127.5-1).transpose(2,0,1)[None]
    return cv2.resize(s.run(None,{s.get_inputs()[0].name:x})[0][0,0],(w,h))
im=cv2.imread('81030d1f.jpg')
C={'acc':(690,1060,1550,1650),'left':(690,1075,1115,1650),'right':(1100,1060,1550,1610),'pol':(370,490,710,1400),'grp':(80,470,2120,1650)}
r=[]
for n,(a,b,c,d) in C.items():
    q=im[b:d,a:c];o=alpha(q);m=(np.clip((o-.15)/.75,0,1)*255).astype(np.uint8);z=np.dstack([q,m]);cv2.imwrite(n+'_c.png',z)
    al=m[...,None]/255.;v=(q*al+np.array([80,200,80])*(1-al)).astype(np.uint8);r.append(cv2.resize(v,(int(v.shape[1]*420/v.shape[0]),420)))
cv2.imwrite('cuts.jpg',np.hstack(r))
