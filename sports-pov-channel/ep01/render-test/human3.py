"""Garments cut as real patterns + solved in cloth.cpp; hair with real hairline; proper boots."""
from human2 import *
import human2,struct
from parts4 import hands4,gloves4,legs4,boots4
T='helper-tights'
def interp(x,xs,ys):return np.interp(x,xs,ys)
def hull_r(pts,nb=72):
    """radius of convex hull of 2D points around origin at nb angles"""
    th=np.arange(nb)*2*np.pi/nb;P=sorted(map(tuple,pts));cr=lambda o,a,b:(a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def half(P):
        h=[]
        for p in P:
            while len(h)>1 and cr(h[-2],h[-1],p)<=0:h.pop()
            h.append(p)
        return h[:-1]
    H=np.array(half(P)+half(P[::-1]));out=np.zeros(nb)
    for i in range(len(H)):
        a=H[i];b=H[(i+1)%len(H)];e=b-a;n=np.array([e[1],-e[0]]);d=n@a;c=n[0]*np.cos(th)+n[1]*np.sin(th)
        with np.errstate(all='ignore'):r=np.where(c>1e-9,d/c,np.inf)
        out=r if i==0 else np.minimum(out,r)
    return np.where(np.isfinite(out)&(out>0),out,0)
def drape(P,w,p0,p1,ease,hang,step=.02,nb=72):
    """reshape verts P (weight w) around axis p0->p1: hull each slice, hang from the widest slice above, add ease(t metres)"""
    ax=p1-p0;L=np.linalg.norm(ax);ax/=L;u=np.cross(ax,[0,1.,0]);u/=np.linalg.norm(u);v=np.cross(ax,u);q=P-p0;t=q@ax;a=q@u;b=q@v;sel=w>.5;t0=t[sel].min();ns=int((t[sel].max()-t0)/step)+2;R=np.zeros((ns,nb))
    for i in range(ns):
        m=sel&(abs(t-t0-i*step)<step*.9)
        R[i]=hull_r(np.stack([a[m],b[m]],1),nb) if m.sum()>6 else (R[i-1] if i else 0)
    for i in range(1,ns):R[i]=np.maximum(R[i],R[i-1]*hang)
    for _ in range(3):
        R[1:-1]=(R[:-2]+2*R[1:-1]+R[2:])/4;R=(np.roll(R,1,1)+2*R+np.roll(R,-1,1))/4
    th=(np.arctan2(b,a)%(2*np.pi))/(2*np.pi)*nb;j=np.floor(th).astype(int)%nb;fj=th-np.floor(th);x=np.clip((t-t0)/step,0,ns-1.001);i=x.astype(int);fi=x-i
    g=lambda i,j:R[np.clip(i,0,ns-1),j%nb];rr=(g(i,j)*(1-fj)+g(i,j+1)*fj)*(1-fi)+(g(i+1,j)*(1-fj)+g(i+1,j+1)*fj)*fi;r=np.hypot(a,b)+1e-9;nr=np.maximum(r,rr)+ease(t);k=1+(nr/r-1)*w
    return p0+np.outer(t,ax)+np.outer(a*k,u)+np.outer(b*k,v)
def kit(n,col,trim,band=None,rough=.72,tile=.026,bump=.3,macro=0,pat=None):
    m=fabric(n,col,rough,tile,bump,.10,macro=macro);N=m.node_tree.nodes;L=m.node_tree.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket
    e=N.new('ShaderNodeAttribute');e.attribute_name='edge';mt=N.new('ShaderNodeMath');mt.operation='LESS_THAN';mt.inputs[1].default_value=.018;L.new(e.outputs['Fac'],mt.inputs[0]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mt.outputs[0],mx.inputs[0]);L.new(src,mx.inputs[6]);mx.inputs[7].default_value=(*trim,1);last=mx.outputs[2]
    if pat:
        a=N.new('ShaderNodeAttribute');a.attribute_name='rest';x=N.new('ShaderNodeSeparateXYZ');L.new(a.outputs['Vector'],x.inputs[0])
        def mm(op,*v):
            n=N.new('ShaderNodeMath');n.operation=op
            for i,k in enumerate(v):
                if isinstance(k,(int,float)):n.inputs[i].default_value=k
                else:L.new(k,n.inputs[i])
            return n.outputs[0]
        ax=mm('ABSOLUTE',x.outputs[0]);w=mm('SINE',mm('MULTIPLY',mm('ADD',x.outputs[2],mm('MULTIPLY',ax,.55)),150.));st=mm('MULTIPLY',mm('GREATER_THAN',w,.35),mm('MINIMUM',mm('MAXIMUM',mm('MULTIPLY',mm('SUBTRACT',x.outputs[2],.12),3.2),0.),1.));sl=mm('GREATER_THAN',mm('SUBTRACT',ax,mm('MULTIPLY',mm('SUBTRACT',.60,x.outputs[2]),.35)),.165)
        for f,c,k in((st,pat[0],.75),(sl,pat[1],1.)):
            q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(mm('MULTIPLY',f,k),q.inputs[0]);L.new(last,q.inputs[6]);q.inputs[7].default_value=(*c,1);last=q.outputs[2]
    # stitch groove
    s=N.new('ShaderNodeMath');s.operation='COMPARE';s.inputs[1].default_value=.0195;s.inputs[2].default_value=.0011;L.new(e.outputs['Fac'],s.inputs[0]);h=N.new('ShaderNodeAttribute');h.attribute_name='hem';s2=N.new('ShaderNodeMath');s2.operation='COMPARE';s2.inputs[1].default_value=.021;s2.inputs[2].default_value=.0010;L.new(h.outputs['Fac'],s2.inputs[0]);ad=N.new('ShaderNodeMath');ad.operation='MAXIMUM';L.new(s.outputs[0],ad.inputs[0]);L.new(s2.outputs[0],ad.inputs[1]);dk=N.new('ShaderNodeMix');dk.data_type='RGBA';dk.blend_type='MULTIPLY';ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.45;L.new(ad.outputs[0],ml.inputs[0]);L.new(ml.outputs[0],dk.inputs[0]);L.new(last,dk.inputs[6]);dk.inputs[7].default_value=(.25,.25,.27,1);last=dk.outputs[2]
    if band:
        a=N.new('ShaderNodeAttribute');a.attribute_name='rest';x=N.new('ShaderNodeSeparateXYZ');L.new(a.outputs['Vector'],x.inputs[0]);c=N.new('ShaderNodeMath');c.operation='COMPARE';c.inputs[1].default_value=band[0];c.inputs[2].default_value=band[1];L.new(x.outputs[2],c.inputs[0]);q=N.new('ShaderNodeMix');q.data_type='RGBA';L.new(c.outputs[0],q.inputs[0]);L.new(last,q.inputs[6]);q.inputs[7].default_value=(*band[2],1);last=q.outputs[2]
    L.new(last,b.inputs['Base Color']);return m
class Human3(Human):
    def __init__(s,name,K,race,mus=.7,nohead=False,long=False,gloves=None,seed=1,face=(),skinval=1.,skinsat=1.):
        s.n=name;s.curl=(16,22);v=BV.copy();target(v,'macrodetails/universal-male-young-averagemuscle-averageweight',1-mus);target(v,'macrodetails/universal-male-young-maxmuscle-averageweight',mus)
        for r,w in race.items():target(v,f'macrodetails/{r}-male-young',w)
        for n,w in face:target(v,n,w)
        s.vo=v;s.v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1;s.W={}
        for b,l in WT.items():
            for i,w in l:s.W.setdefault(i,{})[b]=w
        s.dom={i:max(d,key=d.get) for i,d in s.W.items()};s.rig();s.parts={};s.sg={};s.garments=[]
        J=lambda j:s.v[BF[j][0]].mean(0);zt=J('joint-neck')[2];tor=lambda b:b.startswith(('spine','clavicle','breast','pelvis','root','upperleg','neck'))
        h=f'{HERE}{name}_skin.png'
        if not os.path.exists(h):s.bake(h)
        sk=skinmat(K['skin'],h,skinval,skinsat);s.sk=sk
        def bodypred(b,z):
            if b.startswith(('foot','toe')):return False
            if nohead and b.startswith(HEAD):return False
            if b.startswith(('spine','pelvis','root','breast')) and -.02<z<.38:return False
            if b.startswith(('upperarm','lowerarm01')):return False
            if b.startswith(('metacarpal','finger','wrist','lowerarm','upperleg','lowerleg')):return False
            return True
        s.parts['body']=s.mesh('body','body',bodypred,[sk],0,1);s.col=s.mesh('col','body',lambda b,z:True,[sk],0,0);s.col.hide_render=True
        s.AZ=J('joint-l-ankle')[2]
        arms=('shoulder','upperarm01','upperarm02')+(('lowerarm',) if long else ())
        sh=s.panel('shorts',lambda b,z:b.startswith(('pelvis','root','upperleg','spine05','spine04')) and -.300<z<.045,kit('shorts',K['shorts'],K['shorts'],rough=.62,tile=.018),.006);P=s.get(sh)
        for sd in(1,-1):
            hip=J('joint-%s-upper-leg'%('l' if sd>0 else 'r'));kn=J('joint-%s-knee'%('l' if sd>0 else 'r'));w=np.clip((-P[:,2]-.015)/.09,0,1)*np.clip(P[:,0]*sd/.03,0,1);P=drape(P,w,hip+(hip-kn)*.1,kn,lambda t:np.interp(t,[0,.12,.42],[.004,.012,.030]),.985)
        s.put(sh,P,1.0);s.reg(sh,1.02,pin=lambda q,e,h:q[:,2]>q[:,2].max()-.022,md=lambda q,e,h:np.interp(q[:,2],[-.30,-.05,.03],[.05,.025,.01]))
        if not long:
            sl=s.panel('sleeve',lambda b,z:b.startswith(('lowerarm','upperarm02','wrist')),kit('sleeve',K['sleeve'],K['sleeve'],rough=.7,tile=.016),.0035,clamp=lambda q:s.cuff(q,.006));s.put(sl,s.get(sl),1.0);s.reg(sl,1.07,pin=lambda q,e,h:(abs(q[:,0])<abs(q[:,0]).min()+.03),md=lambda q,e,h:np.full(len(q),.012))
        st=s.panel('shirt',lambda b,z:(tor(b) and -.115<z<zt+.03) or b.startswith(arms),kit('shirt',K['shirt'],K['trim'],tile=.042,pat=K.get('pat')),.005,clamp=s.cuff if long else None);P=s.get(st);tw=s.gw(st,lambda b:tor(b) or b.startswith('shoulder'))
        # torso drop from chest, arms as tubes
        w=np.clip(tw*1.6-.3,0,1)*np.interp(P[:,2],[.36,.47],[1,0]);P=drape(P,w,np.array([0,-.035,.62]),np.array([0,-.035,-.2]),lambda t:np.interp(t,[.15,.35,.75],[.010,.020,.026]),.985)
        for sd in(1,-1):
            c='l' if sd>0 else 'r';a=J(f'joint-{c}-shoulder');e=J(f'joint-{c}-elbow');w=(1-tw)*(P[:,0]*sd>0);d=lambda t:np.interp(t,[.0,.10,.22,.30],[.004,.011,.017,.013 if long else .020])
            aw=s.gw(st,lambda b:b.startswith('lowerarm'));P=drape(P,np.clip(w*1.5-.3,0,1)*(1-aw),a+(a-e)*.15,e,d,.975)
        s.put(st,P,1.0);s.reg(st,1.055 if long else 1.035,pin=lambda q,e,h:(e<.012)&(q[:,2]>.5),md=lambda q,e,h:np.where((abs(q[:,0])<.2)&(q[:,2]>zt-.09),.012,np.where(abs(q[:,0])>.24,.045,np.interp(q[:,2],[-.1,.2,.45],[.13,.075,.035]))),under=('shorts','sleeve'))
        s.panel('socks',lambda b,z:b.startswith(('lowerleg','foot')) and s.AZ-.034<z<-.395,kit('sock',K['socks'],K['socks'],K.get('band'),.85,.016,.7,.10),.0045,clamp=lambda q:np.stack([q[:,0]*0,q[:,1]*0,-np.maximum(q[:,2]+.425,0)*.98],1))
        s.mesh('undersh',T,lambda b,z:b.startswith(('pelvis','root','upperleg','spine05')) and -.22<z<.02,[kit('us',K['shorts'],K['shorts'])],.002,1)
        boots4(s,K['boot'],seed);legs4(s,K['skin'],skinval,skinsat,seed)
        gloves4(s,seed) if gloves else hands4(s,K['skin'],skinval,skinsat,seed)
        if not nohead:
            for n,d,mt in(('eyes','eyes/high-poly/high-poly',texmat('eye',MH+'eyes/materials/brown_eye.png',.06)),('brow','eyebrows/eyebrow012/eyebrow012',None),('lash','eyelashes/eyelashes01/eyelashes01',None)):s.proxy(n,d,mt or texmat(n,MH+d+'.png',.6,True,val=.35),1 if n=='eyes' else 0)
            s.hair3(seed)
    def panel(s,name,pred,mt,off,keep=False,clamp=None):
        o=s.mesh(name,T,pred,[mt],off,0);bpy.context.view_layer.objects.active=o;m=o.modifiers.new('s0','SUBSURF');m.levels=m.render_levels=2;m.boundary_smooth='ALL';bpy.ops.object.modifier_move_to_index(modifier='s0',index=0);bpy.ops.object.modifier_apply(modifier='s0');me=o.data
        if clamp:
            q=s.get(o);k=clamp(q);q=q+k;me.vertices.foreach_set('co',q.astype('f').ravel());me.update();cl=np.linalg.norm(k,axis=1)>1e-9;b=bmesh.new();b.from_mesh(me);bmesh.ops.delete(b,geom=[f for f in b.faces if all(cl[v.index] for v in f.verts)],context='FACES');b.to_mesh(me);b.free();me.update()
        b=bmesh.new();b.from_mesh(me);L=[];q=np.array([v.co for v in b.verts]);top=q[:,2].max()
        for e in b.edges:
            if e.is_boundary:c=(e.verts[0].co+e.verts[1].co)/2;L.append((('hem' if name in('shirt','shorts','sleeve','socks') and abs(c.z-q[:,2].min())<.14 and abs(c.x)<.3 and name!='sleeve' else 'edge'),e.verts[0].co.copy(),e.verts[1].co.copy()))
        b.free();from mathutils.geometry import intersect_point_line
        for k in('edge','hem'):
            S=[(a,c) for n,a,c in L if n==k];d=np.full(len(q),1.)
            if S:
                kd=kdtree.KDTree(len(S)*3);[kd.insert(a.lerp(c,(j+.5)/3),i*3+j) for i,(a,c) in enumerate(S) for j in range(3)];kd.balance();d=np.array([kd.find(Vector(p))[2] for p in q])
            at=me.attributes.new(k,'FLOAT','POINT');at.data.foreach_set('value',d.astype('f'))
        s.parts[name]=o;return o
    def cuff(s,q,T0=-.034):
        d=np.zeros_like(q)
        for c,sg in(('l',1),('r',-1)):
            W=s.v[BF[f'joint-{c}-hand'][0]].mean(0);E=s.v[BF[f'joint-{c}-elbow'][0]].mean(0);a=W-E;L=np.linalg.norm(a);a/=L;t=(q-W)@a;m=(q[:,0]*sg>0)&(t>T0)&(np.linalg.norm(q-W-np.outer(t,a),axis=1)<.09);d-=np.outer(np.where(m,(t-T0)*.98,0),a)
        return d
    def get(s,o):a=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',a);return a.reshape(-1,3).astype(float)
    def gw(s,o,f):
        nm={g.index:g.name for g in o.vertex_groups};r=np.zeros(len(o.data.vertices))
        for v in o.data.vertices:
            t=sum(g.weight for g in v.groups) or 1;r[v.index]=sum(g.weight for g in v.groups if f(nm[g.group]))/t
        return r
    def put(s,o,P,_):
        # light laplacian on interior to remove anatomy, then write back
        me=o.data;E=np.array([e.vertices[:] for e in me.edges]);n=np.zeros(len(P));np.add.at(n,E.ravel(),1);d=np.empty(len(P),'f');me.attributes['edge'].data.foreach_get('value',d);h=np.empty(len(P),'f');me.attributes['hem'].data.foreach_get('value',h);k=(np.minimum(d,h)>.002)[:,None]*.5
        for _ in range(3):
            a=np.zeros_like(P);np.add.at(a,E[:,0],P[E[:,1]]);np.add.at(a,E[:,1],P[E[:,0]]);P=P+(a/n[:,None]-P)*k
        me.vertices.foreach_set('co',P.astype('f').ravel());me.update()
    def reg(s,o,ex,pin,md,under=None):
        me=o.data;q=s.get(o);e=np.empty(len(q),'f');h=e.copy();me.attributes['edge'].data.foreach_get('value',e);me.attributes['hem'].data.foreach_get('value',h);t=[];u=[]
        for p in me.polygons:
            v=p.vertices
            for i in range(1,len(v)-1):t.append((v[0],v[i],v[i+1]));u.append(p.index)
        s.garments.append(dict(o=o,rest=q.astype('f'),tri=np.array(t,'i'),quad=np.array(u,'i'),pin=pin(q,e,h).astype('f'),md=md(q,e,h).astype('f'),ex=ex,under=under))
    def hair3(s,seed):
        rng=np.random.default_rng(seed);me=s.parts['body'].data;zt=max(v.co.z for v in me.vertices);dz=zt-.849
        A=np.array([0,25,42,58,72,85,100,125,150,180.]);Z=np.array([.800,.798,.788,.768,.735,.745,.768,.722,.672,.662])+dz-.004
        hl=lambda c:np.interp(np.degrees(np.arctan2(abs(c[0]+.0037),-(c[1]+.055))),A,Z);G=rng.random((900,3))
        sc=me.attributes.new('scalp','FLOAT','POINT')
        for v in me.vertices:sc.data[v.index].value=float(np.clip((v.co.z-hl(v.co)+.004)/.014,0,1)) if v.co.z>.6 else 0
        P=[]
        for p in me.polygons:
            c=p.center
            if c.z<.62 or c.z<hl(c)-.012:continue
            vs=[me.vertices[i] for i in p.vertices];k=rng.poisson(p.area*1.5e6)
            for u,w in rng.random((k,2)):
                f=lambda a:(a[0]*(1-u)+a[1]*u)*(1-w)+(a[-1]*(1-u)+a[-2]*u)*w;q=f([x.co for x in vs]);g=(q.z-hl(q))+rng.normal(0,.0035)
                if g>0:P.append((q,f([x.normal for x in vs]).normalized(),g))
        R=np.array([p[0] for p in P]);ci=rng.choice(len(R),min(1700,len(R)),False);kd=kdtree.KDTree(len(ci));[kd.insert(Vector(R[i]),n) for n,i in enumerate(ci)];kd.balance();cr=rng.normal(0,1,(len(ci),3));pts=[]
        for q,n,g in P:
            top=float(np.clip((q.z-(.775+dz))/.035,0,1));l=(.004+.010*min(1,g/.05))*(1-top)+(.019+.012*rng.random())*top;_,ix,_=kd.find(q);c=cr[ix]
            fl=Vector((.55+.25*c[0],-.45+.25*c[1],.10)) if top>.3 else Vector((.05*c[0],.45,-.85));fl=(fl-n*fl.dot(n)).normalized();up=.55*top+.22;d=(n*up+fl*(1-.35*top)+Vector(c)*.10+Vector(rng.normal(0,.07,3))).normalized();q0=q-n*.001;tip=q0+d*l+fl*l*.25-Vector((0,0,1))*l*.10*top
            ct=Vector(R[ci[ix]]);tip+=((ct+(tip-q0))-tip)*(.45*top);pts+=[q0,q0+(n*.5+d*.5)*l*.35,q0.lerp(tip,.70)+n*l*.10,tip]
        cu=bpy.data.hair_curves.new(s.n+'_hair');cu.add_curves([4]*len(P));cu.points.foreach_set('position',np.array(pts,'f').ravel());cu.points.foreach_set('radius',np.tile([.000058,.000056,.000046,.000014],len(P)).astype('f'))
        h=bpy.data.materials.new('hair');h.use_nodes=True;N=h.node_tree.nodes;N.clear();x=N.new('ShaderNodeBsdfHairPrincipled');x.inputs['Color'].default_value=(.014,.008,.005,1);x.inputs['Roughness'].default_value=.30;u=N.new('ShaderNodeOutputMaterial');h.node_tree.links.new(x.outputs[0],u.inputs[0]);cu.materials.append(h)
        o=bpy.data.objects.new(s.n+'_hair',cu);bpy.context.collection.objects.link(o);o.parent=s.arm;o.parent_type='BONE';o.parent_bone='head';bn=s.arm.data.bones['head'];o.matrix_parent_inverse=(bn.matrix_local@Matrix.Translation((0,bn.length,0))).inverted();s.parts['hair']=o;print('hair strands',len(P))
        N=s.sk.node_tree.nodes;L=s.sk.node_tree.links;b=N['Principled BSDF'];src=b.inputs['Base Color'].links[0].from_socket;a=N.new('ShaderNodeAttribute');a.attribute_name='scalp';m=N.new('ShaderNodeMix');m.data_type='RGBA';ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=.82;L.new(a.outputs['Fac'],ml.inputs[0]);L.new(ml.outputs[0],m.inputs[0]);L.new(src,m.inputs[6]);m.inputs[7].default_value=(.045,.030,.022,1);L.new(m.outputs[2],b.inputs['Base Color'])
def verts(o,dg):
    e=o.evaluated_get(dg);m=e.to_mesh();a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);a=a.reshape(-1,3);M=np.array(e.matrix_world);e.to_mesh_clear();return(a@M[:3,:3].T+M[:3,3]).astype('f')
def solve(H,frames,sub=14,it=4,kb=.004,drag=.55):
    """frames: scene frames. returns {garment object name: (nf,nv,3)}"""
    sc=bpy.context.scene;g=H.garments;sk={i:[] for i in range(len(g))};B=[]
    for f in frames:
        sc.frame_set(f);dg=bpy.context.evaluated_depsgraph_get();B.append(verts(H.col,dg))
        for i,x in enumerate(g):sk[i].append(verts(x['o'],dg))
    B=np.stack(B);H.col.data.calc_loop_triangles();bt=np.array([t.vertices[:] for t in H.col.data.loop_triangles],'i');out={};done={}
    for i,x in enumerate(g):
        b=B;t=bt;nm=x['o'].name.split('_',1)[1]
        for w in x['under'] or ():
            if w in done:u=done[w];t=np.concatenate([t,u[1]+b.shape[1]]);b=np.concatenate([b,u[0]],1)
        K=np.stack(sk[i]);p=f'{HERE}c_{H.n}_{nm}'
        with open(p+'.in','wb') as f:
            f.write(struct.pack('5i',K.shape[1],len(x['tri']),b.shape[1],len(t),len(frames)))
            for a in(x['rest'],x['tri'],x['pin'],x['md'],t,x['quad'],K,b):f.write(np.ascontiguousarray(a).tobytes())
        print(subprocess.run([HERE+'cloth',p+'.in',p+'.out',str(sub),str(it),str(kb),str(x['ex']),str(drag)],capture_output=True,text=True).stdout.strip(),nm,flush=True)
        o=np.fromfile(p+'.out','f').reshape(len(frames),-1,3);done[nm]=(o,x['tri']);out[x['o'].name]=o;os.remove(p+'.in')
    return out
