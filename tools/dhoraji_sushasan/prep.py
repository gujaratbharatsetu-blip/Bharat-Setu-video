import cv2,numpy as np
im=cv2.imread("q5.png");w,h=900,1250
q=cv2.warpPerspective(im,cv2.getPerspectiveTransform(np.float32([[262,0],[567,0],[560,426],[253,416]]),np.float32([[0,0],[w,0],[w,h],[0,h]])),(w,h),flags=cv2.INTER_CUBIC)
b=q[h-62:][::-1].copy();c=np.vstack([b,q[12:]])
c=cv2.addWeighted(c,1.5,cv2.GaussianBlur(c,(0,0),4),-.5,0);c=cv2.bilateralFilter(c,7,22,7);cv2.imwrite("atal.png",c);print(c.shape)
