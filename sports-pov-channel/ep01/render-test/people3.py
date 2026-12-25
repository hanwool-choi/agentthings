"""Simulate one figure for the whole clip; dump per-frame vertices. usage: people.py hero|gk"""
import bpy,sys,math,time,pickle;sys.path.insert(0,'.');bpy.ops.wm.read_factory_settings(use_empty=True)
from kits import *
who=sys.argv[1];PR=22;N=46;sc=bpy.context.scene;sc.render.fps=24;sc.frame_end=PR+N+2
W=(.80,.80,.78);NV=(.012,.02,.075);BK=(.018,.02,.024)
al=lambda a,b:chain(a,b,'arm','L');ar=lambda a,b:chain(a,b,'arm','R');ll=lambda a,b:chain(a,b,'leg','L');lr=lambda a,b:chain(a,b,'leg','R')
mk=lambda *d:{k:v for x in d for k,v in x.items()}
if who=='hero':
    H=make('hero');yaw=0
    Rf=mk(spine((.02,-.22,1),(0,-.3,1)),al((.30,-.55,-.75),(-.25,-.95,.35)),ar((-.35,.75,-.6),(-.25,-.55,-.75)),ll((.04,.35,-.95),(.02,.85,-.5)),lr((-.05,-.75,-.65),(-.02,.15,-1)),{'foot.R':(0,-.95,-.15),'foot.L':(0,-.3,-.95)})
    Lf=mk(spine((-.02,-.22,1),(0,-.3,1)),ar((-.30,-.55,-.75),(.25,-.95,.35)),al((.35,.75,-.6),(.25,-.55,-.75)),lr((-.04,.35,-.95),(-.02,.85,-.5)),ll((.05,-.75,-.65),(.02,.15,-1)),{'foot.L':(0,-.95,-.15),'foot.R':(0,-.3,-.95)})
    plant=mk(spine((.05,-.10,1),(0,-.35,1)),al((.62,-.70,-.25),(.15,-.95,.2)),ar((-.65,.25,-.6),(-.35,-.6,-.6)),ll((.10,-.55,-.8),(.05,.1,-1)),lr((-.06,.45,-.9),(-.02,.95,-.15)),{'foot.L':(.05,-1,-.2),'foot.R':(0,.2,-1)})
    kick=mk(spine((.08,-.08,1),(0,-.35,1)),al((.55,-.72,-.35),(.10,-.96,.18)),ar((-.62,-.40,-.62),(-.12,-.95,-.05)),ll((.14,-.10,-.97),(.08,.25,-.97)),lr((-.04,-.72,-.70),(-.0,-.50,-.86)),{'foot.L':(.05,-1,-.2),'foot.R':(0,-.98,-.12)})
    follow=mk(spine((.05,.05,1),(0,-.1,1)),al((.62,-.6,-.2),(.15,-.9,.45)),ar((-.7,-.25,-.5),(-.35,-.85,.1)),ll((.12,.10,-.98),(.06,.30,-.95)),lr((.02,-.98,-.12),(.04,-.85,-.5)),{'foot.L':(.05,-1,-.2),'foot.R':(0,-.75,.65)})
    K=[(0,Rf,3.1),(6,Lf,1.75),(9,Rf,1.15),(13,plant,.42),(16,kick,0),(21,follow,-.45),(29,Rf,-1.0),(37,Lf,-1.4),(46,mk(Lf,al((.6,-.2,.8),(.2,-.2,1)),ar((-.6,-.2,.8),(-.2,-.2,1))),-1.7)]
    K=[(f,p,(0,y,0),None) for f,p,y in K]
else:
    H=make('gk');yaw=math.pi
    r1=mk(spine((0,-.45,1),(0,-.35,1)),al((.55,-.45,-.7),(.35,-.9,.0)),ar((-.55,.1,-.8),(-.35,-.8,-.4)),ll((.12,-.8,-.55),(.05,.25,-.95)),lr((-.12,.3,-.95),(-.05,.8,-.6)),{'foot.L':(0,-.95,-.2),'foot.R':(0,-.4,-.9)})
    r2=mk(spine((0,-.45,1),(0,-.35,1)),ar((-.55,-.45,-.7),(-.35,-.9,.0)),al((.55,.1,-.8),(.35,-.8,-.4)),lr((-.12,-.8,-.55),(-.05,.25,-.95)),ll((.12,.3,-.95),(.05,.8,-.6)),{'foot.R':(0,-.95,-.2),'foot.L':(0,-.4,-.9)})
    sp=mk(spine((0,-.6,.85),(0,-.22,1)),al((.85,-.4,-.4),(.7,-.6,-.4)),ar((-.85,-.4,-.35),(-.7,-.6,-.25)),ll((.60,-.65,-.50),(.25,.45,-.85)),lr((-.70,-.35,-.62),(-.35,.45,-.8)),{'foot.L':(.2,-.95,-.2),'foot.R':(-.3,-.9,-.3)})
    lo=mk(spine((-.25,-.5,.85),(0,.12,1)),al((.80,-.25,.35),(.55,-.35,.75)),ar((-.85,-.35,-.45),(-.75,-.45,-.5)),ll((.55,-.80,-.15),(.1,.85,-.5)),lr((-.85,-.50,-.25),(-.90,-.35,-.25)),{'foot.L':(.2,-.6,-.7),'foot.R':(-.5,-.75,.3)})
    dn=mk(spine((-.50,-.30,.78),(.12,.22,.95)),al((.75,-.1,.55),(.4,-.1,.9)),ar((-.75,-.1,-.65),(-.6,-.6,-.4)),ll((.55,-.80,-.10),(.05,.9,-.42)),lr((-.88,-.45,-.12),(-.92,-.35,-.12)),{'foot.L':(.2,-.5,-.8),'foot.R':(-.5,-.6,.6)})
    K=[(0,r1,(.75,-8.2,0),None),(6,r2,(.65,-6.7,0),None),(11,r1,(.55,-5.3,0),None),(15,sp,(.42,-4.3,0),None),(19,lo,(.36,-3.75,0),.33),(26,dn,(.34,-3.35,0),.19),(46,mk(dn,spine((-.42,-.22,.85),(.30,.24,.90)),al((.70,-.35,.10),(.30,-.75,.35))),(.34,-3.25,0),.19)]
def put(p,f,loc,z):
    H.pose(p,f,(loc[0],loc[1],1),yaw);bpy.context.view_layer.update()
    if z is None:
        low=min((H.arm.matrix_world@H.arm.pose.bones[b].tail).z for b in('foot.L','foot.R','toe1-2.L','toe1-2.R'));z=1-low+.035
    H.arm.location.z=z;H.arm.keyframe_insert('location')
f0=K[0];H.pose({},1,(f0[2][0],f0[2][1],.95),yaw)
for f,p,l,z in K:put(p,PR+f,l,z)
c=H.col;t=time.time();gn={g['o'].name for g in H.garments};obs=[o for o in bpy.data.objects if o.type=='MESH' and o.parent==H.arm and o is not c and o.name not in gn]
FF=[int(x) for x in os.environ['FF'].split(',')] if os.environ.get('FF') else None
if FF:obs+=[g['o'] for g in H.garments];sol={}
else:sol=solve(H,range(1,PR+N+1))
out={o.name:[] for o in obs};heads=[]
for f in range(1,PR+N+1):
    if FF and f-PR not in FF or f<PR:continue
    sc.frame_set(f)
    if f>=PR:
        dg=bpy.context.evaluated_depsgraph_get()
        for o in obs:
            e=o.evaluated_get(dg);m=e.to_mesh();a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);a=a.reshape(-1,3);M=np.array(e.matrix_world);out[o.name].append((a@M[:3,:3].T+M[:3,3]).astype('f'))
            e.to_mesh_clear()
        hb=H.arm.pose.bones['head'];heads.append((np.array(H.arm.matrix_world@hb.matrix),np.array(H.arm.matrix_world@H.arm.pose.bones['toe1-2.R'].tail)))
out.update({k:v[PR-1:] for k,v in sol.items()})
sc.frame_set(PR);dg=bpy.context.evaluated_depsgraph_get();keep=[]
for o in obs[:len(obs)-(len(H.garments) if FF else 0)]:
    me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));me.name='M_'+o.name;k=bpy.data.objects.new('K_'+o.name,me);k['src']=o.name;keep.append(k)
for g in H.garments:
    o=g['o'];me=o.data.copy();me.name='M_'+o.name;k=bpy.data.objects.new('K_'+o.name,me);k['src']=o.name;m=k.modifiers.new('sub','SUBSURF');m.levels=m.render_levels=1;k.modifiers.new('sol','SOLIDIFY').thickness=.0014;keep.append(k)
if 'hair' in H.parts:
    h=H.parts['hair'];rest=H.arm.data.bones['head'].matrix_local.copy();k=bpy.data.objects.new('K_hair',h.data);k['rest']=[x for r in rest for x in r];keep.append(k)
OUTN=who+('_ff' if FF else '');bpy.data.libraries.write(f'{OUTN}.blend',set(keep),fake_user=True)
from sockfix import fold
def rst(o):
    a=np.empty(len(o.data.vertices)*3,'f');o.data.attributes['rest'].data.foreach_get('vector',a);return a.reshape(-1,3)
for k in out:out[k]=np.stack(out[k])
out[who+'_socks'],_=fold(rst(H.parts['socks']),rst(H.parts['boots']),out[who+'_socks'])
np.save(f'{OUTN}.npy',{'v':{k:np.stack(v) for k,v in out.items()},'h':heads},allow_pickle=True)
0 if FF else print(who,round(time.time()-t),{k:v[0].shape for k,v in out.items()},'toe@16',heads[16][1],'eye@16',heads[16][0][:3,3])
