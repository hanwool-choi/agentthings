"""Builds assets/motion.npz: every clip as 19 world rotations per frame (heading removed) on the engine skeleton.
Sources: CMU mocap (free, credit required) and the football clips of google-research/football's engine folder (Unlicense / public domain).
Axes: y up, z forward, x = player's left. Quaternions x,y,z,w."""
import sys,os,glob,json,math,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,H)
from quat import *
SC=os.environ.get('MOCAP','/tmp/claude-0/s/708839520543/scratchpad/pes/mocap')+'/';GF='/home/user/google-research/football/third_party/gfootball_engine/data/media/animations/'
B=json.load(open(H+'/../assets/body.json'));NB=B['bones'];PA=B['parent'];J=np.array(B['joint'],float);IX={n:i for i,n in enumerate(NB)}
F45={'L':axq([0,0,1],-45),'R':axq([0,0,1],45)}
# ---------- football clips (keyframes, 1/100 s)
def gf(path,fps=60):
    tr={};meta={};L=open(path).read().split('\n')
    for l in L:
        p=l.split(',')
        if p[0] in('player','body','middle','neck') or p[0][:5] in('left_','right'):
            v=list(map(float,p[1:]));k=3 if p[0]=='player' else 4;a=np.array(v).reshape(-1,k+1);tr[p[0]]=a
        elif p[0]=='extension' and p[1]=='football':a=np.array(list(map(float,p[2:]))).reshape(-1,4);meta['ball']=a
    n=int(max(a[-1,0] for a in tr.values()));T=np.arange(0,n+1e-6,100/fps)
    q={}
    for k,a in tr.items():
        if k=='player':root=np.stack([np.interp(T,a[:,0],a[:,i]) for i in(1,2,3)],1)
        else:
            Q=np.stack([a[:,1],a[:,3],-a[:,2],a[:,4]],1);q[k]=slerpt(a[:,0],Q,T)
    return conv(q,np.stack([root[:,0],root[:,2],-root[:,1]],1),len(T)),{k:v.tolist() for k,v in meta.items()}
def conv(q,root,n):
    I=np.tile([0,0,0,1.],(n,1));g=lambda k:q.get(k,I);R=np.zeros((n,19,4));b=g('body');m=g('middle')
    R[:,0]=b;R[:,1]=mul(b,nl(I,m,.45));ch=mul(b,m);R[:,2]=ch;R[:,3]=mul(ch,nl(I,g('neck'),.5));R[:,4]=mul(ch,g('neck'))
    for s,o,l in(('left','L',13),('right','R',16)):
        u=mul(ch,g(s+'_shoulder'));f=mul(u,g(s+'_elbow'));c=IX['clav'+o];lift=nl(I,g(s+'_shoulder'),.14);R[:,c]=mul(ch,lift);R[:,c+1]=mul(u,F45[o]);R[:,c+2]=mul(f,F45[o]);R[:,c+3]=R[:,c+2]
        t=mul(b,g(s+'_thigh'));k=mul(t,g(s+'_knee'));R[:,l]=t;R[:,l+1]=k;R[:,l+2]=mul(k,g(s+'_ankle'))
    return R,root*np.array([1,1,1])
# ---------- rotations from joint positions (mocap, pose estimates, hand-set directions)
BD={n:None for n in NB}
def _bd(a,b):v=J[IX[b]]-J[IX[a]];return v/np.linalg.norm(v)
for s in 'LR':
    BD['uarm'+s]=_bd('uarm'+s,'farm'+s);BD['farm'+s]=_bd('farm'+s,'hand'+s);BD['hand'+s]=BD['farm'+s];BD['clav'+s]=_bd('clav'+s,'uarm'+s);BD['thigh'+s]=_bd('thigh'+s,'shin'+s);BD['shin'+s]=_bd('shin'+s,'foot'+s)
Z=np.array([0,0,1.]);Y=np.array([0,1.,0]);X=np.array([1.,0,0])
def tw(h,a,s=2.):
    """smooth the twist direction h around the moving axis a (no jumps from frame to frame)"""
    from scipy.ndimage import gaussian_filter1d as G
    if len(h)<4:return h
    h=G(h,s,axis=0,mode='nearest');h=h-a*(a*h).sum(1)[:,None];return nz(h)
def from_dirs(d):
    """d: dict of (n,3) arrays: hipx (right hip->left hip), spine, shx (right->left shoulder), neck, headf, headu, uarmL.. farm.. hand.., thigh.. shin.. foot.. ; returns (n,19,4)"""
    n=len(d['spine']);R=np.zeros((n,19,4));u=nz(d['spine'])
    pe=frame(nz(np.cross(d['hipx'],d.get('pelu',Y+0*u))),d.get('pelu',u*.5+.5*Y));R[:,0]=pe
    ch=frame(nz(np.cross(d['shx'],u)),u);R[:,2]=ch;R[:,1]=nl(pe,ch,.5)
    hd=frame(d['headf'],d['headu']);R[:,4]=hd;R[:,3]=nl(ch,hd,.5)
    fr=rot(ch,Z);fp=rot(pe,Z)
    for s in 'LR':
        a,f=nz(d['uarm'+s]),nz(d['farm'+s]);hinge=f-a*(a*f).sum(1)[:,None];w=np.clip(np.linalg.norm(hinge,axis=1)/.35,0,1)[:,None];fb=fr-a*(a*fr).sum(1)[:,None];h=nz(hinge*w+nz(fb)*(1-w)*.6);h=tw(h,a)
        R[:,IX['uarm'+s]]=aim(BD['uarm'+s],Z,a,h);h2=nz(h*(a*f).sum(1)[:,None]-a*(h*f).sum(1)[:,None]);R[:,IX['farm'+s]]=aim(BD['farm'+s],Z,f,h2)
        ha=nz(d.get('hand'+s,f));R[:,IX['hand'+s]]=aim(BD['hand'+s],Z,ha,h2);R[:,IX['clav'+s]]=nl(ch,mul(ch,I1(n)),1)
        t,k=nz(d['thigh'+s]),nz(d['shin'+s]);kn=t-k;kn=kn-t*(kn*t).sum(1)[:,None];w=np.clip(np.linalg.norm(kn,axis=1)/.4,0,1)[:,None];ff=nz(d['foot'+s]);q0=nz(.6*fp+.4*ff);q0=nz(q0-t*(q0*t).sum(1)[:,None]);h=nz(kn*w*1.2+q0*(1-w*.8));h=tw(h,t)
        R[:,IX['thigh'+s]]=aim(BD['thigh'+s],Z,t,h);hs=h*(t*k).sum(1)[:,None]-t*(h*k).sum(1)[:,None];R[:,IX['shin'+s]]=aim(BD['shin'+s],Z,k,nz(hs+1e-6))
        kf=nz(-k);R[:,IX['foot'+s]]=aim(Z,Y,ff,tw(nz(kf+.6*Y),ff))
    return R
def I1(n):return np.tile([0,0,0,1.],(n,1))
def cmu(name,fps=60):
    sys.path.insert(0,SC);import glb
    nm,par,P,Rw,t=glb.world(SC+'glb/'+name+'.glb',fps);ix={}
    for i,a in enumerate(nm):ix.setdefault(a.lower(),i)
    g=lambda k:P[:,ix[k]];d={}
    d['hipx']=g('lfemur')-g('rfemur');d['spine']=g('lowerneck')-g('lowerback');d['pelu']=nz(g('upperback')-(g('lfemur')+g('rfemur'))/2);d['shx']=g('lhumerus')-g('rhumerus')
    hu=nz(g('head')-g('lowerneck'));d['headu']=hu;hf=np.cross(d['shx'],hu);d['headf']=hf
    for s,o in(('l','L'),('r','R')):
        d['uarm'+o]=g(s+'radius')-g(s+'humerus');d['farm'+o]=g(s+'wrist')-g(s+'radius');d['thigh'+o]=g(s+'tibia')-g(s+'femur');d['shin'+o]=g(s+'foot')-g(s+'tibia');ft=nz(g(s+'toes')-g(s+'foot'));d['foot'+o]=ft
    # the ball-of-foot joint sits lower than the ankle: remove the constant downward pitch seen when the foot is flat
    R=from_dirs(d);c=(g('lfemur')+g('rfemur'))/2
    for o,s in(('L','l'),('R','r')):
        y=nz(d['foot'+o])[:,1];an=g(s+'foot')[:,1];flat=np.median(y[an<=np.percentile(an,25)]);ang=math.degrees(math.asin(flat));i=IX['foot'+o];side=rot(R[:,i],X);R[:,i]=mul(axqs(side,np.full(len(side),math.radians(ang))),R[:,i])
    leg=np.median(np.linalg.norm(d['thighL'],axis=1)+np.linalg.norm(d['shinL'],axis=1));k=.8405/leg;c=c*k;fl=np.percentile(np.minimum(g('lfoot')[:,1],g('rfoot')[:,1])*k,8)-.095;c[:,1]-=fl
    return R,c
def heading(R):f=rot(R[:,0],Z)+rot(R[:,2],Z);return np.unwrap(np.arctan2(f[:,0],f[:,2]))
def smooth(a,k):return np.stack([np.convolve(np.pad(c,(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid') for c in a.T],1) if a.ndim>1 else np.convolve(np.pad(a,(k,k),'edge'),np.ones(2*k+1)/(2*k+1),'valid')
def unhead(R,c,h):q=axqs(np.tile(Y,(len(h),1)),-h);return mul(q[:,None],R)
def feet(R,c):
    """ankle positions relative to the pelvis"""
    o={}
    for s in 'LR':
        a,b=IX['thigh'+s],IX['shin'+s];o[s]=c+rot(R[:,0],J[a]-J[0])+rot(R[:,a],J[b]-J[a])+rot(R[:,b],J[b+1]-J[b])
    return o
def cycle(name,lo=.45,hi=1.4,fps=60,N=48):
    """best seamless gait cycle -> phase-sampled rotations, pelvis offset, stride length, speed"""
    R,c=cmu(name,fps);h=smooth(heading(R),12);U=unhead(R,c,h);n=len(U);vel=np.gradient(smooth(c[:,[0,2]],6),axis=0)*fps;sp=np.linalg.norm(vel,axis=1);w=np.ones(19);w[[13,14,16,17]]=3;best=None
    turn=np.abs(np.gradient(h))*fps
    for T in range(int(lo*fps),int(hi*fps)):
        for a in range(4,n-T-6,2):
            if turn[a:a+T].mean()>.7:continue
            e=sum((1-np.abs((U[a+k]*U[a+T+k]).sum(1)))@w for k in(-3,0,3));m=sp[a:a+T].mean()
            if m<.7:continue
            e+=.02*abs(sp[a]-sp[a+T]);
            if best is None or e<best[0]:best=(e,a,T,m)
    if best is None:return None
    e,a,T,m=best;fr=np.arange(T);w=(fr/T)[:,None,None];Q=nl(U[a:a+T],U[a:a+T],0)
    # spread the seam error over the cycle
    pre=U[a+T-T:a+T-T+T];tail=U[a+T:a+T+1];D=mul(U[a:a+1],inv(U[a+T:a+T+1]));cor=nl(np.tile([0,0,0,1.],(T,19,1)),np.repeat(D,T,0),w);Q=mul(cor,Q)
    lat=c[a:a+T]-0;fwd=np.stack([np.sin(h),0*h,np.cos(h)],1)[a:a+T];side=np.stack([np.cos(h),0*h,-np.sin(h)],1)[a:a+T];cc=np.stack([c[a:a+T,1]],1)[:,0];cc=cc-(np.arange(T)/T)*(c[a+T,1]-c[a,1])
    dist=np.linalg.norm(np.diff(smooth(c[a:a+T+1][:,[0,2]],3),axis=0),axis=1).sum()
    f=feet(Q,np.stack([0*cc,cc,0*cc],1));zl=f['L'][:,2]-f['R'][:,2];s0=int(np.argmax(zl));ph=np.arange(N)/N*T;idx=(ph+s0)%T;Q2=np.concatenate([Q,Q[:1]]);i=idx.astype(int);u=(idx-i)[:,None,None];Qn=nl(Q2[i],Q2[i+1],u);y=np.interp(idx,np.arange(T+1),np.r_[cc,cc[0]])
    g=feet(Qn,np.stack([0*y,y,0*y],1));y=y-(np.minimum(g['L'][:,1],g['R'][:,1]).min()-.085)
    return dict(R=Qn,y=y,stride=dist,speed=m,T=T/fps,err=float(e),amp=float(zl.max()-zl.min()))
if __name__=='__main__':
    if sys.argv[1:]==['scan']:
        for f in sorted(glob.glob(SC+'glb/*.glb')):
            n=os.path.basename(f)[:-4]
            if n.split('_')[0] in('09','16','35','127','141','143','02','07','08','69','36','38'):
                try:r=cycle(n);print(n,None if r is None else {k:round(v,3) for k,v in r.items() if k not in('R','y')},flush=True)
                except Exception as e:print(n,'ERR',repr(e)[:90],flush=True)
