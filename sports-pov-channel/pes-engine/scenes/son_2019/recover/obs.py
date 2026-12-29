import os
import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import numpy as np,pickle,glob,cam as K,ident,fit
from timeD import tA
cams={s:pickle.load(open(f'cam{s}.pkl','rb')) for s in'ACD'};R=ident.load()
def raw(sh,m):
    o={}
    for f in sorted(glob.glob(f'pose_{sh}_{m}_*.pkl')):
        for n,d in pickle.load(open(f,'rb')).items():o.setdefault(n,{}).update(d)
    return o
RAW={(s,m):raw(s,m) for s in'ACD' for m in('rtmw3d','p26')}
def obs(n):
    """[(view, frame, node, pts(19,4), source)]"""
    l=[]
    for (s,m),d in RAW.items():
        for k,(q,b) in d.get(n,{}).items():l.append((s,k,int(round(2*float(tA(k)))) if s=='D' else 2*k+(220 if s=='C' else 0),fit.from_w3d(q) if m=='rtmw3d' else fit.from_26(q),0 if m=='rtmw3d' else 1))
    return l
def yaws(l,sgn=1.):
    """body yaw per observation from shoulder and hip lines (world), with weight"""
    o=[]
    for s,k,g,q,src in l:
        if src:continue
        c=cams[s];Rm=K.Rm(c.pan[k],c.tilt[k],c.roll);P=c.ground([k],np.array([[q[9:11,0].mean(),q[9:11,1].mean()]]),.95)[0];dep=Rm[2]@(P-c.C);mpp=dep/np.exp(c.lf[k]);v=np.zeros(3);w=0
        for a,b in((3,4),(9,10)):
            d=q[a]-q[b];v+=np.array([d[0]*mpp,-d[1]*mpp,sgn*d[2]])*min(q[a,3],q[b,3]);w+=min(q[a,3],q[b,3])
        W=Rm.T@v;o.append((g,np.arctan2(-W[2],W[0]),w,np.hypot(W[0],W[2])/max(w,1e-3)))
    return np.array(o)
