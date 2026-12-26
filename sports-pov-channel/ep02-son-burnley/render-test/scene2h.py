import bpy,sys,math,time,random,os;sys.path.insert(0,'.');bpy.ops.wm.read_factory_settings(use_empty=True)
import human2 as H2
from human import *
A=os.path.abspath('a');sc=bpy.context.scene;t0=time.time();random.seed(4);rng=np.random.default_rng(4)
log=lambda m:print(f'{time.time()-t0:.0f}s',m,flush=True)
F=17;N=46;sc.render.fps=24;sc.frame_end=N+1;GX=1.6;GY=-11.5
HD={}
for who in('hero','gk'):
    with bpy.data.libraries.load(os.path.abspath(who+'.blend')) as(q,d):d.objects=[o for o in q.objects if o.startswith('K_')]
    dat=np.load(who+'.npy',allow_pickle=True).item();HD[who]=dat['h']
    for o in d.objects:
        sc.collection.objects.link(o)
        if o.name.startswith('K_hair'):
            R=Matrix([list(o['rest'])[i:i+4] for i in(0,4,8,12)]);o.rotation_mode='QUATERNION'
            for f,(m,_) in enumerate(dat['h']):
                o.matrix_world=Matrix(m.tolist())@R.inverted();[o.keyframe_insert(k,frame=f+1) for k in('location','rotation_quaternion')]
            continue
        v=dat['v'][o['src']];me=o.data;o.matrix_world=Matrix.Identity(4)
        for m in range(len(o.modifiers)):o.modifiers.remove(o.modifiers[0])
        for f in range(len(v)):k=o.shape_key_add(name=str(f),from_mix=False);k.data.foreach_set('co',v[f].ravel())
        sk=me.shape_keys;sk.use_relative=False
        for f,k in enumerate(sk.key_blocks):k.interpolation='KEY_LINEAR'
        fr=[k.frame for k in sk.key_blocks]
        for f in range(len(v)):sk.eval_time=fr[f];sk.keyframe_insert('eval_time',frame=f+1)
        for p in me.polygons:p.use_smooth=True
        if o['src'].split('_',1)[1] in('shirt','shorts','sleeve'):m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=1;o.modifiers.new('sol','SOLIDIFY').thickness=.0014
log('people')
# ---------- grass
def grass_mat():
    m=bpy.data.materials.new('g');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.55;b.inputs['Specular IOR Level'].default_value=.35
    geo=N.new('ShaderNodeNewGeometry');sp=N.new('ShaderNodeSeparateXYZ');L.new(geo.outputs['Position'],sp.inputs[0])
    def M(op,a,b2=None,c=None):
        n=N.new('ShaderNodeMath');n.operation=op
        for i,x in enumerate((a,b2,c)):
            if x is None:continue
            if isinstance(x,(int,float)):n.inputs[i].default_value=x
            else:L.new(x,n.inputs[i])
        return n.outputs[0]
    x,y,z=sp.outputs
    st=M('MULTIPLY',M('ADD',M('SINE',M('MULTIPLY',M('ADD',y,1.5),.571)),.0),4.0)
    no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.3;no.inputs['Detail'].default_value=8;L.new(geo.outputs['Position'],no.inputs['Vector'])
    fi=N.new('ShaderNodeTexNoise');fi.inputs['Scale'].default_value=90;L.new(geo.outputs['Position'],fi.inputs['Vector'])
    def mix(f,a,b2):
        n=N.new('ShaderNodeMix');n.data_type='RGBA'
        (L.new(f,n.inputs[0]) if not isinstance(f,float) else setattr(n.inputs[0],'default_value',f))
        for i,c in((6,a),(7,b2)):
            if isinstance(c,tuple):n.inputs[i].default_value=(*c,1)
            else:L.new(c,n.inputs[i])
        return n.outputs[2]
    col=mix(M('MINIMUM',M('MAXIMUM',M('ADD',st,.5),0.0),1.0),(.125,.225,.022),(.165,.285,.032));col=mix(M('MULTIPLY',no.outputs[0],.5),col,(.21,.27,.05));col=mix(M('MULTIPLY',M('POWER',fi.outputs[0],3.0),.9),col,(.30,.33,.10))
    # darker at blade root
    col=mix(M('SUBTRACT',1.0,M('MINIMUM',M('ADD',M('MULTIPLY',z,38.0),.28),1.0)),col,(.035,.05,.012))
    def band(v,c,w):return M('LESS_THAN',M('ABSOLUTE',M('SUBTRACT',v,c)),w)
    inbox=band(x,GX,9.16);line=M('MULTIPLY',band(y,GY+5.5,.06),inbox)
    line=M('MAXIMUM',line,band(y,GY,.06))
    for s in(-9.16,9.16):line=M('MAXIMUM',line,M('MULTIPLY',band(x,GX+s,.06),M('LESS_THAN',y,GY+5.5)))
    line=M('MULTIPLY',line,M('GREATER_THAN',y,GY-.07));line=M('MULTIPLY',line,M('MINIMUM',M('ADD',.55,M('MULTIPLY',fi.outputs[0],.75)),1.0))
    col=mix(line,col,(.80,.82,.78));L.new(col,b.inputs['Base Color'])
    b.inputs['Transmission Weight'].default_value=0;b.inputs['Subsurface Weight'].default_value=0;return m
gm=grass_mat()
bpy.ops.mesh.primitive_plane_add(size=160,location=(0,-20,0));bpy.context.object.data.materials.append(gm)
def patch(n,seed):
    r=np.random.default_rng(seed);p=r.random((n,2))-.5;a=r.random(n)*6.283;h=.020+.013*r.random(n);w=.0011+.0008*r.random(n);bd=r.normal(0,.010,(n,2))
    dx=np.cos(a)*w;dy=np.sin(a)*w;V=np.zeros((n,5,3))
    V[:,0]=np.c_[p[:,0]-dx,p[:,1]-dy,0*h];V[:,1]=np.c_[p[:,0]+dx,p[:,1]+dy,0*h];m=p+bd*.35
    V[:,2]=np.c_[m[:,0]+dx*.8,m[:,1]+dy*.8,h*.6];V[:,3]=np.c_[m[:,0]-dx*.8,m[:,1]-dy*.8,h*.6];q=p+bd;V[:,4]=np.c_[q,h]
    me=bpy.data.meshes.new('patch');i=np.arange(n)[:,None]*5;me.from_pydata(V.reshape(-1,3).tolist(),[],np.r_[i+[0,1,2,3]].tolist()+np.r_[i+[3,2,4]].tolist());me.materials.append(gm);return me
near=[patch(26000,i) for i in range(3)];far=[patch(14000,9+i) for i in range(2)]
gc=bpy.data.collections.new('grass');sc.collection.children.link(gc)
for ix in range(-22,26):
    for iy in range(-20,6):
        if abs(ix-.3)>3.2+abs(iy)*.95:continue
        d=math.hypot(ix,iy);o=bpy.data.objects.new('p',random.choice(near if d<16 else far));o.location=(ix,iy,0);gc.objects.link(o)
log('grass')
# ---------- goal
wh=mat('post',(.85,.85,.85),.3);nt=mat('net',(.80,.80,.80),.7)
def tube(pts,r,m,cyc=False):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=4 if r>.01 else 1
    for P in pts:
        s=c.splines.new('POLY');s.points.add(len(P)-1)
        for a,p in zip(s.points,P):a.co=(*p,1)
    o=bpy.data.objects.new('t',c);c.materials.append(m);sc.collection.objects.link(o);return o
L0,R0=GX-3.72,GX+3.72;tube([[(L0,GY,0),(L0,GY,2.5),(R0,GY,2.5),(R0,GY,0)]],.06,wh)
def netp(u,v): # u 0..1 across, v 0 top-front ->1 bottom-back
    x=L0+(R0-L0)*u
    if v<.35:y=GY-v/.35*1.4;z=2.5-.12*math.sin(math.pi*v/.35)*(.6+.4*math.sin(u*9))
    else:k=(v-.35)/.65;y=GY-1.4-.75*k-.10*math.sin(math.pi*k)*math.sin(math.pi*u);z=2.5*(1-k)
    return(x,y,max(.01,z))
P=[[netp(i/62,j/40) for j in range(41)] for i in range(63)]+[[netp(i/62,j/33) for i in range(63)] for j in range(34)]
for sx in(L0,R0):
    for i in range(1,17):y=GY-i*.12;P.append([(sx,y,.01),(sx,y,2.5 if i<12 else 2.5*(2.15-i*.12)/.75)])
    for j in range(1,21):P.append([(sx,GY,j*.12),(sx,GY-1.4-.75*(1-j*.12/2.5),j*.12)])
tube(P,.0022,nt)
for sx in(L0,R0):tube([[(sx,GY-2.6,0),(sx,GY-2.6,2.6)]],.035,mat('st',(.03,.03,.03),.4))
# ---------- ball
for im in bpy.data.images:im.name=im.name
with bpy.data.libraries.load(A+'/football/football.blend') as(s,d):d.objects=s.objects
ball=[o for o in d.objects if o and o.type=='MESH'][0];sc.collection.objects.link(ball)
for im in bpy.data.images:
    if 'football' in im.filepath:im.filepath=A+'/football/textures/'+os.path.basename(im.filepath.replace('\\','/'))
print('ball dim',tuple(ball.dimensions));ball.scale*= .22/max(ball.dimensions)
bm=ball.data.materials[0];N=bm.node_tree.nodes;Lk=bm.node_tree.links;pb=[n for n in N if n.type=='BSDF_PRINCIPLED'][0];ln=pb.inputs['Base Color'].links
src=ln[0].from_socket;rp=N.new('ShaderNodeValToRGB');e=rp.color_ramp.elements;e[0].position=.02;e[0].color=(.10,.05,.30,1);e[1].position=.12;e[1].color=(.62,.72,.012,1);Lk.new(src,rp.inputs[0]);Lk.new(rp.outputs[0],pb.inputs['Base Color'])
CT=16;hx,hy=-.10,-.93;fly=[]
def bpos(f):
    if f<=CT:
        u=f/CT;y0=1.55;return(-.02+(hx+.02)*u,y0+(hy-y0)*(1-(1-u)**1.25),.11)
    t=(f-CT)/24;y=hy-11*t;x=hx+3.05*t;z=.12+5.75*t-4.9*t*t
    if y<GY-1.75:tt=(hy-(GY-1.75))/11;d=t-tt;z0=.12+5.75*tt-4.9*tt*tt;return(hx+3.05*tt+.3*d,GY-1.75+.5*d,max(.11,z0-1.5*d-4.9*d*d))
    return(x,y,z)
for f in range(47):
    ball.location=bpos(f);ball.rotation_euler=(-.35*f if f<=CT else -.35*CT+.22*(f-CT),.4,.8);ball.keyframe_insert('location',frame=f+1);ball.keyframe_insert('rotation_euler',frame=f+1)
# ---------- stand + crowd
con=mat('con',(.10,.105,.115),.8,bump=[(8,.2)]);S0=GY-9
def cube(x,y,z,sx,sy,sz,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);o.data.materials.append(m);return o
led=bpy.data.materials.new('led');led.use_nodes=True;pr=led.node_tree.nodes['Principled BSDF'];pr.inputs['Base Color'].default_value=(.2,.5,.05,1);pr.inputs['Emission Color'].default_value=(.33,.62,.12,1);pr.inputs['Emission Strength'].default_value=.5
ti=led.node_tree.nodes.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(os.path.abspath('led.png'));gq=led.node_tree.nodes.new('ShaderNodeNewGeometry');mp=led.node_tree.nodes.new('ShaderNodeSeparateXYZ');cb=led.node_tree.nodes.new('ShaderNodeCombineXYZ');LL=led.node_tree.links;LL.new(gq.outputs['Position'],mp.inputs[0])
def mm(op,a,b):
    n=led.node_tree.nodes.new('ShaderNodeMath');n.operation=op;LL.new(a,n.inputs[0]);n.inputs[1].default_value=b;return n.outputs[0]
LL.new(mm('MULTIPLY',mp.outputs[0],-1/30.),cb.inputs[0]);LL.new(mm('MULTIPLY',mm('SUBTRACT',mp.outputs[2],.03),1/.94),cb.inputs[1]);LL.new(cb.outputs[0],ti.inputs[0]);LL.new(ti.outputs[0],pr.inputs['Emission Color']);LL.new(ti.outputs[0],pr.inputs['Base Color']);cube(GX,S0+3.4,.5,90,.15,.95,led);cube(GX,S0+1.2,.6,90,.2,1.2,con)
for r in range(46):cube(GX,S0-r*.78,.9+r*.44-.4,90,.8,.9,con)
rf=mat('roof',(.30,.31,.33),.7);tr=mat('truss',(.55,.56,.58),.5);cube(GX,S0-24,27,240,52,1.0,rf)
for i in range(-12,13):cube(GX+i*8.5,S0-24,25.7,.35,52,.5,tr)
for j in range(6):cube(GX,S0-2-j*7.5,26.1,240,.30,.4,tr)
cube(GX,S0-37,24,240,1,14,mat('back',(.05,.055,.065),.8))
fl=bpy.data.materials.new('fl');fl.use_nodes=True;q=fl.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(1,.98,.94,1);q.inputs['Emission Strength'].default_value=9
for i in range(-14,15):cube(GX+i*5.2,S0+1.2,26.1,2.2,.5,.25,fl)
for sx in(-1,1):
    for r in range(30):cube(GX+sx*(47+r*.8),S0+20,.9+r*.5-.4,.9,90,.9,con)
coat=bpy.data.materials.new('coat');coat.use_nodes=True;N=coat.node_tree.nodes;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=.8;oi=N.new('ShaderNodeObjectInfo');cr=N.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT'
cols=[(0,(.012,.014,.02)),(.28,(.02,.03,.06)),(.46,(.045,.045,.05)),(.58,(.10,.09,.08)),(.67,(.03,.04,.03)),(.76,(.35,.35,.36)),(.80,(.22,.02,.02)),(.84,(.015,.03,.10)),(.93,(.13,.085,.05)),(.988,(.45,.55,.04))]
el=cr.color_ramp.elements;el[1].position=.28
for i,(p,c) in enumerate(cols):
    q=el[i] if i<2 else el.new(p);q.position=p;q.color=(*c,1)
coat.node_tree.links.new(oi.outputs['Random'],cr.inputs[0]);coat.node_tree.links.new(cr.outputs[0],b.inputs['Base Color'])
def fskin(p,val):
    m=bpy.data.materials.new('fs');m.use_nodes=True;N=m.node_tree.nodes;b=N['Principled BSDF'];t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(SK+p,check_existing=True);h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=val*.62;m.node_tree.links.new(t.outputs[0],h.inputs['Color']);m.node_tree.links.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.5;return m
SK=os.path.abspath('mh/sys/skins')+'/'
class Fan(Human):
    def __init__(s,name,pose,tone,hat,scarf):
        s.curl=(12,12);v=BV.copy();target(v,'macrodetails/universal-male-young-averagemuscle-averageweight',1);s.n=name;s.v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1
        s.W={}
        for b,l in WT.items():
            for i,w in l:s.W.setdefault(i,{})[b]=w
        s.dom={i:max(d,key=d.get) for i,d in s.W.items()};s.rig();sk=fskin(*tone);top=1e9
        zt=max(s.v[i][2] for f in BF['body'] for i in f);dk=mat('hr',hat[1],.85)
        bp=lambda b,z:not b.startswith(('foot','toe','spine','pelvis','root','upperleg','lowerleg','upperarm'));fc=s.faces('body',bp);a=s.mesh('b',fc,[sk],0,0);kk={tuple(f):u for f,u in zip(H2.BF['body'],H2.BU['body'])};uv=a.data.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',np.array([c for f in fc for c in kk[tuple(f)]],'f').ravel())
        a.data.materials.append(dk)
        for p in a.data.polygons:
            c=p.center
            u=zt-c.z
            if u<.17 and -c.y<.045 and not(u>.10 and -c.y>-.0) or u<(.075 if hat[0] else .052):p.material_index=1
        T=lambda q:s.faces('helper-tights',q)
        s.o=([s.mesh('sc',T(lambda b,z:b.startswith(('neck','clavicle')) and z>.50),[mat('sf',scarf,.95)],.042,1)] if scarf else [])+[a,s.mesh('c',T(lambda b,z:(b.startswith(('spine','clavicle','breast','pelvis','root','shoulder','upperarm','lowerarm','upperleg')) and z>-.12)),[coat],.03,0),s.mesh('t',T(lambda b,z:b.startswith(('upperleg','lowerleg','foot'))),[mat('tr',(.02,.022,.03),.8)],.015,0)]
        s.pose(pose,1,(0,0,0),0);sc.frame_set(1);dg=bpy.context.evaluated_depsgraph_get();bpy.ops.object.select_all(action='DESELECT');me=[]
        for o in s.o:
            m=bpy.data.meshes.new_from_object(o.evaluated_get(dg));k=bpy.data.objects.new('k',m);sc.collection.objects.link(k);k.select_set(True);me.append(k)
        bpy.context.view_layer.objects.active=me[0];bpy.ops.object.join();s.me=me[0].data;me[0].hide_render=True
        for o in s.o+[me[0]]:o.hide_render=True;o.hide_viewport=True
leg=lambda:{**chain((.08,0,-1),(.03,.05,-1),'leg','L'),**chain((-.08,0,-1),(-.03,.05,-1),'leg','R')}
sit=lambda:{**chain((.2,-1,-.1),(.05,.1,-1),'leg','L'),**chain((-.2,-1,-.1),(-.05,.1,-1),'leg','R')}
ar=lambda a,b,c,d:{**chain(a,b,'arm','L'),**chain(c,d,'arm','R')}
PS=[({**spine((0,-.05,1)),**leg(),**ar((.35,-.1,-1),(-.1,-.8,.3),(-.35,-.1,-1),(.1,-.8,.3))},0),({**spine((0,-.1,1)),**leg(),**ar((.5,-.5,.75),(-.25,-.1,1),(-.5,-.5,.75),(.25,-.1,1))},0),({**spine((.05,-.2,1)),**leg(),**ar((.25,-.05,-1),(.05,-.4,-1),(-.25,-.05,-1),(-.05,-.4,-1))},0),
 ({**spine((0,-.3,1)),**sit(),**ar((.3,-.4,-.9),(-.3,-.8,-.2),(-.3,-.4,-.9),(.3,-.8,-.2))},1),({**spine((-.05,-.15,1)),**leg(),**ar((.7,-.3,.5),(-.5,.1,.85),(-.4,-.1,-1),(-.1,-.6,-.6))},0)]
YC='young_caucasian_male/young_lightskinned_male_diffuse.png';MC='middleage_caucasian_male/middleage_lightskinned_male_diffuse.png';OC='old_caucasian_male/old_lightskinned_male_diffuse.png';YA='young_asian_male/young_lightskinned_male_diffuse3.png';AF='young_african_male/young_darkskinned_male_diffuse.png'
tn=[(YC,.9),(MC,.85),(AF,.9),(OC,.9),(YA,.9),(MC,.8),(YC,.8),(YA,.85),(OC,.85),(YC,.95)]
ht=[(0,(.03,.018,.01)),(0,(.09,.06,.04)),(0,(.008,.007,.006)),(1,(.015,.02,.06)),(0,(.01,.008,.007)),(0,(.22,.20,.18)),(1,(.03,.03,.032)),(1,(.55,.55,.54)),(0,(.35,.33,.31)),(0,(.16,.09,.04))]
sf=[None,(.012,.02,.075),None,(.60,.60,.58),None,None,(.012,.02,.075),None,(.55,.55,.55),None]
fans=[Fan(f'f{i}',PS[i%5][0],tn[i],ht[i],sf[i]) for i in range(10)];log('fans')
cc=bpy.data.collections.new('crowd');sc.collection.children.link(cc);n=0
for r in range(46):
    y=S0-r*.78;z=.95+r*.44;hw=8+(-y)*.62
    for k in range(int(2*hw/.52)):
        x=GX-hw+k*.52+rng.normal(0,.05)
        if int((x+200)/11)!=int((x+200-1.1)/11) or rng.random()<.03:continue
        i=int(rng.choice(5,p=[.27,.07,.32,.26,.08]))+5*int(rng.random()<.5);o=bpy.data.objects.new('c',fans[i].me);sit_=PS[i%5][1];s=rng.normal(.98,.04)
        o.location=(x,y+rng.normal(0,.05),z+(.50 if sit_ else .93*s));o.rotation_euler=(0,0,math.pi+rng.normal(0,.22)+(GX-x)*-.012);o.scale=(s*rng.normal(1.03,.06),s,s);cc.objects.link(o);n+=1
        if n%2==0:   # restless until the ball drops, then up
            z0=o.location.z;a=rng.random()*6
            for f in range(1,48,5):
                o.location.z=z0+.012*math.sin(a+f*.4)+(abs(math.sin(a+f*.33))*.22 if f>38 else 0);o.keyframe_insert('location',index=2,frame=f)
log(f'crowd {n}')
# ---------- light
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background'];bg.inputs[0].default_value=(.55,.63,.75,1);bg.inputs[1].default_value=.33
def lamp(p,tg,e,sx,sy):
    l=bpy.data.lights.new('L','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=(1,.985,.95);o=bpy.data.objects.new('L',l);o.location=p;o.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
E0=float(os.environ.get('E0','33000'))
for p,e in(((45,-14,32),1),((-45,-14,32),1),((40,40,32),.9),((-40,40,32),.9),((0,70,34),.6)):lamp(p,(0,-6,0),E0*e,16,3)
for x in(-22,0,22):lamp((GX+x,GY+4,26),(GX+x,S0-16,8),700,14,2)
# ---------- camera
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('cam',c);sc.collection.objects.link(co);sc.camera=co;c.sensor_fit='VERTICAL';c.angle=math.radians(100);c.clip_start=.03
E=np.array([m[:3,3] for m,_ in HD['hero']]);KN=np.array([1,2,3,2,1.])/9;pad=np.r_[E[:1],E[:1],E,E[-1:],E[-1:]];ES=np.stack([(pad[i:i+5]*KN[:,None]).sum(0) for i in range(len(E))]);E=.45*E+.55*ES
pk=[(0,-31,.02),(8,-31,.03),(14,-33,.05),(17,-31,.06),(22,-21,.09),(28,-12,.15),(34,-9,.22),(46,-10,.24)]
def ip(f,i):
    for p,q in zip(pk,pk[1:]):
        if p[0]<=f<=q[0]:u=(f-p[0])/(q[0]-p[0]);u=u*u*(3-2*u);return p[i]+(q[i]-p[i])*u
jr=np.random.default_rng(1).normal(0,1,(52,3));jr=(jr[:-2]+2*jr[1:-1]+jr[2:])/4
for f in range(47):
    e=E[f];co.location=(e[0]*.8,e[1]-.20,e[2]+.12);tg=Vector((ip(f,2)+jr[f,0]*.006,-1,math.tan(math.radians(ip(f,1)+jr[f,1]*.5))));qn=tg.to_track_quat('-Z','Y');rl=Quaternion((0,0,1),math.radians(1.6*math.sin(f*.5)+jr[f,2]*.4));co.rotation_euler=(qn@rl).to_euler();co.keyframe_insert('location',frame=f+1);co.keyframe_insert('rotation_euler',frame=f+1)
if os.environ.get('DBG'):
    co.animation_data_clear();a,b_=[tuple(map(float,q.split(','))) for q in os.environ['DBG'].split('>')];co.location=a;co.rotation_euler=(Vector(b_)-Vector(a)).to_track_quat('-Z','Y').to_euler();c.angle=math.radians(50)
r=sc.render;r.engine='CYCLES';q=float(os.environ.get('Q','.5'));r.resolution_x=int(1080*q)//2*2;r.resolution_y=int(1920*q)//2*2;cy=sc.cycles;cy.samples=int(os.environ.get('S','40'));cy.use_denoising=True;cy.max_bounces=5;cy.use_adaptive_sampling=True
r.use_motion_blur=os.environ.get('MB','1')=='1';r.motion_blur_shutter=.24;sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.view_settings.exposure=float(os.environ.get('EX','0'))
r.use_persistent_data=True;os.makedirs(os.environ['OUT'],exist_ok=True);log('render')
for f in map(int,os.environ['FR'].split(',')):
    sc.frame_set(f+1,subframe=.5);r.filepath=os.path.abspath(f"{os.environ['OUT']}/{f:03d}.png")
    if os.path.exists(r.filepath):continue
    bpy.ops.render.render(write_still=True);log(f)
