"""ball on the 50 Hz grid: A (by eye 0-34, tracker 36-300) + C, L1 on acceleration (touches are sparse kicks), then the fitted shot"""
from common import *
A=pickle.load(open('camA.pkl','rb'));C=pickle.load(open('camC.pkl','rb'));a=pickle.load(open('ballA.pkl','rb'));c=pickle.load(open('ballC.pkl','rb'));a=np.array(a,float);c=np.array(c,float)
E0={0:(1067,315),6:(1109,329),12:(1147,345),18:(1186,341),24:(1214,350),28:(1225,345),36:(1218,352)}
M=[]   # t, X, Z, weight (1/m)
for k,p in E0.items():P=A.ground([k],np.array([p],float),.11)[0];M.append((k,P[0],P[2],1/.10))
for r in a:
    if 37<=r[0]<=301:P=A.ground([int(r[0])],r[None,1:3],.11)[0];M.append((r[0],P[0],P[2],1/.06))
for r in c:
    if r[0]<=190:P=C.ground([int(r[0])],r[None,1:3],.11)[0];M.append((r[0]+110.,P[0],P[2],1/.06))
M=[m for m in M if m[0]<=297.6];M+=[(302.0+q*0,3.57,-12.54,1/.02) for q in(0,)];M=np.array(M);g=np.arange(0,605);n=len(g);X=np.zeros((n,2));SM=float(os.environ.get('SM',40));import scipy.sparse as sp;from scipy.sparse.linalg import spsolve
wm=np.ones(len(M));wa=np.ones(n-2)
i=M[:,0]*2;i0=np.clip(np.floor(i).astype(int),0,n-2);f=i-i0;ok=i<=n-1;Q=sp.csr_matrix((np.r_[(1-f)[ok],f[ok]],(np.r_[np.where(ok)[0],np.where(ok)[0]],np.r_[i0[ok],i0[ok]+1])),shape=(len(M),n));D=sp.diags([1,-2,1],[0,1,2],shape=(n-2,n))
for it in range(40):
    W=sp.diags((M[:,3]*wm)**2);H=Q.T@W@Q+D.T@sp.diags(wa**2)@D+1e-9*sp.eye(n);X=np.stack([spsolve(H.tocsc(),Q.T@W@M[:,k]) for k in(1,2)],1)
    e=np.hypot(*(Q@X-M[:,1:3]).T)*M[:,3];wm=1/np.sqrt(1+(e/2)**2);ac=np.hypot(*(D@X).T);wa=np.sqrt(SM/(ac+.0015))   # L1 on acceleration
r=np.hypot(*(Q@X-M[:,1:3]).T);v=np.hypot(*np.gradient(X,axis=0).T)*50
print('residual median %.3f p90 %.3f'%(np.median(r),np.percentile(r,90)));k=np.where(ac>.02)[0]+1
# list touches
t=[];[t.append(q) for q in k if not t or q-t[-1]>3];print('touches',[(float(q/2),float(round(v[min(q+4,n-1)],1))) for q in t])
S=np.array(pickle.load(open('shot.pkl','rb')),float);np.save('ballgrid.npy',X)
import shotfn
G_=np.arange(0,711);T_=G_/2.;B=np.zeros((711,3));B[:,1]=.11;m=T_<=302;B[m,0]=np.interp(T_[m],g/2,X[:,0]);B[m,2]=np.interp(T_[m],g/2,X[:,1])
m=(T_>302)&(T_<=316);B[m]=shotfn.pos(S,T_[m]);R=np.load('ballnet.npy');tb=348.6
# blend the two fits over 316-318, rebound until it lands, one hop to the defender's boot at 354
m=(T_>317)&(T_<=tb);B[m]=np.stack([np.interp(T_[m],R[:,0],R[:,k]) for k in(1,2,3)],1);m=(T_>316)&(T_<=317);B[m]=shotfn.pos(S,np.array([316.]))[0]*(1-(T_[m]-316)[:,None])+R[0,1:]*(T_[m]-316)[:,None]
L=np.array([np.interp(tb,R[:,0],R[:,k]) for k in(1,2,3)]);P=A.ground([354],np.array([[1261.8,583.4]]),.16)[0];print('land',L.round(2),'boot',P.round(2))
m=T_>tb;u=(T_[m]-tb)/(354-tb);B[m]=L+(P-L)*u[:,None];tt=(T_[m]-tb)/25;D_=(354-tb)/25;B[m,1]=.11+np.maximum(0,.05*u+4.9*tt*(D_-tt))
B[:,1]=np.maximum(B[:,1],.11)
np.save('ball3d.npy',np.c_[T_,B]);pickle.dump(np.c_[T_,B],open('ballfull.pkl','wb'))
# check against the picture
for k,uv in {60:None,200:None,304:None,310:None}.items():print(k,B[2*k].round(2),A.proj([k],B[2*k][None])[0].round(0))
nz_=np.zeros((711,4));nz_[:,3]=.75;f=np.interp(T_,[0,321.2,322,323,324.2,326,328,331,334,338,355],[0,0,.40,.56,.50,.22,-.16,.10,-.06,.03,0]);nz_[:,0]=np.interp(T_,[321,324],[-1.6,-1.9]);nz_[:,1]=np.interp(T_,[321,326],[.55,1.0]);nz_[:,2]=f;np.save('net4.npy',nz_)
