"""3-D points (50 Hz) -> game skeleton (19 bones)"""
import sys,os;H=os.path.dirname(os.path.abspath(__file__));E=os.path.abspath(H+'/../..');sys.path[:0]=[H,E+'/build'];import numpy as np
from anim import *
import anim
from motion_lib import from_dirs
from scipy.ndimage import gaussian_filter1d as G1_
def g(a,s):return G1_(a,s,axis=0,mode='nearest')
def retarget(X,h,contacts=None,nmax=46.):
    n=len(X);u=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);d={}
    hm=(X[:,9]+X[:,10])/2;sm_=(X[:,3]+X[:,4])/2
    d['hipx']=g(u(X[:,9]-X[:,10]),1.);d['shx']=g(u(X[:,3]-X[:,4]),1.);sp=g(u(sm_-hm),1.);d['spine']=sp;up_=np.clip(sp[:,1:2]*1.6-.5,0,1);d['pelu']=u((1-.45*up_)*sp+.45*up_*np.array([0,1.,0]))
    ear=(X[:,1]+X[:,2])/2;fw=g(u(X[:,0]-ear),3.);ex=g(u(X[:,1]-X[:,2]),3.);chf=u(np.cross(d['shx'],sp));fw=u(fw+.35*chf);ex=u(ex+.35*d['shx']);up=u(np.cross(fw,ex));up=u(up+.35*sp+.25*up_*np.array([0,1.,0]));a=np.radians(9);fw=u(fw-up*(fw*up).sum(1)[:,None]);fw=u(fw*np.cos(a)+up*np.sin(a)*1.);d['headf']=fw;d['headu']=u(np.cross(fw,ex))
    for s,e,w,hp,k,an,to,he in(('L',5,7,9,11,13,15,17),('R',6,8,10,12,14,16,18)):
        sh=3 if s=='L' else 4;d['uarm'+s]=X[:,e]-X[:,sh];d['farm'+s]=X[:,w]-X[:,e];d['thigh'+s]=X[:,k]-X[:,hp];d['shin'+s]=X[:,an]-X[:,k];d['foot'+s]=g(X[:,to]-X[:,he],2.)
    p=Player.__new__(Player);p.sc=h/1.80;p.fps=50;p.n=n;p.T=np.arange(n)/50;p.lock=np.ones(n);J_=np.array(J);EAR=np.array([0,.080,-.025]);hd=lambda R:hm-rot(R[:,0],np.tile(((J_[13]+J_[16])/2-J_[0])*p.sc,(n,1)))
    # the trunk leans until the shoulders of the model lie on the measured line, then the neck carries the ears to the measured ears
    for _ in range(3):
        p.R=from_dirs(d);p.root=hd(p.R);P=p.fk();e=g(sm_-(P[:,6]+P[:,10])/2,1.5);e=e-sp*(e*sp).sum(1)[:,None];sp=u(sp+e/(.47*p.sc));d['spine']=sp;d['pelu']=u((1-.45*up_)*sp+.45*up_*np.array([0,1.,0]))
    R=from_dirs(d);p.R=R;p.root=hd(R)
    P=p.fk();v=g(ear-rot(R[:,4],np.tile(EAR*p.sc,(n,1)))-P[:,3],1.5);bn=(J_[4]-J_[3]);v=u(v);c0=u(P[:,2]*0+rot(R[:,2],np.tile(bn,(n,1))));cs=(v*c0).sum(1);mx=np.radians(nmax);ang=np.arccos(np.clip(cs,-1,1));k=np.clip(mx/np.maximum(ang,1e-6),0,1);ax=u(np.cross(c0,v)+1e-9);R[:,3]=mul(axqs(ax,ang*k),R[:,2])
    # pelvis so that the model's hip joints sit on the measured hip centre
    p.root=hd(R)
    # sole on the ground: the ankle target comes from heel and toe so that the boot never sinks or slides
    for f,an,to,he in((15,13,15,17),(18,14,16,18)):
        ft=rot(R[:,f],np.tile([0,1.,0],(n,1)));P=p.fk();t=X[:,an].copy();toe=t+rot(R[:,f],np.tile(np.array([0,-.075,.15])*p.sc,(n,1)));lo=np.minimum(t[:,1]-.078*p.sc,toe[:,1]-.004);t[:,1]+=np.maximum(0,-lo);p.ik(f,t)
    return p
