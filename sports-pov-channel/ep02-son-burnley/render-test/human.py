import math,bpy,json,gzip,numpy as np,random
from mathutils import Vector,Matrix,Quaternion
D='/home/user/makehumancommunity/mpfb2/src/mpfb/data/'
def load():
    V=[];F={};UV=[];g=None
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '):V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('g '):g=l.split()[1];F.setdefault(g,[])
        elif l.startswith('f '):F[g].append([int(p.split('/')[0])-1 for p in l.split()[1:]])
    return np.array(V),F
BV,BF=load()
def target(v,name,w):
    for l in gzip.open(D+'targets/'+name+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#':v[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
RIG=json.load(open(D+'rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG)
WT=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def mat(name,col,rough=.7,sss=0,bump=None,sheen=0,spec=.3):
    m=bpy.data.materials.new(name);m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.012,.004,.002);b.inputs['Subsurface Scale'].default_value=1
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    prev=None
    for sc,st in (bump or[]):
        t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=sc;t.inputs['Detail'].default_value=5
        c=N.new('ShaderNodeTexCoord');L.new(c.outputs['Object'],t.inputs['Vector'])
        u=N.new('ShaderNodeBump');u.inputs['Strength'].default_value=st;u.inputs['Distance'].default_value=1/sc*.6;L.new(t.outputs[0],u.inputs['Height'])
        if prev:L.new(prev.outputs[0],u.inputs['Normal'])
        prev=u
    if prev:L.new(prev.outputs[0],b.inputs['Normal'])
    return m
def skin(tone=(.52,.30,.20)):
    m=mat('skin',tone,.48,.25,[(260,.18),(35,.08)],spec=.45);N=m.node_tree.nodes;L=m.node_tree.links
    t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=14;t.inputs['Detail'].default_value=6;r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    e[0].position=.3;e[0].color=(tone[0]*.78,tone[1]*.66,tone[2]*.6,1);e[1].position=.72;e[1].color=(*[min(1,c*1.12) for c in tone],1)
    L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
class Human:
    def __init__(s,name,mus=.8,kit=None,hair=True,tone=(.5,.29,.19),longsleeve=True,gloves=None,seed=1,nohead=False,sim=True):
        s.n=name;v=BV.copy();s.curl=(16,22)
        target(v,'macrodetails/universal-male-young-averagemuscle-averageweight',1-mus);target(v,'macrodetails/universal-male-young-maxmuscle-averageweight',mus)
        target(v,'macrodetails/caucasian-male-young',.5);target(v,'macrodetails/asian-male-young',.5)
        s.v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1;s.kit=kit
        s.W={}
        for b,l in WT.items():
            for i,w in l:s.W.setdefault(i,{})[b]=w
        s.dom={i:max(d,key=d.get) for i,d in s.W.items()}
        s.rig();s.parts={}
        sk=skin(tone);body=s.mesh('body',s.faces('body',lambda b,z:not b.startswith(('foot','toe')) and not(b.startswith(('spine','pelvis','root','breast')) and -.02<z<.40) and not(longsleeve and b.startswith(('upperarm','lowerarm01'))) and not(nohead and b.startswith(('head','neck','jaw','oris','oculi','orbi','levator','special','temporalis','risorius','tongue')))),[sk],0)
        s.parts['body']=body;s.col=s.mesh('col',s.faces('body',lambda b,z:True),[sk],0,0);s.col.hide_render=True
        for e in(() if nohead else('l','r')):s.mesh('eye'+e,BF[f'helper-{e}-eye'],[mat('eye',(.75,.73,.7),.1)],0)
        K=kit
        T=lambda pred:s.faces('helper-tights',pred)
        cl=dict(bump=[(900,.12),(28,.35),(9,.4)],sheen=.15)
        arm=lambda b:b.startswith(('upperarm','shoulder'));low=lambda b:b.startswith(('lowerarm',))
        tor=lambda b:b.startswith(('spine','clavicle','breast','pelvis','root','upperleg','neck'))
        elbow=.0
        body_sh=mat('shirt',K['shirt'],.75,**cl);trim=mat('trim',K['trim'],.75,**cl)
        zt=s.v[BF['joint-neck'][0]].mean(0)[2]
        s.shirt=s.cloth('shirt',T(lambda b,z:(tor(b) and -.10<z<zt+.03) or b.startswith(('shoulder','upperarm01','upperarm02'))),[body_sh],.017)
        s.mesh('under',T(lambda b,z:(tor(b) and .0<z<zt+.0) or b.startswith(('shoulder','upperarm01','clavicle'))),[body_sh],.004)
        s.mesh('undersh',T(lambda b,z:b.startswith(('pelvis','root','upperleg','spine05')) and -.33<z<.02),[mat('us',K['shorts'],.7,**cl)],.004)
        s.shorts=s.cloth('shorts',T(lambda b,z:b.startswith(('pelvis','root','upperleg','spine05','spine04')) and -.42<z<.04),[mat('shorts',K['shorts'],.7,**cl)],.011)
        s.mesh('socks',T(lambda b,z:b.startswith('lowerleg') and z<-.47),[mat('sock',K['socks'],.85,bump=[(500,.3),(60,.2)],sheen=.3)],.005)
        if longsleeve:s.mesh('sleeve',T(lambda b,z:b.startswith(('lowerarm','upperarm'))),[mat('sleeve',K.get('sleeve',K['shirt']),.7,bump=[(900,.1),(45,.55),(16,.6)],sheen=.1)],.0045)
        ft=s.mesh('boots',s.faces('body',lambda b,z:b.startswith(('foot','toe')) or(b.startswith('lowerleg') and z<-.84)),[mat('boot',K['boots'],.35,bump=[(200,.1)],spec=.6)],.006)
        s.cap(ft)
        for t,a in(('REMESH',dict(mode='VOXEL',voxel_size=.007,use_smooth_shade=True)),('SMOOTH',dict(factor=.8,iterations=9)),('DISPLACE',dict(strength=.010,mid_level=0))):
            m=ft.modifiers.new(t,t);[setattr(m,k,q) for k,q in a.items()]
        if gloves:
            gl=s.mesh('gloves',s.faces('body',lambda b,z:b.startswith(('wrist','metacarpal','finger'))),[mat('glove',gloves,.6,bump=[(300,.2),(40,.3)])],.007)
        if hair:s.hair(seed)
    def faces(s,g,pred):
        out=[]
        for f in BF[g]:
            if all(pred(s.dom.get(i,'root'),s.v[i][2]) for i in f):out.append(f)
        return out
    def pt(s,h):
        st=h['strategy']
        if st=='CUBE':ids=sorted({i for f in BF[h['cube_name']] for i in f})
        elif st=='MEAN':ids=h['vertex_indices']
        elif st=='VERTEX':ids=[h['vertex_index']]
        else:return Vector(h['default_position'])
        return Vector(s.v[ids].mean(0))
    def rig(s):
        a=bpy.data.armatures.new(s.n+'_a');o=bpy.data.objects.new(s.n+'_rig',a);bpy.context.collection.objects.link(o);bpy.context.view_layer.objects.active=o
        bpy.ops.object.mode_set(mode='EDIT')
        for n,b in RIG.items():
            e=a.edit_bones.new(n);e.head=s.pt(b['head']);e.tail=s.pt(b['tail']);e.roll=b.get('roll',0)
            if (e.tail-e.head).length<1e-4:e.tail=e.head+Vector((0,0,.01))
        for n,b in RIG.items():
            if b.get('parent'):a.edit_bones[n].parent=a.edit_bones[b['parent']]
        bpy.ops.object.mode_set(mode='OBJECT');s.arm=o;o.hide_render=True
    def mesh(s,name,faces,mats,off,sub=1,armature=True):
        ids=sorted({i for f in faces for i in f});mp={i:k for k,i in enumerate(ids)}
        me=bpy.data.meshes.new(name);me.from_pydata([tuple(s.v[i]) for i in ids],[],[[mp[i] for i in f] for f in faces]);me.update()
        o=bpy.data.objects.new(s.n+'_'+name,me);bpy.context.collection.objects.link(o)
        for m in mats:me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        if off:
            nn=[v.normal.copy() for v in me.vertices]
            for v,n in zip(me.vertices,nn):v.co+=n*off
        vg={}
        for i in ids:
            for b,w in s.W.get(i,{}).items():
                if b not in vg:vg[b]=o.vertex_groups.new(name=b)
                vg[b].add([mp[i]],w,'REPLACE')
        if armature:m=o.modifiers.new('arm','ARMATURE');m.object=s.arm;m.use_deform_preserve_volume=True
        if sub:m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=sub
        o['ids']=ids;o.parent=s.arm;return o
    def cap(s,o):
        import bmesh
        b=bmesh.new();b.from_mesh(o.data);e=[x for x in b.edges if x.is_boundary];bmesh.ops.holes_fill(b,edges=e,sides=0);b.to_mesh(o.data);b.free()
    def cloth(s,name,faces,mats,off):
        o=s.mesh(name,faces,mats,off,0);bpy.context.view_layer.objects.active=o
        m=o.modifiers.new('sub0','SUBSURF');m.levels=m.render_levels=1
        bpy.ops.object.modifier_move_to_index(modifier='sub0',index=0);bpy.ops.object.modifier_apply(modifier='sub0')
        pin=o.vertex_groups.new(name='pin');zs=[v.co.z for v in o.data.vertices];hi,lo=max(zs),min(zs)
        for v in o.data.vertices:
            if name=='shirt' and v.co.z>hi-.035 and abs(v.co.x)<.12:pin.add([v.index],1,'REPLACE')
            if name=='shorts' and v.co.z>hi-.03:pin.add([v.index],1,'REPLACE')
        c=o.modifiers.new('cloth','CLOTH');c.settings.quality=12;c.settings.mass=.16;c.settings.tension_stiffness=12;c.settings.compression_stiffness=8;c.settings.shear_stiffness=4;c.settings.bending_stiffness=.05
        c.settings.vertex_group_mass='pin';c.settings.shrink_min=-.045 if name=='shirt' else -.07;c.collision_settings.distance_min=.004;c.collision_settings.use_self_collision=True;c.collision_settings.self_distance_min=.003
        o.modifiers.new('sol','SOLIDIFY').thickness=.0015;m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=1
        return o
    def hair(s,seed):
        rng=np.random.default_rng(seed);b=s.parts['body'].data;hd=s.v[BF['joint-head-2'][0]].mean(0);top=max(s.v[i][2] for f in BF['body'] for i in f)
        P=[];N=[]
        for p in b.polygons:
            c=p.center
            zrel=top-c.z;front=-c.y   # facing -y
            if zrel<.15 and not(front>.075 and zrel>.05) and not(front>.02 and zrel>.10) and abs(c.x)<.081+.02*(zrel<.09):
                k=int(p.area*3.2e6)+1
                vs=[b.vertices[i].co for i in p.vertices]
                for _ in range(min(k,400)):
                    u,w=rng.random(2);q=(vs[0]*(1-u)+vs[1]*u)*(1-w)+(vs[-1]*(1-u)+vs[-2]*u)*w;P.append(q);N.append(p.normal.copy())
        cu=bpy.data.hair_curves.new(s.n+'_hair');cu.add_curves([4]*len(P));L=[]
        for q,n in zip(P,N):
            l=.014+.012*rng.random();d=(n*.35+Vector((rng.normal(0,.25),.75+rng.normal(0,.2),-.35+rng.normal(0,.2)))).normalized()
            L+= [q,q+n*l*.3,q+(n*.5+d*.5)*l*.65,q+d*l*.95+Vector((0,.004,-.004))]
        cu.points.foreach_set('position',np.array(L).ravel());cu.points.foreach_set('radius',np.tile([.00012,.0001,.00008,.00002],len(P)).astype('f'))
        h=bpy.data.materials.new('hair');h.use_nodes=True;N2=h.node_tree.nodes;N2.clear();x=N2.new('ShaderNodeBsdfHairPrincipled');x.inputs['Color'].default_value=(.02,.013,.01,1);u=N2.new('ShaderNodeOutputMaterial');h.node_tree.links.new(x.outputs[0],u.inputs[0]);cu.materials.append(h)
        o=bpy.data.objects.new(s.n+'_hair',cu);bpy.context.collection.objects.link(o);o.parent=s.arm;o.parent_type='BONE';o.parent_bone='head'
        bn=s.arm.data.bones['head'];o.matrix_parent_inverse=(bn.matrix_local@Matrix.Translation((0,bn.length,0))).inverted();s.parts['hair']=o
    # dirs in body space: x=body left, -y=front, z=up
    def pose(s,dirs,frame,loc,yaw,lean=0,twist=0):
        pb=s.arm.pose.bones;sc=bpy.context.scene;sc.frame_set(frame)
        for b in pb:b.rotation_mode='QUATERNION';b.rotation_quaternion=(1,0,0,0)
        s.arm.location=loc;s.arm.rotation_euler=(0,0,yaw);s.arm.keyframe_insert('location');s.arm.keyframe_insert('rotation_euler')
        order=[n for n in RIG if n in dirs]
        def depth(n):
            d=0
            while RIG[n].get('parent'):n=RIG[n]['parent'];d+=1
            return d
        bpy.context.view_layer.update()
        for n in sorted(order,key=depth):
            b=pb[n];cur=(b.tail-b.head).normalized();q=cur.rotation_difference(Vector(dirs[n]).normalized());M=b.matrix.copy();R=q.to_matrix().to_4x4()@M.to_3x3().to_4x4();R.translation=M.translation;b.matrix=R;bpy.context.view_layer.update()
        for sd,cur in(('L',s.curl[0]),('R',s.curl[1])):
            for i in(2,3,4,5):
                for j in(1,2,3):
                    b=pb[f'finger{i}-{j}.{sd}'];w=pb[f'wrist.{sd}'];k=pb[f'metacarpal2.{sd}'];m=pb[f'metacarpal4.{sd}']
                    if not hasattr(s,'sg'):s.sg={}
                    n=(k.tail-w.head).cross(m.tail-w.head).normalized()
                    if sd not in s.sg:
                        B=s.arm.data.bones;q=(B[k.name].tail_local-B[w.name].head_local).cross(B[m.name].tail_local-B[w.name].head_local);s.sg[sd]=1 if q.z<0 else -1
                    n=n*s.sg[sd];d=(b.tail-b.head).normalized();ax=d.cross(n).normalized();M=b.matrix.copy();R=(Quaternion(ax,math.radians(cur*(.8 if j==1 else 1.15)+i*1.5)).to_matrix()@M.to_3x3()).to_4x4();R.translation=M.translation;b.matrix=R;bpy.context.view_layer.update()
        for b in pb:b.keyframe_insert('rotation_quaternion')
def chain(up,lo,part,side):  # helper: same direction for both split bones
    a,b={'arm':('upperarm','lowerarm'),'leg':('upperleg','lowerleg')}[part]
    return {f'{a}01.{side}':up,f'{a}02.{side}':up,f'{b}01.{side}':lo,f'{b}02.{side}':lo}
def spine(d,h=None):
    r={f'spine0{i}':d for i in(5,4,3,2,1)};r.update({'neck01':h or d,'neck02':h or d,'neck03':h or d,'head':h or d});return r
