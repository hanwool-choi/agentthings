"""Animation layer: paths + gait cycles + football clips -> per-frame bone rotations. Time in seconds, world as in the choreography files:
goal line y=0, goal centre x=0, attack towards -y, metres. Engine axes: X=x, Y=up, Z=-y."""
import os,json,math,numpy as np
from scipy.interpolate import PchipInterpolator as PC
from scipy.ndimage import gaussian_filter1d as G1
import motion_lib as ML
from motion_lib import IX,J,PA,NB,gf,cmu,from_dirs,heading,unhead,smooth,cycle,feet,GF
from quat import *
H=os.path.dirname(os.path.abspath(__file__));A_=H+'/../assets/';FPS=60
def sm(a,b,x):u=np.clip((np.asarray(x,float)-a)/(b-a+1e-9),0,1);return u*u*(3-2*u)
def mirror(R):
    M=R*np.array([1,-1,-1,1.]);o=list(range(19))
    for a,b in(('clav','clav'),('uarm','uarm'),('farm','farm'),('hand','hand'),('thigh','thigh'),('shin','shin'),('foot','foot')):o[IX[a+'L']],o[IX[a+'R']]=IX[a+'R'],IX[a+'L']
    return M[...,o,:]
# ---------- library (cached)
def build_lib():
    L={}
    for k,n in dict(walk='16_15-walk_skeleton',jog='16_35-run-jog_skeleton',run='16_46-run-jog_skeleton').items():
        c=cycle(n);L[k]=c
    b=cycle('143_39-walk-backwards_skeleton');L['back']=b
    r=L['run'];m=nz(r['R'].sum(0,keepdims=True)*1.);# mean pose (rotations stay in one hemisphere)
    Q=r['R']*np.sign((r['R']*m).sum(-1,keepdims=True));m=nz(Q.mean(0,keepdims=True));amp=np.full(19,1.12);amp[[13,16]]=1.30;amp[[14,17]]=1.22;amp[[6,10,7,11]]=1.30
    S=nl(np.repeat(m,len(Q),0),Q,amp[None,:]*np.ones((len(Q),1)));lean=axq([1,0,0],7);S[:,1:12]=mul(lean,S[:,1:12]);L['sprint']=dict(R=S,y=r['y']-.012,stride=3.95,speed=7.8,T=.5)
    for k,s in(('walk',1.45),('jog',3.0),('run',5.0),('sprint',7.8)):L[k]['sp']=s
    L['walk']['stride']=1.50;L['jog']['stride']=2.35;L['run']['stride']=3.05
    return L
_C=None
def lib():
    global _C
    if _C is None:_C=build_lib()
    return _C
_clip={}
def clip(name):
    """football clip or mocap clip -> dict(R (n,19,4), root (n,3), ball list, heading per frame) at 60 fps"""
    if name in _clip:return _clip[name]
    if name.endswith('_skeleton'):R,c=cmu(name,60);ball=None
    else:
        R,c,=gf(GF+name+'.anim',60)[0];ball=gf(GF+name+'.anim',60)[1].get('ball');c=c.copy();c[:,1]=J[0][1]+c[:,1]
    _clip[name]=dict(R=R,root=c,ball=ball,h=heading(R));return _clip[name]
def samp(a,t):
    n=len(a)-1;x=np.clip(np.asarray(t,float)*60,0,n);i=np.minimum(x.astype(int),max(n-1,0));u=x-i;b=a[np.minimum(i+1,n)]
    if a.ndim==3:return nl(a[i],b,u)
    return a[i]*(1-u[...,None])+b*u[...,None]
def yq(h):h=np.asarray(h,float)/2;z=0*h;return np.stack([z,np.sin(h),z,np.cos(h)],-1)
LOW=[0,13,14,15,16,17,18];UP=[2,3,4,5,6,7,8,9,10,11,12]
class Player:
    """path [(t,x,y)], yaw [(t,deg)] facing (0 = towards -y goal, + = towards +x) or None, look = head target function/points, acts list of dicts:
       clip, at (scene time of the clip's key moment), key (clip time of it), rate, pre/post (clip seconds used), fin/fout (blend seconds), mir, root (use the clip's own travel), yaw (heading override), part 'all'|'up', w"""
    def __init__(s,path,yaw=None,acts=(),fps=FPS,t0=0,t1=None,ph0=0.,style=None,feetlock=True,poses=(),look=None,name='',h=1.80):
        s.t0,s.fps=t0,fps;s.sc=h/1.80;s.t1=t1 if t1 is not None else path[-1][0];n=int(round((s.t1-t0)*fps))+1;T=s.T=t0+np.arange(n)/fps;s.n=n;L=lib()
        P=np.array(path,float);
        if len(P)==1:P=np.vstack([P,P+[1,0,0]])
        X=PC(P[:,0],P[:,1:],axis=0)(np.clip(T,P[0,0],P[-1,0]));X=G1(X,fps*.05,axis=0,mode='nearest');pos=np.stack([X[:,0],0*T,-X[:,1]],1);vel=np.gradient(pos,1/fps,axis=0) if n>1 else 0*pos;vel=G1(vel,fps*.06,axis=0,mode='nearest');sp=np.linalg.norm(vel,axis=1)
        hv=np.arctan2(vel[:,0],vel[:,2]);
        # heading of travel, held when standing
        for i in range(n):
            if sp[i]<.35:hv[i]=hv[i-1] if i else np.nan
        k=np.where(~np.isnan(hv))[0];hv=np.interp(np.arange(n),k,np.unwrap(hv[k])) if len(k) else np.zeros(n)
        if yaw is not None:yk=np.array(yaw,float);f=np.radians(PC(yk[:,0],yk[:,1])(np.clip(T,yk[0,0],yk[-1,0])) if len(yk)>1 else np.full(n,yk[0,1]))
        else:f=G1(hv,fps*.08,mode='nearest')
        d=(hv-f+np.pi)%(2*np.pi)-np.pi;back=sm(1.75,2.1,np.abs(d));back=(G1(back,fps*.05,mode='nearest')>.5)*1.;mv=sm(.4,1.4,sp)
        dl=np.where(back>.5,(d+np.pi+np.pi)%(2*np.pi)-np.pi,d);dl=np.clip(dl,-1.35,1.35)*mv;dl=G1(dl,fps*.07,mode='nearest');hl=f+dl*.82;hu=f+dl*.14
        # gait mix
        names=['walk','jog','run','sprint'];ss=[L[k]['sp'] for k in names];st=[L[k]['stride'] for k in names];stride=np.interp(sp,[0,.6]+ss,[.7,1.0]+st);bk=G1(back,fps*.06,mode='nearest');stride=stride*(1-bk)+np.interp(sp,[0,1.5,4],[.6,1.05,1.9])*bk
        ph=ph0+np.r_[0,np.cumsum(sp[1:]/fps/stride[1:]/s.sc)];s.ph=ph;N=len(L['walk']['R']);x=(ph%1)*N;i=x.astype(int)%N;u=x-np.floor(x);j=(i+1)%N
        g=lambda k:nl(L[k]['R'][i],L[k]['R'][j],u);gy=lambda k:L[k]['y'][i]*(1-u)+L[k]['y'][j]*u
        Q=g('walk');Y=gy('walk')
        for a,b in zip(names,names[1:]):
            w=np.clip((sp-L[a]['sp'])/(L[b]['sp']-L[a]['sp']),0,1);Q=nl(Q,g(b),w);Y=Y*(1-w)+gy(b)*w
        xb=((-ph)%1)*N;
        if bk.max()>0:Q=nl(Q,g('back'),bk);Y=Y*(1-bk)+gy('back')*bk
        idle=stand(T,style or 'ready',ph0);wi=sm(.25,1.1,sp);Q=nl(idle[0],Q,wi);Y=idle[1]*(1-wi)+Y*wi
        W=np.zeros((n,19));W[:]=hu[:,None];W[:,LOW]=hl[:,None];W[:,1]=(hl+hu)/2;R=mul(yq(W),Q);root=pos.copy();root[:,1]=Y*s.sc;s.f=f;lock=np.ones(n)
        for a in acts:
            c=clip(a['clip']);r=a.get('rate',1.);tc=a.get('key',0)+(T-a['at'])*r;t_a,t_b=a['at']-a.get('pre',.4)/r,a['at']+a.get('post',.4)/r;w=sm(t_a-a.get('fin',.10)/2,t_a+a.get('fin',.10)/2,T)*(1-sm(t_b-a.get('fout',.2)/2,t_b+a.get('fout',.2)/2,T))*a.get('w',1.)
            if w.max()<=0:continue
            C=samp(c['R'],tc);CR=samp(c['root'],tc);h0=float(np.interp(a.get('key',0)*60,np.arange(len(c['h'])),c['h']))
            if a.get('mir'):C=mirror(C);CR=CR*[-1,1,1];h0=-h0
            ya=math.radians(a['yaw']) if 'yaw' in a else float(np.interp(a['at'],T,f));hh=ya-h0+(math.radians(a.get('dyaw',0)));C=mul(yq(np.full((n,1),hh)),C)
            if a.get('part')=='up':wb=np.zeros((n,19));wb[:,UP]=w[:,None];wb[:,1]=w*.5;R=nl(R,C,wb)
            else:
                R=nl(R,C,w);yy=CR[:,1]*s.sc+a.get('dy',0);root[:,1]=root[:,1]*(1-w)+yy*w
                if a.get('root'):
                    kk=samp(c['root'],np.array([a.get('key',0)]))[0]*([-1,1,1] if a.get('mir') else [1,1,1]);dv=(CR-kk)*a.get('rscale',1.);dv=rot(yq(np.full(n,hh)),dv);an=np.array([np.interp(a['at'],T,pos[:,0]),0,np.interp(a['at'],T,pos[:,2])]);tr=an+dv;root[:,0]=root[:,0]*(1-w)+tr[:,0]*w;root[:,2]=root[:,2]*(1-w)+tr[:,2]*w
                if a.get('free'):lock*=1-w
        for p in poses:   # direction poses: dict(at0,at1 (fully on), fin,fout, keys [(t,dirs)], part, w)
            w=sm(p['at0']-p.get('fin',.15),p['at0'],T)*(1-sm(p['at1'],p['at1']+p.get('fout',.2),T))*p.get('w',1.)
            if w.max()<=0:continue
            C=pose_track(p['keys'],T);hx=f if 'yaw' not in p else np.full(n,math.radians(p['yaw']));C=mul(yq(np.repeat(hx[:,None],19,1)),C);wb=np.zeros((n,19));wb[:,{'up':UP,'arms':UP[3:],'all':list(range(19)),'head':[3,4]}[p.get('part','up')]]=w[:,None]
            if p.get('part','up')=='up':wb[:,1]=w*.4
            R=nl(R,C,wb)
        if look is not None:R=head_look(R,root,look,T)
        s.R,s.root=R,root;s.lock=lock
        s.ground()
        if feetlock:s.footlock()
        s.expr=np.zeros(n)
    def fk(s,R=None,root=None):
        R=s.R if R is None else R;root=s.root if root is None else root;P=np.zeros((len(R),19,3));P[:,0]=root
        for k in range(1,19):P[:,k]=P[:,PA[k]]+rot(R[:,PA[k]],(np.array(J[k])-J[PA[k]])*s.sc)
        return P
    def ground(s):
        P=s.fk();toe=np.array([0,-.075,.15])*s.sc;m=np.full(s.n,9.)
        for f in(15,18):m=np.minimum(m,np.minimum(P[:,f,1]-.078*s.sc,(P[:,f]+rot(s.R[:,f],toe))[:,1]-.004))
        up=np.maximum(0,-m);up=np.maximum(up,G1(up,s.fps*.03,mode='nearest'));s.root[:,1]+=np.minimum(up,.30)
    def footlock(s,thr=.125,vmax=2.6):
        P=s.fk()
        for f in(15,18):
            a=P[:,f];v=np.linalg.norm(np.gradient(a[:,[0,2]],1/s.fps,axis=0),axis=1) if s.n>1 else np.zeros(1);on=(a[:,1]<thr)&(v<vmax)&(s.lock>.5);d=np.zeros((s.n,3));i=0
            while i<s.n:
                if on[i]:
                    k=i
                    while k+1<s.n and on[k+1] and np.linalg.norm(a[k+1,[0,2]]-a[(i+k)//2,[0,2]])<.30:k+=1
                    if k-i>=2:
                        c=np.median(a[i:k+1,[0,2]],0);e=c-a[i:k+1][:,[0,2]];l=np.linalg.norm(e,axis=1,keepdims=True);e=e*np.minimum(1,.17/(l+1e-6));d[i:k+1,0],d[i:k+1,2]=e[:,0],e[:,1]
                    i=k+1
                else:i+=1
            d=G1(d,s.fps*.022,axis=0,mode='nearest');s.ik(f,a+d)
    def ik(s,f,target,w=None):
        """two-bone leg IK, keeps the knee plane"""
        P=s.fk();h,k,a=P[:,f-2],P[:,f-1],P[:,f];l1=np.linalg.norm(np.array(J[f-1])-J[f-2])*s.sc;l2=np.linalg.norm(np.array(J[f])-J[f-1])*s.sc;t=target if w is None else a+(target-a)*w[:,None]
        D=t-h;dn=np.linalg.norm(D,axis=1);dm=np.clip(dn,.25,(l1+l2)*.999);u=nz(D);kn=k-h;pv=kn-u*(kn*u).sum(1)[:,None];ff=rot(s.R[:,f-2],np.array([0,0,1.]));pv=nz(pv*8+ff-u*(ff*u).sum(1)[:,None]);c=np.clip((l1*l1+dm*dm-l2*l2)/(2*l1*dm),-1,1);nk=h+u*(l1*c)[:,None]+pv*(l1*np.sqrt(1-c*c))[:,None];na=h+u*dm[:,None]
        q=arc(nz(k-h),nz(nk-h));s.R[:,f-2]=mul(q,s.R[:,f-2]);q2=arc(nz(rot(q,a-k)),nz(na-nk));s.R[:,f-1]=mul(q2,mul(q,s.R[:,f-1]))
    def reach(s,f,t,xyz,win=.10):
        """bring a foot (15/18) to a world point at time t (ball contact)"""
        P=s.fk();w=np.exp(-((s.T-t)/win)**2);i=int(np.argmin(abs(s.T-t)));d=np.array(xyz)-P[i,f];l=np.linalg.norm(d);d=d*min(1,.45/(l+1e-9));s.ik(f,P[:,f]+d*w[:,None]);return l
    def ankle(s,f,t):P=s.fk();i=int(np.argmin(abs(s.T-t)));return P[i,f]
def arc(a,b):
    c=np.cross(a,b);d=(a*b).sum(-1,keepdims=True);return nz(np.concatenate([c,1+d],-1))
def head_look(R,root,look,T):
    """look: function t-> world point (engine axes) or None; turns neck/head up to ~60 deg towards it"""
    tg=np.array([look(t) for t in T]);hp=root+np.array([0,.66,0]);d=nz(tg-hp);ch=R[:,2];lo=rot(inv(ch),d);yw=np.clip(np.arctan2(lo[:,0],lo[:,2]),-1.15,1.15);pt=np.clip(np.arcsin(np.clip(lo[:,1],-1,1)),-.65,.5);bh=np.abs(np.arctan2(lo[:,0],lo[:,2]));w=1-sm(1.9,2.6,bh)
    yw=G1(yw*w,3,mode='nearest');pt=G1(pt*w,3,mode='nearest');q=mul(yq(yw),axqs(np.tile([1.,0,0],(len(T),1)),-pt));hd=mul(ch,q);R=R.copy();R[:,4]=nl(R[:,4],hd,.85);R[:,3]=nl(R[:,3],nl(ch,hd,.5),.85);return R
_st={}
def stand(T,style,ph0):
    """idle: breathing ready stance built from directions"""
    n=len(T);b=np.sin(T*2.1+ph0*9)*.012;s=np.sin(T*1.1+ph0*5)*.03
    cr={'ready':.20,'stand':.03,'keeper':.42,'crouch':.30}[style];d={};o=np.ones(n)
    d['hipx']=np.tile([1.,0,0],(n,1));d['shx']=np.stack([o,0*o,s],1);d['spine']=np.stack([s,o,cr*1.1+b],1);d['headu']=np.stack([0*o,o,.12*o],1);d['headf']=np.stack([s,-.10*o,o],1)
    wd={'ready':.16,'stand':.07,'keeper':.34,'crouch':.2}[style];k=cr*1.5
    for x,g in(('L',1),('R',-1)):
        d['thigh'+x]=np.stack([g*wd*o,-o,k*o],1);d['shin'+x]=np.stack([g*wd*.5*o,-o,-k*.85*o],1);d['foot'+x]=np.stack([g*.18*o,0*o,o],1)
        ar={'ready':((.35,-.9,-.1),(.10,-.75,.62)),'stand':((.18,-1,-.05),(.05,-.95,.22)),'keeper':((.62,-.62,.30),(.30,-.25,.9)),'crouch':((.3,-.8,.3),(-.1,-.6,.7))}[style]
        for nm,v in zip(('uarm','farm'),ar):d[nm+x]=np.tile([g*v[0],v[1],v[2]],(n,1))+np.stack([0*b,b,b],1)
    R=from_dirs(d);f=feet(R,np.zeros((n,3)));return R,.088-np.minimum(f['L'][:,1],f['R'][:,1])
def dirs(sp=(0,1,.05),hd=(0,-.05,1),aL=None,aR=None,lL=((.08,-1,.05),(.03,-1,-.05)),lR=((-.08,-1,.05),(-.03,-1,-.05)),fL=(.1,0,1),fR=(-.1,0,1),sh=(1,0,0),hip=(1,0,0),hu=None):
    """body-frame direction pose, axes x left, y up, z forward"""
    aL=aL or ((.18,-1,-.05),(.05,-.95,.22));aR=aR or ((-.18,-1,-.05),(-.05,-.95,.22));v=lambda q:np.array([q],float);hf=v(hd)
    return from_dirs(dict(hipx=v(hip),shx=v(sh),spine=v(sp),headf=hf,headu=v(hu) if hu else v((0,1,0))-hf*float(hd[1]),uarmL=v(aL[0]),farmL=v(aL[1]),uarmR=v(aR[0]),farmR=v(aR[1]),thighL=v(lL[0]),shinL=v(lL[1]),thighR=v(lR[0]),shinR=v(lR[1]),footL=v(fL),footR=v(fR)))[0]
def pose_track(keys,T):
    if len(keys)==1:return np.repeat(keys[0][1][None],len(T),0)
    t=np.array([k[0] for k in keys],float);o=np.zeros((len(T),19,4));K=[k[1] for k in keys]
    for i,x in enumerate(T):
        j=int(np.clip(np.searchsorted(t,x,'right')-1,0,len(t)-2));o[i]=nl(K[j],K[j+1],float(sm(t[j],t[j+1],x)))
    return o
# ---------- scene writer
def write(path,meta,cam,ball,net,players,crowd,fade=None,vis=None):
    """cam (n,8), ball (n,7), net (n,4), players: list of (R (n,19,4), root (n,3), expr (n), vis (n)), crowd (n,2)"""
    n=len(cam);C=[cam,ball,net,crowd]
    for R,root,ex,v in players:C+=[v[:,None],ex[:,None],root,R.reshape(n,76)]
    C.append((fade if fade is not None else np.zeros(n))[:,None]);D=np.concatenate(C,1).astype('f4');meta['n']=n;D.tofile(path+'.bin');json.dump(meta,open(path+'.json','w'));return D
def spin(pos,r=.11):
    """ball rotation from travel"""
    q=np.array([0,0,0,1.]);o=[q]
    for a,b in zip(pos,pos[1:]):
        d=b-a;l=np.linalg.norm(d[[0,2]]);
        if l>1e-6:ax=np.array([d[2],0,-d[0]])/l;q=nz(mul(axqs(ax[None],np.array([min(l/r,1.1)]))[0],q))
        o.append(q)
    return np.array(o)
if __name__=='__main__':
    L=lib()
    for k,v in L.items():print(k,v['R'].shape,round(v['stride'],2),v['y'].min().round(3),v['y'].max().round(3))
    import glob
    for f in sorted(glob.glob(GF+'shot/**/*.anim',recursive=True)+glob.glob(GF+'deflect/idle/*far.anim',recursive=True)+glob.glob(GF+'deflect/walk/angled/*far.anim')+glob.glob(GF+'celebration/**/*.anim',recursive=True)+glob.glob(GF+'sliding/**/*.anim',recursive=True)):
        n=f[len(GF):-5];c=clip(n);b=c['ball'];r=c['root']
        msg=''
        if b:
            t=b[0][0]/100;i=min(int(t*60),len(r)-1);P=np.zeros((1,19,3));P[:,0]=r[i]
            for k in range(1,19):P[:,k]=P[:,PA[k]]+rot(c['R'][i:i+1,PA[k]],np.array(J[k])-J[PA[k]])
            bp=np.array([b[0][1],b[0][3],-b[0][2]]);d={m:round(float(np.linalg.norm(P[0,IX[m]]-bp)),2) for m in('footL','footR','handL','handR','head')};k=min(d,key=d.get);msg=f'touch {t:.2f}s {k} {d[k]} ball {bp.round(2).tolist()}'
        print(n,f'{len(r)/60:.2f}s move {np.linalg.norm((r[-1]-r[0])[[0,2]]):.1f}m yaw {math.degrees(c["h"][-1]-c["h"][0]):.0f}',msg)
