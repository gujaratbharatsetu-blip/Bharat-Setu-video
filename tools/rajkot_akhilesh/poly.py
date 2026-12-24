import cv2,numpy as np
from PIL import Image
G=[(410,290),(406,255),(414,215),(425,165),(470,105),(520,70),(566,47),(605,80),(632,120),(654,168),(690,232),(708,290),(713,345),(706,395),(690,432),(722,445),(762,485),(830,542),(888,600),(930,662),(985,750),(1020,830),(1035,915),(1042,985),(960,975),(905,1002),(890,1046),(46,1046),(46,1000),(60,950),(95,885),(115,835),(150,742),(185,652),(245,588),(272,566),(330,560),(358,535),(366,495),(388,458),(425,432),(458,418),(456,402),(425,392),(402,352),(392,315)]
S=4;im=cv2.imread('fr27.0.png');b=cv2.resize(im,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
b=cv2.fastNlMeansDenoisingColored(b,None,3,3,5,15);b=cv2.addWeighted(b,1.6,cv2.GaussianBlur(b,(0,0),4),-.6,0)
P=np.array([[(x/3+215)*S,(y/3+70)*S] for x,y in G],np.int32);m=np.zeros(b.shape[:2],np.uint8);cv2.fillPoly(m,[P],255)
m=cv2.GaussianBlur(m,(0,0),9);m=np.clip((m.astype(np.float32)-128)*4+90,0,255).astype(np.uint8);m=cv2.GaussianBlur(m,(0,0),1.8)
a=np.dstack([b[...,::-1],m]);I=Image.fromarray(a);I=I.crop(I.getchannel('A').getbbox());I=I.crop((0,0,I.width,I.height-14));I.save('sar_cut.png');print(I.size)
