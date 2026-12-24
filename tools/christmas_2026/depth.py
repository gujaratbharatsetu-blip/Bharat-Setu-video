import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('m/midas.onnx');n=s.get_inputs()[0];print(n.shape)
for f in ['1_star','2_nativity','3_church','4_santa','5_tree']:
    im=cv2.imread(f+'.png');x=cv2.resize(im[:,:,::-1],(256,256),interpolation=cv2.INTER_AREA).astype('f')/255
    x=(x-[.485,.456,.406])/[.229,.224,.225]
    d=s.run(None,{n.name:x.transpose(2,0,1)[None].astype('f')})[0].squeeze()
    d=(d-d.min())/(d.max()-d.min());d=cv2.resize(d,(288,512),interpolation=cv2.INTER_CUBIC)
    d=cv2.GaussianBlur(cv2.dilate(d,np.ones((7,7))),(0,0),7);np.save(f+'_d.npy',d.astype('f'))
    cv2.imwrite(f+'_d.jpg',np.clip(d*255,0,255).astype('u1'))
cv2.imwrite('dsheet.jpg',np.hstack([cv2.imread(f+'_d.jpg') for f in ['1_star','2_nativity','3_church','4_santa','5_tree']]))
