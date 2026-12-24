import cv2,numpy as np,onnxruntime as o
def seg(model,im,sz,mean,std):
    s=o.InferenceSession(model);x=cv2.cvtColor(cv2.resize(im,(sz,sz)),cv2.COLOR_BGR2RGB).astype(np.float32);x=(x/x.max()-np.array(mean))/np.array(std)
    y=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0,0];y=(y-y.min())/(y.max()-y.min());return cv2.resize(y,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC).clip(0,1)
im=cv2.imread('/mnt/user-data/uploads/a117e45e-image.jpg');print(im.shape)
s=im.shape[1]/415
im=im[int(262*s):int(645*s),int(50*s):int(372*s)]
im=cv2.resize(im,None,fx=2.6/s*1.0,fy=2.6/s,interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.3,cv2.GaussianBlur(im,(0,0),2.5),-.3,0)
a=seg('/tmp/isnet.onnx',im,1024,(.5,)*3,(1,)*3);b=seg('/tmp/u2h.onnx',im,320,(.485,.456,.406),(.229,.224,.225))
out=[]
for n,m in(('isn',a),('u2h',b)):
    m=(m*255).astype(np.uint8);cv2.imwrite(f'hs_{n}.png',np.dstack([im,m]));k=m[...,None]/255.;out.append((im*k+np.array((120,200,120))*(1-k)).astype(np.uint8))
cv2.imwrite('hs_t.png',np.hstack(out))
