"""runpose.py A|C model part parts threads : pose for every named player in every frame of a wide view -> pose_<view>_<model>_<part>.pkl {name:{frame:(K,4)}}"""
import os

import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import ident,pose,pickle,cv2,numpy as np,time
sh,m,pt,ps,th=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);c=pickle.load(open(f'cam{sh}.pkl','rb'));R=ident.load();n=len(c.pan);off=0 if sh=='A' else ident.OFF;J={}
ts=np.arange(n)+off
for nm,r in R.items():
    X=r['X'];m_=(ts>=X[0,0]-2)&(ts<=X[-1,0]+2)
    if m_.sum()==0:continue
    Y,_=ident.track(X,np.clip(ts[m_],X[0,0],X[-1,0]));ks=np.where(m_)[0];G=np.stack([Y[:,0],0*Y[:,0],Y[:,1]],1);a=c.proj(ks,G);b=c.proj(ks,G+[0,1.8,0]);J[nm]={}
    for k,p,q in zip(ks,a,b):
        o=r['box'][sh].get(k)
        if o is None:
            h=p[1]-q[1];o=np.array([p[0]-.32*h,q[1],p[0]+.32*h,p[1]])
            if o[2]<10 or o[0]>1910 or o[3]<0:continue
        J[nm][k]=np.array(o)
P=pose.Pose(f'models/{m}.onnx',th);out={k:{} for k in J};t=time.time();N=0
for k in range(pt,n,ps):
    l=[(nm,b[k]) for nm,b in J.items() if k in b and nm!='LIN']
    if not l:continue
    im=cv2.imread(f'f/{c.f0+k:04d}.jpg');r=P(im,[b for _,b in l])
    for (nm,b),q in zip(l,r):out[nm][k]=(q.astype(np.float32),b)
    N+=len(l)
    if k%40<ps:print(k,N,round(time.time()-t),flush=True)
pickle.dump(out,open(f'pose_{sh}_{m}_{pt}.pkl','wb'));print('done',N,time.time()-t)
