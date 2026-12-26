"""close-ups in match light: close.py <gk|hero> <frame> <view> [S] [R]"""
import bpy,sys,math,time;sys.path.insert(0,'.');bpy.ops.wm.read_factory_settings(use_empty=True);t0=time.time()
import numpy as np;from mathutils import Vector,Matrix
who,fr,view=sys.argv[1],int(sys.argv[2]),sys.argv[3];S=int(sys.argv[4]) if len(sys.argv)>4 else 24;R=int(sys.argv[5]) if len(sys.argv)>5 else 512;sc=bpy.context.scene;SX='_ff' if '--ff' in sys.argv else ''
if SX:fr=int(sys.argv[6])
with bpy.data.libraries.load(f'{who}{SX}.blend') as(q,d):d.objects=[o for o in q.objects if o.startswith('K_')]
dat=np.load(who+SX+'.npy',allow_pickle=True).item();V={}
for o in d.objects:
    sc.collection.objects.link(o)
    if o.type!='MESH':
        M=Matrix([list(o['rest'])[i:i+4] for i in(0,4,8,12)]);o.matrix_world=Matrix(dat['h'][fr][0].tolist())@M.inverted();continue
    v=dat['v'][o['src']][fr];n=o['src'].split('_',1)[1];V[n]=v;o.matrix_world=Matrix.Identity(4);o.data.vertices.foreach_set('co',v.ravel());o.data.update()
    if n not in('shirt','shorts','sleeve'):o.modifiers.clear()
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
print({k:(len(v),v.min(0).round(2).tolist(),v.max(0).round(2).tolist()) for k,v in V.items() if k in('gloves','boots','body')})
def half(a,k,s):m=a[:,k].mean();return a[a[:,k]>m] if s>0 else a[a[:,k]<=m]
if view=='glove':a=half(V['gloves'],2,1);c=a.mean(0);p=c+np.array([.10,.62,.22]);L=70
eye=np.array(dat['h'][fr][0])[:3,3]
if view in('hand','handR'):a=V['hands'];a=a[a[:,0]>a[:,0].mean()] if view=='hand' else a[a[:,0]<a[:,0].mean()];c=a.mean(0);p=eye+np.array([0,-.20,.12]);L=float(np.linalg.norm(c-p))*135
if view=='boot':a=half(V['boots'],2,1) if who=='hero' else half(V['boots'],0,1);c=a.mean(0);p=c+np.array([.25,.55,.35]) if who=='gk' else c+np.array([.12,.45,.55]);L=60
if view=='boot2':a=half(V['boots'],2,1) if who=='hero' else half(V['boots'],0,1);c=a.mean(0);p=c+np.array([-.75,-.05,.12]);L=70
if view=='knee':a=V['legs'];a=a[a[:,0]>a[:,0].mean()] if who=='gk' else a[a[:,1]<a[:,1].mean()];c=a.mean(0);p=c+(np.array([.10,.55,.40]) if who=='gk' else np.array([.2,-.6,.15]));L=60
if view=='knee2':a=V['legs'];a=a[a[:,0]<a[:,0].mean()];c=a.mean(0);p=c+np.array([-.10,.6,.35]);L=60
if view=='palm':a=half(V['gloves'],2,1);c=a.mean(0);p=c+np.array([-.35,-.55,-.15]);L=70
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(.55,.63,.75,1);b.inputs[1].default_value=.33
for q,e in(((45,-14,32),1),((-45,-14,32),1),((40,40,32),.9),((-40,40,32),.9),((0,70,34),.6)):
    l=bpy.data.lights.new('L','AREA');l.shape='RECTANGLE';l.size=16;l.size_y=3;l.energy=33000*e;l.color=(1,.985,.95);o=bpy.data.objects.new('L',l);o.location=q;o.rotation_euler=(Vector((0,-6,0))-Vector(q)).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(o)
bpy.ops.mesh.primitive_plane_add(size=60);m=bpy.data.materials.new('g');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.10,.17,.025,1);bpy.context.object.data.materials.append(m)
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;cd.lens=L;cd.clip_start=.02;co.location=p.tolist();co.rotation_euler=(Vector(c.tolist())-Vector(p.tolist())).to_track_quat('-Z','Y').to_euler()
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;r.resolution_x=r.resolution_y=R;r.threads_mode='FIXED';r.threads=2;sc.view_settings.view_transform='Standard';r.filepath=f'/tmp/claude-0/s/708839520543/scratchpad/bl/cl_{who}_{view}.png';bpy.ops.render.render(write_still=True);print('done',round(time.time()-t0))
