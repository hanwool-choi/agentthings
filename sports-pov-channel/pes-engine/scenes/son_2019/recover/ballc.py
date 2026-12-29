import os
import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import cv2,numpy as np,pickle
def cands(im,amin,amax):
    h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);m=cv2.inRange(h,(22,110,130),(37,255,255));m[80:210,1420:1740]=0;n,l,s,c=cv2.connectedComponentsWithStats(m,connectivity=8);o=[]
    for i in range(1,n):
        x,y,w,hh,a=s[i]
        if amin<=a<=amax and max(w,hh)<3.2*min(w,hh)+4:o.append((c[i][0],c[i][1],a,w,hh))
    return o
if __name__=='__main__':
    a,b,amin,amax,out=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),sys.argv[5];r={}
    for f in range(a,b+1):r[f]=cands(cv2.imread(f'f/{f:04d}.jpg'),amin,amax)
    pickle.dump(r,open(out,'wb'));print(out,np.bincount([len(v) for v in r.values()]))
