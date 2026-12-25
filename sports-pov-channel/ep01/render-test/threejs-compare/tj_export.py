import bpy,sys,json,numpy as np;H='/tmp/claude-0/s/708839520543/scratchpad/bl/';bpy.ops.wm.open_mainfile(filepath=H+'t2_gk.blend');sc=bpy.context.scene;sc.frame_set(24);dg=bpy.context.evaluated_depsgraph_get();out=[];blob=b''
def add(a,t):
    global blob
    a=np.ascontiguousarray(a,t);o=len(blob);blob+=a.tobytes();blob+=b'\0'*((-len(blob))%4);return[o,int(a.size)]
for o in bpy.data.objects:
    if o.hide_render or o.type not in('MESH','CURVES') or not o.name.startswith('gk_'):continue
    e=o.evaluated_get(dg);M=np.array(e.matrix_world);n=o.name[3:]
    if o.type=='CURVES':
        d=e.data;p=np.empty(len(d.points)*3,'f');d.points.foreach_get('position',p);p=p.reshape(-1,3)@M[:3,:3].T+M[:3,3];out.append(dict(n=n,curves=add(p,'f4')));continue
    m=e.to_mesh();m.calc_loop_triangles();lt=len(m.loop_triangles);li=np.empty(lt*3,'i');m.loop_triangles.foreach_get('loops',li);vi=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',vi);co=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',co);nr=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('normal',nr)
    R=M[:3,:3];co=co.reshape(-1,3)@R.T+M[:3,3];nr=nr.reshape(-1,3)@R.T;v=vi[li];uv=np.zeros((len(m.loops),2),'f')
    if m.uv_layers:u=np.empty(len(m.loops)*2,'f');m.uv_layers[0].data.foreach_get('uv',u);uv=u.reshape(-1,2)
    ex={}
    for k,w in(('rest',3),('edge',1),('scalp',1)):
        a=m.attributes.get(k)
        if a and a.domain=='POINT':q=np.empty(len(m.vertices)*w,'f');a.data.foreach_get('vector' if w==3 else 'value',q);ex[k]=add(q.reshape(-1,w)[v],'f4')
    out.append(dict(n=n,pos=add(co[v],'f4'),nor=add(nr[v],'f4'),uv=add(uv[li],'f4'),**ex))
open(H+'tj/h.bin','wb').write(blob);json.dump(dict(m=out,hd=list(sc['hd'])),open(H+'tj/h.json','w'));print([x['n'] for x in out],len(blob)//1e6)
