import numpy as np,math
def nz(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
def mul(a,b):
    ax,ay,az,aw=np.moveaxis(a,-1,0);bx,by,bz,bw=np.moveaxis(b,-1,0);return np.stack([aw*bx+ax*bw+ay*bz-az*by,aw*by-ax*bz+ay*bw+az*bx,aw*bz+ax*by-ay*bx+az*bw,aw*bw-ax*bx-ay*by-az*bz],-1)
def inv(a):return a*np.array([-1,-1,-1,1.])
def rot(q,v):
    v=np.broadcast_to(v,np.broadcast_shapes(q[...,:3].shape,np.shape(v)));t=2*np.cross(q[...,:3],v);return v+q[...,3:]*t+np.cross(q[...,:3],t)
def axq(ax,deg):a=np.array(ax,float);a/=np.linalg.norm(a);r=math.radians(deg)/2;return np.r_[a*math.sin(r),math.cos(r)]
def axqs(ax,r):r=np.asarray(r)[...,None]/2;return np.concatenate([nz(ax)*np.sin(r),np.cos(r)],-1)
def nl(a,b,w):
    w=np.asarray(w,float)
    if w.ndim and w.ndim<np.ndim(a):w=w.reshape(w.shape+(1,)*(np.ndim(a)-w.ndim))
    s=np.where((a*b).sum(-1,keepdims=True)<0,-1.,1.);return nz(a*(1-w)+b*s*w)
def slerpt(t,Q,T):
    Q=Q.copy()
    for i in range(1,len(Q)):
        if Q[i]@Q[i-1]<0:Q[i]*=-1
    if len(Q)==1:return np.repeat(Q,len(T),0)
    if len(Q)>=4:
        from scipy.interpolate import PchipInterpolator as PC
        return nz(PC(t,Q,axis=0)(np.clip(T,t[0],t[-1])))
    return nz(np.stack([np.interp(T,t,Q[:,k]) for k in range(4)],1))
def mat2q(M):
    M=np.asarray(M);out=np.zeros(M.shape[:-2]+(4,));F=M.reshape(-1,3,3);o=out.reshape(-1,4)
    from scipy.spatial.transform import Rotation as Rn
    o[:]=Rn.from_matrix(F).as_quat();return o.reshape(M.shape[:-2]+(4,))
def frame(f,u):
    """rotation taking z->f, y->~u"""
    f=nz(f);x=nz(np.cross(u,f));y=np.cross(f,x);return mat2q(np.stack([x,y,f],-1))
def aim(bd,bh,d,h):
    """rotation taking bind direction bd (with hint bh) to direction d (with hint h)"""
    bd=np.asarray(bd,float);n=len(d);B=frame(np.repeat(bd[None],n,0),np.repeat(np.asarray(bh,float)[None],n,0));return mul(frame(d,h),inv(B))
