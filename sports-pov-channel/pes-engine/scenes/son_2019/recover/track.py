"""boxes -> ground positions in metres -> tracks (one per person), for a solved wide camera. track.py A|C"""
import os

import sys;sys.path.insert(0,os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'));import numpy as np,cv2,pickle
from scipy.optimize import linear_sum_assignment as LSA
sh=sys.argv[1];c=pickle.load(open(f'cam{sh}.pkl','rb'));D=np.load('det_all.npy',allow_pickle=True).item();n=len(c.pan);f0=c.f0
def colour(im,b):
    x0,y0,x1,y1=b[:4];w,h=x1-x0,y1-y0;p=im[int(y0+.18*h):int(y0+.48*h)+1,int(x0+.28*w):int(x1-.28*w)+1].reshape(-1,3).astype(float)
    if len(p)==0:return np.zeros(3)
    hsv=cv2.cvtColor(p.astype(np.uint8)[None],cv2.COLOR_BGR2HSV)[0].astype(float);g=(hsv[:,0]>34)&(hsv[:,0]<62)&(hsv[:,1]>90);p=p[~g] if (~g).sum()>4 else p;return np.median(p,0)
O=[]
for k in range(n):
    im=cv2.imread(f'f/{f0+k:04d}.jpg');o=[]
    for b in D[f0+k]:
        x0,y0,x1,y1,s=b;w,h=x1-x0,y1-y0
        if s<.22:continue
        g=c.ground([k],np.array([[(x0+x1)/2,y1-.02*h]]))[0]
        if not(abs(g[0])<37 and -108<g[2]<3):continue
        t=c.proj([k],np.array([g+[0,1.8,0]]))[0];hh=(y1-t[1]);r=h/hh   # height compared with a 1.80 m person
        if not .35<r<1.45:continue
        o.append((g[0],g[2],*b[:4],s,r,*colour(im,b)))
    O.append(np.array(o))
pickle.dump(O,open(f'obs{sh}.pkl','wb'));print(sh,'boxes per frame',np.mean([len(o) for o in O]))
