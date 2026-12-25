s=open('../xmas/bug.py').read().split("L=Image.open(")[0].replace("'santa_dance.mp4'","'../xmas/santa_dance.mp4'")
exec(s)
P=[]
for f in S:
    f=f.astype('f4');f[:,:,:3]*=f[:,:,3:]/255;P.append(cv2.resize(f,(int(f.shape[1]*.9),int(f.shape[0]*.9)),interpolation=cv2.INTER_AREA).clip(0,255).astype('u1'))
np.save('santa.npy',np.array(P));print(P[0].shape)
