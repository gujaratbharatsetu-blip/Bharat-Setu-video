import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('../xmas/m/midas.onnx');n=s.get_inputs()[0]
def ext(im,keep,add):
    top=cv2.resize(im[:keep],(im.shape[1],keep+add),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(top,(0,0),14)
    w=np.clip((np.arange(keep+add)-(keep+add-60))/60,0,1)[:,None,None];top=(b*(1-w)+top*w).astype('u1')
    return np.vstack([top,im[keep:]])[:2048]
for f in ['gir','somnath','sou','ahmedabad','garba','surat','rajkot','kutch','church']:
    im=cv2.imread(f+'.png')[:,:,:3]
    if im.shape[0]!=2048:im=cv2.resize(im,(1152,2048),interpolation=cv2.INTER_CUBIC)
    if f=='somnath':im=ext(im,140,330)
    if f=='sou':im=ext(im,75,350)
    cv2.imwrite(f+'_p.png',im);x=cv2.resize(im[:,:,::-1],(256,256),interpolation=cv2.INTER_AREA).astype('f')/255
    x=(x-[.485,.456,.406])/[.229,.224,.225];d=s.run(None,{n.name:x.transpose(2,0,1)[None].astype('f')})[0].squeeze()
    d=(d-d.min())/(d.max()-d.min());d=cv2.GaussianBlur(cv2.dilate(cv2.resize(d,(288,512),interpolation=cv2.INTER_CUBIC),np.ones((9,9))),(0,0),8);np.save(f+'_d.npy',d.astype('f4'))
cv2.imwrite('v.jpg',np.hstack([cv2.resize(cv2.imread(f+'_p.png'),(380,676),interpolation=cv2.INTER_AREA) for f in('somnath','sou','church','ahmedabad')]))
