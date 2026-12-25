"""Photo-textured, cloth-simulated footballer. CC0 MakeHuman base/skins + C++ detail maps (detail.cpp)."""
import math,bpy,json,gzip,os,subprocess,bmesh,numpy as np
from mathutils import Vector,Matrix,Quaternion,kdtree
D='/home/user/makehumancommunity/mpfb2/src/mpfb/data/';HERE='/tmp/claude-0/s/708839520543/scratchpad/bl/';MH=HERE+'mh/sys/'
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
def target(v,name,w):
    for l in gzip.open(D+'targets/'+name+'.target.gz','rt'):
        p=l.split()
        if len(p)==4 and p[0][0]!='#':v[int(p[0])]+=w*np.array([float(x) for x in p[1:]])
RIG=json.load(open(D+'rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG);WT=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def img(p,data=False):
    i=bpy.data.images.load(p,check_existing=True)
    if data:i.colorspace_settings.name='Non-Color'
    return i
def base(n):
    m=bpy.data.materials.new(n);m.use_nodes=True;return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def texmat(n,p,rough=.5,alpha=False,tint=None,sat=1,val=1,nrm=None):
    m,N,L,b=base(n);t=N.new('ShaderNodeTexImage');t.image=img(p);h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;h.inputs['Value'].default_value=val;L.new(t.outputs[0],h.inputs['Color']);L.new(h.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=rough
    if alpha:L.new(t.outputs[1],b.inputs['Alpha'])
    if nrm:q=N.new('ShaderNodeTexImage');q.image=img(nrm,True);k=N.new('ShaderNodeNormalMap');L.new(q.outputs[0],k.inputs['Color']);L.new(k.outputs[0],b.inputs['Normal'])
    return m
def skinmat(diff,hmap,val=1.,sat=1.):
    m,N,L,b=base('skin');t=N.new('ShaderNodeTexImage');t.image=img(diff);h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=val;h.inputs['Saturation'].default_value=sat;L.new(t.outputs[0],h.inputs['Color'])
    d=N.new('ShaderNodeTexImage');d.image=img(hmap,True);d.interpolation='Cubic'
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';mx.blend_type='MULTIPLY';mx.inputs[0].default_value=.55;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.18;r.color_ramp.elements[0].color=(.55,.33,.27,1);r.color_ramp.elements[1].position=.50;L.new(d.outputs[0],r.inputs[0]);L.new(h.outputs[0],mx.inputs[6]);L.new(r.outputs[0],mx.inputs[7]);L.new(mx.outputs[2],b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55;bp.inputs['Distance'].default_value=.0011;L.new(d.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    mr=N.new('ShaderNodeMapRange');mr.inputs[1].default_value=.2;mr.inputs[2].default_value=.65;mr.inputs[3].default_value=.62;mr.inputs[4].default_value=.40;L.new(d.outputs[0],mr.inputs[0]);L.new(mr.outputs[0],b.inputs['Roughness'])
    b.inputs['Specular IOR Level'].default_value=.42;b.inputs['Subsurface Weight'].default_value=.30;b.inputs['Subsurface Radius'].default_value=(1,.35,.18);b.inputs['Subsurface Scale'].default_value=.006;return m
def fabric(n,col,rough=.78,tile=.026,bump=.35,sheen=.12,trans=0,macro=0):
    m,N,L,b=base(n);a=N.new('ShaderNodeAttribute');a.attribute_name='rest';mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/tile,)*3;L.new(a.outputs['Vector'],mp.inputs[0])
    t=N.new('ShaderNodeTexImage');t.image=img(HERE+'jersey.png',True);t.projection='BOX';t.projection_blend=.25;L.new(mp.outputs[0],t.inputs[0])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=bump;bp.inputs['Distance'].default_value=.0006;L.new(t.outputs[0],bp.inputs['Height']);last=bp
    if macro:
        no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1;no.inputs['Detail'].default_value=4;no.inputs['Distortion'].default_value=.6;q=N.new('ShaderNodeMapping');q.inputs['Scale'].default_value=(30,30,95);L.new(a.outputs['Vector'],q.inputs[0]);L.new(q.outputs[0],no.inputs['Vector']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=macro;b2.inputs['Distance'].default_value=.006;L.new(no.outputs[0],b2.inputs['Height']);L.new(bp.outputs[0],b2.inputs['Normal']);last=b2
    L.new(last.outputs[0],b.inputs['Normal']);r=N.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*[c*.80 for c in col],1);r.inputs[7].default_value=(*col,1);L.new(t.outputs[0],r.inputs[0]);L.new(r.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.25;b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Sheen Roughness'].default_value=.4;return m
def plain(n,col,rough=.5,spec=.4):
    m,N,L,b=base(n);b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=spec;return m
HEAD=('head','neck02','neck03','jaw','oris','oculi','orbi','levator','special','temporalis','risorius','tongue','eye')
class Human:
    def __init__(s,name,K,race='caucasian',mus=.7,hair=True,nohead=False,long=False,gloves=None,seed=1,face=(),skinval=1.,skinsat=1.,simlevel=2):
        s.n=name;s.curl=(16,22);v=BV.copy();target(v,'macrodetails/universal-male-young-averagemuscle-averageweight',1-mus);target(v,'macrodetails/universal-male-young-maxmuscle-averageweight',mus)
        for r,w in race.items():target(v,f'macrodetails/{r}-male-young',w)
        for n,w in face:target(v,n,w)
        s.vo=v;s.v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1;s.W={}
        for b,l in WT.items():
            for i,w in l:s.W.setdefault(i,{})[b]=w
        s.dom={i:max(d,key=d.get) for i,d in s.W.items()};s.rig();s.parts={};s.sg={}
        zt=s.v[BF['joint-neck'][0]].mean(0)[2];tor=lambda b:b.startswith(('spine','clavicle','breast','pelvis','root','upperleg','neck'))
        h=f'{HERE}{name}_skin.png'
        if not os.path.exists(h):s.bake(h)
        sk=skinmat(K['skin'],h,skinval,skinsat)
        def bodypred(b,z):
            if b.startswith(('foot','toe')):return False
            if nohead and (b.startswith(HEAD)):return False
            if b.startswith(('spine','pelvis','root','breast')) and -.02<z<.38:return False
            if b.startswith(('upperarm','lowerarm01')):return False
            if gloves and b.startswith(('metacarpal','finger','wrist','lowerarm')):return False
            return True
        s.parts['body']=s.mesh('body','body',bodypred,[sk],0,1);s.col=s.mesh('col','body',lambda b,z:True,[sk],0,0);s.col.hide_render=True
        T='helper-tights';sh=fabric('shirt',K['shirt']);tr=fabric('trim',K['trim']);so=fabric('shorts',K['shorts'],.7)
        s.mesh('under',T,lambda b,z:(tor(b) and 0<z<zt-.01) or b.startswith(('shoulder','upperarm01','clavicle')),[sh],.004,1);s.mesh('undersh',T,lambda b,z:b.startswith(('pelvis','root','upperleg','spine05')) and -.33<z<.02,[so],.004,1)
        arms=('shoulder','upperarm01','upperarm02')+(('lowerarm',) if long else ())
        s.shirt=s.cloth('shirt',T,lambda b,z:(tor(b) and -.10<z<zt+.035) or b.startswith(arms),[sh,tr],.015,simlevel);s.shorts=s.cloth('shorts',T,lambda b,z:b.startswith(('pelvis','root','upperleg','spine05','spine04')) and -.42<z<.04,[so,tr],.011,simlevel)
        s.mesh('socks',T,lambda b,z:b.startswith(('lowerleg','foot')) and z<-.47,[fabric('sock',K['socks'],.85,.018,.8,.3,macro=.25)],.004,2)
        if not long:s.mesh('sleeve',T,lambda b,z:b.startswith(('lowerarm','upperarm')),[fabric('sleeve',K['sleeve'],.7,.016,.3,.15,macro=.55)],.0042,2)
        s.proxy('boots','clothes/shoes02/shoes02',texmat('boot',MH+'clothes/shoes02/shoes02_diffuse.png',.42,sat=K.get('bootsat',.1),val=K.get('bootval',1)),1,cut=lambda p:p[2]<-.845)
        if gloves:
            g=s.mesh('gloves','body',lambda b,z:b.startswith(('wrist','metacarpal','finger','lowerarm02')),[fabric('glove',gloves,.55,.012,.5,.05,macro=.3)],.0075,2)
        if not nohead:
            for n,d,mt in(('eyes','eyes/high-poly/high-poly',texmat('eye',MH+'eyes/materials/brown_eye.png',.08)),('brow','eyebrows/eyebrow012/eyebrow012',None),('lash','eyelashes/eyelashes01/eyelashes01',None)):
                s.proxy(n,d,mt or texmat(n,MH+d+'.png',.6,True,val=.35),1 if n=='eyes' else 0)
        if hair:s.hair(seed)
    def bake(s,out):
        p=out[:-4]+'.txt'
        with open(p,'w') as f:
            for q,u in zip(BF['body'],BU['body']):
                b=s.dom.get(q[0],'root');rg=1 if b.startswith(('finger','metacarpal','wrist','lowerarm02')) else 2 if b.startswith(HEAD) else 0
                for t in([0,1,2],[0,2,3]) if len(q)==4 else([0,1,2],):f.write(' '.join(' '.join(f'{x:.6f}' for x in(*u[i],*s.v[q[i]])) for i in t)+f' {rg}\n')
        subprocess.run([HERE+'detail','skin',p,out[:-4]+'.pgm','4096'],check=True);from PIL import Image;Image.fromarray(np.array(Image.open(out[:-4]+'.pgm')).astype('uint16')).save(out)
    def pt(s,h):
        st=h['strategy']
        if st=='CUBE':ids=sorted({i for f in BF[h['cube_name']] for i in f})
        elif st=='MEAN':ids=h['vertex_indices']
        elif st=='VERTEX':ids=[h['vertex_index']]
        else:return Vector(h['default_position'])
        return Vector(s.v[ids].mean(0))
    def rig(s):
        a=bpy.data.armatures.new(s.n+'_a');o=bpy.data.objects.new(s.n+'_rig',a);bpy.context.collection.objects.link(o);bpy.context.view_layer.objects.active=o;bpy.ops.object.mode_set(mode='EDIT')
        for n,b in RIG.items():
            e=a.edit_bones.new(n);e.head=s.pt(b['head']);e.tail=s.pt(b['tail']);e.roll=b.get('roll',0)
            if (e.tail-e.head).length<1e-4:e.tail=e.head+Vector((0,0,.01))
        for n,b in RIG.items():
            if b.get('parent'):a.edit_bones[n].parent=a.edit_bones[b['parent']]
        bpy.ops.object.mode_set(mode='OBJECT');s.arm=o;o.hide_render=True
    def build(s,name,P,faces,uvs,wts,mats,off,sub,arm=True):
        ids=sorted({i for f in faces for i in f});mp={i:k for k,i in enumerate(ids)};me=bpy.data.meshes.new(name);me.from_pydata([tuple(P[i]) for i in ids],[],[[mp[i] for i in f] for f in faces]);me.update()
        uv=me.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',np.array([c for f in uvs for c in f],'f').ravel());o=bpy.data.objects.new(s.n+'_'+name,me);bpy.context.collection.objects.link(o)
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        if off:
            nn=[v.normal.copy() for v in me.vertices]
            for v,n in zip(me.vertices,nn):v.co+=n*off
        at=me.attributes.new('rest','FLOAT_VECTOR','POINT');q=np.empty(len(ids)*3,'f');me.vertices.foreach_get('co',q);at.data.foreach_set('vector',q);vg={}
        for i in ids:
            for b,w in wts(i).items():
                g=vg.get(b)
                if g is None:g=vg[b]=o.vertex_groups.new(name=b)
                g.add([mp[i]],w,'ADD')
        if arm:m=o.modifiers.new('arm','ARMATURE');m.object=s.arm;m.use_deform_preserve_volume=True
        if sub:m=o.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=sub
        o.parent=s.arm;return o
    def mesh(s,name,g,pred,mats,off,sub=1):
        F=[];U=[]
        for f,u in zip(BF[g],BU[g]):
            if all(pred(s.dom.get(i,'root'),s.v[i][2]) for i in f):F.append(f);U.append(u)
        return s.build(name,s.v,F,U,lambda i:s.W.get(i,{}),mats,off,sub)
    def proxy(s,name,path,mt,sub,cut=None):
        ref=[];sc=[1,1,1];on=False;obj=None
        for l in open(MH+path+'.mhclo'):
            p=l.split()
            if not p:continue
            if p[0]=='obj_file':obj=p[1]
            elif p[0] in('x_scale','y_scale','z_scale'):k='xyz'.index(p[0][0]);sc[k]=abs(s.vo[int(p[1])][k]-s.vo[int(p[2])][k])/float(p[3])
            elif p[0]=='verts':on=True
            elif on:
                if p[0].lstrip('-').isdigit() and len(p) in(1,9):
                    ref.append(([int(p[0])]*3,[1,0,0],[0,0,0]) if len(p)==1 else([int(x) for x in p[:3]],[float(x) for x in p[3:6]],[float(x) for x in p[6:9]]))
                elif p[0]=='delete_verts':on=False
        V=np.array([sum(w*s.vo[i] for i,w in zip(a,b))+np.array(d)*sc for a,b,d in ref]);V=np.stack([V[:,0],-V[:,2],V[:,1]],1)*.1;_,F,U=loadobj(MH+os.path.dirname(path)+'/'+obj);F=sum(F.values(),[]);U=sum(U.values(),[])
        if cut:k=[all(cut(V[i]) for i in f) for f in F];F=[f for f,x in zip(F,k) if x];U=[f for f,x in zip(U,k) if x]
        def wt(i):
            r={}
            for j,w in zip(ref[i][0],ref[i][1]):
                for b,x in s.W.get(j,{}).items():r[b]=r.get(b,0)+max(0,w)*x
            t=sum(r.values()) or 1;return{b:x/t for b,x in r.items() if x/t>.01}
        return s.build(name,V,F,U,wt,[mt],0,sub)
    def cloth(s,name,g,pred,mats,off,lev):
        o=s.mesh(name,g,pred,mats,off,0);bpy.context.view_layer.objects.active=o;m=o.modifiers.new('sub0','SUBSURF');m.levels=m.render_levels=lev;bpy.ops.object.modifier_move_to_index(modifier='sub0',index=0);bpy.ops.object.modifier_apply(modifier='sub0');me=o.data
        b=bmesh.new();b.from_mesh(me);B={'neck':[],'arm':[],'hem':[]};top=max(v.co.z for v in b.verts)
        for v in b.verts:
            if v.is_boundary:B['neck' if v.co.z>top-.07 and abs(v.co.x)<.13 else 'arm' if abs(v.co.x)>.22 else 'hem'].append(v.co.copy())
        b.free()
        if name=='shirt':
            for k,w in(('neck',.020),('arm',.022)):
                if not B[k]:continue
                t=kdtree.KDTree(len(B[k]));[t.insert(c,i) for i,c in enumerate(B[k])];t.balance()
                for p in me.polygons:
                    if t.find(p.center)[2]<w:p.material_index=1
        pin=o.vertex_groups.new(name='pin');zs=[v.co.z for v in me.vertices];hi=max(zs)
        for v in me.vertices:
            if (name=='shirt' and v.co.z>hi-.035 and abs(v.co.x)<.12) or(name=='shorts' and v.co.z>hi-.03):pin.add([v.index],1,'REPLACE')
        c=o.modifiers.new('cloth','CLOTH');q=c.settings;q.quality=10;q.mass=.05;q.tension_stiffness=14;q.compression_stiffness=9;q.shear_stiffness=5;q.bending_stiffness=.02;q.air_damping=1.4;q.vertex_group_mass='pin';q.shrink_min=-.055 if name=='shirt' else -.07
        k=c.collision_settings;k.distance_min=.003;k.collision_quality=4;k.use_self_collision=True;k.self_distance_min=.002;o.modifiers.new('sol','SOLIDIFY').thickness=.0012;return o
    def hair(s,seed):
        rng=np.random.default_rng(seed);b=s.parts['body'].data;hd=s.v[BF['joint-head-2'][0]].mean(0);top=max(s.v[i][2] for f in BF['body'] for i in f);P=[];Nn=[]
        for p in b.polygons:
            c=p.center;zr=top-c.z;fr=-c.y
            if zr<.16 and abs(c.x)<.095 and c.z>hd[2]-.05 and not(fr>.088 and zr>.034) and not(fr>.03 and zr>.075+.02*rng.random()) and not(fr>-.01 and zr>.115):
                vs=[b.vertices[i] for i in p.vertices];k=int(p.area*1.1e6)+1
                R=rng.random((k,2))
                for u,w in R:
                    f=lambda a:(a[0]*(1-u)+a[1]*u)*(1-w)+(a[-1]*(1-u)+a[-2]*u)*w
                    P.append((f([x.co for x in vs]),f([x.normal for x in vs]).normalized(),zr))
        pts=[]
        for q,n,zr in P:
            l=(.010+.024*max(0,1-zr/.09))*(.75+.5*rng.random());fl=Vector((.25*math.sin(q.x*60+q.y*35),.8,.12+.25*math.sin(q.x*90)));fl=(fl-n*fl.dot(n)).normalized();d=(n*(.75-.35*min(1,zr/.08))+fl*.75+Vector(rng.normal(0,.10,3))).normalized();q=q-n*.001;pts+=[q,q+(n*.6+d*.4)*l*.35,q+(n*.25+d*.75)*l*.7,q+d*l+fl*l*.18]
        cu=bpy.data.hair_curves.new(s.n+'_hair');cu.add_curves([4]*len(P));cu.points.foreach_set('position',np.array(pts,'f').ravel());cu.points.foreach_set('radius',np.tile([.000045,.000042,.000035,.00001],len(P)).astype('f')*1.25)
        h=bpy.data.materials.new('hair');h.use_nodes=True;N=h.node_tree.nodes;N.clear();x=N.new('ShaderNodeBsdfHairPrincipled');x.inputs['Color'].default_value=(.030,.018,.011,1);x.inputs['Roughness'].default_value=.32;u=N.new('ShaderNodeOutputMaterial');h.node_tree.links.new(x.outputs[0],u.inputs[0]);cu.materials.append(h)
        o=bpy.data.objects.new(s.n+'_hair',cu);bpy.context.collection.objects.link(o);o.parent=s.arm;o.parent_type='BONE';o.parent_bone='head';bn=s.arm.data.bones['head'];o.matrix_parent_inverse=(bn.matrix_local@Matrix.Translation((0,bn.length,0))).inverted();s.parts['hair']=o;print('hair strands',len(P))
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
