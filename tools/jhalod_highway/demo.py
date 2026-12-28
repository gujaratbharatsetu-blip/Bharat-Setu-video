import logo0;logo0.mk(.8)
from sj import *
T=Theme(0,"x");S=SJ(T)
o=[S.land(3,1,2),S.land(1.2,1,2),S.road(2),S.road(1,1,7),S.road(6.5,1,7),S.vill(5,[0,.5,1,2,3,4]),S.crops(1.8,[.4,1,1.6],2.4),S.crops(4,[.4,1,1.6],2.4),S.two(3,0,1,0,1),S.two(3,2,3,0,1,470),S.info(3,2),S.corr(3,0,1,9),S.corr(6,0,1,5),S.cal2(2),S.cal4(2,1),S.fast(4,1,2),S.ask(2,3,6),S.ask(5,3,6)]
for f in o: T.blit(f,T.ov[T.H-T.bh:],0,T.H-T.bh);T.logo(f,0)
T2=Theme(1,"x");S2=SJ(T2);g=S2.land(3,1,2)
r=[cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA) for x in o]
cv2.imwrite("demo.jpg",np.vstack([np.hstack(r[i:i+4]) for i in range(0,16,4)]+[np.hstack(r[16:]+[cv2.resize(cv2.imread('g.jpg'),(480,270)),cv2.resize(g,(480,270))])]));cv2.imwrite("g2.jpg",cv2.resize(g,(405,720)))
