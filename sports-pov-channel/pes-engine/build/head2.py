"""Close-up heads: the real MakeHuman head mesh (CC0) with morph targets, a spherical 512 px face texture baked from a CC0 skin plus painted brows, lids, lips, stubble, scalp and soft light, eyeballs and teeth, and a hair volume with its own strand texture.
Proportions of key players are set by eye against openly licensed photographs / the match footage; no photo pixels are used.
python3 head2.py <key> -> assets/head_<key>.json, face_<key>_{n,o}.png, hair_<key>.png"""
import gzip,json,math,os,sys,numpy as np,cv2,bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
from PIL import Image
from scipy.ndimage import gaussian_filter as GF,distance_transform_edt as EDT
D=os.environ.get('MPFB_DATA','/home/user/makehumancommunity/mpfb2/src/mpfb/data')+'/';MH=os.environ.get('MH_SYS','/tmp/claude-0/s/708839520543/scratchpad/bl/mh/sys')+'/';A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets/')
def slim(P):
    """neck stump no wider than a neck, so that it drops into the collar"""
    P=P.copy();zc=-.036;r=np.hypot(P[:,0],P[:,2]-zc);low=np.clip((1.560-P[:,1])/.014,0,1)*np.clip((.030-P[:,2])/.02,0,1);lim=.0575;k=np.where(r>lim,1-low*(1-lim/np.maximum(r,1e-6)),1.);P[:,0]*=k;P[:,2]=zc+(P[:,2]-zc)*k;return P
def loadobj(p):
    V=[];VT=[];F={};U={};g='x'
    for l in open(p):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):q=[p.split('/') for p in l.split()[1:]];F.setdefault(g,[]).append([int(x[0])-1 for x in q]);U.setdefault(g,[]).append([int(x[1])-1 for x in q])
    return np.array(V),np.array(VT),F,U
BV,VT,BF,BU=loadobj(D+'3dobjs/base.obj')
_t={}
def tgt(n):
    if n not in _t:
        I=[];X=[]
        for l in gzip.open(D+'targets/'+n+'.target.gz','rt'):
            p=l.split()
            if len(p)==4 and p[0][0]!='#':I.append(int(p[0]));X.append([float(x) for x in p[1:]])
        _t[n]=(np.array(I,int),np.array(X,float).reshape(-1,3))
    return _t[n]
EAR=set()
for f in os.listdir(D+'targets/ears/'):
    if 'scale' in f and f.endswith('.gz'):
        _i,_x=tgt('ears/'+f[:-10]);_m=np.linalg.norm(_x,axis=1);EAR|=set(_i[_m>.12*_m.max()].tolist())
X_='expression/units/caucasian/'
SK={'cau':'young_caucasian_male','cau2':'young_caucasian_male2','asi':'young_asian_male','afr':'young_african_male','mid':'middleage_caucasian_male'}
def skin(k):
    p=MH+'skins/'+SK[k];f=sorted(q for q in os.listdir(p) if q.endswith('.png') and 'diffuse' in q or q.endswith('.png'))
    f=[q for q in f if 'diffuse' in q] or f;return cv2.cvtColor(cv2.imread(p+'/'+f[-1]),cv2.COLOR_BGR2RGB).astype(np.float32)/255
E2=lambda n,w:{f'eyes/{s}-eye-{n}':w for s in 'lr'}
C2=lambda n,w:{f'cheek/{s}-cheek-{n}':w for s in 'lr'}
# ---- uv layout: spherical map of the head in u 0..0.86, patches in the right strip
UW=.86
def gu(t):return .5+np.sign(t)*np.interp(np.abs(t),[0,60,100,180],[0,.31,.415,.5])
def gv(p):return np.interp(p,[-86,-66,-48,38,54,90],[1,.95,.86,.20,.10,0])
def build(key,spec,N=512):
    rng=np.random.default_rng(7);v0=BV.copy()
    def ap(v,n,w):I,X=tgt(n);v[I]+=w*X
    ap(v0,'macrodetails/universal-male-young-averagemuscle-averageweight',.6);ap(v0,'macrodetails/universal-male-young-maxmuscle-averageweight',.4)
    for r,w in spec['race'].items():ap(v0,f'macrodetails/{r}-male-young',w)
    for t,w in spec.get('t',{}).items():ap(v0,t,w)
    uvm=lambda f:np.mean([VT[i] for i in f],0)
    yn=np.mean([BV[i][1] for f in BF['joint-neck'] for i in f])
    face=[];sock=[];mou=[]
    for f,u in zip(BF['body'],BU['body']):
        m=uvm(u);y=min(BV[i][1] for i in f);
        if y<yn-.75:continue
        if m[0]>.636 and .147<m[1]<.83:face.append((f,u))
        elif m[0]>.74 and m[1]<.147:mou.append((f,u))
        elif m[0]<.156 and .53<m[1]<.65:sock.append((f,u))
        elif .2<m[0]<.56 and m[1]>.80 and max(abs(BV[i][0]) for i in f)<1.15:face.append((f,u))
    out={};ears=lambda f:all(i in EAR for i in f)
    loopf=lambda A_,B_:[tuple(sorted(e)) for e in {tuple(sorted((f[k],f[(k+1)%len(f)]))) for f,_ in A_ for k in range(len(f))}&{tuple(sorted((f[k],f[(k+1)%len(f)]))) for f,_ in B_ for k in range(len(f))}]
    ML=loopf(face,mou);tris=[];idx={};V_=[];kind=[]   # shared topology
    def vid(i,ui,k,extra=0):
        q=(i,ui,k,extra)
        if q not in idx:idx[q]=len(V_);V_.append((i,ui,k));kind.append(k)
        return idx[q]
    vm=v0*.1;ye=np.mean([vm[i][1] for f in BF['joint-l-eye'] for i in f]);earp=np.array([vm[i] for i in EAR if BV[i][0]>.3 and vm[i][0]>.05]);ec=(earp.max(0)+earp.min(0))/2;eh=(earp.max(0)-earp.min(0))/2
    C0=np.array([0,ec[1]+.012,ec[2]+.012])
    sph=lambda p:(math.degrees(math.atan2(p[0],p[2]-C0[2])),math.degrees(math.atan2(p[1]-C0[1],math.hypot(p[0],p[2]-C0[2]))))
    for f,u in face:
        e=ears(f);k='e' if e else 'f';back=0
        if not e:
            th=[sph(vm[i])[0] for i in f]
            if max(th)-min(th)>180:back=1   # seam at the back: negative side copy
        q=[vid(i,ui,k,back) for i,ui in zip(f,u)]
        for j in range(1,len(q)-1):tris.append((q[0],q[j],q[j+1]))
        if back:
            for j in q:kind[j]='b'
    for g,k in(('helper-l-eye','l'),('helper-r-eye','r'),('helper-upper-teeth','t'),('helper-lower-teeth','w')):
        for f,u in zip(BF[g],BU[g]):
            q=[vid(i,ui,k) for i,ui in zip(f,u)]
            for j in range(1,len(q)-1):tris.append((q[0],q[j],q[j+1]))
    for f,u in mou:
        if max(BV[i][2] for i in f)<BV[:,2].min()+0:continue
        q=[vid(i,ui,'m') for i,ui in zip(f,u)]
        for j in range(1,len(q)-1):tris.append((q[0],q[j],q[j+1]))
    I=np.array([a for a,_,_ in V_]);mhuv=np.array([VT[b] for _,b,_ in V_]);kind=np.array(kind);T_=np.array(tris)
    # new uv from the neutral head
    UV=np.zeros((len(I),2));P0=vm[I];
    for j,(p,k) in enumerate(zip(P0,kind)):
        if k in'fb':
            t,ph=sph(p)
            if k=='b' and t>0:t-=360
            u=gu(np.array(t)) if t>=-180 else gu(np.array(-180.))-(-180-t)/80*.085;UV[j]=(.02+u*(UW-.03),gv(ph))
        elif k=='e':s=np.sign(p[0]);UV[j]=(.93+.055*(p[2]-ec[2])/eh[2]*.95,.125-.115*(p[1]-ec[1])/eh[1]*.95)
        elif k in'lr':pass
        elif k in'tw':UV[j]=(.93+.055*p[0]/.028,0)
        else:UV[j]=(.93,.63)
    eyes={}
    for k in'lr':
        m=np.where(kind==k)[0];p=P0[m];c=(p.max(0)+p.min(0))/2;r=(p.max(0)-p.min(0)).max()/2;eyes[k]=(c,r);d=(p-c)/r;front=d[:,2]>-.1;UV[m]=np.stack([.93+.055*d[:,0]*.98,.345-.055*d[:,1]*.98],1)
    m=np.where(np.isin(kind,['t','w']))[0];ty=P0[m][:,1];ymid=(ty.max()+ty.min())/2;UV[m,1]=.49-.045*(ty-ymid)/((ty.max()-ty.min())/2)
    ym=np.mean([vm[a][1] for e in ML for a in e])
    ytop=P0[kind=='f'][:,1].max();fr=P0[(kind=='f')&(abs(P0[:,0])<.010)];nose=fr[fr[:,2].argmax()];c=fr[(fr[:,1]<nose[1]-.035)&(fr[:,2]>nose[2]-.045)];ych=c[:,1].min();RR=lambda y:(y-ych)/(ytop-ych)
    out['meas']=dict(eye_r=RR(ye),nose_r=float(RR(nose[1])),mouth_r=float(RR(ym)))
    tex0=skin(spec['skin']);SS=2;M=N*SS
    # --- rasterise maps once (positions differ per expression, uv is shared)
    ti=-np.ones((M,M),int);bc=np.zeros((M,M,3),np.float32)
    order=np.argsort([0 if kind[t[0]] in'fb' else 1 for t in T_],kind='stable')
    for q in order:
        a=UV[T_[q]]*M;x0,y0=np.floor(a.min(0)).astype(int)-1;x1,y1=np.ceil(a.max(0)).astype(int)+1
        if x1-x0>M*.4:continue
        xs,ys=np.meshgrid(np.arange(max(0,x0),min(M,x1+1)),np.arange(max(0,y0),min(M,y1+1)));
        if xs.size==0:continue
        d=(a[1]-a[0])[0]*(a[2]-a[0])[1]-(a[1]-a[0])[1]*(a[2]-a[0])[0]
        if abs(d)<1e-9:continue
        px,py=xs+.5-a[0][0],ys+.5-a[0][1];w1=(px*(a[2]-a[0])[1]-py*(a[2]-a[0])[0])/d;w2=(py*(a[1]-a[0])[0]-px*(a[1]-a[0])[1])/d;ok=(w1>=-.02)&(w2>=-.02)&(w1+w2<=1.02)
        ti[ys[ok],xs[ok]]=q;bc[ys[ok],xs[ok]]=np.stack([1-w1-w2,w1,w2],-1)[ok]
    hole=ti<0;ii=EDT(hole,return_distances=False,return_indices=True);tiF=ti[ii[0],ii[1]];bcF=bc[ii[0],ii[1]]
    smp=lambda arr:(arr[T_[tiF]]*bcF[...,None]).sum(2)
    uvx=smp(mhuv);S=tex0.shape[0];base=cv2.remap(tex0,(uvx[...,0]*S-.5).astype(np.float32),((1-uvx[...,1])*S-.5).astype(np.float32),cv2.INTER_CUBIC)
    kf=np.isin(kind[T_[tiF][...,0]],['f','b','e']);kt=kind[T_[tiF][...,0]]
    hc=np.array(spec['hair'])/255.;tint=np.array(spec.get('tint',(1,1,1)));P0m=smp(P0)
    th=np.degrees(np.arctan2(P0m[...,0],P0m[...,2]-C0[2]));R0=RR(P0m[...,1])
    n1=GF(rng.standard_normal((M,M)),(3,.8));n1/=n1.std();n2=GF(rng.standard_normal((M,M)),2.);n2/=n2.std();n3=rng.standard_normal((M,M))
    def hairline(t):
        a=abs(t);hl=spec.get('line',[(0,.835),(20,.835),(38,.825),(52,.775),(62,.68),(70,.50),(79,.42),(86,.42),(96,.52),(112,.36),(130,.22),(150,.13),(180,.10)]);return np.interp(a,[q[0] for q in hl],[q[1] for q in hl])
    for ex in 'no':
        v=v0.copy()
        for t,w in (spec.get('smile',SMILE) if ex=='o' else spec.get('rest',{})).items():ap(v,t,w*(spec.get('eyes',1.) if 'closure' in t else 1.))
        v=v*.1;P=v[I].copy();ring={a for e in ML for a in e};inn=np.isin(kind,['m','t','w'])&~np.isin(I,list(ring))
        if ex=='n' or (spec.get('shut') and not spec.get('open')):P[inn,2]-=(.022 if spec.get('shut') else .007)*np.clip((P[inn,2]-(nose[2]-.05))/.02,0,1)
        else:P[kind=='t',1]-=spec.get('tu',.0035);P[kind=='t',2]+=.0015;P[kind=='w',1]-=spec.get('tl',.013)
        if ex=='n':   # lips meet in one clean line, corners set by spec['lift']
            rg=np.array(sorted(ring));rp=v[rg];hw_=np.abs(rp[:,0]).max();xs_=np.linspace(-hw_,hw_,13);md=np.array([(lambda q:(q.max()+q.min())/2)(rp[np.abs(rp[:,0]-x)<hw_/7][:,1]) if (np.abs(rp[:,0]-x)<hw_/7).any() else rp[:,1].mean() for x in xs_]);md=GF((md+md[::-1])/2,1.2,mode='nearest')
            cz=np.array([rp[np.abs(rp[:,0]-x)<hw_/7][:,2].max() if (np.abs(rp[:,0]-x)<hw_/7).any() else rp[:,2].min() for x in xs_]);cz=GF((cz+cz[::-1])/2,.8,mode='nearest')
            dl=np.stack([rp[:,0]*0,np.interp(rp[:,0],xs_,md)-rp[:,1],np.interp(rp[:,0],xs_,cz)-rp[:,2]],1);on=np.isin(I,rg);fk=np.isin(kind,['f'])
            dd=((P[:,None]-rp[None])**2).sum(2);ww=np.exp(-dd/.0032**2);sw=ww.sum(1);dv=(ww@dl)/np.maximum(sw,1e-9)[:,None]*np.clip(sw,0,1)[:,None];dv[on]=dl[np.searchsorted(rg,I[on])];P=P+dv*(fk|on)[:,None]
            li=spec.get('lift',.0022);mz=rp[:,2].max();yc=md.mean();P[:,1]+=np.where(fk|on,li*np.exp(-((np.abs(P[:,0])-hw_*1.02)/.010)**2-((P[:,1]-yc)/.011)**2)*(P[:,2]>mz-.05),0)
        # normals
        fn=np.cross(P[T_[:,1]]-P[T_[:,0]],P[T_[:,2]]-P[T_[:,0]]);nr=np.zeros((len(v),3))
        for c_ in range(3):np.add.at(nr,I[T_[:,c_]],fn)
        nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-12;NR=nr[I]
        bt=BVHTree.FromPolygons(P.tolist(),T_.tolist());dirs=[]
        for k in range(40):z=1-(k+.5)/40;a=k*2.39996;q=math.sqrt(1-z*z);dirs.append((q*math.cos(a),q*math.sin(a),z))
        ao=np.ones(len(I));seen={}
        for j in range(len(I)):
            if I[j] in seen:ao[j]=seen[I[j]];continue
            nv=NR[j]
            if not nv.any():continue
            t0=np.cross(nv,[0,1,.01]);t0/=np.linalg.norm(t0);t1=np.cross(nv,t0);o=P[j]+nv*.0012;h=0
            for dx,dy,dz in dirs:
                if bt.ray_cast(Vector(o),Vector(t0*dx+t1*dy+nv*dz),.045)[0]:h+=1
            ao[j]=1-h/40;seen[I[j]]=ao[j]
        PM=smp(P);NM=smp(NR);NM/=np.linalg.norm(NM,axis=-1,keepdims=True)+1e-9;AO=smp(ao[:,None])[...,0]
        col=np.clip(base,0,1)**1.02*tint
        # flatten the skin photograph towards one tone, keep some of its detail
        mt=np.array(spec['tone'])/255.;lum=GF(col,(26,26,0));col=np.clip(mt*(col/(lum+1e-3))**spec.get('detail',.8)*(.72+.28*lum/np.median(lum[kf],0)),0,1)
        g=lambda x,y,z,s:np.exp(-(((P0m[...,0]-x)/s[0])**2+((P0m[...,1]-y)/s[1])**2+((P0m[...,2]-z)/.03)**2))
        el=eyes['l'][0];blush=sum(g(sx*(el[0]+.012),el[1]-.034,nose[2]-.03,(.022,.018)) for sx in(1,-1))*.8+g(0,nose[1],nose[2],(.014,.014))*.8+g(0,ych+.004,nose[2]-.012,(.02,.012))*.35
        col=col*(1-blush[...,None]*spec.get('blush',.16)*np.array([.05,.85,.75]));shd=sum(g(sx*el[0],el[1]-.016,el[2]+.01,(.017,.007)) for sx in(1,-1));col*=1-(.10*shd)[...,None]
        # lips: ring around the mouth line
        lp=np.array([v[a] for e in ML for a in e]);lpx=lp[:,0];hw=np.abs(lpx).max();ly=PM[...,1]-np.interp(PM[...,0],np.linspace(-hw,hw,9),[np.median(lp[np.abs(lpx-x)<hw/6][:,1]) if (np.abs(lpx-x)<hw/6).any() else ym for x in np.linspace(-hw,hw,9)])
        # neutral-space lip mask: measured on the neutral mesh so that it follows the skin
        lp0=np.array([vm[a] for e in ML for a in e]);hw0=np.abs(lp0[:,0]).max();mx=P0m[...,0]/hw0;dy=P0m[...,1]-ym;up=spec.get('lipu',.0068)*np.clip(1-np.abs(mx)**2.2,0,1)**.8*(1-.16*np.exp(-(mx/.10)**2));dn=spec.get('lipd',.0088)*np.clip(1-np.abs(mx)**2.4,0,1)**.7
        inl=np.clip(np.minimum(up-dy,dy+dn)/.0014,0,1)*(np.abs(mx)<1.02)*(P0m[...,2]>nose[2]-.045);lipc=np.array(spec.get('lipc',(196,122,112)))/255.;tone_l=np.clip(.92+.30*np.clip((-dy)/.006,-1,1)*.35+.04*n2,.5,1.2);col=col*(1-.72*inl[...,None])+lipc*tone_l[...,None]*.72*inl[...,None]
        ml=np.exp(-(dy/.0010)**2)*np.clip((1.10-np.abs(mx))/.15,0,1)*(P0m[...,2]>nose[2]-.045);col*=1-(.55*ml*(1 if ex=='n' else .3))[...,None]
        # brows
        bw=spec.get('bw',.0048);bh=spec.get('bh',.0);
        for k,sx in(('l',1),('r',-1)):
            c,r=eyes[k];dx=(P0m[...,0]-c[0])*sx;arch=spec.get('arch',.0028);by=c[1]+.0195+bh+arch*(1-((dx-.006)/.020)**2)-spec.get('slant',.0)*(dx/.02);wd=bw*np.interp(dx,[-.021,-.016,-.004,.012,.028],[.55,.95,1.,.78,.05]);d_=np.abs(P0m[...,1]-by)/(wd+1e-6);m=np.clip(1.35-d_,0,1)*np.interp(dx,[-.0215,-.017,.022,.029],[0,1,1,0])*(P0m[...,2]>C0[2]+.03)
            m=np.clip(m*(.88+.16*n1),0,1)*spec.get('bk',.86);col=col*(1-m[...,None])+hc*.75*m[...,None]
        # lids: dark line along the socket edge
        for k in'lr':
            c,r=eyes[k];d3=np.linalg.norm(PM-c,axis=-1)-r;zz=(P0m[...,2]>c[2]-.004);upl=np.clip((PM[...,1]-c[1])/.004+.4,0,1);m=np.exp(-(np.clip(d3-.0006,0,1)/.0011)**2)*zz*(np.abs(PM[...,0]-c[0])<r*1.35);m=m*(.30+.62*upl)*(.55 if ex=='o' else 1.)*(np.abs(PM[...,1]-c[1])<.012);col=col*(1-m[...,None])+np.array([.07,.045,.04])*m[...,None]
            # crease above the lid
            cr=np.exp(-((P0m[...,1]-(c[1]+spec.get('crease',.0085)-((P0m[...,0]-c[0])/.03)**2*.006))/.0010)**2)*(np.abs(P0m[...,0]-c[0])<.0155)*zz;col*=1-(cr*spec.get('creasek',.22))[...,None]
        # stubble
        st=spec.get('stub',0)
        if st:
            be=np.clip(np.minimum((R0+.16)/.06,(spec.get('stubtop',.33)+.10*np.clip((np.abs(th)-40)/40,0,1)-R0)/.05),0,1)*np.interp(np.abs(th),[0,70,86],[1,1,0]);clear=np.clip((np.hypot(P0m[...,0]/.026,(P0m[...,1]-ym+.001)/.011)-.85)/.3,0,1);mo=np.clip(1-np.hypot(P0m[...,0]/.024,(P0m[...,1]-ym-.013)/.0065),0,1)*spec.get('mou',.6)
            m=np.clip(be*clear+mo,0,1)*st*np.clip(.82+.28*n3+.12*n1,0,1.3);m=np.clip(m,0,.92);col=col*(1-m[...,None])+(col*.30+hc*.42)*m[...,None]
        # scalp under the hair, short sides
        hl=hairline(th);fade=np.interp(np.abs(th),[0,55,70,180],[.018,.03,spec.get('fade',.10),spec.get('fade',.10)]);hm=np.clip((R0-hl+.012*n2*.35)/fade,0,1)*spec.get('scalp',.97)*(P0m[...,1]>ych+.0);hm=np.where(kt=='e',0,hm);hk=hc*np.clip(.62+.22*n1+.10*n3,.2,1.3)[...,None];col=col*(1-hm[...,None])+hk*hm[...,None]
        # eyes, teeth, mouth
        for k in'lr':
            m=kt==k;c,r=eyes[k];q=(PM-c)/r;rr=np.hypot(q[...,0]-spec.get('gaze',(0,0))[0],q[...,1]-spec.get('gaze',(0,0))[1]);iris=np.array(spec.get('iris',(58,36,24)))/255.
            w=np.stack([.86+0*rr,.83+0*rr,.80+0*rr],-1)*(1-.35*np.clip(q[...,1]*2.2+.1,0,1))[...,None]*(1-.25*np.clip(np.abs(q[...,0])*1.4-.5,0,1))[...,None];e=np.where((rr<.50)[...,None],iris*(1.25-.9*np.clip(q[...,1]*2+.35,0,1))[...,None],w);e=np.where((np.abs(rr-.49)<.05)[...,None],iris*.35,e);e=np.where((rr<.22)[...,None],.02,e);e=np.where((np.hypot(q[...,0]-.17,q[...,1]-.17)<.085)[...,None],1.,e);col=np.where(m[...,None],e,col)
        tm=np.isin(kt,['t','w']);tooth=np.array([.93,.90,.84])*(1-.32*(np.abs(PM[...,0])/.024)**2.2)[...,None]*np.where(np.abs((PM[...,0]/.0071)%1-.5)>.46,.80,1.)[...,None];tooth=tooth if ex=='o' else lipc*np.array([.70,.62,.62])*np.ones(tm.shape+(1,));col=np.where(tm[...,None],np.clip(tooth,0,1),col);mc_=np.array([.30,.10,.10])*np.clip((PM[...,2]-(nose[2]-.05))/.03,.15,1)[...,None] if ex=='o' else lipc*(.90+.04*n2)[...,None]*np.array([.98,.94,.94]);col=np.where((kt=='m')[...,None],mc_,col)
        # light
        L=np.array([.12,.80,.59]);L/=np.linalg.norm(L);sh=(.70+.36*np.clip((NM@L)*.5+.5,0,1)**1.4)*(.40+.60*np.clip(AO,0,1)**.75);AO=np.maximum(AO,.85*np.exp(-(np.clip(np.abs(mx)-1.1,0,9)/.12)**2-(np.clip(np.abs(dy)-.006,0,9)/.004)**2)*(P0m[...,2]>nose[2]-.05)) if ex=='n' else AO;sh=(.70+.36*np.clip((NM@L)*.5+.5,0,1)**1.4)*(.40+.60*np.clip(AO,0,1)**.75);isf=np.isin(kt,['l','r']);sh=np.where(isf,.98,sh);sh=np.where(tm,.92,sh);sh=np.where(kt=='m',.8 if ex=='o' else .97,sh)
        spv=np.clip(NM@np.array([.10,.52,.85]),0,1)**26*.09*kf*(hm<.3);im=np.clip(col*sh[...,None]*1.06+spv[...,None],0,1);im=im.reshape(N,SS,N,SS,3).mean((1,3));vv=(np.arange(N)+.5)[:,None]/N;uu=(np.arange(N)+.5)[None]/N;fm=(uu<UW)*np.clip((vv-.79)/.05,0,1);fs=(uu<UW)*np.clip((np.abs(uu/UW-.5)-.33)/.03,0,1)*np.clip((vv-.42)/.05,0,1);fm=np.maximum(fm,fs*.8)[...,None];im=im*(1-fm)+GF(im,(7,7,0))*fm;im8=(im*255).astype('uint8');cv2.imwrite(f'{A}face_{key}_{ex}.png',im8[...,::-1])
        off=np.array([0,1.790-spec.get('drop',0)-ytop,-.018-(C0[2]-.006)]);Q=P.copy()
        # the neck narrows into the collar
        low=np.clip((ych-.026-Q[:,1])/.028,0,1);zc=C0[2]-.012;rr=np.hypot(Q[:,0],Q[:,2]-zc);lim=spec.get('neck',1.)*(.0555);k=np.where(rr>lim,1-low*(1-lim/np.maximum(rr,1e-6)),1.);k=np.where(kind=='m',1,k);Q[:,0]*=k;Q[:,2]=zc+(Q[:,2]-zc)*k
        out[ex]=np.round(slim(Q+off),4)
        if ex=='n':
            keep=dict(P=P,bt=BVHTree.FromPolygons(P.tolist(),[t for t in T_.tolist() if kind[t[0]] in'fb']),off=off)
    # ---------- hair volume
    hs={}
    if spec.get('hs'):
        h=spec['hs'];bt=keep['bt'];nt,nr_=48,13;ths=np.linspace(-180,180,nt+1);hp=[];huv=[];ht=[];tk=[]
        def surf(t,ph,ears=1):
            a,b=math.radians(t),math.radians(ph);d=Vector((math.sin(a)*math.cos(b),math.sin(b),math.cos(a)*math.cos(b)));q=bt.ray_cast(Vector(C0)+d*.25,-d,.25);p=np.array(q[0]) if q[0] else C0+np.array(d)*.09;hole=(p-C0)@np.array(d)<.045   # the ray went in through the ear opening
            if ears and 66<abs(t)<122:   # the hair follows the skull, not the ears
                f_=(abs(t)-66)/56;sg=1 if t>0 else -1;xa=abs(surf(66*sg,ph,0)[0][0]-C0[0]);xb=abs(surf(122*sg,ph,0)[0][0]-C0[0]);xl=xa*(1-f_)+xb*f_+.004*math.sin(math.pi*f_)+.03*(0 if hole else float(np.clip((ph+6)/14,0,1)))   # above the ears the real skull is used
                if hole or abs(p[0]-C0[0])>xl:p=C0+np.array(d)*xl/max(abs(d[0]),.3)
            return p,np.array(d)
        def phi_of(t,r):
            lo,hi=-60.,89.
            for _ in range(18):
                m=(lo+hi)/2;p,_d=surf(t,m)
                if RR(p[1])<r:lo=m
                else:hi=m
            return lo
        lump=GF(rng.standard_normal((nr_+1,nt)),(.7,1.1),mode=('nearest','wrap'));lump/=lump.std()+1e-9;lump=np.concatenate([lump,lump[:,:1]],1)
        for j in range(nr_+1):
            s=j/nr_
            for i,t in enumerate(ths):
                p0=phi_of(t,float(hairline(t))-h.get('low',.0)*(abs(t)>70)-h.get('fringe',0)*np.interp(abs(t),[0,38,58],[1,.8,0]));ph=p0+(89.5-p0)*s**.85;p,d=surf(t,ph);el=np.clip((ph-15)/50,0,1);front=np.clip(1-abs(t)/75,0,1)
                side=np.interp(ph,[-30,h.get('p0',26),h.get('p1',44),62],[h['side'],h['side']*1.25,h.get('mid',(h['side']+h['top'])/2),h['top']]);T=side+h.get('quiff',0)*np.clip(1-abs(ph-52)/34,0,1)*front;T*=(1+h.get('lump',.2)*lump[j,i]*(.3+.7*el));T*=np.interp(s,[0,.07,.16],[h.get('edge',.12),.72,1]);T=max(T,.0012)
                q=p+d*T*np.array([1,1,1])+np.array([h.get('sweep',0)*el*T*(.6+.4*front),T*.25*el,h.get('fwd',0)*T*front*el]);hp.append(q);tk.append(T);huv.append((i/nt,1-s))
        W=nt+1
        for j in range(nr_):
            for i in range(nt):a=j*W+i;ht+=[(a,a+1,a+W+1),(a,a+W+1,a+W)]
        HP=np.array(hp)
        # strand direction in texture space by line integral convolution
        HN=(256,512);xx,yy=np.meshgrid((np.arange(HN[1])+.5)/HN[1],(np.arange(HN[0])+.5)/HN[0]);t_=(xx-.5)*360;s_=1-yy;tr=np.radians(t_)
        # wanted flow in 3-D: across the head on top (part side -> sweep side), down/back on the sides
        fx=h.get('flow',(1.,.35));topw=np.clip((s_-.35)/.25,0,1);rad=np.clip(1-s_,.04,1)
        # on top: planar coords x=rad*sin, z=rad*cos ; d(rad),d(theta)
        dx,dz=fx;dr=dx*np.sin(tr)+dz*np.cos(tr);dt=(dx*np.cos(tr)-dz*np.sin(tr))/rad;du_top,dv_top=dt/(2*np.pi)*HN[1],dr*HN[0]
        du_s,dv_s=np.where(t_>0,-.35,.35)*HN[1]*.10*-np.sign(1)*(np.abs(t_)<150),np.ones_like(t_)*HN[0]*.25*1.
        du=du_top*topw+(-np.sign(t_)*-.06*HN[1])*(1-topw);dv=dv_top*topw+.22*HN[0]*(1-topw);ln=np.hypot(du,dv)+1e-6;du,dv=du/ln,dv/ln
        rnd=rng.random(HN).astype(np.float32);rnd=GF(rnd,(.45,.45),mode='wrap');rnd=(rnd-rnd.min())/(np.ptp(rnd));acc=np.zeros(HN,np.float32);
        for sg in(1,-1):
            X=np.tile(np.arange(HN[1],dtype=np.float32),(HN[0],1));Y=np.tile(np.arange(HN[0],dtype=np.float32)[:,None],(1,HN[1]))
            for k in range(h.get('lic',22)):
                acc+=cv2.remap(rnd,X,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP);a=cv2.remap(du.astype(np.float32),X,Y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);b=cv2.remap(dv.astype(np.float32),X,Y,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REPLICATE);X=(X+sg*a)%HN[1];Y=np.clip(Y+sg*b,0,HN[0]-1)
        acc=(acc-acc.mean())/acc.std();clump=GF(acc,(3,3),mode=('nearest','wrap'));clump/=clump.std();val=.50+.17*acc+.13*clump;val*=np.interp(s_,[0,.10,.4,.75,1],[.55,.72,.95,1.12,1.05]);val=np.clip(val,.05,1.35)
        sheen=np.exp(-((s_-.62)/.13)**2)*np.clip(np.cos(tr)*.4+.6,0,1)*np.clip(.6+.5*acc,0,2)*h.get('sheen',.30);rgb=np.clip(hc*val[...,None]*1.9+sheen[...,None]*np.array([.20,.22,.26]),0,1)
        # alpha: ragged hem
        jag=GF(rng.standard_normal((1,HN[1])),(0,1.2),mode='wrap');jag/=jag.std();al=((s_-.012-h.get('jag',.02)*(jag+1.2))>0).astype(float);ima=np.concatenate([rgb,al[...,None]],-1)
        # tufts: tapered cards along the flow that break the outline
        tf=h.get('tufts',0);cp=[];cu=[];ct=[];rq=np.random.default_rng(5);strip=np.zeros((64,512,4));
        for k in range(16):   # sixteen lock pictures 32 px wide
            for q in range(34):
                x0=4+rq.random()*24;x1=16+(x0-16)*rq.uniform(.0,.6)+rq.uniform(-3,3);L=rq.uniform(.55,1.);n_=64;yy_=np.arange(int(64*L));xv=x0+(x1-x0)*(yy_/64)**1.4;c_=hc*rq.uniform(.55,1.55)*1.25
                for y_,x_ in zip(yy_,xv):
                    xi=int(x_);wd=1 if y_>40 else 2;strip[63-y_,k*32+max(0,xi):k*32+min(32,xi+wd)]=[*np.clip(c_*(.75+.5*y_/64),0,1),1]
        full=np.concatenate([ima,strip],0);mc=np.array(spec['hair'][:3])/255.;bl=np.clip((mc.mean()-.22)/.2,0,.62);full[...,:3]=full[...,:3]*(1-bl)+(full[...,:3].mean((0,1),keepdims=True)*.35+mc*.75)*bl;full=np.clip(full,0,1);H_=full.shape[0];cv2.imwrite(f'{A}hair_{key}.png',(full[...,[2,1,0,3]]*255).astype('uint8'));huv=[(u*(1-1/512)+.5/512,w*(256-1)/H_+.5/H_) for u,w in huv]
        PS=[]
        for k in range(tf):
            i=rq.integers(0,nt);j=int(np.clip(rq.normal(h.get('tj',6),2.4),2,nr_-1));t=ths[i]
            if abs(t)>h.get('tmax',150):continue
            a=j*W+i;p=HP[a];nn=np.cross(HP[a+1]-p,HP[a+W]-p) if j<nr_ else np.array([0,1.,0]);nn=nn/(np.linalg.norm(nn)+1e-9);nn=nn if nn@(p-C0)>0 else -nn
            fl=np.array([fx[0],.0,fx[1]]) if j>4 else np.array([.15*np.sign(t),-.9,-.35]);fl=fl/np.linalg.norm(fl);fl=fl+rq.normal(0,.28,3);fl-=nn*(fl@nn);fl/=np.linalg.norm(fl);sd=np.cross(fl,nn);L=h.get('tl',.030)*rq.uniform(.7,1.3);w=h.get('tw',.011)*rq.uniform(.8,1.3);lift=h.get('lift',.5)*rq.uniform(.3,1.);b=len(cp);pic=rq.integers(0,16)
            for m_ in range(4):
                q=m_/3;c_=p-nn*.004+fl*L*q+nn*L*lift*q*(1-.55*q);w_=w*(1-.55*q)
                for sg in(-1,1):cp.append(c_+sd*sg*w_/2);cu.append(((pic*32+16+sg*14.5)/512,(256+63.5-62*q)/H_))
            for m_ in range(3):e=b+m_*2;ct+=[(e,e+1,e+3),(e,e+3,e+2)]
        b=len(HP);allp=np.concatenate([HP]+([np.array(cp)] if cp else []));allt=ht+[(x+b,y+b,z+b) for x,y,z in ct]
        hs={spec.get('hname','own'):dict(p=np.round(allp+keep['off'],4).ravel().tolist(),uv=np.round(np.array(huv+cu),4).ravel().tolist(),t=[int(i) for t in allt for i in t],jag=1)}
    r=dict(n=out['n'].ravel().tolist(),o=out['o'].ravel().tolist(),uv=np.round(UV,5).ravel().tolist(),t=T_.ravel().tolist(),hair=hs,nf=np.where(np.isin(kind,['t','w','l','r']))[0].tolist(),hairc=spec['hair'],hairtex=1,tone=list(spec['tone']));json.dump(r,open(f'{A}head_{key}.json','w'));print(key,'verts',len(I),'tris',len(T_),{k:round(float(q),3) for k,q in out['meas'].items()},'hair',{k:len(q['t'])//3 for k,q in hs.items()});return r
def tuck(key):
    """skull vertices that reach through the hair volume go just under it (they are never seen)"""
    f=f'{A}head_{key}.json';h=json.load(open(f));n=0
    if 'own' not in h['hair']:return
    H=np.array(h['hair']['own']['p']).reshape(-1,3);T=np.array(h['hair']['own']['t']).reshape(-1,3);nh=49*14;T=T[(T<nh).all(1)];c=H[:nh].mean(0);a,e1,e2=H[T[:,0]],H[T[:,1]]-H[T[:,0]],H[T[:,2]]-H[T[:,0]]
    for ex in 'no':
        P=np.array(h[ex]).reshape(-1,3)
        for i in np.where((abs(P[:,0])>.045)&((P[:,1]>c[1]-.066)|((P[:,1]>c[1]-.095)&(P[:,2]<c[2]-.024))))[0]:
            d=P[i]-c;L=np.linalg.norm(d);d=d/L;p=np.cross(d,e2);det=(e1*p).sum(1);t=c-a;u=(t*p).sum(1)/det;q=np.cross(t,e1);v=(q*d).sum(1)/det;s=(e2*q).sum(1)/det;ok=(u>=0)&(v>=0)&(u+v<=1)&(s>0)
            if ok.any() and s[ok].max()-.0065<L<s[ok].max()+.013:P[i]=c+d*(s[ok].max()-.0065);n+=1
        h[ex]=np.round(P,4).ravel().tolist()
    json.dump(h,open(f,'w'));print(key,'tucked',n)
from head2_specs import SP,SMILE
if __name__=='__main__':
    for k in sys.argv[1:]:build(k,SP[k]);tuck(k)
