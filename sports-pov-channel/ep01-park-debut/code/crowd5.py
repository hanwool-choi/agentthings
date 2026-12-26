"""Animated supporters. build: python3 crowd5.py -> crowd.blend (types x states). Crowd.update(t) swaps pose meshes and bounces."""
import sys,os,math;EP='/tmp/claude-0/s/708839520543/scratchpad/ep/';sys.path.insert(0,EP)
import numpy as np,act
NT=12;IDLE=4;RISE=2;CH=8
def build():
    import bpy;bpy.ops.wm.read_factory_settings(use_empty=True);from human5 import (Human,BV,BF,BU,WT,target,chain,spine,prep,Human5,HERE,MH,Vector);import time;t0=time.time();sc=bpy.context.scene;SK=MH+'skins/'
    def mt(n,c,r=.85):
        m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;return m
    coat=mt('coat',(.1,.1,.1));N=coat.node_tree.nodes;oi=N.new('ShaderNodeObjectInfo');cr=N.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT'
    cols=[(0,(.010,.011,.015)),(.26,(.018,.022,.045)),(.38,(.040,.040,.045)),(.60,(.22,.012,.016)),(.70,(.32,.015,.02)),(.745,(.10,.085,.07)),(.80,(.028,.035,.028)),(.86,(.36,.36,.36)),(.90,(.13,.012,.014)),(.95,(.015,.03,.10))];cols=[(p,tuple(x*.52 for x in c)) for p,c in cols]
    el=cr.color_ramp.elements;el[1].position=.26
    for i,(p,c) in enumerate(cols):q=el[i] if i<2 else el.new(p);q.position=p;q.color=(*c,1)
    coat.node_tree.links.new(oi.outputs['Random'],cr.inputs[0]);coat.node_tree.links.new(cr.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    def fskin(p,val):
        m=mt('fs',(1,1,1),.5);N=m.node_tree.nodes;t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(SK+p,check_existing=True);h=N.new('ShaderNodeHueSaturation');h.inputs['Value'].default_value=val*.46;m.node_tree.links.new(t.outputs[0],h.inputs['Color']);m.node_tree.links.new(h.outputs[0],N['Principled BSDF'].inputs['Base Color']);return m
    tr=[mt('tr',(.018,.020,.030)),mt('tr2',(.03,.04,.075)),mt('tr3',(.05,.045,.04))]
    YC='young_caucasian_male/young_lightskinned_male_diffuse.png';MC='middleage_caucasian_male/middleage_lightskinned_male_diffuse.png';OC='old_caucasian_male/old_lightskinned_male_diffuse.png';YA='young_asian_male/young_lightskinned_male_diffuse3.png';AF='young_african_male/young_darkskinned_male_diffuse.png'
    tn=[(YC,.9),(MC,.85),(AF,.9),(OC,.9),(YA,.9),(MC,.8),(YC,.8),(YA,.85),(OC,.85),(YC,.95),(MC,.95),(AF,1.0)];ht=[(0,(.03,.018,.01)),(0,(.09,.06,.04)),(0,(.008,.007,.006)),(1,(.30,.012,.016)),(0,(.01,.008,.007)),(0,(.22,.20,.18)),(1,(.03,.03,.032)),(1,(.55,.55,.54)),(0,(.30,.28,.26)),(0,(.16,.09,.04)),(1,(.015,.02,.05)),(0,(.01,.008,.007))]
    sf=[None,(.40,.012,.018),None,(.55,.55,.53),(.40,.012,.018),None,(.40,.012,.018),None,None,(.55,.55,.53),None,(.40,.012,.018)];wt=[.2,.8,.4,.9,.1,1.,.3,.2,.7,.4,.9,.3]
    class Fan(Human):
        def __init__(s,i):
            s.curl=(12,12);v=BV.copy();target(v,'macrodetails/universal-male-young-averagemuscle-averageweight',1-wt[i]*.8);target(v,'macrodetails/universal-male-young-averagemuscle-maxweight',wt[i]*.8);s.n=f'f{i}';s.v=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1;s.W={}
            for b,l in WT.items():
                for k,w in l:s.W.setdefault(k,{})[b]=w
            s.dom={k:max(d,key=d.get) for k,d in s.W.items()};s.rig();prep(s);zt=max(s.v[k][2] for f in BF['body'] for k in f);bp=lambda b,z:not b.startswith(('foot','toe','spine','pelvis','root','upperleg','lowerleg','upperarm'))
            a=s.mesh('b','body',bp,[fskin(*tn[i]),mt('hr',ht[i][1])],0,0)
            for p in a.data.polygons:
                c=p.center;u=zt-c.z
                if u<.17 and -c.y<.045 and not(u>.10 and -c.y>0) or u<(.075 if ht[i][0] else .052):p.material_index=1
            T='helper-tights';s.o=[a,s.mesh('c',T,lambda b,z:b.startswith(('spine','clavicle','breast','pelvis','root','shoulder','upperarm','lowerarm','upperleg')) and z>-.12,[coat],.028,0),s.mesh('t',T,lambda b,z:b.startswith(('upperleg','lowerleg','foot')),[tr[i%3]],.015,0)]
            if sf[i]:s.o.append(s.mesh('sc',T,lambda b,z:b.startswith(('neck','clavicle')) and z>.50,[mt('sf',sf[i],.95)],.042,1))
        def bake(s,name,d,curl=14):
            q=dict(dirs=d,x=0,y=0,yaw=0,roll=0,pitch=0,lift=0,curl=(curl,curl,8));s.setpose(q);s.arm.location=(0,0,0);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();V=[];F=[];U=[];MI=[];M=[];n=0
            for o in s.o:
                e=o.evaluated_get(dg);m=e.to_mesh();c=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',c);c=c.reshape(-1,3);W=np.array(e.matrix_world);V.append(c@W[:3,:3].T+W[:3,3]);u=np.empty(len(m.loops)*2,'f');m.uv_layers[0].data.foreach_get('uv',u);U.append(u);b=len(M);M+=[x for x in o.data.materials]
                for p in m.polygons:F.append([k+n for k in p.vertices]);MI.append(b+p.material_index)
                n+=len(c);e.to_mesh_clear()
            me=bpy.data.meshes.new(name);me.from_pydata(np.concatenate(V).tolist(),[],F);[me.materials.append(x) for x in M];me.polygons.foreach_set('material_index',MI);me.polygons.foreach_set('use_smooth',[True]*len(F));me.uv_layers.new(name='UVMap').data.foreach_set('uv',np.concatenate(U));return me
    Fan.setpose=Human5.setpose;out=[]
    leg=lambda b=0:{**chain((.09,-.02-b,-1),(.03,.05+b*1.6,-1),'leg','L'),**chain((-.09,-.02-b,-1),(-.03,.05+b*1.6,-1),'leg','R')};sit={**chain((.2,-1,-.1),(.05,.1,-1),'leg','L'),**chain((-.2,-1,-.1),(-.05,.1,-1),'leg','R')};ar=lambda a,b,c,d:{**chain(a,b,'arm','L'),**chain(c,d,'arm','R')}
    base=[({**spine((0,-.05,1)),**leg(),**ar((.35,-.1,-1),(-.1,-.8,.3),(-.35,-.1,-1),(.1,-.8,.3))}),({**spine((0,-.30,1)),**sit,**ar((.3,-.4,-.9),(-.3,-.8,-.2),(-.3,-.4,-.9),(.3,-.8,-.2))}),({**spine((.05,-.15,1)),**leg(),**ar((.25,-.05,-1),(.05,-.4,-1),(-.25,-.05,-1),(-.05,-.4,-1))})]
    B=lambda a,b,w:{k:act.nz(np.array(a.get(k,b[k]),float)*(1-w)+np.array(b[k],float)*w) for k in b}
    for i in range(NT):
        f=Fan(i);b0=base[i%3];rg=np.random.default_rng(i);up={**spine((0,.02,1)),**leg(),**ar((.45,-.25,.85),(-.05,-.15,1),(-.45,-.25,.85),(.05,-.15,1))}
        for k in range(IDLE):
            a=2*math.pi*k/IDLE;d={n:np.array(v,float)+(np.array([.06*math.sin(a),-.03*math.cos(a),0]) if n.startswith('spine') else 0) for n,v in b0.items()}
            for n in('neck01','neck02','neck03','head'):d[n]=np.array([.13*math.sin(a+1),-.10,1.])
            out.append(f.bake(f'fan{i}_i{k}',{n:act.nz(v) for n,v in d.items()}))
        for k in range(RISE):out.append(f.bake(f'fan{i}_r{k}',B(b0,up,(.35,.72)[k])))
        for k in range(CH):
            a=2*math.pi*k/CH;s_,c_=math.sin(a),math.cos(a);st=i%4
            if st==0:arm=ar((.42,-.30-.10*c_,.75+.20*c_),(-.05,-.30+.20*c_,.9),(-.42,-.30-.10*c_,.75+.20*c_),(.05,-.30+.20*c_,.9))              # both fists pumping
            elif st==1:w=.16+.34*(1+c_)/2;arm=ar((.35,-.42,.75),(-.30+w,-.35,.85),(-.35,-.42,.75),(.30-w,-.35,.85))                                # clapping overhead
            elif st==2:arm=ar((.40,-.55-.15*s_,.35+.45*(1+c_)/2),(.0,-.75+.45*c_,.65),(-.55,-.10,-.75),(-.10,-.90,.25*s_))                     # one arm punching
            else:arm=ar((.75,-.20,.62+.16*s_),(.35,-.10+.10*c_,.93),(-.75,-.20,.62-.16*s_),(-.35,-.10-.10*c_,.93))                             # arms wide, swaying
            out.append(f.bake(f'fan{i}_c{k}',{**spine((.05*s_,-.06-.07*c_,1),(.04*s_,.04,1)),**leg(.10*(1-c_)/2),**arm},45 if st in(0,2) else 6))
        print('fan',i,round(time.time()-t0),len(out[-1].vertices),flush=True)
    for m in out:m.use_fake_user=True
    bpy.data.libraries.write(EP+'crowd.blend',set(out),fake_user=True)
class Crowd:
    def __init__(s,sc,STD,rng,RW,RH,log):
        import bpy
        with bpy.data.libraries.load(EP+'crowd.blend') as(q,d):d.meshes=[m for m in q.meshes if m.startswith('fan')]
        g=lambda i,c,n:[bpy.data.meshes[f'fan{i}_{c}{k}'] for k in range(n)];s.M=[g(i,'i',IDLE)+g(i,'r',RISE)+g(i,'c',CH) for i in range(NT)];col=bpy.data.collections.new('crowd');sc.collection.children.link(col);s.o=[];P=[];TY=[];AW=[]
        for name,rows,L,place,yaw in STD:
            for r in range(rows):
                k=-L/2+.4
                while k<L/2-.4:
                    k+=.50+rng.normal(0,.03)
                    if int((k+300)/12.5)!=int((k+300-1.15)/12.5) or rng.random()<.035:continue
                    i=int(rng.integers(NT));x,y=place(k,r);S=rng.normal(.98,.045);o=bpy.data.objects.new(f'c{len(s.o)}',s.M[i][0]);z=.55+r*RH+(.50 if i%3==1 else .865*S)
                    o.location=(x,y,z);o.rotation_euler=(0,0,yaw+math.pi+rng.normal(0,.20));o.scale=(S*rng.normal(1.02,.05),S,S);col.objects.link(o);s.o.append(o);P.append((x,y,z,.55+r*RH+.865*S));TY.append(i);AW.append(0 if name=='far' else 1)
        n=len(s.o);s.P=np.array(P);s.T=np.array(TY);s.A=np.array(AW);s.ph=rng.random(n);s.fq=rng.uniform(1.5,2.6,n);s.dl=np.clip(rng.gamma(2.2,2.6,n),1,20)+np.where(rng.random(n)<.05,900,0);s.am=np.where(rng.random(n)<.72,rng.uniform(.05,.24,n),.02);s.ant=act.SHOT-rng.gamma(2,9,n);s.cur=np.zeros(n,int);s.cz=s.P[:,2].copy();s.yaw=None;log(f'crowd {n}')
    def update(s,t,cam):
        n=len(s.o);u=t-(act.GOAL+s.dl);cheer=(u>5)&(s.A>0);rise=(u>0)&~cheer&(s.A>0);ant=(t>s.ant)&(s.T%3==1)&(s.A>0)&~cheer&~rise
        idx=((t/24*.35+s.ph)*IDLE).astype(int)%IDLE;idx=np.where(ant,IDLE,idx);idx=np.where(rise,IDLE+(u>2.5),idx);cy=t/24*s.fq+s.ph;idx=np.where(cheer,IDLE+RISE+(cy*CH).astype(int)%CH,idx)
        z=np.where((idx>=IDLE),s.P[:,3],s.P[:,2])+np.where(cheer,np.abs(np.sin(math.pi*cy))*s.am*np.exp(-np.clip(u-110,0,None)/120),.006*np.sin(t/24*2+s.ph*6.28))
        for i in np.where((idx!=s.cur)|(np.abs(z-s.cz)>.004))[0]:
            o=s.o[i]
            if idx[i]!=s.cur[i]:o.data=s.M[s.T[i]][idx[i]]
            o.location.z=z[i]
        s.cur=idx;s.cz=z
if __name__=='__main__':build()
