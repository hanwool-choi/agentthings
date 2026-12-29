"""Arms again, on top of the solved bodies. All broadcast cameras stand on one side, so how far an elbow is away from the trunk is hardly seen; anatomy decides it:
fixed bone lengths, elbow outside the trunk, the elbow bends one way only, hands stay out of the body, a hidden arm swings against the opposite leg. Pictures keep their full weight.
arms.solve(NAME) -> points (711,19,3) with new elbows and wrists"""
import sys;from obs import *
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve
from scipy.ndimage import gaussian_filter1d as G1
u=lambda v:v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9);sg_=lambda a,s:G1(a,s,axis=0,mode='nearest')
def frame(X):
    hm,sm=(X[:,9]+X[:,10])/2,(X[:,3]+X[:,4])/2;up=u(sg_(sm-hm,1.5));lt=sg_(u(X[:,3]-X[:,4])+.35*u(X[:,9]-X[:,10]),1.5);lt=u(lt-up*(lt*up).sum(1)[:,None]);fw=np.cross(lt,up);return lt,up,u(fw)
ASG,BSG,ESG=.17,.20,(.032,.040)   # elbow seen on the near arm, half hidden by the trunk on the far one
def solve(n,X=None,it=40,verbose=True,views='ACD'):
    Z=np.load(f'fit_{n}.npz');X=(Z['X'] if X is None else X).copy();h=float(Z['h'])/1.8;N=len(X);lt,up,fw=frame(X);g0=int(Z['g0']);l=[o for o in obs(n) if o[0] in views and 0<=o[2]-g0<N];hm=(X[:,9]+X[:,10])/2;stats={}
    speed=np.linalg.norm(np.gradient(sg_(hm,6),.02,axis=0),axis=1);run=np.clip((speed-1.5)/3.,0,1)
    for sd,(s,e,w,ko,ho) in enumerate(((3,5,7,12,10),(4,6,8,11,9))):
        out=lt if sd==0 else -lt;S=X[:,s];L1,L2=.290*h,.255*h
        th=u(X[:,ko]-X[:,ho]);sw=(th*fw).sum(1)   # opposite thigh, forward part
        q=np.array([o[3][[e,w]] for o in l]);nd=np.array([o[2]-g0 for o in l],int);fr=np.array([o[1] for o in l]);vw=np.array([o[0] for o in l])
        dn=nd[vw=='D'].astype(int);near=np.zeros(N,bool)
        for k_ in(-1,0,1):near[np.clip(dn+k_,0,N-1)]=True
        vk=np.where((vw!='D')&near[nd],.25,1.)   # the close shot outvotes the wide ones
        # both trackers saw the same picture: where they disagree neither is believed much, the surer one more
        ag=np.ones((len(l),2));by={}
        for i,o in enumerate(l):by.setdefault((o[0],o[1]),[]).append(i)
        for (v,_),ii in by.items():
            if len(ii)==2:
                i,j=ii;d=np.linalg.norm(q[i,:,:2]-q[j,:,:2],axis=1)/(60. if v=='D' else 14.);dis=np.clip((d-.35)/.6,0,1);z=q[i,:,3]-q[j,:,3];ag[i]=1-dis*np.where(z>.15,.5,.93);ag[j]=1-dis*np.where(z<-.15,.5,.93)
        seen=np.zeros((N,2))
        for j in range(2):np.maximum.at(seen[:,j],nd,np.where(vw=='D',1.,.5)*np.clip((q[:,j,3]-.25)/.4,0,1)*ag[:,j])
        seen=np.maximum(sg_(seen,1.5),0)
        ot=4 if sd==0 else 3;es=np.full(len(l),ESG[0])
        for v in set(vw):
            m=np.where(vw==v)[0];c=cams[v];Rm=K.Rm(c.pan[fr[m]],c.tilt[fr[m]],c.roll);es[m]=np.where(np.einsum('mj,mj->m',Rm[:,2],X[nd[m],s]-X[nd[m],ot])>.06,ESG[1],ESG[0])
        P=np.stack([X[:,e],X[:,w]],1)
        def prior(P):
            E,W=P[:,0],P[:,1];a=(E-S)/L1;b=(W-E)/L2;ao,au,af=[(a*k).sum(1) for k in(out,up,fw)];bo,bu,bf=[(b*k).sum(1) for k in(out,up,fw)]
            hid=1-seen;hE,hW=hid[:,0],hid[:,1];back=np.clip(-af-.45,0,1);r=[(np.linalg.norm(E-S,axis=1)-L1)/.006,(np.linalg.norm(W-E,axis=1)-L2)/.006]
            r.append((ao-(.20+.50*back))/ASG);r.append(np.minimum(ao-.06,0)/.06);r.append(np.minimum(.80-ao,0)/.08);r.append((bo-(-.16+.18*np.clip(-af,0,1)))/BSG);r.append(np.minimum(.75-np.abs(bo),0)/.10)
            # the elbow bends forward only; about a right angle when nothing is seen
            p=np.stack([0*af,af,-au],1);p/=np.linalg.norm(p,axis=1)[:,None]+1e-6;flex=bu*p[:,1]+bf*p[:,2];r.append(np.minimum(flex-.02,0)/.07);al=(a*b).sum(1);r.append((al-.15)/.45*run*hW);r.append(np.minimum(al+.60,0)/.08)
            r.append((af-(-.12+.95*sw))/.40*(.08+.92*hE)*run);r.append((au+.72)/.45*hE)
            # hand and forearm stay outside the trunk
            for Q,rad in((W,1.),((W+E)/2,.95)):
                v=Q-hm;x=(v*out).sum(1);y=(v*up).sum(1);z=(v*fw).sum(1);d=np.sqrt((x/(.200*h))**2+((z-.01)/(.165*h))**2)+1e-6;on=((y>-.12*h)&(y<.56*h));r.append(np.minimum(d-rad*1.08,0)/.10*on)
            r.append(np.minimum((W-hm)@np.zeros(3)+((W-hm)*out).sum(1)+.10*h,0)/.03)   # a hand crosses the centre line only a little
            return np.stack(r,1)
        def rep(P,use):
            R_=np.zeros((len(l),4));c_=np.zeros((len(l),2))
            for v in set(vw):
                m=np.where(vw==v)[0];c=cams[v];Q=P[nd[m]];uv=c.proj(np.repeat(fr[m],2),Q.reshape(-1,3)).reshape(-1,2,2);Rm=K.Rm(c.pan[fr[m]],c.tilt[fr[m]],c.roll);dep=np.einsum('mj,mpj->mp',Rm[:,2],Q-c.C);mpp=dep/np.exp(c.lf[fr[m]])[:,None];R_[m]=((uv-q[m,:,:2])*mpp[...,None]).reshape(-1,4);c_[m]=mpp
            return R_,c_
        g=np.arange(N)
        for k in range(it):
            r0=prior(P);J=np.zeros((N,r0.shape[1],6));ep=1e-4
            for d in range(6):Q=P.reshape(N,6).copy();Q[:,d]+=ep;J[:,:,d]=(prior(Q.reshape(N,2,3))-r0)/ep
            e0,mpp=rep(P,None);Jr=np.zeros((len(l),4,6))
            for d in range(6):Q=P.reshape(N,6).copy();Q[:,d]+=ep;Jr[:,:,d]=(rep(Q.reshape(N,2,3),None)[0]-e0)/ep
            sig=np.hypot(np.stack([es,0*es+.034],1),mpp*1.3)*(1+3*(1-min(1,k/12)));d2=(e0.reshape(-1,2,2)**2).sum(-1);sc=np.clip((q[...,3]-.20)/.45,.01,1);wt=vk[:,None]*np.sqrt(sc)*ag/sig*np.where((vw=='D')[:,None],(1+d2/(sig*3.)**2)**-.25,1/(1+d2/(sig*2.8)**2));wt=np.repeat(wt,2,1)
            H=[];b=np.zeros(N*6);Jw=Jr*wt[...,None];A=np.einsum('nij,nik->njk',J,J);np.add.at(A,nd,np.einsum('nij,nik->njk',Jw,Jw));bb=np.einsum('nij,ni->nj',J,r0);np.add.at(bb,nd,np.einsum('nij,ni->nj',Jw,e0*wt));A+=np.eye(6)*4.
            ii=(g[:,None,None]*6+np.arange(6)[None,:,None])+0*A.astype(int);jj=(g[:,None,None]*6+np.arange(6)[None,None])+0*A.astype(int);M=sp.csr_matrix((A.ravel(),(ii.ravel(),jj.ravel())),shape=(N*6,N*6));b=bb.ravel()
            # smooth relative to the shoulder: accelerations of a running arm
            F=(P-S[:,None]).reshape(N,6);D2=sp.diags([1,-2,1],[0,1,2],shape=(N-2,N),dtype=float);wa=1/(np.array([70,70,70,120,120,120.])*.02**2);acc=D2@F
            wr=wa*np.ones_like(acc)/(1+(acc*wa)**2/9)**.5
            for d in range(6):
                Wd=sp.diags(wr[:,d]**2);T=(D2.T@Wd@D2).tocoo();M=M+sp.csr_matrix((T.data,(T.row*6+d,T.col*6+d)),shape=M.shape);b[d::6]+=D2.T@(wr[:,d]**2*acc[:,d])
            dx=spsolve(M.tocsc(),-b);dx*=min(1,.12/np.abs(dx).max());P=P+dx.reshape(N,2,3)
        a_=u(sg_(u(P[:,0]-S),.9));b_=u(sg_(u(P[:,1]-P[:,0]),.9));P[:,0]=S+a_*L1;P[:,1]=P[:,0]+b_*L2   # what is left of single-frame twitches
        X[:,e],X[:,w]=P[:,0],P[:,1];ed=np.sqrt(d2)[vw=='D'];ok=q[vw=='D'][...,3]>.45;stats['LR'[sd]]=[round(float(np.median(ed[:,j][ok[:,j]]))*100,1) for j in(0,1)]+[round(float(np.quantile(ed[:,j][ok[:,j]],.9))*100,1) for j in(0,1)] if ok.any() else None
    if verbose:print(n,'cm in shot D: elbow, wrist median; 90%',stats,flush=True)
    return X
if __name__=='__main__':
    for n in sys.argv[1:]:
        X=solve(n);Z=np.load(f'fit_{n}.npz');g=np.array([o[2]-int(Z['g0']) for o in obs(n) if o[0]=='D' and (o[3][5:9,3]>.45).sum()>2]);i=np.arange(len(X));w=np.clip(np.minimum(i-g.min(),g.max()-i)/14.,0,1);w=(w*w*(3-2*w))[:,None,None]
        X=Z['X']*(1-w)+X*w;print(n,'close shot: main-shot time',g.min()/2,'to',g.max()/2)   # outside the close shot the plain fit follows the wide pictures better
        np.savez(f'arm_{n}.npz',X=X,g0=Z['g0'],h=Z['h'])
