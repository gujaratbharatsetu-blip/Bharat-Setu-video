import onnxruntime as o,numpy as np,cv2
s=o.InferenceSession('/tmp/isnet.onnx');im=cv2.imread('/mnt/user-data/uploads/b231a6dd-image.jpg')[310:800,480:860];im=cv2.resize(im,None,fx=2.4,fy=2.4,interpolation=cv2.INTER_LANCZOS4);im=cv2.addWeighted(im,1.35,cv2.GaussianBlur(im,(0,0),2.5),-.35,0)
x=cv2.cvtColor(cv2.resize(im,(1024,1024)),cv2.COLOR_BGR2RGB).astype('float32')/255-.5
m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());m=np.clip((cv2.resize(m,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC)-.25)/.6,0,1)
cv2.imwrite('cut.png',np.dstack([im,(m*255).astype('uint8')]));cv2.imwrite('ca.jpg',(im*m[...,None]+np.array([200,230,200])*(1-m[...,None])).astype('uint8'))
