import onnxruntime as o,numpy as np,cv2
s=o.InferenceSession('u2h.onnx');n=s.get_inputs()[0].name
def cut(im):
    h,w=im.shape[:2];x=cv2.resize(im,(1024,1024))[...,::-1].astype('f4')/255-.5
    m=s.run(None,{n:x.transpose(2,0,1)[None].astype('f4')})[0][0,0];m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(w,h))
if __name__=='__main__':
    im=cv2.imread('cp.jpg');im=cv2.resize(im,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);m=cut(im);cv2.imwrite('cp_cut.png',np.dstack([im,(m*255).astype('u1')]))
    a=m[...,None];p1=im*a+np.array([80,200,80])*(1-a)
    c=cv2.VideoCapture('raw/src.mp4');c.set(1,int(11.35*30));_,f=c.read();cv2.imwrite('hero.png',f);m=cut(f);cv2.imwrite('hero_m.png',(m*255).astype('u1'));a=m[...,None];p2=f*a+np.array([80,200,80])*(1-a)
    p1=cv2.resize(p1.astype('u1'),(744,720));cv2.imwrite('cutt.jpg',np.hstack([p1,p2.astype('u1')]))
