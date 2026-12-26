"""merge re-solved celebration (d/<who>_n.*) into the main data: old before a, new a..b, cross-fade b..c, old after"""
import numpy as np,glob,sys,os,act
for w,a,b,c in(('hero',176,264,276),('pal',168,264,276)):
    f0=act.RANGE[w][0]
    for n in sorted(glob.glob(f'd/{w}_n.*.npy')):
        o=n.replace(f'{w}_n.',f'{w}.');A=np.load(o);B=np.load(n);assert A.shape==B.shape,(n,A.shape,B.shape);k=np.clip((c-(np.arange(len(A))+f0))/(c-b),0,1);k=k*k*(3-2*k)*((np.arange(len(A))+f0)>=a);i=c-f0
        print(os.path.basename(o),'old/new gap at',c,'%.4f'%abs(A[i]-B[i]).max(),flush=True);R=A*(1-k.reshape(-1,*[1]*(A.ndim-1)))+B*k.reshape(-1,*[1]*(A.ndim-1));np.save(o+'.tmp.npy',R.astype(A.dtype));os.replace(o+'.tmp.npy',o)
