"""Recover the original broadcast camera, frame by frame, from pitch lines. No image or video model is involved: hand marks in a few key frames,
white-line snapping and background tracking in every frame, one shared camera centre, all solved together (bundle adjustment).
Engine axes: X across the goal, Y up, Z towards the camera-side goal (goal line Z=0, pitch Z<0). Pixels: origin top left."""
import json,math,sys,numpy as np,cv2
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
def seg(a,b):return np.array([a,b],float)
def pitch(Lq=105.,Wq=68.):
    """name -> polyline in metres; only the box, goal and circle sizes are fixed by the laws of the game, Lq and Wq belong to the ground"""
    L={};w=Wq/2
    for e,z,d in(('',0.,-1.),('2_',-Lq,1.)):
        L.update({e+'goal':seg((-w,0,z),(w,0,z)),e+'box_front':seg((-20.16,0,z+d*16.5),(20.16,0,z+d*16.5)),e+'box_L':seg((-20.16,0,z),(-20.16,0,z+d*16.5)),e+'box_R':seg((20.16,0,z),(20.16,0,z+d*16.5)),
          e+'six_front':seg((-9.16,0,z+d*5.5),(9.16,0,z+d*5.5)),e+'six_L':seg((-9.16,0,z),(-9.16,0,z+d*5.5)),e+'six_R':seg((9.16,0,z),(9.16,0,z+d*5.5)),
          e+'post_L':seg((-3.72,0,z),(-3.72,2.50,z)),e+'post_R':seg((3.72,0,z),(3.72,2.50,z)),e+'bar':seg((-3.72,2.50,z),(3.72,2.50,z))})
        a=math.acos(5.5/9.15);t=np.linspace(-a,a,25);L[e+'arc']=np.stack([9.15*np.sin(t),0*t,z+d*(11+9.15*np.cos(t))],1)
    t=np.linspace(0,2*math.pi,73);L['circle']=np.stack([9.15*np.sin(t),0*t,-Lq/2+9.15*np.cos(t)],1);L['half']=seg((-w,0,-Lq/2),(w,0,-Lq/2));L['touch_L']=seg((-w,0,0),(-w,0,-Lq));L['touch_R']=seg((w,0,0),(w,0,-Lq))
    return L
def Rm(p,t,r):
    """rows: right, up, forward"""
    p,t,r=np.broadcast_arrays(*(np.asarray(q,float) for q in(p,t,r)));cp,sp,ct,st,cr,sr=np.cos(p),np.sin(p),np.cos(t),np.sin(t),np.cos(r),np.sin(r);z=0*cp
    f=np.stack([sp*ct,st,cp*ct],-1);ri=np.stack([-cp,z,sp],-1);u=np.cross(ri,f);return np.stack([ri*cr[...,None]+u*sr[...,None],u*cr[...,None]-ri*sr[...,None],f],-2)
class Cam:
    """C centre, arrays pan, tilt, lf (log focal in pixels), roll, k1"""
    def __init__(s,C,pan,tilt,lf,roll,k1,w,h):s.C,s.pan,s.tilt,s.lf,s.roll,s.k1,s.w,s.h=np.asarray(C,float),np.atleast_1d(pan).astype(float),np.atleast_1d(tilt).astype(float),np.atleast_1d(lf).astype(float),roll,k1,w,h
    def dirs(s,i,D):
        R=Rm(s.pan[i],s.tilt[i],s.roll);q=np.einsum('...ij,...j->...i',R,D);z=np.where(q[...,2]>1e-6,q[...,2],np.nan);x,y=q[...,0]/z,q[...,1]/z;f=np.exp(s.lf[i]);d=1+s.k1*np.minimum((x*x+y*y)*(f/s.w)**2,.6);return np.stack([s.w/2+f*x*d,s.h/2-f*y*d],-1)
    def proj(s,i,P):return s.dirs(i,np.asarray(P,float)-s.C)
    def ray(s,i,uv):
        f=np.exp(s.lf[i]);x=(np.asarray(uv,float)-[s.w/2,s.h/2])/f[...,None]*[1,-1];x0=x
        for _ in range(4):x=x0/(1+s.k1*(x**2).sum(-1,keepdims=True)*(f[...,None]/s.w)**2)
        d=np.concatenate([x,np.ones(x.shape[:-1]+(1,))],-1);return np.einsum('...ji,...j->...i',Rm(s.pan[i],s.tilt[i],s.roll),d)
    def ground(s,i,uv,y=0.):d=s.ray(i,uv);return s.C+d*((y-s.C[1])/d[...,1])[...,None]
    def engine(s):
        """rows for the renderer: pos3, look3, vertical fov (deg), roll"""
        n=len(s.pan);d=Rm(s.pan,s.tilt,0.)[:,2]*50;return np.concatenate([np.tile(s.C,(n,1)),s.C+d,np.degrees(2*np.arctan(s.h/2/np.exp(s.lf)))[:,None],np.full((n,1),s.roll)],1)
def dense(L,step=.5):
    o={}
    for k,P in L.items():
        q=[]
        for a,b in zip(P,P[1:]):n=max(1,int(np.linalg.norm(b-a)/step));q+=[a+(b-a)*t/n for t in range(n)]
        o[k]=np.array(q+[P[-1]])
    return o
def linedist(c,i,uv,P):
    """signed distance in pixels of marks uv to the projected polyline P"""
    q=c.proj(np.full(len(P),i),P);ok=~np.isnan(q[:,0]);q=q[ok]
    if len(q)<2:return np.full(len(uv),50.)
    a,b=q[:-1],q[1:];d=b-a;l=(d*d).sum(1)+1e-9;v=uv[:,None]-a[None];t=(v*d).sum(-1)/l;t[:,1:-1]=np.clip(t[:,1:-1],0,1);t[:,0]=np.minimum(t[:,0],1);t[:,-1]=np.maximum(t[:,-1],0)
    if len(q)==2:t=(v*d).sum(-1)/l
    e=v-t[...,None]*d;m=np.argmin((e*e).sum(-1),1);k=np.arange(len(uv));n=np.stack([-d[:,1],d[:,0]],1)/np.sqrt(l)[:,None];return (e[k,m]*n[m]).sum(-1)
def grey(im):
    """white paint and posts are bright and colourless compared with grass"""
    f=im.astype(np.float32);return cv2.GaussianBlur(f.min(2),(0,0),.8)
def inside(p,M):
    k=np.zeros(len(p),bool)
    for x0,y0,x1,y1 in M or []:k|=(p[:,0]>=x0)&(p[:,0]<=x1)&(p[:,1]>=y0)&(p[:,1]<=y1)
    return k
def tracks(a,b,nmax=140,M=None):
    """static background matches between two frames (camera only rotates and zooms, so one homography explains them; players drop out as outliers)"""
    ga,gb=(cv2.cvtColor(q,cv2.COLOR_BGR2GRAY) for q in(a,b));mk=np.full(ga.shape,255,np.uint8)
    for x0,y0,x1,y1 in M or []:mk[y0:y1,x0:x1]=0   # captions and logos fixed on the screen
    p=cv2.goodFeaturesToTrack(ga,700,.006,7,mask=mk)
    if p is None:return np.zeros((0,2)),np.zeros((0,2))
    q,st,_=cv2.calcOpticalFlowPyrLK(ga,gb,p,None,winSize=(17,17),maxLevel=3);r,s2,_=cv2.calcOpticalFlowPyrLK(gb,ga,q,None,winSize=(17,17),maxLevel=3);p,q,r=p[:,0],q[:,0],r[:,0];ok=(st[:,0]>0)&(s2[:,0]>0)&(np.linalg.norm(p-r,axis=1)<.4)&~inside(q,M);p,q=p[ok],q[ok]
    if len(p)<12:return np.zeros((0,2)),np.zeros((0,2))
    H,m=cv2.findHomography(p,q,cv2.RANSAC,1.0);m=m[:,0]>0;p,q=p[m],q[m]
    if len(p)>nmax:k=np.random.default_rng(0).choice(len(p),nmax,False);p,q=p[k],q[k]
    return p.astype(float)+.5,q.astype(float)+.5   # pixel centres
def snap(c,g,D,rng,step=14,mc=9.):
    """search across every projected line for the painted ridge; returns points, model index and unit normals"""
    n=len(c.pan);out=[]
    for i in range(n):
        for k,P in D.items():
            q=c.proj(np.full(len(P),i),P);ok=(~np.isnan(q[:,0]))&(q[:,0]>8)&(q[:,0]<c.w-8)&(q[:,1]>8)&(q[:,1]<c.h-8);j=np.where(ok)[0]
            if len(j)<3:continue
            s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q[j],axis=0),axis=1))];
            if s[-1]<18:continue
            pick=np.unique(np.searchsorted(s,np.arange(step/2,s[-1],step)));pick=pick[(pick>0)&(pick<len(j)-1)]
            for a in pick:
                t=q[j[a+1]]-q[j[a-1]];t/=np.linalg.norm(t)+1e-9;nn=np.array([-t[1],t[0]]);r=np.arange(-rng-3,rng+3.01,.5);x=q[j[a]]+r[:,None]*nn
                v=cv2.remap(g[i],(x[:,0]-.5).astype(np.float32).reshape(1,-1),(x[:,1]-.5).astype(np.float32).reshape(1,-1),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0]
                h=v-np.maximum(np.minimum(np.roll(v,7),np.roll(v,-7)),0);h=np.where((np.roll(v,7)<v)&(np.roll(v,-7)<v),h,0);h[:6]=h[-6:]=0;m=int(h.argmax())
                if h[m]<mc or abs(r[m])>rng:continue
                w=np.maximum(h[max(0,m-3):m+4]-h[m]*.4,0);o=float((w*r[max(0,m-3):m+4]).sum()/w.sum());out.append((i,k,j[a],*(q[j[a]]+o*nn),*nn))
    return out
def solve(w,h,marks,imgs=None,Lq=105.,Wq=68.,C0=(-59.,18.,-47.),free_center=True,passes=((9,14),(5,12),(3,10)),verbose=True,use_k1=False,mask=None):
    """marks: {frame:{line:[[u,v],...]}}; imgs: list of frames (BGR) or None when only marked frames are wanted; mask(i): rectangles on the screen to ignore"""
    PL=dense(pitch(Lq,Wq),2.);D=dense(pitch(Lq,Wq));   # long lines must be cut up, the lens bends them
    fr=sorted(marks);C0=np.array(C0,float)
    lfb=lambda l:(l-np.clip(l,math.log(w*.9),math.log(w*12)))*300   # keeps the zoom in a lens-like range
    # 1. key frames alone, shared centre; coarse start by looking at the mean of the marked lines
    def start(i):
        M=marks[i];best=None
        for lf in np.log(w*np.array([1.2,1.8,2.6,3.8,5.5])):
            T=np.mean([PL[k].mean(0) for k in M],0)-C0
            for dp in(-.12,0,.12):
                c=lambda x:Cam(C0,x[0],x[1],x[2],0,0,w,h);f=lambda x:np.concatenate([linedist(c(x),0,np.array(v,float),PL[k]) for k,v in M.items()]+[lfb(x[2:3])])
                x0=[math.atan2(T[0],T[2])+dp,math.asin(T[1]/np.linalg.norm(T)),lf];s=least_squares(f,x0,loss='soft_l1',f_scale=4,x_scale=[.05,.05,.2],max_nfev=40)
                if best is None or s.cost<best.cost:best=s
        return best.x
    X=np.array([start(i) for i in fr]);nk=len(fr)
    def unk(x):return Cam(C0+x[:3]*10,x[5::3],x[6::3],x[7::3],x[3]*.05,x[4]*.1 if use_k1 else 0.,w,h)
    pr=lambda x:np.r_[x[:3]*(.4 if free_center else 1e3),x[3],x[4]]
    f=lambda x:np.concatenate([linedist(unk(x),a,np.array(v,float),PL[k]) for a,i in enumerate(fr) for k,v in marks[i].items()]+[lfb(x[7::3]),pr(x)])
    s=least_squares(f,np.r_[np.zeros(5),X.ravel()],loss='soft_l1',f_scale=3.,max_nfev=200);ck=unk(s.x)
    if verbose:e=np.abs(f(s.x)[:-5-nk]);print(f'key frames {nk}: marks to lines median {np.median(e):.2f} px, 95% {np.percentile(e,95):.2f}; centre {ck.C.round(2).tolist()}')
    if imgs is None:return ck
    # 2. every frame: background tracks + line snapping
    n=len(imgs);G=[grey(q) for q in imgs];mk=mask or (lambda i:[]);TR=[tracks(imgs[i],imgs[i+1],M=mk(i)) for i in range(n-1)]
    for i in range(n):
        for x0,y0,x1,y1 in mk(i):G[i][y0:y1,x0:x1]=0
    def chain():
        """start values: carry the camera from key frame to key frame with the frame-to-frame homographies"""
        P=np.full((n,3),np.nan);W=np.zeros(n);acc=np.zeros((n,3))
        for a,i in enumerate(fr):
            for di in(1,-1):
                x=np.array([ck.pan[a],ck.tilt[a],ck.lf[a]]);j=i;w0=1.
                while True:
                    acc[j]+=x*w0;W[j]+=w0
                    if not(0<=j+di<n) or (j+di) in fr:break
                    p,q=TR[min(j,j+di)];p,q=(p,q) if di>0 else (q,p)
                    if len(p)>8:
                        c1=Cam(ck.C,x[0],x[1],x[2],ck.roll,ck.k1,w,h);r=c1.ray(np.zeros(len(p),int),p);x=least_squares(lambda y:(Cam(ck.C,y[0],y[1],y[2],ck.roll,ck.k1,w,h).dirs(np.zeros(len(p),int),r)-q).ravel(),x,x_scale=[.01,.01,.05],loss='soft_l1',max_nfev=15).x
                    j+=di;w0=1/(1+abs(j-i))
        return acc/W[:,None]
    P=chain();x=np.r_[s.x[:5],P.ravel()];TI=np.concatenate([np.full(len(p),i) for i,(p,q) in enumerate(TR)]);TA=np.concatenate([p for p,q in TR]);TB=np.concatenate([q for p,q in TR]);km=[(i,k,np.array(v,float)) for i in fr for k,v in marks[i].items()]
    for ps,(rg,stp) in enumerate(passes):
        S=snap(unk(x),G,{k:v for k,v in D.items()},rg,stp);SI=np.array([q[0] for q in S]);SP=np.array([D[q[1]][q[2]] for q in S]);SU=np.array([q[3:5] for q in S]);SN=np.array([q[5:7] for q in S])
        def res(x):
            c=unk(x);a=((c.proj(SI,SP)-SU)*SN).sum(1);b=(c.dirs(TI+1,c.ray(TI,TA))-TB).ravel()*.5;m=np.concatenate([linedist(c,i,v,PL[k]) for i,k,v in km])*.35;ac=np.diff(x[5:].reshape(-1,3),2,axis=0).ravel()*[*([60.,60.,25.]*(n-2))];return np.nan_to_num(np.r_[a,b,m,ac,pr(x)],nan=30.)
        nr=len(res(x));J=lil_matrix((nr,len(x)),dtype=np.int8);J[:,:5]=1;o=0
        def put(rows,i):
            for d in range(3):J[rows,5+3*np.asarray(i)+d]=1
        put(np.arange(len(S)),SI);o=len(S);ti=np.repeat(TI,2);put(o+np.arange(len(ti)),ti);put(o+np.arange(len(ti)),ti+1);o+=len(ti)
        for i,k,v in km:put(o+np.arange(len(v)),np.full(len(v),i));o+=len(v)
        for i in range(n-2):
            for a in range(3):put([o+3*i+a],[i]);put([o+3*i+a],[i+1]);put([o+3*i+a],[i+2])
        sc=np.r_[np.ones(5),np.tile([.01,.01,.03],n)];s=least_squares(res,x,jac_sparsity=J.tocsr(),x_scale=sc,loss='soft_l1',f_scale=1.2,max_nfev=14,tr_solver='lsmr');x=s.x;e=np.abs(res(x)[:len(S)])
        if verbose:print(f'pass {ps+1}: {len(S)} line samples, {len(TI)} background tracks; line error median {np.median(e):.2f} px, 95% {np.percentile(e,95):.2f}',flush=True)
    c=unk(x);c.report=dict(median=float(np.median(e)),p95=float(np.percentile(e,95)),samples=len(S),perframe=[float(np.median(e[SI==i])) if (SI==i).any() else None for i in range(n)]);return c
def overlay(c,i,im,Lq=105.,Wq=68.,col=(255,0,255)):
    o=im.copy()
    for P in dense(pitch(Lq,Wq)).values():
        q=c.proj(np.full(len(P),i),P)
        for a,b in zip(q,q[1:]):
            if np.isfinite(a).all() and np.isfinite(b).all() and max(abs(a).max(),abs(b).max())<4000:cv2.line(o,tuple(int((v-.5)*8) for v in a),tuple(int((v-.5)*8) for v in b),col,1,cv2.LINE_AA,3)
    return o
