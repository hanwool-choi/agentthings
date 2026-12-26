"""Simulate one actor for its whole range. usage: people5.py <who> [--fast]  (--fast: no cloth solve, garments skinned)"""
import sys,os,time;EP='/tmp/claude-0/s/708839520543/scratchpad/ep/';sys.path.insert(0,EP);import bpy;bpy.ops.wm.read_factory_settings(use_empty=True)
import act;from human5 import *
S=MH+'skins/';RED=(.40,.010,.016);BLK=(.017,.017,.019);WHT=(.70,.70,.69);BLU=(.014,.040,.33);NVY=(.020,.024,.036)
bt=lambda up,ac,st=(.6,.6,.58),pl=(.02,.02,.022):dict(up=up,ac=ac,pl=pl,stud=st,lace=tuple(.85*c+.05 for c in ac))
def red(skin,boot):return dict(skin=S+skin,shirt=RED,trim=WHT,shorts=BLK,socks=BLK,band=(-.452,.012,WHT),sleeve=RED,boot=boot)
def blue(skin,boot):return dict(skin=S+skin,shirt=BLU,trim=WHT,shorts=WHT,socks=WHT,band=(-.452,.014,BLU),sleeve=BLU,boot=boot)
F_=lambda *a:list(a)
YC='young_caucasian_male/young_lightskinned_male_diffuse.png';YC2='young_caucasian_male/young_lightskinned_male_diffuse2.png';MC='middleage_caucasian_male/middleage_lightskinned_male_diffuse.png';AF='young_african_male/young_darkskinned_male_diffuse.png';YA='young_asian_male/young_lightskinned_male_diffuse3.png'
if not os.path.exists(S+YC2):YC2=YC
def make(w):
    if w=='hero':return Human5('p_hero',red(YA,bt((.62,.62,.60),(.02,.02,.022))),{'asian':1},mus=.6,nohead=True,long=True,knit=True,skinval=.92)
    if w=='mate':return Human5('p_mate',red(AF,bt((.02,.02,.022),(.6,.6,.58))),{'african':1},mus=.7,long=True,seed=5,skinval=.95,face=F_(('head/head-oval',.4),('nose/nose-width1-incr',.3)))
    if w=='mat2':return Human5('p_mat2',red(AF,bt((.02,.02,.022),(.6,.6,.58))),{'african':1},mus=.7,long=True,seed=5,skinval=.95,face=F_(('head/head-oval',.4),('nose/nose-width1-incr',.3)))
    if w=='pal':return Human5('p_pal',red(YC,bt((.60,.60,.58),(.02,.03,.12))),{'caucasian':1},mus=.75,seed=7,skinval=.74,skinsat=1.05,hairc=(.045,.021,.009),face=F_(('head/head-square',.35),('chin/chin-width-incr',.3),('nose/nose-hump-decr',.4)))
    if w=='def1':return Human5('p_def1',blue(MC,bt((.02,.02,.022),(.6,.6,.58))),{'caucasian':1},mus=.75,long=True,seed=8,skinval=.92,hairc=(.05,.028,.014),face=F_(('head/head-rectangular',.5)))
    if w=='def2':return Human5('p_def2',blue(YC,bt((.02,.02,.022),(.55,.08,.03))),{'caucasian':1},mus=.6,seed=9,skinval=.88,hairc=(.10,.048,.020),face=F_(('head/head-oval',.7),('nose/nose-hump-incr',.3)))
    if w=='def3':return Human5('p_def3',blue(AF,bt((.55,.55,.53),(.02,.02,.022))),{'african':.8,'caucasian':.2},mus=.7,long=True,seed=10,skinval=1.05,face=F_(('head/head-round',.4)))
    if w=='gk':
        k=dict(skin=S+YC,shirt=NVY,pat=((.036,.042,.062),(.012,.014,.022)),trim=(.13,.135,.15),shorts=NVY,socks=NVY,boot=bt((.02,.02,.022),(.6,.6,.58)))
        return Human5('p_gk',k,{'caucasian':.85,'african':.15},mus=.62,long=True,gloves=(.27,.28,.29),seed=3,skinval=.90,skinsat=1.05,leghair=True,face=F_(('head/head-oval',.5),('nose/nose-hump-incr',.4),('chin/chin-width-incr',.4)))
def frames(w,H,PR=20):
    """list of posed dicts (pre-roll blends in from the rest pose), direction tracks smoothed"""
    a=act.A[w];f0,f1=act.RANGE[w];L=[a.at(f) for f in range(f0,f1+1)];ks=sorted(set().union(*[set(q['dirs']) for q in L]));T=np.stack([[q['dirs'].get(k,(0,0,1)) for k in ks] for q in L]);p=np.pad(T,((1,1),(0,0),(0,0)),'edge');T=(p[:-2]+2*p[1:-1]+p[2:])/4;T/=np.linalg.norm(T,axis=2,keepdims=True)
    for q,t in zip(L,T):q['dirs']=dict(zip(ks,t))
    v=np.array([L[1]['x']-L[0]['x'],L[1]['y']-L[0]['y']]);rest={k:np.array((H.L[H.idx[k]].to_3x3()@Vector((0,1,0))).normalized()) for k in ks if k in H.idx};pre=[]
    for i in range(PR):
        u=act.sm(0,PR-5,i);q=dict(L[0]);q['dirs']={k:act.nz(rest[k]*(1-u)+L[0]['dirs'][k]*u) for k in rest};q['x']=L[0]['x']-v[0]*(PR-i);q['y']=L[0]['y']-v[1]*(PR-i);q['curl']=[c*u for c in q['curl']];pre.append(q)
    return pre,L
def look_local(H,q,f,w):
    b=act.ball(f) if w not in('pal','mat2') else act.A['hero'].pos(f)+np.array([0,0,1.62]);W=Quaternion((0,0,1),q['yaw'])@Quaternion((0,1,0),q['roll'])@Quaternion((1,0,0),q['pitch']);return W.inverted()@(Vector(b)-Vector((q['x'],q['y'],1.)))
if __name__=='__main__':
    w=sys.argv[1];fast='--fast' in sys.argv;t0=time.time();H=make(w);print('built',round(time.time()-t0),flush=True);pre,L=frames(w,H);f0,f1=act.RANGE[w];sc=bpy.context.scene;vl=bpy.context.view_layer
    gn={g['o'].name for g in H.garments};obs=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==H.arm and o is not H.col and o.name not in gn];gs=H.garments;OUT=f'{EP}d/{w}'+('_f' if fast else os.environ.get('SUF',''))
    nf=len(L);mm={};hd=[];B=[];SK={i:[] for i in range(len(gs))}
    step=[('p',q) for q in pre]*(0 if fast else 1)+[(i,q) for i,q in enumerate(L)]
    for i,q in step:
        lk=None if i=='p' else look_local(H,q,f0+i,w)
        if i!='p':H.face(dict(q['face'],blink=1. if (f0+i)%61 in(20,21) and w not in('gk','pal','mat2') else 0.))
        M,W=H.setpose(q,lk);vl.update();dg=bpy.context.evaluated_depsgraph_get()
        if not fast:
            B.append(verts(H.col,dg))
            for k,g in enumerate(gs):SK[k].append(verts(g['o'],dg))
        if i!='p':
            for o in obs+([g['o'] for g in gs] if fast else []):
                v=verts(o,dg)
                if o.name not in mm:mm[o.name]=np.lib.format.open_memmap(f'{OUT}.{o.name}.npy','w+','f4',(nf,*v.shape))
                mm[o.name][i]=v
            hd.append(np.array(W@M[H.idx['head']]))
    print('posed',round(time.time()-t0),nf,flush=True);np.save(OUT+'.head.npy',np.array(hd))
    if not fast:
        import struct;H.col.data.calc_loop_triangles();bt_=np.array([t.vertices[:] for t in H.col.data.loop_triangles],'i');B=np.stack(B);done={};N0=len(pre)
        for k,x in enumerate(gs):
            b=B;t=bt_;nm=x['o'].name.split('_')[-1]
            for u in x['under'] or ():
                if u in done:z=done[u];t=np.concatenate([t,z[1]+b.shape[1]]);b=np.concatenate([b,z[0]],1)
            K=np.stack(SK[k]);p=f'{EP}d/c_{w}_{nm}'
            with open(p+'.in','wb') as f:
                f.write(struct.pack('5i',K.shape[1],len(x['tri']),b.shape[1],len(t),len(K)))
                for a in(x['rest'],x['tri'],x['pin'],x['md'],t,x['quad'],K,b):f.write(np.ascontiguousarray(a).tobytes())
            r=subprocess.run([BL+'cloth',p+'.in',p+'.out','12','4','.004',str(x['ex']),'.55'],capture_output=True,text=True);print(r.stdout.strip(),nm,round(time.time()-t0),flush=True)
            o=np.fromfile(p+'.out','f').reshape(len(K),-1,3);done[nm]=(o,x['tri']);np.save(f"{OUT}.{x['o'].name}.npy",o[N0:]);os.remove(p+'.in');os.remove(p+'.out')
    M,W=H.setpose(L[0]);H.face(L[0]['face']);vl.update();dg=bpy.context.evaluated_depsgraph_get();keep=[]
    for o in obs:
        me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.name='M_'+o.name;k=bpy.data.objects.new('K_'+o.name,me);k['src']=o.name;keep.append(k)
    for g in gs:o=g['o'];me=o.data.copy();k=bpy.data.objects.new('K_'+o.name,me);k['src']=o.name;k['cloth']=1;keep.append(k)
    if 'hair' in H.parts:
        h=H.parts['hair'];rest=H.L[H.idx['head']];k=bpy.data.objects.new('K_'+w+'_hair',h.data);k['rest']=[x for r in rest for x in r];keep.append(k)
    bpy.data.libraries.write(OUT+'.blend',set(keep),fake_user=True);print(w,'done',round(time.time()-t0),nf,{k:v.shape[1] for k,v in mm.items()},flush=True)
