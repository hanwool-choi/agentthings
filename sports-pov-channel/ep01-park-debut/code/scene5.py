"""Night-match scene for ep01. env: OUT dir, FR output-frame list (indices into act.edl()), Q scale, S samples, FAST=1 uses unsolved cloth, LITE=1 no crowd/grass, CAM='x,y,z>tx,ty,tz@srcframe' debug view"""
import sys,os,time,math,random;EP='/tmp/claude-0/s/708839520543/scratchpad/ep/';BL='/tmp/claude-0/s/708839520543/scratchpad/bl/';sys.path[:0]=[EP,BL];os.chdir(BL)
import bpy,numpy as np;from mathutils import Vector,Matrix,Quaternion
import act;bpy.ops.wm.read_factory_settings(use_empty=True)
E=os.environ.get;sc=bpy.context.scene;t0=time.time();log=lambda m:print(f'{time.time()-t0:.0f}s',m,flush=True);LITE=E('LITE')=='1';SX='_f' if E('FAST')=='1' else '';random.seed(4);SXF=lambda w:'_f' if E('FAST')=='1' or not os.path.exists(f'{EP}d/{w}.blend') else '';rng=np.random.default_rng(4)
sc.render.fps=24;sc.frame_start=9;sc.frame_end=11;CF=10;WHO=E('WHO','hero,mate,def1,def2,def3,gk,pal,mat2').split(',')
WHO=[w for w in WHO if os.path.exists(f'{EP}d/{w}{SXF(w)}.blend')]
# ---------- rolling actors: three absolute shape keys (previous, current, next) refilled per output frame
def cub(a,t,ix=None):
    """Catmull-Rom sample of a[(frames),...] at float t (clamped)"""
    n=len(a);t=min(max(t,0),n-1);i=min(int(t),n-2);u=t-i;G=(lambda k:np.asarray(a[k])) if ix is None else (lambda k:np.asarray(a[k])[ix])
    if u<1e-6:return G(i)
    if u>1-1e-6:return G(i+1)
    p0,p1,p2,p3=(G(min(max(k,0),n-1)) for k in(i-1,i,i+1,i+2));return .5*((2*p1)+(p2-p0)*u+(2*p0-5*p1+4*p2-p3)*u*u+(3*p1-p0-3*p2+p3)*u**3)
ACT={}
CL=dict(c1=('mate',lambda t:t+82,88,(-19.5,46.),2.6,0,62),c2=('def1',lambda t:t+84,96,(-16.8,43.5),2.9,0,62),c3=('def1',lambda t:min(196,98+(t-176)*.62),98,(-20.5,37.5),1.2,172,400),c4=('mate',lambda t:min(170,86+(t-190)*.9),88,(-25.5,45.),.35,172,400),c5=('def3',lambda t:min(124,60+(t-172)*.4),66,(-9.5,34.0),2.2,172,400))
for w in WHO+([] if E('NOCL') else [c for c in CL if CL[c][0] in WHO]):
    CX=CL.get(w);wn=w;w=CX[0] if CX else w
    with bpy.data.libraries.load(f'{EP}d/{w}{SXF(w)}.blend') as(q,d):d.objects=[o for o in q.objects if o.startswith('K_')]
    R=dict(o=[],hair=None,h=np.load(f'{EP}d/{w}{SXF(w)}.head.npy'),f0=act.RANGE[w][0],f1=act.RANGE[w][1]);ACT[wn]=R;R['cl']=None
    if CX:R['cl']=CX[1];p_=act.A[w].pos(CX[2]);R['T']=np.array(Matrix.Translation((*CX[3],0))@Matrix.Rotation(CX[4],4,'Z')@Matrix.Translation((-p_[0],-p_[1],0)));R['f0c'],R['f1c']=CX[5],CX[6]
    for o in d.objects:
        sc.collection.objects.link(o)
        if o.type!='MESH':o.rotation_mode='QUATERNION';R['hair']=o;o['ri']=1;R['rest']=Matrix([list(o['rest'])[i:i+4] for i in(0,4,8,12)]).inverted();continue
        part=o['src'].split('_')[-1];far=bool(CX) or w in('def1','def3','mate')
        if (far and part in('teeth','tongue','lash','leghair')) or (CX and part in('laces','studs','strap','undersh')):bpy.data.objects.remove(o);continue
        o.matrix_world=Matrix.Identity(4);o.modifiers.clear();me=o.data;v=np.load(f"{EP}d/{w}{SXF(w)}.{o['src']}.npy",mmap_mode='r');ix=None
        it=(4 if part in('hands','gloves') else 2 if part=='body' and CX else 0) if far else 0
        if it:   # drop subdivision levels on distant figures; surviving vertices index into the solved data
            n0=len(me.vertices);at=me.attributes.new('vid','INT','POINT');at.data.foreach_set('value',np.arange(n0,dtype='i4'));md=o.modifiers.new('d','DECIMATE');md.decimate_type='UNSUBDIV';md.iterations=it;bpy.context.view_layer.update();m2=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));o.modifiers.clear();ix=np.empty(len(m2.vertices),'i4');m2.attributes['vid'].data.foreach_get('value',ix);o.data=me=m2
        if part in('shorts','undersh') and os.path.exists(f'{EP}d/{w}.hide.npz'):   # faces always under the shirt are not drawn
            import bmesh;hd=np.load(f'{EP}d/{w}.hide.npz')[part];hd=hd if ix is None else hd[ix];at=me.attributes.new('vk','INT','POINT');at.data.foreach_set('value',np.arange(len(me.vertices),dtype='i4'));bm=bmesh.new();bm.from_mesh(me);bmesh.ops.delete(bm,geom=[v_ for v_ in bm.verts if hd[v_.index]],context='VERTS');bm.to_mesh(me);bm.free();k_=np.empty(len(me.vertices),'i4');me.attributes['vk'].data.foreach_get('value',k_);ix=k_ if ix is None else ix[k_]
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        for n in'pcn':o.shape_key_add(name=n,from_mix=False)
        sk=me.shape_keys;sk.use_relative=False
        for k in sk.key_blocks:k.interpolation='KEY_LINEAR'
        for i,k in enumerate(sk.key_blocks):sk.eval_time=k.frame;sk.keyframe_insert('eval_time',frame=9+i)
        lay=sk.animation_data.action
        for fc in (lay.fcurves if hasattr(lay,'fcurves') else lay.layers[0].strips[0].channelbags[0].fcurves):
            for kp in fc.keyframe_points:kp.interpolation='LINEAR'
        if o.get('cloth'):m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=1;o.modifiers.new('sol','SOLIDIFY').thickness=.0014
        R['o'].append((o,v,ix))
log('people '+','.join(WHO))
def setkey(o,k,loc=None,rot=None):
    fr=9+k
    if loc is not None:o.location=loc;o.keyframe_insert('location',frame=fr)
    if rot is not None:o.rotation_quaternion=rot;o.keyframe_insert('rotation_quaternion',frame=fr)
def xf(a,X):return a if X is None else a@X[:3,:3].T+X[:3,3]
def actors(t,dt):
    for w,R in ACT.items():
        C=R['cl'];on=(R['f0c']<=t<=R['f1c']) if C else R['f0']<=t<=R['f1'];clk=C or (lambda u:u);X=R.get('T')
        for o,v,ix in R['o']:
            o.hide_render=not on
            if on:
                for k,kb in enumerate(o.data.shape_keys.key_blocks):kb.data.foreach_set('co',xf(cub(v,clk(t+(k-1)*dt)-R['f0'],ix),X).astype('f').ravel())
                o.data.update()
        h=R['hair']
        if h:
            h.hide_render=not on
            if on:
                for k in range(3):m=(Matrix(X.tolist()) if C else Matrix())@Matrix(cub(R['h'],clk(t+(k-1)*dt)-R['f0']).tolist())@R['rest'];setkey(h,k,m.translation,m.to_quaternion())
def mat(n,c,r=.6,spec=.4,em=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=spec
    if em:b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=em
    return m
# ---------- pitch (winter, worn, two mowing tones, cut-up goalmouth)
def grass_mat():
    m=bpy.data.materials.new('g');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.50;b.inputs['Specular IOR Level'].default_value=.40
    geo=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0])
    def M(op,*a):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,x in enumerate(a):
            if isinstance(x,(int,float)):n.inputs[i].default_value=x
            else:L.new(x,n.inputs[i])
        return n.outputs[0]
    def noise(s,d=3,dist=0):
        n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;n.inputs['Distortion'].default_value=dist;L.new(geo.outputs['Position'],n.inputs['Vector']);return n.outputs[0]
    def mix(f,a,c):
        n=N.new('ShaderNodeMix');n.data_type='RGBA';L.new(f,n.inputs[0])
        for i,k in((6,a),(7,c)):
            if isinstance(k,tuple):n.inputs[i].default_value=(*k,1)
            else:L.new(k,n.inputs[i])
        return n.outputs[2]
    cl=lambda v:M('MINIMUM',M('MAXIMUM',v,0.),1.);x,y,z=sp.outputs;no=noise(1.1,8);fi=noise(90);big=noise(.22,4,.8)
    st=cl(M('ADD',M('MULTIPLY',M('SINE',M('MULTIPLY',y,.571)),4.),.5))
    col=mix(st,(.098,.158,.024),(.128,.196,.034));col=mix(M('MULTIPLY',no,.55),col,(.175,.190,.050));col=mix(M('MULTIPLY',M('POWER',fi,3.),.9),col,(.25,.24,.10))
    # wear: goalmouth, penalty spot channel, random scuffs
    d=M('SQRT',M('ADD',M('POWER',M('MULTIPLY',x,.24),2.),M('POWER',M('MULTIPLY',M('SUBTRACT',y,2.2),.30),2.)));wear=cl(M('ADD',M('MULTIPLY',M('SUBTRACT',1.15,d),.95),M('MULTIPLY',M('SUBTRACT',no,.55),2.2)));sc_=cl(M('MULTIPLY',M('SUBTRACT',big,.56),4.));wear=M('MAXIMUM',M('MULTIPLY',wear,.62),M('MULTIPLY',sc_,.34));col=mix(wear,col,(.150,.118,.055))
    col=mix(M('SUBTRACT',1.,cl(M('ADD',M('MULTIPLY',z,38.),.26))),col,(.040,.045,.016))
    A=lambda v,c,w:M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',v,c)),w);ax=M('ABSOLUTE',x);W=.055;lt=lambda a,c:M('LESS_THAN',a,c);gt=lambda a,c:M('GREATER_THAN',a,c);mul=lambda a,c:M('MULTIPLY',a,c)
    ln=[A(y,0.,W),mul(A(y,5.5,W),lt(ax,9.16)),mul(A(ax,9.16,W),mul(gt(y,0.),lt(y,5.5))),mul(A(y,16.5,W),lt(ax,20.16)),mul(A(ax,20.16,W),mul(gt(y,0.),lt(y,16.5))),mul(A(ax,34.,W),gt(y,-.05)),A(y,52.5,W)]
    r=M('SQRT',M('ADD',M('POWER',x,2.),M('POWER',M('SUBTRACT',y,11.),2.)));ln+=[mul(A(r,9.15,W),gt(y,16.5)),lt(r,.11)];l=ln[0]
    for q in ln[1:]:l=M('MAXIMUM',l,q)
    l=mul(l,mul(lt(ax,34.06),M('MINIMUM',M('ADD',.50,mul(fi,.75)),1.)));col=mix(l,col,(.74,.76,.72));L.new(col,b.inputs['Base Color']);return m
gm=grass_mat();gp=gm.copy();b_=gp.node_tree.nodes['Principled BSDF'];b_.inputs['Specular IOR Level'].default_value=.02;b_.inputs['Roughness'].default_value=1.;me=bpy.data.meshes.new('pl');me.from_pydata([(-130,-100,0),(130,-100,0),(130,160,0),(-130,160,0)],[],[(0,1,2,3)]);me.materials.append(gp);sc.collection.objects.link(bpy.data.objects.new('pl',me))
def patch(n,seed):
    r=np.random.default_rng(seed);p=r.random((n,2))-.5;a=r.random(n)*6.283;h=.018+.013*r.random(n);w=.0011+.0008*r.random(n);bd=r.normal(0,.011,(n,2));dx=np.cos(a)*w;dy=np.sin(a)*w;V=np.zeros((n,5,3));V[:,0]=np.c_[p[:,0]-dx,p[:,1]-dy,0*h];V[:,1]=np.c_[p[:,0]+dx,p[:,1]+dy,0*h];m=p+bd*.35
    V[:,2]=np.c_[m[:,0]+dx*.8,m[:,1]+dy*.8,h*.6];V[:,3]=np.c_[m[:,0]-dx*.8,m[:,1]-dy*.8,h*.6];q=p+bd;V[:,4]=np.c_[q,h];me=bpy.data.meshes.new('patch');i=np.arange(n)[:,None]*5;me.from_pydata(V.reshape(-1,3).tolist(),[],np.r_[i+[0,1,2,3]].tolist()+np.r_[i+[3,2,4]].tolist());me.materials.append(gm);return me
if not LITE:
    near=[patch(24000,i) for i in range(4)];gc=bpy.data.collections.new('grass');sc.collection.children.link(gc);hp=np.array([act.A['hero'].pos(f)[:2] for f in range(0,act.END,6)]);n=0
    for ix in range(-36,20):
        for iy in range(-4,62):
            d=np.hypot(hp[:,0]-ix,hp[:,1]-iy).min()
            if d>(24 if iy>12 else 18):continue
            o=bpy.data.objects.new(f'p{n}',near[(ix*7+iy*13)%4]);o.location=(ix,iy,0);o.rotation_euler=(0,0,(ix*3+iy*5)%4*math.pi/2);gc.objects.link(o);n+=1
    log(f'grass {n}')
# ---------- goal with a net that takes the ball
wh=mat('post',(.82,.82,.82),.3);nt=mat('net',(.74,.74,.74),.7)
def tube(pts,r,m):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4 if r>.01 else 1
    for P in pts:
        s=c.splines.new('POLY');s.points.add(len(P)-1)
        for a,p in zip(s.points,P):a.co=(*p,1)
    o=bpy.data.objects.new('t',c);c.materials.append(m);sc.collection.objects.link(o);return o
L0,R0=-3.72,3.72;tube([[(L0,0,0),(L0,0,2.5),(R0,0,2.5),(R0,0,0)]],.06,wh)
def netp(u,v):
    x=L0+(R0-L0)*u
    if v<.35:y=-v/.35*1.4;z=2.5-.12*math.sin(math.pi*v/.35)*(.6+.4*math.sin(u*9))
    else:k=(v-.35)/.65;y=-1.4-.75*k-.10*math.sin(math.pi*k)*math.sin(math.pi*u);z=2.5*(1-k)
    return(x,y,max(.01,z))
NP=[[netp(i/62,j/40) for j in range(41)] for i in range(63)]+[[netp(i/62,j/33) for i in range(63)] for j in range(34)]
for sx in(L0,R0):
    for i in range(1,17):y=-i*.12;NP.append([(sx,y,.01),(sx,y,2.5 if i<12 else 2.5*(2.15-i*.12)/.75)])
    for j in range(1,21):NP.append([(sx,0,j*.12),(sx,-1.4-.75*(1-j*.12/2.5),j*.12)])
net=tube(NP,.0022,nt);NB=np.array([p for P in NP for p in P]);HIT=act.ball(act.NET)
for sx in(L0,R0):tube([[(sx,-2.6,0),(sx,-2.6,2.6)]],.035,mat('st',(.03,.03,.03),.4))
def netwave(t):
    if t<act.GOAL or t>act.NET+60:d=np.zeros_like(NB)
    else:
        r=np.linalg.norm((NB-HIT)*[1,.6,1],axis=1);u=(t-act.NET)/24;fix=np.clip(NB[:,2]/.4,0,1)*np.clip(-NB[:,1]/.8,0,1)
        if u<0:a=(1+u*8)*np.exp(-(r/.45)**2)
        else:a=np.exp(-u*2.4)*np.cos(u*11-r*2.6)*np.exp(-(r/(.45+1.7*u))**2)
        d=np.outer(a*fix,[.05,-.42,-.03]);
        if u>=0:d+=np.outer(.05*np.exp(-u*1.1)*np.sin(u*9-r*4)*fix,[0,1,0])
    P=NB+d;i=0
    for s in net.data.splines:
        n=len(s.points);s.points.foreach_set('co',np.c_[P[i:i+n],np.ones(n)].astype('f').ravel());i+=n
    net.data.update_tag()
# ---------- ball (white, generic panels)
with bpy.data.libraries.load(BL+'a/football/football.blend') as(s,d):d.objects=s.objects
ball=[o for o in d.objects if o and o.type=='MESH'][0];sc.collection.objects.link(ball)
for im in bpy.data.images:
    if 'football' in im.filepath:im.filepath=BL+'a/football/textures/'+os.path.basename(im.filepath.replace('\\','/'))
ball.scale*=.22/max(ball.dimensions);bm=ball.data.materials[0];N=bm.node_tree.nodes;Lk=bm.node_tree.links;pb=[n for n in N if n.type=='BSDF_PRINCIPLED'][0];src=pb.inputs['Base Color'].links[0].from_socket;rp=N.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.02;e[0].color=(.02,.03,.09,1);e[1].position=.12;e[1].color=(.50,.50,.49,1);Lk.new(src,rp.inputs[0]);Lk.new(rp.outputs[0],pb.inputs['Base Color']);ball.rotation_mode='QUATERNION';AX=Vector((-1,.25,.1)).normalized()
# ---------- stadium: three stands, roof, floodlights, plain boards
con=mat('con',(.05,.052,.058),.85);seat=mat('seat',(.012,.03,.16),.6);dark=mat('dk',(.012,.013,.016),.9);steel=mat('ste',(.16,.17,.19),.5)
def cube(c,s,m,rz=0):
    me=bpy.data.meshes.new('cube');me.from_pydata([(x,y,z) for x in(-.5,.5) for y in(-.5,.5) for z in(-.5,.5)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);o=bpy.data.objects.new(f'q{len(bpy.data.objects)}',me);sc.collection.objects.link(o);o.location=c;o.scale=s;o.rotation_euler=(0,0,rz);me.materials.append(m);return o
def bmat(n,png):
    m=mat(n,(.5,.5,.5),.45);N=m.node_tree.nodes;L=m.node_tree.links;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(EP+png,check_existing=True);u=N.new('ShaderNodeUVMap');L.new(u.outputs[0],t.inputs[0]);b=N['Principled BSDF'];L.new(t.outputs[0],b.inputs['Base Color']);L.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.10;return m
bd=bmat('board','boards.png')
def board(a,b,h,y0,m):
    a,b=Vector(a),Vector(b);me=bpy.data.meshes.new('bd');ln=(b-a).length;me.from_pydata([(*a,y0),(*b,y0),(*b,y0+h),(*a,y0+h)],[],[(0,1,2,3)]);uv=me.uv_layers.new(name='UVMap');r=ln/(h*12.8);uv.data.foreach_set('uv',[0,0,r,0,r,1,0,1]);me.materials.append(m);o=bpy.data.objects.new('bd',me);sc.collection.objects.link(o)
YB=-5.0;XB=-36.9
board((37,YB),(-37,YB),.92,.04,bd);board((XB,-3),(XB,64),.92,.04,bd);board((39.5,64),(39.5,-3),.92,.04,bd)
STD=[]   # (origin fn, facing yaw, rows, half width, name)
RW,RH=.78,.46
def stand(name,rows,L,place,yaw):
    for r in range(rows):
        x,y=place(0,r);cube((x,y,.55+r*RH-.6),(L,.82,1.2),con,yaw)
    STD.append((name,rows,L,place,yaw))
stand('end',38,78,lambda s,r:(s,YB-1.7-r*RW),0.);stand('side',38,112,lambda s,r:(XB-1.7-r*RW,s+32),math.pi/2);stand('far',16,70,lambda s,r:(s,108+r*RW),math.pi)
rf=mat('rf',(.045,.048,.055),.8);cube((0,YB-21,21.2),(92,34,.6),rf);cube((XB-21,30,20.8),(34,124,.6),rf);cube((0,YB-33,11),(92,.8,22),dark);cube((XB-33,30,11),(.8,124,22),dark);cube((0,126,8),(92,.8,16),dark)
for i in range(-9,10):cube((i*4.8,YB-21,20.6),(.22,34,.5),steel)
for i in range(-12,13):cube((XB-21,30+i*4.8,20.2),(34,.22,.5),steel)
for i in range(-4,5):cube((i*12.8,YB-9.5,10.4),(.16,.16,20.6),steel)
fl=mat('fl',(1,.98,.94),.5,em=9)
for i in range(-10,11):cube((i*4.2,YB-5,20.7),(1.5,.35,.16),fl)
for i in range(-13,14):cube((XB-4.6,30+i*4.4,20.3),(.35,1.5,.16),fl)
def pylon(x,y,a):
    cube((x,y,17),(.7,.7,34),steel);fm=mat('lamp',(1,.985,.95),.5,em=55)
    for i in range(5):
        for j in range(4):
            o=cube((x+math.cos(a)*(i-2)*1.15,y+math.sin(a)*(i-2)*1.15,34+j*1.05),(.72,.30,.72),fm,a)
for x,y,a in((-52,-24,-.8),(52,-24,.8),(-52,110,.8),(52,110,-.8)):pylon(x,y,a)
# ---------- crowd
import crowd5
CR=None if LITE else crowd5.Crowd(sc,STD,rng,RW,RH,log)
# ---------- light: warm-white floodlights from the four corners, faint sky glow
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.10,.12,.20,1);bg.inputs[1].default_value=.16
nt=w.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');sx_=nt.nodes.new('ShaderNodeSeparateXYZ');nz_=nt.nodes.new('ShaderNodeTexNoise');nz_.inputs['Scale'].default_value=2.2;nz_.inputs['Detail'].default_value=5.;ad=nt.nodes.new('ShaderNodeMath');ad.operation='MULTIPLY_ADD';ad.inputs[1].default_value=.30;rp=nt.nodes.new('ShaderNodeValToRGB')   # floodlight haze under thin cloud
nt.links.new(tc.outputs['Generated'],nz_.inputs['Vector']);nt.links.new(tc.outputs['Generated'],sx_.inputs[0]);nt.links.new(nz_.outputs[0],ad.inputs[0]);nt.links.new(sx_.outputs[2],ad.inputs[2]);nt.links.new(ad.outputs[0],rp.inputs[0]);nt.links.new(rp.outputs[0],bg.inputs[0])
rp.color_ramp.elements[0].position=.22;rp.color_ramp.elements[0].color=(.215,.205,.235,1);rp.color_ramp.elements[1].position=1.;rp.color_ramp.elements[1].color=(.040,.048,.085,1);e_=rp.color_ramp.elements.new(.55);e_.color=(.098,.105,.155,1)
def lamp(p,tg,e,sx,sy,c=(1,.975,.93)):
    l=bpy.data.lights.new('L','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('L',l);o.location=p;o.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o);o.visible_camera=False
for x,y,e in((-50,-22,1.),(50,-22,1.),(-50,108,1.9),(50,108,1.9),(-46,45,.55),(46,45,.55)):lamp((x,y,35),(-5,14,0),52000*e,5.5,4.5)
for x in(-26,0,26):lamp((x,YB+3,20),(x,YB-14,7),420,16,2)
for y in(0,30,60):lamp((XB+4,y,20),(XB-14,y,7),420,2,16)
# ---------- cameras
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('cam',c);sc.collection.objects.link(co);sc.camera=co;c.sensor_fit='VERTICAL';c.clip_start=.02;co.rotation_mode='QUATERNION'
HH=np.load(f'{EP}d/hero{SXF('hero')}.head.npy');EY=HH[:,:3,3]+np.array([0,0,.115]);fr=np.array([[math.sin(act.A['hero'].at(f)['yaw']),-math.cos(act.A['hero'].at(f)['yaw']),0] for f in range(len(EY))]);EY=EY+fr*.115
def gs(a,s):
    r=int(3*s)+1;k=np.exp(-.5*(np.arange(-r,r+1)/s)**2);k/=k.sum();p=np.pad(a,((r,r),(0,0)),'edge');return np.stack([np.convolve(p[:,i],k,'valid') for i in range(a.shape[1])],1)
ES=gs(EY,1.6);EY=.35*EY+.65*ES;GZ=np.array([act.gaze(float(f),EY[f]) for f in range(len(EY))]);GZ=gs(GZ,1.9);jr=gs(np.random.default_rng(1).normal(0,1,(len(EY),3)),1.1)*1.5;SP=np.interp(np.arange(len(EY)),np.arange(act.A['hero'].f0,act.A['hero'].f1+1),act.A['hero'].sp)
imp=np.zeros(len(EY));  # impacts: header, strike, landing, hug
for f,a in((act.HEAD,1.),(act.SHOT,.55),(247,.8),(258,.6)):
    q=np.arange(len(EY))-f;imp+=a*np.where(q>=0,np.exp(-q/3.2)*np.cos(q*1.5),0)
ROLL=np.array([1.3*math.sin(2*math.pi*act.A['hero'].ph[f])*min(1,SP[f]/5)+jr[f,2]*.5+imp[f]*3.0 for f in range(len(EY))])
def camq(d,roll):return Vector(d).to_track_quat('-Z','Y')@Quaternion((0,0,1),math.radians(roll))
def pov(t):
    g=cub(GZ,t);j=cub(jr,t);s=.004+.0016*float(np.interp(t,range(len(SP)),SP));g=act.nz(g)+np.array([j[0]*s,j[0]*s*.3,j[1]*s*.8])+np.array([0,0,-.05*float(np.interp(t,range(len(imp)),imp))]);return cub(EY,t),camq(g,float(np.interp(t,range(len(ROLL)),ROLL)))
def ballcam(t):
    b=act.ball(t);bk=act.ball(t-1);v=act.nz(b-bk) if t<act.NET else act.nz(np.array([.1,-1,.05]));p=b-v*.52+np.array([.10,0,.15])
    g=np.array(ACT['gk']['h'][int(min(max(round(t)-60,0),136))])[:3,3]+np.array([0,0,.07]) if 'gk' in ACT else np.array([-2.5,2.7,1.5]);tg=act.nz(np.array([-2.85,-.5,1.75])-p);tk=act.nz(g-p);u=act.sm(act.SHOT+2,act.SHOT+7,t)*(1-act.sm(act.GOAL-4.6,act.GOAL-2.0,t))*.80;d=act.nz(tg*(1-u)+tk*u);w=act.sm(act.GOAL-1.2,act.GOAL+1.5,t)
    if t>act.GOAL-.2:p=ballcam(act.GOAL-.2)[0]+np.array([.05,-.16,-.03])*(t-act.GOAL+.2)*.5
    d=act.nz(d*(1-w)+act.nz(b-p)*w);return p,camq(d,8*math.sin((min(t,act.GOAL+2)-act.SHOT)*.33))
FOV={'pov':108.,'ball':86.}
def lens(v):
    # equisolid action-camera projection: keeps the ball round and faces undistorted near the frame edge
    c.type='PANO';h=c.panorama_type if hasattr(c,'panorama_type') else None;c.panorama_type='FISHEYE_EQUISOLID';c.sensor_height=24.;c.sensor_width=24.*r.resolution_x/r.resolution_y;c.fisheye_lens=12./(2*math.sin(math.radians(v)/4));c.fisheye_fov=math.radians(200)
EDL=act.edl()
def setup(kind,t,dt):
    actors(t,dt);lens(FOV.get(kind,60))
    for k in range(3):
        u=t+(k-1)*dt;p,q=(pov if kind=='pov' else ballcam)(min(max(u,0),act.END));setkey(co,k,p,q);b=act.ball(min(max(u,0),act.END));setkey(ball,k,b,Quaternion(AX,act.spin(u)))
    netwave(t)
    if CR:CR.update(t,co.location)
def lin(o):
    a=o.animation_data.action
    for fc in (a.fcurves if hasattr(a,'fcurves') else a.layers[0].strips[0].channelbags[0].fcurves):
        for kp in fc.keyframe_points:kp.interpolation='LINEAR'
r=sc.render;r.engine='CYCLES';r.use_simplify=True;sc.cycles.texture_limit_render='2048';r.simplify_subdivision_render=6;q=float(E('Q','.5'));r.resolution_x=int(1080*q)//2*2;r.resolution_y=int(1920*q)//2*2;cy=sc.cycles;cy.samples=int(E('S','20'));cy.use_denoising=True;cy.max_bounces=3;cy.diffuse_bounces=2;cy.glossy_bounces=2;cy.transmission_bounces=3;cy.transparent_max_bounces=6;cy.use_adaptive_sampling=True;cy.sample_clamp_indirect=4
r.use_motion_blur=E('MB','1')=='1';sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=float(E('EX','0'));r.use_persistent_data=True;os.makedirs(E('OUT','o'),exist_ok=True) if E('OUT','o').startswith('/') else os.makedirs(EP+E('OUT','o'),exist_ok=True);log('ready')
if __name__=='__main__':
    dbg=E('CAM');OUT=EP+E('OUT','o')
    for f in ([0] if dbg else map(int,E('FR').split(','))):
        fp=f"{OUT}/{E('NAME',f'{f:03d}')}.png"
        if os.path.exists(fp) and not dbg:continue
        if dbg:
            v,t=dbg.split('@');a,b=[tuple(map(float,z.split(','))) for z in v.split('>')];setup('pov',float(t),1.);co.animation_data_clear();co.location=a;co.rotation_quaternion=camq(Vector(b)-Vector(a),0);c.angle=math.radians(float(E('FV','50')))
        else:kind,t,dt=EDL[f];setup(kind,t,dt);lin(co);lin(ball)
        r.motion_blur_shutter=.30
        for w in filter(None,E('NOCAM','').split(',')):   # NOCAM=def2: keep shadows, but do not draw an actor the ball camera flies through
            for o in [x[0] for x in ACT[w]['o']]+[ACT[w]['hair']]:
                if o:o.visible_camera=False
        sc.frame_set(CF);r.filepath=fp;bpy.ops.render.render(write_still=True);log(f'{f} {EDL[f][0]} t={EDL[f][1]:.1f}')
