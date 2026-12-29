"""Low-poly heads with small painted face textures, PS2 style. Source: MakeHuman base mesh, targets and skins (CC0).
A radial grid is ray-cast onto the high-resolution head; colour + soft baked light go into a 128x128 face texture. Heads 0-7 are generic; 8-10 follow the proportions of key players (see CREDITS.md) and can be swapped for generic ones.
Output: assets/head_<n>.json, assets/face_<n>_{n,o}.png (neutral, smiling)"""
import gzip,json,math,os,sys,numpy as np,bpy
from PIL import Image,ImageFilter
from mathutils.bvhtree import BVHTree
from mathutils import Vector
D=os.environ.get('MPFB_DATA','/home/user/makehumancommunity/mpfb2/src/mpfb/data')+'/';MH=os.environ.get('MH_SYS','/tmp/claude-0/s/708839520543/scratchpad/bl/mh/sys')+'/';A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets/')
def loadobj(p):
    V=[];VT=[];F={};U={};g='x'
    for l in open(p):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('vt '):VT.append([float(x) for x in l.split()[1:3]])
        elif l.startswith('g '):g=l.split()[1]
        elif l.startswith('f '):
            q=[p.split('/') for p in l.split()[1:]];F.setdefault(g,[]).append([int(x[0])-1 for x in q]);U.setdefault(g,[]).append([VT[int(x[1])-1] if len(x)>1 and x[1] else (0,0) for x in q])
    return np.array(V),F,U
BV,BF,BU=loadobj(D+'3dobjs/base.obj')
def tgt(name):
    I=[];X=[]
    for l in gzip.open(D+'targets/'+name+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#':I.append(int(p[0]));X.append([float(x) for x in p[1:]])
    return np.array(I,int),np.array(X,float).reshape(-1,3)
EAR=set();ed=D+'targets/ears/'
for f in os.listdir(ed):
    if 'scale' in f and f.endswith('.gz'):EAR|=set(tgt('ears/'+f[:-10])[0].tolist())
X='expression/units/caucasian/'
MOUTH={'n':[], 'o':[(X+'mouth-corner-puller',.55),(X+'mouth-upward-retraction',.20),(X+'eyebrows-left-up',.25),(X+'eyebrows-right-up',.25)]}
SK={'cau':'young_caucasian_male/young_lightskinned_male_diffuse.png','cau2':'young_caucasian_male2/','asi':'young_asian_male/young_lightskinned_male_diffuse3.png','afr':'young_african_male/young_darkskinned_male_diffuse.png','mid':'middleage_caucasian_male/'}
def skinimg(k):
    p=MH+'skins/'+SK[k]
    if p.endswith('/'):p+=[f for f in os.listdir(p) if f.endswith('.png')][0]
    return np.asarray(Image.open(p).convert('RGB').resize((2048,2048),Image.LANCZOS)).astype(float)/255
# radial grid (degrees from the front; row 0 = neck base, last = crown)
TH=[0,7,14,23,33,45,60,78,96,118,146,180];TH=[-t for t in TH[1:-1]][::-1]+TH;TH=[-180]+TH
RW=[-.66,-.42,-.22,-.085,.005,.055,.105,.155,.195,.235,.285,.325,.385,.455,.505,.555,.615,.70,.79,.87,.935,.98]
def hairline(th):
    a=abs(th);return float(np.interp(a,[0,20,40,56,66,74,86,96,112,130,150,180],[.815,.825,.805,.74,.60,.44,.40,.50,.36,.22,.13,.09]))
def ell(a,b,c,d,x):return np.interp(x,[a,b,c,d],[0,1,1,0])
def build(n,spec):
    rng=np.random.default_rng(spec.get('seed',n));out={}
    v0=BV.copy()
    def ap(v,name,w):
        I,X_=tgt(name);v[I]+=w*X_
    ap(v0,'macrodetails/universal-male-young-averagemuscle-averageweight',.6);ap(v0,'macrodetails/universal-male-young-maxmuscle-averageweight',.4)
    for r,w in spec['race'].items():ap(v0,f'macrodetails/{r}-male-young',w)
    for t,w in spec.get('t',{}).items():ap(v0,t,w)
    sk=skinimg(spec['skin']);tint=np.array(spec.get('tint',(1,1,1)));hc=np.array(spec['hair'])/255.
    for ex,ts in MOUTH.items():
        v=v0.copy()
        for t,w in ts:ap(v,t,w)
        v=v*.1
        # keep head+neck
        ymin=v[BF['joint-neck'][0]].mean(0)[1]-.045 if 'joint-neck' in BF else 0
        F=[];U=[]
        for f,u in zip(BF['body'],BU['body']):
            if v[f][:,1].min()>ymin-.05 and abs(v[f][:,0]).max()<.17:F.append(f);U.append(u)
        ear=[any(i in EAR for i in f) for f in F]
        head=[k for k in range(len(F)) if not ear[k]]
        hv=v[sorted({i for k in head for i in F[k]})];ytop=hv[:,1].max();fr=hv[(abs(hv[:,0])<.012)]
        nose=fr[fr[:,2].argmax()]
        # chin: lowest front point below the nose that is still far forward
        c=fr[(fr[:,1]<nose[1]-.035)&(fr[:,2]>nose[2]-.045)];ych=c[:,1].min()
        Y=lambda r:ych+r*(ytop-ych)
        VN=np.zeros_like(v)
        for f in F:
            g_=np.cross(v[f[2]]-v[f[0]],v[f[-1]]-v[f[1]])
            for q_ in f:VN[q_]+=g_
        VN/=np.linalg.norm(VN,axis=1)[:,None]+1e-12
        bt=BVHTree.FromPolygons(v.tolist(),[F[k] for k in head]);bte=BVHTree.FromPolygons(v.tolist(),F)
        ut=v[sorted({i for f in BF['helper-upper-teeth'] for i in f})];MC=np.array([0,ut[:,1].min()+.0045,0]);eyes=[];
        for s in 'lr':
            fs=BF[f'helper-{s}-eye'];vi=sorted({i for f in fs for i in f});e=v[vi];c0=(e.max(0)+e.min(0))/2;eyes.append((c0,(e.max(0)-e.min(0)).max()/2))
        ef=[f for s in 'lr' for f in BF[f'helper-{s}-eye']];be=BVHTree.FromPolygons(v.tolist(),ef)
        tf=[f for g in('helper-upper-teeth','helper-lower-teeth') for f in BF.get(g,[])];bte_t=BVHTree.FromPolygons(v.tolist(),tf) if tf else None
        def axis(r):
            y=Y(r);zf=bt.ray_cast(Vector((0,y,.4)),Vector((0,0,-1)));zb=bt.ray_cast(Vector((0,y,-.4)),Vector((0,0,1)));a=zf[0][2] if zf[0] else .05;b=zb[0][2] if zb[0] else -.1;return (a+b)/2
        ar=np.array([-.7,-.4,-.2,.0,.2,.5,.8,.98]);az=np.array([axis(q) for q in ar]);az[3]=(az[2]+az[4])/2
        def cast(th,r,b=bt):
            a=math.radians(th);o=Vector((0,Y(r),float(np.interp(r,ar,az))));d=Vector((math.sin(a),0,math.cos(a)));h=b.ray_cast(o+d*.25,-d,.25)
            return (np.array(h[0]),np.array(h[1]),h[2]) if h[0] else (None,None,None)
        def radius(th,r):
            h=cast(th,r)[0]
            if h is None or (72<abs(th)<122 and .22<r<.66):   # skip the hole left by the ear
                s=1 if th>=0 else -1;a,b=cast(s*70,r)[0],cast(s*124,r)[0];o=np.array([0,Y(r),np.interp(r,ar,az)]);ra=np.linalg.norm(a-o) if a is not None else .07;rb=np.linalg.norm(b-o) if b is not None else .07;return float(np.interp(abs(th),[70,124],[ra,rb]))
            return float(np.linalg.norm(h-np.array([0,Y(r),np.interp(r,ar,az)])))
        # dense radius map; the sides and the back are smoothed (no ear bumps), the neck narrows into the collar
        gt=np.arange(-180,181,6.);gr=np.linspace(-.70,.995,58);RG=np.array([[radius(t_,r_) for t_ in gt] for r_ in gr])
        from scipy.ndimage import gaussian_filter as GF_;SM=GF_(RG,(2.6,2.4),mode=('nearest','wrap'));ws=np.clip((abs(gt)-46)/26,0,1)[None]*np.clip((.86-gr)/.12,0,1)[:,None];RG=RG*(1-ws)+SM*ws
        nk=np.interp(gr,[-.70,-.42,-.20,-.09],[.050,.0505,.0545,.30])[:,None];RG=np.minimum(RG,nk*spec.get('neck',1.))
        if ex=='n':RG0=RG
        else:mz=np.clip((34-abs(gt))/8,0,1)[None]*np.clip((.36-gr)/.05,0,1)[:,None]*np.clip((gr+.03)/.03,0,1)[:,None];RG=np.where(mz>0,np.maximum(RG,RG0-.0035*mz),RG)
        from scipy.interpolate import RegularGridInterpolator as RI;RF=RI((gr,gt),RG,bounds_error=False,fill_value=None);
        if ex=='n':RF0=RF
        radius=lambda th,r:float(RF((min(.995,max(-.70,r)),th)))
        pt=lambda th,r,k=0.:np.array([math.sin(math.radians(th))*(radius(th,r)+k),Y(r),np.interp(r,ar,az)+math.cos(math.radians(th))*(radius(th,r)+k)])
        P=[];uv=[];tri=[]
        uth=lambda th:.5+math.copysign(float(np.interp(abs(th),[0,45,90,180],[0,.24,.385,.5])),th)
        urw=lambda r:1-float(np.interp(r,[-.66,-.08,.0,.80,1.02],[.0,.13,.17,.85,1.]))
        nc=len(TH)
        RW2=RW[:4]+[RW[3]]+RW[4:]
        for q_,r in enumerate(RW2):   # neck rows use the right half of the texture twice (the left corner holds the ear)
            for th in TH:P.append(pt(th,r));u_=uth(th);uv.append((max(u_,1-u_) if q_<4 else u_,urw(r)))
        P.append(np.array([0,ytop+.001,np.interp(1.,ar,az)]));uv.append((.5,.0))
        for i in range(len(RW2)-1):
            for j in range(nc-1):a=i*nc+j;tri+=[(a,a+1,a+nc+1),(a,a+nc+1,a+nc)]
        q=(len(RW2)-1)*nc
        for j in range(nc-1):tri.append((q+j,q+j+1,len(P)-1))
        # ears: outline ring + inner point
        ei=[i for i in EAR if v[i][0]>0 and abs(v[i][1]-Y(.42))<.05 and abs(v[i][0])>.05];E_=v[ei];ec=(E_.max(0)+E_.min(0))/2;eh=(E_.max(0)-E_.min(0))/2*np.array([1,.74,.62])
        for s in(1,-1):
            b=len(P);n0=9
            for k in range(n0):
                a=2*math.pi*k/n0;p=np.array([0,ec[1]+.004+eh[1]*.86*math.cos(a)*(1 if math.cos(a)>0 else .92),ec[2]+eh[2]*.9*math.sin(a)*(.62 if math.cos(a)<-.3 else 1.)-.012]);back=max(0,(ec[2]-p[2])/eh[2]);base=radius(96,.40);p[0]=s*(base+.015*back+.001)
                P.append(p);uv.append((.035+.03*math.sin(a)*s,.93-.055*math.cos(a)))
            P.append(np.array([s*(radius(96,.40)+.004),ec[1],ec[2]+eh[2]*.15]));uv.append((.035,.93))
            for k in range(n0):t=(b+k,b+(k+1)%n0,b+n0);tri.append(t if s<0 else t[::-1])
            for k in range(n0):   # back side
                P.append(P[b+k]*np.array([1,1,1])+np.array([-.012*s,0,.004]));uv.append((.035,.99))
            for k in range(n0):
                a_,b_,c_,d_=b+k,b+(k+1)%n0,b+n0+1+(k+1)%n0,b+n0+1+k;tri+=[(a_,b_,c_),(a_,c_,d_)] if s>0 else [(c_,b_,a_),(d_,c_,a_)]
        P=np.array(P)
        # ---- texture
        N=128;ss=2;T=np.zeros((N*ss,N*ss,3));inv_u=lambda u:math.copysign(float(np.interp(abs(u-.5),[0,.24,.385,.5],[0,45,90,180])),u-.5);inv_v=lambda w:float(np.interp(1-w,[.0,.13,.17,.85,1.],[-.66,-.08,.0,.80,1.02]))
        light=np.array([0,.72,.69]);dirs=[]
        for k in range(18):
            z=1-(k+.5)/18;a=k*2.39996;q=math.sqrt(1-z*z);dirs.append((q*math.cos(a),q*math.sin(a),z))
        MT={};brow_y=Y(.605);lip=spec.get('lip',(.72,.42,.38))
        for yi in range(N*ss):
            r=inv_v((yi+.5)/(N*ss))
            for xi in range(N*ss):
                th=inv_u((xi+.5)/(N*ss));p,nn,fi=cast(th,min(r,.995),bte)
                if p is None:p=pt(th,min(r,.995));nn=np.array([math.sin(math.radians(th)),0,math.cos(math.radians(th))]);fi=None
                col=None
                a=math.radians(th);o=Vector((0,Y(min(r,.995)),float(np.interp(r,ar,az))));d=Vector((math.sin(a),0,math.cos(a)));he=be.ray_cast(o+d*.25,-d,.25)
                if he[0] and abs(th)<48 and (np.array(he[0])-np.array(o)).dot(np.array(d))>(p-np.array(o)).dot(np.array(d))-.0008:
                    e=np.array(he[0]);c0,rd=min(eyes,key=lambda q:np.linalg.norm(q[0]-e));lk=e-c0;rr=math.hypot(lk[0],lk[1]+.0005)/rd
                    col=np.array([.76,.73,.70]) if rr>.50 else np.array(spec.get('iris',(.23,.14,.09))) if rr>.22 else np.array([.03,.03,.03])
                    if .44<rr<.52:col=np.array([.12,.09,.08])
                    if math.hypot(lk[0]/rd-.16,lk[1]/rd-.18)<.13:col=np.array([1.,1,1])
                    col=col*(1-.45*max(0,lk[1]/rd*1.6));sh=.92
                else:
                    if fi is not None and fi<len(F):
                        pp=v[F[fi]];uu=np.array(U[fi]);w=1/(np.linalg.norm(pp-p,axis=1)+4e-4)**1.5;w/=w.sum();t=(uu*w[:,None]).sum(0);n_=(VN[F[fi]]*w[:,None]).sum(0);nn=n_ if n_@nn>0 else -n_;col=sk[min(2047,int((1-t[1])*2047)),min(2047,int(t[0]*2047))].copy()
                    else:col=sk[620,1024].copy()
                    col=col**1.05*tint
                    inside=0
                    if ex=='o' and abs(th)<40:
                        mx,my,hw=p[0],p[1]-MC[1],spec.get('mouthw',.0255);q_=1-(mx/hw)**2;top=.0030*(mx/hw)**2+.0012;bot=top-.0135*max(0,q_)**.75
                        if q_>0 and bot<my<top:inside=1;f2=(top-my)/(top-bot+1e-6);col=np.array([.20,.07,.07]) if f2>.70 or f2<.07 or abs(mx)>hw*.93 else np.array([.93,.90,.85])*(1-.30*(abs(mx)/hw)**3)*(.80 if (abs(mx)%.0062)<.0007 else 1)
                        elif q_>-.25:
                            e_=min(abs(my-top),abs(my-bot))
                            if e_<.0052:lw=(1-e_/.0052)*.75;col=col*(1-lw)+np.array(spec.get('lipc',(.74,.42,.38)))*lw
                    nv=nn/np.linalg.norm(nn);
                    if (yi%2==0 and xi%2==0) or (xi==0):
                        t0=Vector(np.cross(nv,[0.,1,.01]));t0.normalize();t1=Vector(nv).cross(t0);hit=0
                        for dx,dy,dz in dirs:
                            g=t0*dx+t1*dy+Vector(nv)*dz
                            if bte.ray_cast(Vector(p)+Vector(nv)*.0015,g,.05)[0]:hit+=1
                        ao=1-hit/len(dirs)
                        AO=ao
                    sh=(.74+.25*max(0,float(nv@light)))*(.66+.34*AO**.8) if not inside else .92
                    f_=r
                    # painted brow, lashes line, lips, stubble, scalp
                    ex_=min(eyes,key=lambda q:abs(q[0][0]-p[0]))[0];dx=(p[0]-ex_[0])*(1 if ex_[0]>0 else -1)   # + = outwards
                    if abs(th)<52:
                        by=ex_[1]+.0205+spec.get('bh',0)+.0045*(1-((dx-.004)/.022)**2);bw=np.interp(dx,[-.021,-.015,.012,.026],[0,1,.75,0])*spec.get('bw',.0052);bb=max(0,1-abs(p[1]-by)/(bw+1e-6)) if bw>.0003 else 0;bb=min(1,bb*1.9)*spec.get('bk',.8)*(.8+.2*rng.random());col=col*(1-bb)+hc*.55*bb
                        ld=p-ex_;rl=math.hypot(ld[0]/.0175,(ld[1]-.001)/.0085);lk_=np.interp(rl,[.7,.95,1.25],[0,.55,0])*(1 if ld[1]>0 else .35);col=col*(1-lk_)+np.array([.10,.06,.05])*lk_
                    st=spec.get('stub',0)*ell(-.10,.0,.24,.33,r)*np.interp(abs(th),[0,60,88],[1,1,0])*(0.75+.5*rng.random());st*=float(np.interp(math.hypot(p[0]/.026,(r-.195)/.045),[.8,1.25],[0,1]));col=col*(1-st)+(col*.35+hc*.12)*st
                    hl=hairline(th);hm=np.clip((r-hl)/.035,0,1)*spec.get('scalp',1.)*(.85+.3*rng.random());hm=min(1,hm);col=col*(1-hm)+(hc*(.55+.5*rng.random()))*hm
                T[yi,xi]=np.clip(col,0,1)**(1/1.0)*sh*1.12
        im=Image.fromarray((np.clip(T,0,1)*255).astype('uint8')).resize((N,N),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1,60,0))
        # ear patch (lower left corner, unused neck back)
        px=np.asarray(im).astype(float).copy();cheek=.93*px[int(N*.42):int(N*.50),int(N*.60):int(N*.66)].reshape(-1,3).mean(0)
        for y in range(int(N*.86),N):
            for x in range(0,int(N*.075)):dd=math.hypot((x/N-.035)/.03,(y/N-.93)/.055);px[y,x]=cheek*(np.interp(dd,[0,.35,.6,.8,1.,1.2],[.42,.55,.80,1.05,.92,.7]))*np.array([1.03,.95,.93])
        im=Image.fromarray(np.clip(px,0,255).astype('uint8')).quantize(256,method=Image.MEDIANCUT,dither=Image.NONE).convert('RGB');im.save(f'{A}face_{n}_{ex}.png')
        O=np.array([0,Y(-.02)+.0,np.interp(.2,ar,az)-.0]);nb=np.array([0,1.487,-.022]);h_=1.795-(ytop-Y(-.66))   # place so that the crown is at 1.80
        off=np.array([0,1.790-spec.get('drop',0)-ytop,-.018-np.interp(-.45,ar,az)]);out[ex]=np.round(P+off,4)
        if ex=='n':
            # hair shells
            shells={}
            for st,(t0,t1,low,jag,lump) in HAIR.items():
                hp=[];hu=[];ht=[];S_=[0,.10,.26,.45,.65,.84,1.0];cols=TH
                for j,s in enumerate(S_):
                    for th in cols:
                        h0=hairline(th)+low(th);r=h0+(.985-h0)*s;k=(t0+(t1-t0)*min(1,s*1.5))*(1+lump*(((int(abs(th+400)*7.3)+j*5)%7)/7-.5)*(1.6 if lump<.6 else .8));k=k*(.35 if j==0 and jag==0 else 1.)
                        hp.append(pt(th,min(r,.985),k)+np.array([0,(k*.75)*s,0]));hu.append(((th+180)/360*2,1-s*.98 if s<1 else .02))
                hp.append(np.array([0,ytop+t1*(1.32 if st=='shag' else 1.0),np.interp(1.,ar,az)]));hu.append((.5,.0))
                for i in range(len(S_)-1):
                    for j in range(len(cols)-1):a=i*len(cols)+j;ht+=[(a,a+1,a+len(cols)+1),(a,a+len(cols)+1,a+len(cols))]
                q=(len(S_)-1)*len(cols)
                for j in range(len(cols)-1):ht.append((q+j,q+j+1,len(hp)-1))
                if st=='shag':   # loose curls breaking the outline: small three-sided wisps
                    rq=np.random.default_rng(11);ga=2.39996
                    for w_ in range(74):
                        r_=.30+.66*((w_+.5)/74)**.8;th_=((w_*ga*180/math.pi)%360)-180
                        if abs(th_)<58 and r_<.86 or hairline(th_)+low(th_)>r_-.02:continue
                        k_=t0+(t1-t0)*min(1,(r_-.3)*2.2);b0=pt(th_,min(r_,.97),k_*.80)+np.array([0,k_*.55*max(0,(r_-.5)*2),0]);cn=np.array([0,Y(.55),np.interp(.55,ar,az)]);nm_=b0-cn;nm_/=np.linalg.norm(nm_)
                        tg_=np.cross(nm_,[0,1,.01]);tg_/=np.linalg.norm(tg_)+1e-9;up_=np.cross(tg_,nm_);sd_=rq.choice([-1,1])*rq.uniform(.4,1.);dr=nm_*rq.uniform(.55,.95)+tg_*sd_+up_*rq.uniform(-.9,.35);dr/=np.linalg.norm(dr);rb=rq.uniform(.013,.020);ln_=rq.uniform(.022,.036)
                        i0=len(hp);e1=np.cross(dr,nm_);e1/=np.linalg.norm(e1)+1e-9;e2=np.cross(dr,e1);uu=rq.random()
                        for a_ in range(3):an_=a_*2.0944;hp.append(b0+rb*(math.cos(an_)*e1+math.sin(an_)*e2)-nm_*.006);hu.append((uu+a_*.05,.55))
                        hp.append(b0+dr*ln_);hu.append((uu+.05,.30))
                        for a_ in range(3):ht.append((i0+a_,i0+(a_+1)%3,i0+3))
                shells[st]=dict(p=np.round(np.array(hp)+off,4).ravel().tolist(),uv=np.round(hu,4).ravel().tolist(),t=[i for t in ht for i in t],jag=jag)
            out['hair']=shells
    print(n,'verts',len(P),'tris',len(tri),'neck y',(Y(-.66)+off[1]).round(3),flush=True)
    return dict(n=out['n'].ravel().tolist(),o=out['o'].ravel().tolist(),uv=np.round(uv,4).ravel().tolist(),t=[i for t in tri for i in t],hair=out['hair'],hairc=spec['hair'],tone=(np.array(Image.open(f'{A}face_{n}_n.png').convert('RGB'))[60:72,40:52].reshape(-1,3).mean(0)).round().tolist())
Z=lambda th:0.
HAIR={ # thickness low/high (m), hairline shift, jagged alpha hem, lumpiness
 'crop':(.004,.009,Z,0,.25),'short':(.008,.020,Z,0,.35),'side':(.010,.030,lambda th:-.03*(abs(th)<40),0,.30),
 'shag':(.026,.050,lambda th:float(np.interp(th,[-180,-140,-100,-70,-52,-38,-24,-8,8,24,40,54,70,100,140,180],[-.24,-.25,-.24,-.12,-.19,-.17,-.07,.0,-.03,-.10,-.17,-.20,-.12,-.24,-.25,-.24])),1,.95),
 # heavy straight fringe down to the brows, ears covered, long at the neck
 'bowl':(.013,.030,lambda th:float(np.interp(abs(th),[0,20,40,52,62,80,100,125,180],[-.165,-.17,-.18,-.20,-.27,-.06,-.12,-.30,-.30])),1,.22),
 'buzz':(.0025,.005,Z,0,.1),
 'curl':(.018,.032,lambda th:float(np.interp(abs(th),[0,50,90,180],[-.02,-.02,-.05,-.05])),0,.75)}
SP=[dict(race={'asian':1.},skin='asi',hair=(30,24,22),tint=(1.0,.98,.94),t={'head/head-oval':.4},bh=.001),
 dict(race={'caucasian':1.},skin='cau',hair=(74,50,32),stub=.35,t={'head/head-square':.4}),
 dict(race={'african':1.},skin='afr',hair=(22,18,16),iris=(.12,.07,.05),tint=(.95,.92,.9)),
 dict(race={'caucasian':1.},skin='cau',hair=(28,22,20),stub=.65,t={'head/head-rectangular':.6,'nose/nose-greek-incr':.4},iris=(.18,.12,.08)),
 dict(race={'caucasian':1.},skin='cau',hair=(150,112,66),t={'head/head-round':.5},iris=(.25,.36,.45),bk=.6,tint=(1.04,1.,.98)),
 dict(race={'african':.7,'caucasian':.3},skin='afr',hair=(26,20,18),tint=(1.18,1.14,1.1),t={'head/head-oval':.4},iris=(.14,.08,.05)),
 dict(race={'caucasian':1.},skin='cau',hair=(120,62,30),t={'head/head-invertedtriangular':.5},bk=.6,iris=(.28,.36,.30),tint=(1.05,.97,.94)),
 dict(race={'asian':.5,'caucasian':.5},skin='asi',hair=(44,32,26),stub=.25,t={'head/head-diamond':.4})]
E2=lambda n,w:{f'eyes/{s}-eye-{n}':w for s in 'lr'}
C2=lambda n,w:{f'cheek/{s}-cheek-{n}':w for s in 'lr'}
# key players: proportions measured by eye from openly licensed photographs (credits in CREDITS.md); the face itself is modelled and painted here, no photo pixels are used
SP+=[dict(name='park',race={'asian':1.},skin='asi',hair=(24,20,20),tint=(1.05,.985,.90),bh=.0015,bk=.55,bw=.0044,iris=(.14,.09,.06),lid=.8,
  t={'head/head-rectangular':.40,'head/head-scale-vert-incr':.10,'head/head-scale-horiz-incr':.75,'mouth/mouth-scale-horiz-incr':.35,**E2('height1-decr',.45),**E2('height2-decr',.50),**E2('height3-decr',.45),**E2('epicanthus-in',.6),**E2('trans-out',.25),**E2('eyefold-down',.15),**E2('corner2-up',.6),**C2('bones-incr',.80),**C2('volume-decr',.10),
     'nose/nose-width3-incr':.30,'nose/nose-width2-incr':.20,'nose/nose-scale-vert-incr':.10,'mouth/mouth-upperlip-height-incr':.10,'mouth/mouth-lowerlip-height-incr':.15,'mouth/mouth-trans-forward':.10,'chin/chin-width-incr':.35,'chin/chin-height-decr':.55,'chin/chin-prominent-decr':.2}),
 dict(name='saha',race={'african':1.},skin='afr',hair=(20,17,16),tint=(1.12,1.06,1.0),iris=(.12,.08,.05),bw=.0046,bk=.75,stub=.25,
  t={'head/head-oval':.6,'head/head-scale-vert-incr':.2,**C2('volume-decr',.35),**C2('bones-incr',.3),'nose/nose-width3-decr':.25,'nose/nose-scale-vert-incr':.2,'chin/chin-height-incr':.2,'chin/chin-width-decr':.2}),
 dict(name='rooney',race={'caucasian':1.},skin='cau2',hair=(56,38,28),tint=(1.10,.98,.94),iris=(.30,.40,.50),bw=.0042,bk=.55,bh=-.0012,stub=.22,neck=1.04,drop=.010,
  t={'head/head-square':.45,'head/head-round':.45,'head/head-scale-vert-decr':.05,**C2('volume-incr',.45),**E2('height2-decr',.35),**E2('trans-in',.15),'forehead/forehead-scale-vert-incr':.2,'nose/nose-width3-incr':.25,'nose/nose-volume-incr':.15,'mouth/mouth-scale-horiz-decr':.15,'chin/chin-width-incr':.55,'chin/chin-height-decr':.10,'chin/chin-prominent-incr':.25})]
if __name__=='__main__':
    n=int(sys.argv[1]);json.dump(build(n,SP[n]),open(f'{A}head_{n}.json','w'))
