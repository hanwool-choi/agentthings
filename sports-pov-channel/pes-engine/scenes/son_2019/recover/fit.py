"""Several views of 2-D joints -> smooth 3-D joints on a 50 Hz grid (Gauss-Newton on points: reprojection, relative depth, bone lengths, acceleration, ground, foot contacts).
Grid node g = 2*t, t = frame of shot A (25 fps)."""
import os

import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import numpy as np,pickle,cam as K,scipy.sparse as sp
from scipy.linalg import solveh_banded
# our points: 0 nose 1 earL 2 earR 3 shoL 4 shoR 5 elbL 6 elbR 7 wriL 8 wriR 9 hipL 10 hipR 11 kneL 12 kneR 13 ankL 14 ankR 15 toeL 16 toeR 17 heeL 18 heeR
NP=19;SW=np.array([0,2,1,4,3,6,5,8,7,10,9,12,11,14,13,16,15,18,17]);LEG=np.arange(9,19);ARM=np.arange(3,9)
def from_w3d(q):   # 133 keypoints
    o=q[[0,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,20,19,22]].copy();o[15]=(q[17]*.6+q[18]*.4);o[16]=(q[20]*.6+q[21]*.4);o[15,3]=q[17:19,3].min();o[16,3]=q[20:22,3].min();return o
def from_26(q):    # Halpe 26: 20 LBigToe 21 RBigToe 22 LSmallToe 23 RSmallToe 24 LHeel 25 RHeel
    o=q[[0,3,4,5,6,7,8,9,10,11,12,13,14,15,16,20,21,24,25]].copy();o[15]=(q[20]*.6+q[22]*.4);o[16]=(q[21]*.6+q[23]*.4);o[15,3]=q[[20,22],3].min();o[16,3]=q[[21,23],3].min();return o
# bone lengths for a 1.80 m person (keypoint centres, calibrated on the footage) , sigma (m)
B0={(3,4):(.340,.02),(9,10):(.200,.015),(3,9):(.500,.025),(4,10):(.500,.025),(3,10):(.560,.03),(4,9):(.560,.03),(3,5):(.290,.012),(4,6):(.290,.012),(5,7):(.255,.012),(6,8):(.255,.012),
 (9,11):(.430,.012),(10,12):(.430,.012),(11,13):(.425,.012),(12,14):(.425,.012),(13,15):(.165,.015),(14,16):(.165,.015),(13,17):(.075,.012),(14,18):(.075,.012),(15,17):(.215,.015),(16,18):(.215,.015),
 (1,2):(.150,.01),(0,1):(.130,.012),(0,2):(.130,.012),(1,3):(.235,.03),(2,4):(.235,.03),(1,4):(.300,.03),(2,3):(.300,.03)}
SA=np.array([14,14,14,14,14,45,45,80,80,16,16,90,90,170,170,210,210,190,190.])   # typical acceleration (m/s2)
class Fit:
    def __init__(s,cams,obs,g0,g1,h=1.80,X0=None):
        """obs: list of (view, frame, node, pts (19,4 u v z score), px per metre is taken from the camera)"""
        s.c=cams;s.g0,s.n=g0,g1-g0+1;s.h=h/1.80;s.X=X0.copy();s.views={}
        for v in cams:
            l=[o for o in obs if o[0]==v]
            if l:s.views[v]=dict(fr=np.array([o[1] for o in l]),nd=np.array([o[2]-g0 for o in l]),q=np.array([o[3] for o in l],float),src=np.array([o[4] for o in l]))
        s.contact=None;s.prior=None;s.bones=[(i,j,L*s.h,sg) for (i,j),(L,sg) in B0.items()]
    def step(s,sig=.03,rob=2.5,depth=.12,allow_swap=True,acc=1.,verbose=False):
        n=s.n;X=s.X;R=[];C=[];V=[];rhs=[];row=0;stat={}
        def add(cols,vals,r):   # cols,vals (m,k) ; r (m,)
            nonlocal row
            m=len(r);R.append(np.repeat(np.arange(m)+row,cols.shape[1]));C.append(cols.ravel());V.append(vals.ravel());rhs.append(r);row+=m
        ix=lambda g,p,d:(g*NP+p)*3+d
        for v,o in s.views.items():
            c=s.c[v];m=len(o['fr']);fr=np.repeat(o['fr'],NP);P=X[o['nd']];q=o['q']
            uv=c.proj(fr,P.reshape(-1,3)).reshape(m,NP,2);Rm=K.Rm(c.pan[o['fr']],c.tilt[o['fr']],c.roll);dep=np.einsum('mj,mpj->mp',Rm[:,2],P-c.C);f=np.exp(c.lf[o['fr']]);mpp=dep/f[:,None]   # metres per pixel
            e=(uv-q[...,:2])*mpp[...,None]
            if allow_swap:   # left/right decided per group against the current estimate
                es=(uv-q[:,SW,:2])*mpp[...,None]
                for G in(LEG,ARM):
                    w=np.clip(np.minimum(q[:,G,3],q[:,SW[G],3]),.05,1);rb=lambda a:(w*np.minimum((a[:,G]**2).sum(-1),.12**2)).sum(1);sw=rb(es)<rb(e)*.72
                    qq=q[sw][:,SW];q=q.copy();t=q[sw];t[:,G]=qq[:,G];q[sw]=t
                    stat[(v,'legs' if G is LEG else 'arms')]=float(sw.mean())
                e=(uv-q[...,:2])*mpp[...,None]
            sg=sig*np.where(np.arange(NP)<3,1.3,1.)*(1+.8*(np.array([.0,0,0,0,0,.2,.2,.5,.5,.1,.1,.2,.2,.3,.3,.6,.6,.6,.6])));sg=np.hypot(sg,mpp*.6)
            sc=np.clip((q[...,3]-.10)/.45,.02,1);d2=(e**2).sum(-1)/sg**2;w=np.sqrt(sc)/sg/(1+d2/rob**2);stat[(v,'err')]=float(np.median(np.sqrt((e**2).sum(-1))[q[...,3]>.35]))
            J=np.zeros((m,NP,2,3));eps=1e-3
            for d in range(3):Pd=P.copy();Pd[...,d]+=eps;J[...,d]=(c.proj(fr,Pd.reshape(-1,3)).reshape(m,NP,2)-uv)/eps
            G=np.repeat(o['nd'][:,None],NP,1);PI=np.repeat(np.arange(NP)[None],m,0)
            for a in range(2):add(np.stack([ix(G,PI,d) for d in range(3)],-1).reshape(-1,3),(J[:,:,a]*(mpp*w)[...,None]).reshape(-1,3),(-(e[...,a]*w)).ravel())
            if depth:
                z=q[...,2];has=o['src']==0;z=z*s.h
                if has.any():
                    zz=z-(z[:,9:10]+z[:,10:11])/2;dd=dep-(dep[:,9:10]+dep[:,10:11])/2;r=dd-zz;k=np.setdiff1d(np.arange(NP),[9,10]);dl=(dep[:,9]-dep[:,10])-(z[:,9]-z[:,10])
                    wz=np.sqrt(sc)/depth/(1+(r/depth)**2/6)*has[:,None];fw=Rm[:,2]
                    cols=np.stack([ix(G[:,k],PI[:,k],d) for d in range(3)]+[ix(G[:,k],0*PI[:,k]+9,d) for d in range(3)]+[ix(G[:,k],0*PI[:,k]+10,d) for d in range(3)],-1);F=np.repeat(fw[:,None],len(k),1);val=np.concatenate([F,-F/2,-F/2],-1)*wz[:,k][...,None];add(cols.reshape(-1,9),val.reshape(-1,9),(-r*wz)[:,k].ravel())
                    wl=np.sqrt(np.minimum(sc[:,9],sc[:,10]))/depth/(1+(dl/depth)**2/6)*has;cols=np.stack([ix(o['nd'],9,d) for d in range(3)]+[ix(o['nd'],10,d) for d in range(3)],-1);add(cols,np.concatenate([fw,-fw],-1)*wl[:,None],-dl*wl)
        g=np.arange(n)
        for i,j,L,sg in s.bones:
            D=X[:,i]-X[:,j];l=np.linalg.norm(D,axis=1)+1e-9;u=D/l[:,None]/sg;add(np.stack([ix(g,i,d) for d in range(3)]+[ix(g,j,d) for d in range(3)],-1),np.concatenate([u,-u],-1),-(l-L)/sg)
        dt=.02;wa=1/(SA*dt*dt*acc);g=np.arange(1,n-1)
        for p in range(NP):
            for d in range(3):
                w=wa[p]*np.ones(n-2);a=X[2:,p,d]-2*X[1:-1,p,d]+X[:-2,p,d];w=w/(1+(a*wa[p])**2/9)**.5;add(np.stack([ix(g-1,p,d),ix(g,p,d),ix(g+1,p,d)],-1),np.stack([w,-2*w,w],-1),-a*w)
        # ground
        g=np.arange(n)
        for p,y0 in((15,.025),(16,.025),(17,.035),(18,.035),(13,.07),(14,.07),(11,.07),(12,.07),(9,.12),(10,.12),(3,.14),(4,.14),(5,.05),(6,.05),(7,.04),(8,.04),(0,.10),(1,.11),(2,.11)):
            y=X[:,p,1];m=y<y0;add(ix(g[m],p,1)[:,None],np.full((m.sum(),1),1/.006),(y0-y[m])/.006)
        if s.contact is not None:
            for p,on,sgc in s.contact:   # on: boolean per node; keep still between consecutive contact nodes and on the ground
                k=np.where(on[:-1]&on[1:])[0]
                for d in range(3):add(np.stack([ix(k,p,d),ix(k+1,p,d)],-1),np.tile([-1/sgc,1/sgc],(len(k),1)),-(X[k+1,p,d]-X[k,p,d])/sgc)
                k=np.where(on)[0];y0=.025 if p in(15,16) else .035;add(ix(k,p,1)[:,None],np.full((len(k),1),1/.01),-(X[k,p,1]-y0)/.01)
        if s.prior is not None:
            gn,pp,xyz,sgp=s.prior
            for d in range(3):add(ix(gn,pp,d)[:,None],(1/sgp)[:,None],-(X[gn,pp,d]-xyz[:,d])/sgp)
        add((np.arange(n*NP*3))[:,None],np.full((n*NP*3,1),1/.6),np.zeros(n*NP*3))   # damping
        A=sp.csr_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),shape=(row,n*NP*3));b=np.concatenate(rhs);H=(A.T@A).tocoo();bw=NP*3*3-1;Hb=np.zeros((bw+1,n*NP*3));m=H.col>=H.row;Hb[bw+H.row[m]-H.col[m],H.col[m]]=H.data[m]
        dx=solveh_banded(Hb,A.T@b,overwrite_ab=True,check_finite=False).reshape(n,NP,3);l=np.abs(dx).max();dx*=min(1,.35/l);s.X=X+dx;stat['dx']=float(np.abs(dx).mean());return stat
    def find_contacts(s,yt=.075,vt=2.2):
        X=s.X;l=[]
        for p in(15,16,17,18):
            v=np.linalg.norm(np.gradient(X[:,p],.02,axis=0),axis=1);y=X[:,p,1];on=(y<yt)&(v<vt)
            # close one-node holes, drop single nodes
            on=on|(np.r_[on[1:],False]&np.r_[False,on[:-1]]);on=on&(np.r_[on[1:],False]|np.r_[False,on[:-1]]);l.append((p,on,.006))
        s.contact=l;return {p:int(on.sum()) for p,on,_ in l}
def init_pose(Y,yaw,h):
    """standing figure at the ground track, facing yaw"""
    T=np.array([[0,1.62,.10],[.075,1.63,0],[-.075,1.63,0],[.17,1.44,0],[-.17,1.44,0],[.20,1.17,0],[-.20,1.17,0],[.20,1.05,.2],[-.20,1.05,.2],[.10,.94,0],[-.10,.94,0],[.10,.51,.05],[-.10,.51,.05],[.10,.10,0],[-.10,.10,0],[.10,.03,.15],[-.10,.03,.15],[.10,.035,-.06],[-.10,.035,-.06]])*h/1.8
    c,s=np.cos(yaw),np.sin(yaw);X=np.zeros((len(Y),NP,3));X[...,0]=Y[:,None,0]+c[:,None]*T[:,0]+s[:,None]*T[:,2];X[...,2]=Y[:,None,1]-s[:,None]*T[:,0]+c[:,None]*T[:,2];X[...,1]=T[:,1];return X
