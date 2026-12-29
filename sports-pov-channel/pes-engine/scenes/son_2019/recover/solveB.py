"""celebration close-up: one telephoto camera on the far corner stand, player running to it"""
import os

import sys;E=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../..');sys.path[:0]=[E+'/sync',E+'/build','.'];import numpy as np,pickle,cam as K,fit
from scipy.ndimage import gaussian_filter1d as G
from scipy.optimize import least_squares
from anim import Player
H=1.83;F=np.arange(356,424);n=len(F);g1=2*(n-1);nd=np.arange(g1+1);f_=356+nd/2
C=np.array([52.,12.2,8.2])
# ground path of the pelvis
v=np.interp(f_,[356,386,392,398,403,408,424],[6.,5.9,5.3,3.6,.6,.35,.35]);s=np.cumsum(v)*.02;s-=np.interp(364,f_,s);az=np.radians(21);PX=20.16+s*np.cos(az);PZ=-3.0+s*np.sin(az)
yaw=np.arctan2(C[0]-PX,C[2]-PZ);fw=np.stack([np.sin(yaw),0*yaw,np.cos(yaw)],1);lf=np.stack([np.cos(yaw),0*yaw,-np.sin(yaw)],1);gp=np.stack([PX,0*PX,PZ],1)
loc=lambda q:gp[:,None]+lf[:,None]*q[...,0:1]+np.array([0,1.,0])*q[...,1:2]+fw[:,None]*q[...,2:3]
base=fit.init_pose(np.zeros((1,2)),np.zeros(1),H)[0]
def key(h,L,lean=0,side=0):
    """pose from pelvis height, leg points, trunk lean (forward, to his left)"""
    p=base.copy();up=[0,1,2,3,4,5,6,7,8];hy=base[9:11,1].mean();p[up,1]-=hy;a,b=np.radians(lean),np.radians(side);y=p[up,1].copy();z=p[up,2].copy();x=p[up,0].copy();p[up,2]=z*np.cos(a)+y*np.sin(a);y2=y*np.cos(a)-z*np.sin(a);p[up,0]=x*np.cos(b)+y2*np.sin(b);p[up,1]=y2*np.cos(b)-x*np.sin(b)+h
    for i,q in L.items():p[i]=q
    return p
KN=key(.47,{9:(.10,.50,0),10:(-.10,.45,0),11:(.17,.60,.40),13:(.19,.12,.42),15:(.20,.03,.58),17:(.19,.04,.35),12:(-.15,.09,.20),14:(-.15,.10,-.22),16:(-.15,.03,-.38),18:(-.15,.15,-.27)},-8,-18)
LU=key(.70,{9:(.10,.72,0),10:(-.10,.70,0),11:(.15,.52,.37),13:(.15,.10,.30),15:(.16,.03,.46),17:(.15,.035,.23),12:(-.13,.30,.13),14:(-.13,.13,-.26),16:(-.13,.03,-.14),18:(-.13,.16,-.32)},6,-5)
WK=key(.93,{11:(.10,.51,.16),13:(.10,.10,.12),15:(.10,.03,.28),17:(.10,.035,.05),12:(-.10,.50,.05),14:(-.10,.14,-.26),16:(-.10,.03,-.13),18:(-.10,.15,-.33)},2,0)
ST=key(.935,{},0,0)
# running legs from the motion library, seen in the runner's own frame
pl=Player([((q-356)/25,PX[i],-PZ[i]) for i,q in enumerate(f_) if i%6==0 or i==len(f_)-1],fps=50,t1=(n-1)/25,h=H,name='SON',feetlock=False);fk=pl.fk()
rel=lambda P:np.stack([np.einsum('ijk,ik->ij',P-pl.root[:,None]*[1,0,1],lf),P[...,1],np.einsum('ijk,ik->ij',P-pl.root[:,None]*[1,0,1],fw)],-1)
from anim import rot
ft={15:rot(pl.R[:,15],np.tile([0,-.06,.16],(pl.n,1)))+fk[:,15],16:rot(pl.R[:,18],np.tile([0,-.06,.16],(pl.n,1)))+fk[:,18],17:rot(pl.R[:,15],np.tile([0,-.055,-.055],(pl.n,1)))+fk[:,15],18:rot(pl.R[:,18],np.tile([0,-.055,-.055],(pl.n,1)))+fk[:,18]}
src={9:13,10:16,11:14,12:17,13:15,14:18};RL=np.stack([fk[:,src[i]] if i in src else ft[i] for i in range(9,19)],1);RL=rel(RL)
Q=np.zeros((g1+1,19,3));kf=[(356,None),(388,None),(396,KN),(405,KN),(410.5,LU),(415.5,WK),(420,ST),(424,ST)]
for i,q in enumerate(f_):
    j=max(k for k in range(len(kf)) if kf[k][0]<=q);a,b=kf[j],kf[min(j+1,len(kf)-1)];u=0 if b[0]==a[0] else (q-a[0])/(b[0]-a[0]);u=u*u*(3-2*u);r=base.copy();r[9:]=RL[i];r[:9,1]+=RL[i][:2,1].mean()-base[9:11,1].mean();A_=r if a[1] is None else a[1];B_=r if b[1] is None else b[1];Q[i]=A_*(1-u)+B_*u
X=loc(Q);PR=X.copy()
# observations
l=[]
for m in('rtmw3d','p26'):
    D=pickle.load(open(f'pose_B_{m}_0.pkl','rb'))['SON']
    for f,(q,b) in D.items():
        p=fit.from_w3d(q) if m=='rtmw3d' else fit.from_26(q);p=p.astype(float).copy();bad=(p[:,1]>1068)|(p[:,0]<5);p[bad,3]=0
        if 356<=f<=391 or f in(398,399):p[9:,3]*=np.where(np.arange(9,19)<11,1,0)
        l.append(('B',f-356,2*(f-356),p,0 if m=='rtmw3d' else 1))
LN={374:((285,269),(500,234)),378:((0,264),(500,189)),382:((0,214),(500,144)),386:((0,133),(500,60)),389:((0,81),(500,3)),392:((0,46),(270,0))};LN={k:np.array(v)*3.84 for k,v in LN.items()}
cam=K.Cam(C,np.zeros(n),np.zeros(n),np.full(n,np.log(1000/1.*27)),0.,0.,1920,1080);P=X[::2]
aim=P[:,[3,4]].mean(1)-C;cam.pan=np.arctan2(aim[:,0],aim[:,2]);cam.pan=np.unwrap(cam.pan);cam.tilt=np.arctan2(aim[:,1],np.hypot(aim[:,0],aim[:,2]))
UP=[0,1,2,3,4,9,10]
def camsolve(P,sm):
    ob=[(k,q[UP]) for _,k,_,q,_ in l];ks=np.array([k for k,_ in ob]);q=np.array([a for _,a in ob]);w=np.sqrt(np.clip((q[...,3]-.1)/.5,0,1))/14.;x0=np.r_[cam.pan,cam.tilt,cam.lf,0,0,0,0];u_=np.linspace(0,1,n)[:,None]
    def res(x):
        cam.pan,cam.tilt,cam.lf=x[:n],x[n:2*n],x[2*n:3*n];O=np.zeros((n,1,3));O[:,0,0]=(x[3*n]*(1-u_)+x[3*n+1]*u_)[:,0];O[:,0,2]=(x[3*n+2]*(1-u_)+x[3*n+3]*u_)[:,0];PO=P+O;uv=cam.proj(np.repeat(ks,len(UP)),PO[ks][:,UP].reshape(-1,3)).reshape(len(ks),len(UP),2);e=(uv-q[...,:2])*w[...,None];r=[np.arctan(e/3).ravel()*3]
        for f,p in LN.items():
            L=np.array([[20.16,0,z] for z in(-16.5,0)]);r.append(K.linedist(cam,f-356,p,L)/6)
        for a,sg in((cam.pan,.0012),(cam.tilt,.0012),(cam.lf,.010)):r.append((a[2:]-2*a[1:-1]+a[:-2])/sg/sm)
        r.append((cam.lf[1:]-cam.lf[:-1])/.03);r.append(x[3*n:]/1.);return np.concatenate(r)
    from scipy.sparse import lil_matrix
    m=len(res(x0));J=None;s_=least_squares(res,x0,max_nfev=25,x_scale=np.r_[np.full(2*n,.01),np.full(n,.05),np.full(4,.3)],jac_sparsity=None,method='trf',tr_solver='exact');res(s_.x);s_.off=s_.x[3*n:];return s_
def sp(P):return None
import time;t=time.time()
S=camsolve(P,1.)
def shift(X,PR,S):
    u=np.linspace(0,1,g1+1);O=np.zeros((g1+1,1,3));O[:,0,0]=S.off[0]*(1-u)+S.off[1]*u;O[:,0,2]=S.off[2]*(1-u)+S.off[3]*u;return X+O,PR+O
X,PR=shift(X,PR,S);print(S.off.round(2),'cam0 cost %.1f'%S.cost,'f',np.exp(cam.lf[[0,20,40,60]]).round(0),'%.0fs'%(time.time()-t))
legs=np.arange(9,19);gn=np.repeat(nd,10);pp=np.tile(legs,g1+1)
for it in range(9):
    ff=fit.Fit({'B':cam},l,0,g1,H,X);w=np.where((f_<394)|((f_>=397)&(f_<=412)),.07,.14);ff.prior=(gn,pp,PR[:,legs].reshape(-1,3),np.repeat(w,10)*np.tile([1.5,1.5,1,1,1,1,1,1,1,1],g1+1))
    for k in range(8):st=ff.step(sig=.04,rob=3.,allow_swap=False,depth=.12)
    X=ff.X;S=camsolve(X[::2],1.);X,PR=shift(X,PR,S);print(it,S.off.round(2),{str(k):round(v,3) for k,v in st.items()},'cam %.1f'%S.cost,np.exp(cam.lf[[0,20,40,50,67]]).round(0),'%.0fs'%(time.time()-t))
r=[(f,K.linedist(cam,f-356,p,np.array([[20.16,0,-16.5],[20.16,0,0]])).round(0).tolist()) for f,p in LN.items()];print('line px',r)
np.savez('fit_B.npz',X=X,g0=0,h=H);pickle.dump(cam,open('camB.pkl','wb'));print('pelvis',X[[0,30,66,90,130],9:11].mean(1).round(2).tolist())
