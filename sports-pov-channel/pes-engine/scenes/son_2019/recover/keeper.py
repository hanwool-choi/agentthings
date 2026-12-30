"""keeper.py : while he runs out bent forward (frames 264-300) the pose detector had taken his back for his chest; swap left and right there and turn over into the dive"""
import numpy as np
F='fit_BGK.npz';z=dict(np.load(F));X=z['X'];g0=int(z['g0']);t=(np.arange(len(X))+g0)/2
face=lambda X:np.cross(X[:,3:5].mean(1)-X[:,9:11].mean(1),X[:,4]-X[:,3])[:,2]   # > 0: chest towards the goal behind him
i=(t>268)&(t<298)
if np.median(face(X)[i])>0:
    S=X[:,[0]+[j+(1 if j%2 else -1) for j in range(1,19)]]
    a=int(np.argmin(abs(t-268)));S[:a]=S[a]+(X[:a,9:11].mean(1)-X[a,9:11].mean(0))[:,None]*[1,0,1]   # before he is fully in the picture: hold the first good pose
    w=np.clip((t-300.)/4.5,0,1);w=(w*w*(3-2*w))[:,None,None];z['X']=S*(1-w)+X*w;np.savez(F,**z);print('keeper turned',face(z['X'])[i].round(2)[:3])
else:print('already right')
