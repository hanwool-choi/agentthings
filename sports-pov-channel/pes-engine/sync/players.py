"""Players and ball from picture measurements, given the solved camera (cam.py).
fit_pose: bends an animated player (build/anim.Player) until its joints fall on the joints measured in the original picture; the animation only fills what the picture does not show.
fit_ball: physical flight between contacts, seen through the same camera."""
import os,sys,numpy as np
from scipy.optimize import least_squares
from scipy.sparse import lil_matrix
from scipy.interpolate import CubicSpline
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','build'))
from quat import *
from anim import Player,IX,PA,J,FPS
MARK=['head','neck','uarmL','uarmR','farmL','farmR','handL','handR','thighL','thighR','shinL','shinR','footL','footR']   # joints that can be measured (rtmlib/RTMPose or by hand)
BEND=['pelvis','chest','head','uarmL','farmL','uarmR','farmR','thighL','shinL','thighR','shinR']
def _anc(k):
    o=[k]
    while k>0:k=PA[k];o.append(k)
    return o
KIDS={b:[k for k in range(19) if IX[b] in _anc(k)] for b in BEND}
def rv(v):
    a=np.linalg.norm(v,axis=-1,keepdims=True);return np.concatenate([v*np.where(a>1e-8,np.sin(a/2)/np.maximum(a,1e-9),.5),np.cos(a/2)],-1)
def foot_path(cam,marks):
    """marks [(frame, time, u, v)] = lowest point between the feet -> [(t,x,y)] path for Player (y = distance from the goal line)"""
    m=np.array(marks,float);g=cam.ground(m[:,0].astype(int),m[:,2:4]);return [(t,x,-z) for t,(x,_,z) in zip(m[:,1],g)]
def fit_pose(pl,cam,fidx,T,uv,vis,every=4,sig=1.5,sa=.45,sr=.25,iters=14):
    """pl Player (modified in place), cam solved camera, fidx camera frame of each sample, T its time, uv (n,14,2) measured joints, vis (n,14) 0..1"""
    n=len(T);K=max(4,int(np.ceil((n-1)/every))+1);tk=np.linspace(T[0],T[-1],K);nb=len(BEND);NP=nb*3+3;ti=np.clip((T-pl.t0)*pl.fps,0,pl.n-1);i0=np.minimum(ti.astype(int),pl.n-2);u=ti-i0;R0=nl(pl.R[i0],pl.R[i0+1],u);r0=pl.root[i0]*(1-u[:,None])+pl.root[i0+1]*u[:,None];mi=[IX[m] for m in MARK]
    H=np.array([np.maximum(0,1-abs((T-t)/(tk[1]-tk[0]))) for t in tk]).T   # linear hats: each sample touches two keys
    lim=np.tile(np.r_[[ .5,.5,1.]*3,np.ones(24)],1)[:nb]
    def bend(R,x,Hh):
        D=Hh@x.reshape(K,NP);R=R.copy()
        for a,b in enumerate(BEND):
            q=rv(D[:,a*3:a*3+3])[:,None];R[:,KIDS[b]]=mul(np.repeat(q,len(KIDS[b]),1),R[:,KIDS[b]])
        return R,D[:,-3:]
    def res(x):
        R,dr=bend(R0,x,H);P=pl.fk(R,r0+dr)[:,mi];e=(cam.proj(np.repeat(fidx,14).reshape(n,14),P)-uv)*vis[...,None]/sig;X=x.reshape(K,NP);return np.nan_to_num(np.r_[np.clip(e,-60,60).ravel(),(X[:,:-3]/sa).ravel(),(X[:,-3:]/sr*[1,2.,1]).ravel(),(np.diff(X,2,axis=0)/.30).ravel()])
    nr=n*28+K*(NP-3)+K*3+(K-2)*NP;Jm=lil_matrix((nr,K*NP),dtype=np.int8)
    for i in range(n):
        for k in np.where(H[i]>0)[0]:Jm[i*28:i*28+28,k*NP:(k+1)*NP]=1
    o=n*28
    for k in range(K):Jm[o+k*(NP-3):o+(k+1)*(NP-3),k*NP:(k+1)*NP]=1
    o+=K*(NP-3)
    for k in range(K):Jm[o+k*3:o+k*3+3,k*NP:(k+1)*NP]=1
    o+=K*3
    for k in range(K-2):Jm[o+k*NP:o+(k+1)*NP,k*NP:(k+3)*NP]=1
    s=least_squares(res,np.zeros(K*NP),jac_sparsity=Jm.tocsr(),loss='soft_l1',f_scale=1.5,max_nfev=iters,tr_solver='lsmr');x=s.x
    # apply to the full-rate animation, easing in and out at both ends
    tt=pl.T;Hf=np.array([np.maximum(0,1-abs((np.clip(tt,tk[0],tk[-1])-t)/(tk[1]-tk[0]))) for t in tk]).T;w=np.clip(np.minimum((tt-tk[0])/.25+1,(tk[-1]-tt)/.25+1),0,1);Hf=Hf*(w*w*(3-2*w))[:,None];pl.R,dr=bend(pl.R,x,Hf);pl.root=pl.root+dr;return pl
def flight(p,v,T,cd=.25,side=0.,lift=0.,m=.43,r=.11):
    """positions at times T (from T[0]) with drag, swerve and lift"""
    o=[p.copy()];A=np.pi*r*r*.6/m*cd
    for a,b in zip(T,T[1:]):
        k=max(1,int((b-a)*240));d=(b-a)/k
        for _ in range(k):
            s=np.linalg.norm(v);ac=np.array([0,-9.81,0])-A*s*v+side*np.array([v[2],0,-v[0]])+np.array([0,lift*np.hypot(v[0],v[2]),0]);v=v+ac*d;p=p+v*d
        o.append(p.copy())
    return np.array(o)
def fit_ball(cam,fidx,T,uv,p0=None,p1=None,s0=.12,s1=.15,sig=1.5):
    """one flight between two contacts. p0/p1: 3-D position of the ball at the contact (foot, ground, head, net) when known"""
    a=cam.ground(fidx[:1],uv[:1],.11)[0] if p0 is None else np.array(p0,float);b=cam.ground(fidx[-1:],uv[-1:],.11)[0] if p1 is None else np.array(p1,float);t=T[-1]-T[0];v=(b-a)/t+[0,4.9*t,0]
    U=lambda x:flight(a+x[:3],v+x[3:6]*5,T,.25,x[6]*.25,x[7]*.05)
    def f(x):
        Q=U(x);r=[((cam.proj(fidx,Q)-uv)/sig).ravel(),x[6:8],x[:3]/(s0 if p0 is not None else [2,.02,2])]
        if p1 is not None:r.append((Q[-1]-b)/s1)
        return np.nan_to_num(np.concatenate(r))
    s=least_squares(f,np.zeros(8),loss='soft_l1',f_scale=2.,max_nfev=80);return U(s.x)
