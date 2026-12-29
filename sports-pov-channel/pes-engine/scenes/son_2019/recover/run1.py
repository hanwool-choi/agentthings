"""fit one player: python3 run1.py NAME [height]  -> fit_NAME.npz"""
from obs import *
import time
from scipy.ndimage import gaussian_filter1d as G
HT=dict(SON=1.83,S20=1.88,S27=1.72,S17=1.87,S10=1.88,S15=1.88,S4=1.87,S5=1.89,S6=1.87,S24=1.76,S22=1.95,B2=1.78,B11=1.83,B5=1.85,B12=1.75,B13=1.83,B23=1.82,B6=1.82,B4=1.85,B19=1.80,B9=1.91,BGK=1.91,REF=1.80)
def init(n,l,g0,g1,h):
    X=R[n]['X'];nd=np.arange(g0,g1+1);ts=nd/2;Y,_=ident.track(X,np.clip(ts,X[0,0],X[-1,0]),sg=5.);v=np.gradient(Y,axis=0)*50;v=G(v,8,axis=0);sp=np.hypot(*v.T);o=yaws(l)
    # direction field: velocity (trusted when fast) + body lines
    U=np.stack([v[:,0],v[:,1]],1)/(sp[:,None]+1e-6)*(np.clip((sp-1.2)/2.,0,1)**2*12)[:,None];K_=np.exp(-((nd[:,None]-o[None,:,0])/8.)**2/2)*o[:,2]*np.clip(o[:,3]/.25,0,1);U+=np.stack([K_@np.sin(o[:,1]),K_@np.cos(o[:,1])],1)*.8;U=G(U,5,axis=0);return Y,np.unwrap(np.arctan2(U[:,0],U[:,1])),sp
def solve(n,l=None,verbose=True,views='ACD',h=None,it=(14,10),c_=cams,acc=1.,X0=None,off=None):
    h=h or HT[n];l=l or obs(n);l=[o for o in l if o[0] in views];gs=[o[2] for o in l];g0,g1=min(gs),max(gs);t=time.time()
    if X0 is None:Y,yaw,sp=init(n,l,g0,g1,h);X0=fit.init_pose(Y,yaw,h)
    f=fit.Fit(c_,l,g0,g1,h,X0)
    for k in range(it[0]):
        sig=.12*(.03/.12)**min(1,k/7);st=f.step(sig=sig,rob=3.,acc=acc,allow_swap=k>1,depth=.15)
    ct=f.find_contacts()
    for k in range(it[1]):
        st=f.step(sig=.03,rob=2.5,acc=acc,depth=.15)
        if k%3==2:ct=f.find_contacts()
    if verbose:print(n,'nodes',g0,g1,{(''.join(map(str,k)) if isinstance(k,tuple) else k):round(v,3) for k,v in st.items()},'contacts',ct,'%.0fs'%(time.time()-t))
    return f,g0,g1,h
if __name__=='__main__':
    for n in sys.argv[1:]:f,g0,g1,h=solve(n);np.savez(f'fit_{n}.npz',X=f.X,g0=g0,h=h)
