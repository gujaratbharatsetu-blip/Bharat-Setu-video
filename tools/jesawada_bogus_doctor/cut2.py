import re
s=open('cut.py').read();s=s[:s.index("p=cv2.imread(U+'280")];exec(s)
q=cut(cv2.imread(U+'8af20112-image.jpg'));cv2.imwrite('c_rana.png',q);A=q[...,3:]/255.
cv2.imwrite('r.jpg',(q[...,:3]*A+np.array([80,200,80])*(1-A)).astype('u1'))
