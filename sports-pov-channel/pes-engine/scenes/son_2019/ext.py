"""motion for the free replay cameras: the recovered poses, continued with library running where a player had left every broadcast picture"""
import os,numpy as np
from sceneAll import players,N_
from anim import Player,nl
from sonmeta import HT
from scipy.ndimage import gaussian_filter1d as G
F='ext.npz'
def build():
    names=[x for x in N_ if os.path.exists(f'fit_{x}.npz')];g=np.arange(711);t=g/2;out={}
    for n,(R,ro,e,v) in zip(names,players(names,t)):
        on=np.where(v>.5)[0];a,b=on[0],on[-1];R=R.copy();ro=ro.copy();vis=v.copy();W=16
        if b<709:
            s=G(ro[a:b+1,[0,2]],6,axis=0,mode='nearest');vel=(s[-1]-s[-13])/.24;sp=np.hypot(*vel);d=vel/max(sp,.1);tg=np.array([4.,-14.])-s[-1];tg/=np.linalg.norm(tg)+1e-6;m=710-b;P=[];p=s[-1].copy();pp=[(0.,*s[-min(25,len(s))]),((min(25,len(s))-1)/50,*s[-1])];T0=pp[-1][0];q=p.copy()
            for i in range(1,m+30):
                tt=i/50;d=d*.992+tg*.008;d/=np.linalg.norm(d);w=max(2.6,sp*np.exp(-tt/3.2)) if sp>2 else sp;q=q+d*w/50
                if i%10==0:pp.append((T0+tt,*q))
            pl=Player([(x,y,-z) for x,y,z in pp],fps=50,t1=T0+m/50,h=HT[n],name=n);k0=int(round(T0*50));i=np.arange(b-W,711);j=np.clip(k0+i-b,0,pl.n-1);w=np.clip((i-(b-W))/W,0,1)[:,None];w=w*w*(3-2*w)
            j0=np.minimum(i,b);dr=ro[b]-pl.root[k0];tr=pl.root[j]+dr*np.array([1,0,1]);ro[i]=np.where((i<=b)[:,None],ro[j0],0)*(1-w)+tr*w;R[i]=nl(R[j0],pl.R[j],w[:,None] if R.ndim==3 and w.ndim==1 else w);vis[b:]=1
        if a>0:
            i=np.arange(a);R[i]=R[a];ro[i]=ro[a]
            if n=='BGK':   # keeper on his toes before the picture reaches him
                sw=np.sin(i/50*2*np.pi*.9);ro[i,0]+=.05*sw*np.clip((a-i)/20,0,1);ro[i,1]+=.012*np.abs(sw);vis[i]=1
        out[n+'_R']=R.astype('f4');out[n+'_p']=ro.astype('f4');out[n+'_v']=vis.astype('f4')
    np.savez(F,**out);print('ext',len(names))
def get(names,t):
    if not os.path.exists(F):build()
    Z=np.load(F);u=np.clip(2*np.asarray(t,float),0,709.999);i=u.astype(int);a=u-i;P=[]
    for n in names:R,p,v=Z[n+'_R'],Z[n+'_p'],Z[n+'_v'];P.append((nl(R[i],R[i+1],a[:,None]),p[i]*(1-a[:,None])+p[i+1]*a[:,None],np.zeros(len(u)),(np.minimum(v[i],v[i+1])>.5)*1.))
    return P
if __name__=='__main__':build()
