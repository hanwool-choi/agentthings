"""Hands, goalkeeper gloves, legs/knees, football boots: sculpted meshes + limbs.cpp surface maps."""
from human2 import *
import struct
from PIL import Image
from mathutils.bvhtree import BVHTree
MP=HERE+'maps/';os.makedirs(MP,exist_ok=True)
SDN={'l':0,'r':1}
def raw(o):
    a=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',a);return a.reshape(-1,3).astype(float)
def nor(o):
    a=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('normal',a);return a.reshape(-1,3).astype(float)
def setco(o,P):o.data.vertices.foreach_set('co',P.astype('f').ravel());o.data.update()
def smooth(o,P,n,k=.5,w=None):
    E=np.array([e.vertices[:] for e in o.data.edges]);c=np.zeros(len(P));np.add.at(c,E.ravel(),1);kk=k if w is None else (k*w)[:,None]
    for _ in range(n):
        a=np.zeros_like(P);np.add.at(a,E[:,0],P[E[:,1]]);np.add.at(a,E[:,1],P[E[:,0]]);P=P+(a/c[:,None]-P)*kk
    return P
def ss(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def applysub(o,lv):
    bpy.context.view_layer.objects.active=o;m=o.modifiers.new('s0','SUBSURF');m.levels=m.render_levels=lv;bpy.ops.object.modifier_move_to_index(modifier='s0',index=0);bpy.ops.object.modifier_apply(modifier='s0')
def dom(o):
    nm={g.index:g.name for g in o.vertex_groups};return [nm[max(v.groups,key=lambda g:g.weight).group] if v.groups else 'root' for v in o.data.vertices]
def uvs(o):
    u=np.empty(len(o.data.loops)*2,'f');o.data.uv_layers[0].data.foreach_get('uv',u);return u.reshape(-1,2)
def mapmat(n,base,bump=.0012,sss=0,spec=.45,strength=1.,sheen=0,coat=0):
    m,N,L,b=globals()['base'](n) if False else __import__('human2').base(n)
    a,h,r=[N.new('ShaderNodeTexImage') for _ in range(3)];a.image=img(base+'_a.png');h.image=img(base+'_h.png',True);h.interpolation='Cubic';r.image=img(base+'_r.png',True)
    L.new(a.outputs[0],b.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=strength;bp.inputs['Distance'].default_value=bump;L.new(h.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal']);L.new(r.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=spec
    if sss:b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.18);b.inputs['Subsurface Scale'].default_value=.0045
    if sheen:b.inputs['Sheen Weight'].default_value=sheen
    if coat:b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.25
    return m
def bake(mode,name,o,P,Nn,lab,J,rect,W,H,seed,photo=None,val=1.,sat=1.,nail=False,flat=None):
    """P/Nn: per-vertex evaluation position & normal; lab per vertex; rect u0,v0,u1,v1 -> remaps the UV layer"""
    me=o.data;me.calc_loop_triangles();n=len(me.loop_triangles);li=np.empty(n*3,'i');me.loop_triangles.foreach_get('loops',li);vi=np.empty(len(me.loops),'i');me.loops.foreach_get('vertex_index',vi);u=uvs(o)
    if rect:u=(u-np.array(rect[:2]))/(np.array(rect[2:])-np.array(rect[:2]));me.uv_layers[0].data.foreach_set('uv',u.astype('f').ravel())
    v=vi[li];D=np.concatenate([u[li],P[v],Nn[v]],1).reshape(n,24);L=lab[v].reshape(n,3)[:,:1];D=np.concatenate([D,L],1).astype('f4');b=MP+name
    with open(b+'.bin','wb') as f:f.write(struct.pack('2i',len(J),n));f.write(np.asarray(J,'f4').tobytes());f.write(D.tobytes())
    subprocess.run([HERE+'limbs',mode,b+'.bin',b,str(W),str(H),str(seed)],check=True,capture_output=True);c=np.array(Image.open(b+'_c.ppm')).astype('f4')/255;h=np.array(Image.open(b+'_h.pgm')).astype('f4')/65535;r=np.array(Image.open(b+'_r.pgm')).astype('f4')/255
    if photo:
        def crop(im,mode_):
            w,hh=im.size;return np.array(im.convert(mode_).crop((int(rect[0]*w),int((1-rect[3])*hh),int(rect[2]*w),int((1-rect[1])*hh))).resize((W,H),Image.BICUBIC)).astype('f4')/255
        from PIL import ImageFilter
        ph=crop(Image.open(photo),'RGB');lum=ph.mean(2);bl=np.array(Image.fromarray((lum*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/260))).astype('f4')/255
        if flat:
            lo=np.stack([np.array(Image.fromarray((ph[...,k]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/9))) for k in range(3)],2).astype('f4')/255;ph=lo*flat+ph*(1-flat)
        g=ph.mean(2,keepdims=True);ph=np.clip((g+(ph-g)*sat)*val,0,1);a=np.clip(ph*c*2,0,1);h=h+np.clip(lum-bl,-.1,.1)*.35
        if nail:
            q=crop(Image.open(D_+'textures/mpfb_fingernails.jpg'),'L');q=np.clip((q-.35)*3.3,0,1)[...,None];sm=np.stack([np.array(Image.fromarray((np.clip(a[...,k],0,1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/110))) for k in range(3)],2).astype('f4')/255;nc=np.clip(sm*np.array([1.04,1.0,1.04])+.05,0,1)*(.88+.12*lum[...,None]/np.maximum(bl[...,None],.01));a=a*(1-q)+np.clip(nc,0,1)*q;r=r*(1-q[...,0])+.24*q[...,0];h=h*(1-q[...,0])+(.50)*q[...,0];ed=np.array(Image.fromarray((q[...,0]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(W/1400))).astype('f4')/255;ring=np.clip(1-abs(ed-.5)*4,0,1);h-=ring*.10;a=a*(1-.22*ring[...,None])
    else:a=c
    Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(b+'_a.png');Image.fromarray((np.clip(h,0,1)*65535).astype('uint16')).save(b+'_h.png');Image.fromarray((np.clip(r,0,1)*255).astype('uint8')).save(b+'_r.png')
    for e in('.bin','_c.ppm','_h.pgm','_r.pgm'):os.remove(b+e)
    return b
D_=D
HR=(.35,.005,.775,.205);LR=(.10,.13,.66,.50)
def handinfo(s,o,P,Nn,db):
    J=lambda j:s.v[BF[j][0]].mean(0);lab=np.zeros(len(P),int);q=np.array(Image.open(D_+'textures/mpfb_fingernails.jpg').convert('L')).astype('f4')/255;u=uvs(o);vi=np.empty(len(o.data.loops),'i');o.data.loops.foreach_get('vertex_index',vi);nl=np.zeros(len(P));px=(np.clip(u*np.array([1,-1])+np.array([0,1]),0,.9999)*q.shape[0]).astype(int);nl[vi]=q[px[:,1],px[:,0]]
    for i,b in enumerate(db):
        k=int(b[6]) if b.startswith('finger') else 6 if b.startswith('lowerarm') else 0;lab[i]=k+(0 if b.endswith('.L') else 10)
    out=[]
    for sd in'lr':
        base=SDN[sd]*10;W=J(f'joint-{sd}-hand');js=[J(f'joint-{sd}-finger-{f}-{j}') for f in range(1,6) for j in range(1,5)];nn=[]
        for f in range(1,6):
            m=(lab==base+f)&(nl>.4);T=js[(f-1)*4+3]-js[(f-1)*4+1];T/=np.linalg.norm(T);a=Nn[m].mean(0);a-=T*(a@T);nn.append(a/np.linalg.norm(a))
        d=np.mean(nn[1:],0);t=js[9]-W if False else js[8]-W;t/=np.linalg.norm(t);d-=t*(d@t);d/=np.linalg.norm(d);out+=[W,*js,*nn,d,J(f'joint-{sd}-elbow')]
    return lab,np.array(out),nl
def hands4(s,skin,val,sat,seed=1):
    o=s.mesh('hands','body',lambda b,z:b.startswith(('wrist','metacarpal','finger','lowerarm02')),[plain('tmp',(1,1,1))],0,0);applysub(o,2);P=raw(o);N=nor(o);lab,J,nl=handinfo(s,o,P,N,dom(o));P0=P.copy();d=np.zeros(len(P))
    for sd in(0,1):
        j=J[sd*28:sd*28+28];m0=(lab==sd*10);W=j[0];D3=j[26];up=np.clip(N@D3,0,1)
        for f in range(2,6):
            M=j[1+(f-1)*4];ax=M-W;L=np.linalg.norm(ax);ax/=L;q=P-W;t=q@ax;r=np.linalg.norm(np.cross(q,ax)-np.outer(q@D3,np.cross(D3,ax)),axis=1);side=np.cross(D3,ax);l=q@side
            d+=m0*up*.0011*np.exp(-(l/.0026)**2)*ss(.02,.05,t)*(1-ss(L*.92,L*1.02,t));d+=m0*up*.0013*np.exp(-(np.linalg.norm(P-M-D3*.008,axis=1)/.0085)**2)
        for f in range(1,6):
            k=lab==sd*10+f;p2=j[1+(f-1)*4+1+(f==1)*0];nd=np.clip(N@j[20+f],0,1);d+=k*nd*.0007*np.exp(-(np.linalg.norm(P-p2-j[20+f]*.007,axis=1)/.0065)**2)
    d+=.00035*np.clip((nl-.4)*3,0,1);setco(o,P+N*d[:,None]);b=bake('hand',s.n+'_hand',o,P0,N,lab,J,HR,4096,2048,seed,photo=skin,val=val,sat=sat,nail=True);o.data.materials[0]=mapmat('hand',b,.0010,.22,.42);s.parts['hands']=o
def gloves4(s,seed=3):
    o=s.mesh('gloves','body',lambda b,z:b.startswith(('wrist','metacarpal','finger','lowerarm02')),[plain('tmp',(1,1,1))],0,0);applysub(o,2);P=raw(o);N=nor(o);lab,J,nl=handinfo(s,o,P,N,dom(o));P0=P.copy();f=(lab%10>0)&(lab%10<6)
    Q=smooth(o,P,14,.5);setco(o,Q);n2=nor(o);off=np.where(f,.0062,.0052);off=smooth(o,np.repeat(off[:,None],3,1),6)[:,0]
    for sd in(0,1):
        j=J[sd*28:sd*28+28]
        for k in range(1,6):
            m=lab==sd*10+k;q=j[20+k];off+=m*(.0016*np.clip(n2@q,0,1)+.0016*np.clip(-(n2@q),0,1));T=j[1+(k-1)*4+3]-j[1+(k-1)*4+2];T/=np.linalg.norm(T);off+=m*.0016*np.clip(n2@T,0,1)
        off+=(lab==sd*10)*(.0022*np.clip(-(n2@j[26]),0,1))
    R=smooth(o,Q+n2*off[:,None],3,.4);setco(o,R);b=bake('glove',s.n+'_glove',o,P0,N,lab,J,HR,4096,2048,seed);o.data.materials[0]=mapmat('glove',b,.0019,0,.35)
    # wrist strap: separate raised band with pull tab
    t=np.full(len(P),9.)
    for sd in(0,1):
        j=J[sd*28:sd*28+28];a=j[0]-j[27];a/=np.linalg.norm(a);m=(lab//10==sd)&((lab%10==6)|(lab%10==0));t[m]=((P0-j[0])@a)[m]
    F=[p.vertices[:] for p in o.data.polygons if all(-.045<t[v]<.018 for v in p.vertices)];ids=sorted({v for q in F for v in q});mp={v:i for i,v in enumerate(ids)};n3=nor(o);nm={g.index:g.name for g in o.vertex_groups};vs=o.data.vertices
    for sd in(0,1):
        j=J[sd*28:sd*28+28];a=j[0]-j[27];a/=np.linalg.norm(a);m=(lab//10==sd)&(t<1);R=R-np.outer(np.where(m,(t-np.clip(t,-.029,.002))*.985,0),a)
    st=fabric('strap',(.60,.61,.60),.6,.012,.5,.05);w=s.build('strap',R+n3*.0012,[[mp[v] and v or v for v in q] for q in F],[[(0,0)]*len(q) for q in F],lambda i:{nm[g.group]:g.weight for g in vs[i].groups},[st],0,0);bpy.context.view_layer.objects.active=w;m=w.modifiers.new('so','SOLIDIFY');m.thickness=.0026;m.offset=1;bpy.ops.object.modifier_move_to_index(modifier='so',index=0);bpy.ops.object.modifier_apply(modifier='so');s.parts['gloves']=o
def legs4(s,skin,val,sat,seed,hair=9000):
    o=s.mesh('legs','body',lambda b,z:b.startswith(('upperleg','lowerleg')) and -.56<z<-.16,[plain('tmp',(1,1,1))],0,0);applysub(o,2);P=raw(o);N=nor(o);J=np.array([s.v[BF[f'joint-{c}-knee'][0]].mean(0) for c in'lr']);J[:,2]+=.004;lab=np.where(P[:,0]>0,0,10);d=np.zeros(len(P))
    for sd in(0,1):
        m=lab==sd*10;u=P[:,2]-J[sd][2];v=P[:,0]-J[sd][0];s1=1 if sd==0 else -1;fr=np.clip(-N[:,1],0,1)
        r=np.sqrt((u/.027)**2+(v/.023)**2);d+=m*fr*(.0052*(1-ss(.70,1.15,r)));ring=np.exp(-((r-1.35)/.28)**2);d-=m*fr*.0030*ring;d+=m*fr*.0034*np.exp(-((u+.058)/.013)**2-(v/.013)**2);d+=m*fr*.0022*np.exp(-(v/.0085)**2)*ss(-.055,-.045,u)*(1-ss(-.034,-.026,u))
        for sg,a,zc in((-1,.0060,.052),(1,.0040,.075)):d+=m*np.clip(-N[:,1]+.35,0,1)*a*np.exp(-((u-zc)/.026)**2-((v-sg*s1*.030)/.018)**2)
        d+=m*np.clip(N[:,1],0,1)*(.0035*np.exp(-(u/.05)**2)*(np.exp(-((v-.027)/.008)**2)+np.exp(-((v+.027)/.008)**2))-.002*np.exp(-(u/.035)**2-(v/.014)**2))
    setco(o,P+N*d[:,None]);b=bake('leg',s.n+'_leg',o,P,N,lab,J,LR,4096,int(4096*(LR[3]-LR[1])/(LR[2]-LR[0])),seed,photo=skin,val=val,sat=sat,flat=.72);o.data.materials[0]=mapmat('leg',b,.0011,.20,.40);s.parts['legs']=o
    # leg hair as skinned ribbons
    rng=np.random.default_rng(seed);R=raw(o);Nn=nor(o);T=[];A=[]
    for p in o.data.polygons:
        z=p.center.z
        if -.44<z<-.21:T.append(p.vertices[:]);A.append(p.area)
    T=np.array(T);A=np.array(A);k=rng.choice(len(T),hair,p=A/A.sum());V=[];F=[];wt=[];nm={g.index:g.name for g in o.vertex_groups};vs=o.data.vertices;gw={}
    for i,t in enumerate(T[k]):
        a,b2=rng.random(2);c=(1-a)*(1-b2),a*(1-b2),a*b2,(1-a)*b2;q=sum(R[t[j]]*c[j] for j in range(4));n=Nn[t].mean(0);n/=np.linalg.norm(n);dn=np.array([rng.normal(0,.35),rng.normal(0,.2),-1.]);dn-=n*(dn@n);dn/=np.linalg.norm(dn);sd=np.cross(n,dn);l=rng.uniform(.006,.015);w=.000038;cu=rng.normal(0,.0012);pts=[q-n*.0004,q+n*l*.28+dn*l*.34+sd*cu*.5,q+n*l*.38+dn*l*.72+sd*cu,q+n*l*.36+dn*l+sd*cu*1.6];ws=[w,w,w*.7,w*.15];e=sd*.8+n*.6;e/=np.linalg.norm(e);i0=len(V)
        for x,y in zip(pts,ws):V+=[x-e*y,x+e*y]
        F+=[(i0,i0+1,i0+3,i0+2),(i0+2,i0+3,i0+5,i0+4),(i0+4,i0+5,i0+7,i0+6)];wt+=[int(t[0])]*8
    def ww(i):
        v=wt[i]
        if v not in gw:gw[v]={nm[g.group]:g.weight for g in vs[v].groups}
        return gw[v]
    s.build('leghair',np.array(V),F,[[(0,0)]*4 for _ in F],ww,[plain('lh',(.045,.026,.016) if seed!=1 else (.018,.012,.009),.45)],0,0)
def boots4(s,K,seed):
    J=lambda j:s.v[BF[j][0]].mean(0);an=J('joint-l-ankle');o=s.mesh('boots',T_,lambda b,z:b.startswith(('foot','toe','lowerleg')) and z<an[2]+.022,[plain('tmp',(1,1,1))],0,0);applysub(o,2);P=raw(o);A=[J(f'joint-{c}-ankle') for c in'lr'];B=[J(f'joint-{c}-foot-1') for c in'lr']
    P=smooth(o,P,4,.5);setco(o,P);N=nor(o);zm=P[:,2].min();sd=np.where(P[:,0]>0,0,1);ay=np.array([a[1] for a in A])[sd];bx=np.array([b[0] for b in B])[sd];f=ay-P[:,1]
    off=.0048+.0012*ss(-.4,.3,-N[:,2]);Q=P+N*off[:,None];zs=zm-.0052+.0085*ss(.150,.212,f)+.0016*np.exp(-((f-.055)/.03)**2);low=ss(-.35,-.75,N[:,2]);Q[:,2]=Q[:,2]*(1-low)+zs*low;Q[:,2]=np.maximum(Q[:,2],zs)
    fr=ss(.165,.212,f);Q[:,0]=bx+(Q[:,0]-bx)*(1-.10*fr);Q[:,1]-=.004*fr
    # low-cut collar: clamp the rim to an anatomical line, higher at heel and tongue
    rim=an[2]+.003+.012*ss(.000,-.040,f)+.016*ss(.030,.060,f)-.004*np.exp(-((f-.008)/.02)**2);over=Q[:,2]>rim;Q[over,2]=rim[over]+(Q[over,2]-rim[over])*.04;Q=smooth(o,Q,2,.35,w=1-low);setco(o,Q);Nn=nor(o)
    bpy.context.view_layer.objects.active=o;bpy.ops.object.select_all(action='DESELECT');o.select_set(True);bpy.ops.object.mode_set(mode='EDIT');bpy.ops.mesh.select_all(action='SELECT');bpy.ops.uv.smart_project(angle_limit=1.25,island_margin=.006);bpy.ops.object.mode_set(mode='OBJECT')
    JJ=[A[0],B[0],A[1],B[1],np.array([0,0,Q[:,2].min()]),K['up'],K['ac'],K['pl']];b=bake('boot',s.n+'_boot',o,Q,Nn,sd*10,JJ,None,4096,4096,seed);o.data.materials[0]=mapmat('boot',b,.0015,0,.5,coat=.12)
    nm={g.index:g.name for g in o.vertex_groups};vs=o.data.vertices;kd=kdtree.KDTree(len(vs));[kd.insert(v.co,v.index) for v in vs];kd.balance();bv=BVHTree.FromPolygons([v.co for v in vs],[p.vertices[:] for p in o.data.polygons])
    near=lambda q:{nm[g.group]:g.weight for g in vs[kd.find(Vector(q))[1]].groups}
    def part(n,V,F,mt,sub=0):V=np.array(V);w=[near(q) for q in V];return s.build(n,V,F,[[(0,0)]*len(q) for q in F],lambda i:w[i],[mt],0,sub)
    V=[];F=[]
    for c in(0,1):
        s1=1-2*c
        for x,ff,r in((.027,.098,1),(-.026,.095,1),(.031,.128,1),(-.028,.126,1),(.026,.158,.95),(-.022,.160,.95),(.002,.182,.9),(.021,-.024,1.05),(-.021,-.024,1.05),(.022,.006,1.05),(-.022,.006,1.05)):
            hit=bv.ray_cast(Vector((B[c][0]+x*s1,A[c][1]-ff,zm-.05)),Vector((0,0,1)))
            if hit[0] is None:continue
            q=np.array(hit[0]);i0=len(V);rings=[(.0078,.002),(.0066,-.0035),(.0052,-.0095),(.0044,-.0108),(.0001,-.0112)]
            for R,z in rings:V+=[q+np.array([R*r*math.cos(a),R*r*math.sin(a),z]) for a in np.arange(16)*math.pi/8]
            for g in range(len(rings)-1):F+=[(i0+g*16+j,i0+g*16+(j+1)%16,i0+g*16+16+(j+1)%16,i0+g*16+16+j) for j in range(16)]
    part('studs',V,F,plain('stud',tuple(K['stud']),.3,.5))
    V=[];F=[]
    def tube(pts,r):
        pts=np.array(pts);t=np.gradient(pts,axis=0);t/=np.linalg.norm(t,axis=1)[:,None]+1e-9;i0=len(V)
        for q,d in zip(pts,t):
            a=np.cross(d,[0,0,1.]);a/=np.linalg.norm(a)+1e-9;b3=np.cross(d,a);V.extend(q+a*r*1.45*math.cos(x)+b3*r*.75*math.sin(x) for x in np.arange(8)*math.pi/4)
        for g in range(len(pts)-1):F.extend((i0+g*8+j,i0+g*8+(j+1)%8,i0+g*8+8+(j+1)%8,i0+g*8+8+j) for j in range(8))
    def lay(c,ff,l,lift):
        for g in range(12):
            h=bv.ray_cast(Vector((B[c][0]+l,A[c][1]-ff,an[2]+.12)),Vector((0,0,-1)))
            if h[0] is not None and h[1].z>.15 and h[0].z>an[2]-.052:break
            ff+=.0025
        q=h[0] if h[0] is not None else Vector((B[c][0]+l,A[c][1]-ff,an[2]));n=h[1] if h[0] is not None else Vector((0,0,1));return np.array(q)+np.array(n)*lift
    for c in(0,1):
        for i in range(7):
            ff=.044+.0125*i
            for sg in(1,-1):
                if i<6:tube([lay(c,ff+.0125*u,sg*.021*(1-2*u),.0016+.0016*math.sin(math.pi*u)*(1 if sg>0 else .3)) for u in np.linspace(0,1,13)],.00135)
        for sg in(1,-1):
            tube([lay(c,.040+.017*math.sin(u*math.pi)*(.9+.2*sg),sg*(.002+.030*math.sin(u*math.pi*.5)*(1-.55*u*u)),.0030+.004*math.sin(math.pi*u)) for u in np.linspace(0,1,17)],.0013);tube([lay(c,.040+.034*u*u,sg*(.003+.026*u),.0030*(1-u)+.0012) for u in np.linspace(0,1,12)],.0012)
        tube([lay(c,.040,l,.0046) for l in np.linspace(-.005,.005,6)],.0022)
    part('laces',V,F,fabric('lace',tuple(K['lace']),.8,.006,.6,.1));s.parts['boots']=o
T_='helper-tights'
