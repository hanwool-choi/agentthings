"""Animated faces (expression units as shape keys, teeth, tongue), knit player gloves, direct FK posing."""
import sys,os;BL='/tmp/claude-0/s/708839520543/scratchpad/bl/';sys.path.insert(0,BL);os.chdir(BL)
from human3 import *
import human3,human2,parts4
from parts4 import raw,nor,smooth,applysub,dom,handinfo,ss
from PIL import Image
X='expression/units/caucasian/'
UN={'open':[('mouth-open',1.)],'smile':[('mouth-corner-puller',1.0),('mouth-upward-retraction',.55),('mouth-elevation',.25),('nose-left-elevation',.2),('nose-right-elevation',.2)],'browup':[('eyebrows-left-up',.8),('eyebrows-right-up',.8)],'browdn':[('eyebrows-left-down',1.),('eyebrows-right-down',1.),('nose-compression',.35)],
 'wide':[('eye-left-opened-up',.9),('eye-right-opened-up',.9)],'squint':[('eye-left-closure',.62),('eye-right-closure',.62),('eye-left-slit',.35),('eye-right-slit',.35)],'blink':[('eye-left-closure',1.),('eye-right-closure',1.)],'stretch':[('mouth-retraction',.8),('mouth-parling',.55),('neck-platysma',.8)],
 'sad':[('mouth-depression',.7),('eyebrows-left-inner-up',.7),('eyebrows-right-inner-up',.7)],'nose':[('nose-left-dilatation',.8),('nose-right-dilatation',.8),('nose-compression',.4)]}
def knit():
    p=BL+'knit.png'
    if os.path.exists(p):return p
    n=1024;c=16;w=n/c;r=22;hh=n/r;y,x=np.mgrid[0:n,0:n].astype('f');cx=(x/w)%1;out=np.zeros((n,n),'f')
    for side in(0,1):
        u=(cx-(.27 if side==0 else .73))/.27;sl=(.55 if side==0 else -.55);v=((y/hh)+u*sl)%1-.5;h=np.clip(1-u*u,0,1)**.5*np.clip(1-(v/.62)**2,0,1)**.5;tw=.10*np.sin((v*2.2+u*(1 if side else -1)*1.2)*2*np.pi*2);out=np.maximum(out,h*(1+tw)*np.where(abs(u)<1,1,0))
    rng=np.random.default_rng(2);out=np.clip(out*.86+rng.normal(0,.035,out.shape),0,1);Image.fromarray((out*65535).astype('uint16')).save(p);return p
def knitmat(n,col,uvscale,rib=False,bump=1.):
    m,N,L,b=human2.base(n);tc=N.new('ShaderNodeUVMap');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(*uvscale,1);L.new(tc.outputs[0],mp.inputs[0]);t=N.new('ShaderNodeTexImage');t.image=img(knit(),True);L.new(mp.outputs[0],t.inputs[0])
    a=N.new('ShaderNodeAttribute');a.attribute_name='rest';no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=62;no.inputs['Detail'].default_value=5;L.new(a.outputs['Vector'],no.inputs['Vector'])
    b1=N.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.55;b1.inputs['Distance'].default_value=.004;L.new(no.outputs[0],b1.inputs['Height']);b2=N.new('ShaderNodeBump');b2.inputs['Strength'].default_value=bump;b2.inputs['Distance'].default_value=.0011;L.new(t.outputs[0],b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal'])
    r=N.new('ShaderNodeMix');r.data_type='RGBA';r.inputs[6].default_value=(*[c*.25 for c in col],1);r.inputs[7].default_value=(*col,1);L.new(t.outputs[0],r.inputs[0])
    fz=N.new('ShaderNodeTexNoise');fz.inputs['Scale'].default_value=900;L.new(a.outputs['Vector'],fz.inputs['Vector']);q=N.new('ShaderNodeMix');q.data_type='RGBA';f=N.new('ShaderNodeMapRange');f.inputs[1].default_value=.58;f.inputs[2].default_value=.80;f.inputs[4].default_value=.35;L.new(fz.outputs[0],f.inputs[0]);L.new(f.outputs[0],q.inputs[0]);L.new(r.outputs[2],q.inputs[6]);q.inputs[7].default_value=(*[c*2.6+.012 for c in col],1);L.new(q.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.92;b.inputs['Specular IOR Level'].default_value=.18;b.inputs['Sheen Weight'].default_value=.22;b.inputs['Sheen Roughness'].default_value=.45;b.inputs['Sheen Tint'].default_value=(.55,.56,.60,1);return m
def knitgloves(s,col=(.013,.013,.016),seed=1):
    o=s.mesh('gloves','body',lambda b,z:b.startswith(('wrist','metacarpal','finger','lowerarm02')),[knitmat('knit',col,(20,18))],0,0);applysub(o,2);P=raw(o);N=nor(o);lab,J,nl=handinfo(s,o,P,N,dom(o));f=(lab%10>0)&(lab%10<6);Q=smooth(o,P,5,.5);o.data.vertices.foreach_set('co',Q.astype('f').ravel());o.data.update();n2=nor(o);off=np.where(f,.0027,.0020)
    rng=np.random.default_rng(seed)
    for sd in(0,1):
        j=J[sd*28:sd*28+28];t=np.full(len(P),-1.);a=j[0]-j[27];a/=np.linalg.norm(a)
        for k in range(1,6):
            m=lab==sd*10+k;jt=j[1+(k-1)*4:5+(k-1)*4]
            tip=jt[3]-jt[2];tip/=np.linalg.norm(tip);off=off+m*.0013*np.clip(n2@tip,0,1)            # empty knit past the fingertip
            for q in jt[1:3]:                                                                        # bunching at the joints
                ax=jt[2]-jt[1];ax/=np.linalg.norm(ax);u=(P-q)@ax;off=off+m*(.0008*np.cos(u/.0030)*np.exp(-(u/.0085)**2))*np.where(n2@j[20+k]<0,1.3,.6)
        w=(lab//10==sd)&((lab%10==6)|(lab%10==0));u=(P-j[0])@a;off=off+w*np.where(u<.004,.0010+.0007*np.cos(np.arctan2((P-j[0])@np.cross(a,j[26]),(P-j[0])@j[26])*34),0)*(u>-.06)   # ribbed cuff
        off=off+w*.0012*np.exp(-((u-.010)/.006)**2)
    o.data.vertices.foreach_set('co',(Q+n2*off[:,None]).astype('f').ravel());o.data.update();at=o.data.attributes['rest'];s.parts['gloves']=o
def prep(s):
    s.bones=[b for b in s.arm.data.bones];s.order=sorted(range(len(s.bones)),key=lambda i:(s.bones[i].name.startswith('finger'),len(s.bones[i].parent_recursive)));s.idx={b.name:i for i,b in enumerate(s.bones)};s.L=[b.matrix_local.copy() for b in s.bones];s.par=[s.idx[b.parent.name] if b.parent else -1 for b in s.bones];s.len=[b.length for b in s.bones]
    for b in s.arm.pose.bones:b.rotation_mode='QUATERNION'
    s.arm.rotation_mode='QUATERNION'
    s.sg5={}
    for sd in'LR':
        q=(s.L[s.idx['metacarpal2.'+sd]]@Vector((0,s.len[s.idx['metacarpal2.'+sd]],0))-s.L[s.idx['wrist.'+sd]].translation).cross(s.L[s.idx['metacarpal4.'+sd]]@Vector((0,s.len[s.idx['metacarpal4.'+sd]],0))-s.L[s.idx['wrist.'+sd]].translation);s.sg5[sd]=1 if q.z<0 else -1
class Human5(Human3):
    def __init__(s,name,K,race,knit=False,leghair=False,hairc=None,**kw):
        s.ids={};s.refs={};s.knit=knit
        g=human3.hands4;human3.hands4=(lambda q,*a,**k:knitgloves(q)) if knit else g
        lg=human3.legs4;human3.legs4=(lambda *a,**k:lg(*a,hair=9000 if leghair else 8))
        try:super().__init__(name,K,race,**kw)
        finally:human3.hands4=g;human3.legs4=lg
        if not kw.get('nohead'):
            tm=texmat('teeth',MH+'teeth/teeth_base/teeth.png',.18);s.tt=[]
            for n,p in(('teeth','teeth/teeth_base/teeth_base'),('tongue','tongue/tongue01/tongue01')):
                if os.path.exists(MH+p+'.mhclo'):
                    d=os.path.dirname(MH+p);px=[f for f in os.listdir(d) if f.endswith('.png')]
                    s.proxy(n,p,texmat(n,d+'/'+px[0],.22,val=1.35,sat=.75) if px else plain(n,(.35,.08,.07),.3),1)
            s.facekeys();em=s.parts['eyes'].data.materials[0];tn=[n for n in em.node_tree.nodes if n.type=='TEX_IMAGE'][0];em.node_tree.links.new(tn.outputs[1],em.node_tree.nodes['Principled BSDF'].inputs['Alpha']);[setattr(n.inputs['Value'],'default_value',.92) for n in em.node_tree.nodes if n.type=='HUE_SAT']
            if hairc:s.parts['hair'].data.materials[0].node_tree.nodes['Principled Hair BSDF'].inputs['Color'].default_value=(*hairc,1)
        prep(s)
    def build(s,name,P,faces,*a,**k):
        s.ids[name]=sorted({i for f in faces for i in f});return super().build(name,P,faces,*a,**k)
    def proxy(s,name,path,mt,sub,cut=None):
        on=False;ref=[]
        for l in open(MH+path+'.mhclo'):
            p=l.split()
            if not p:continue
            if p[0]=='verts':on=True
            elif on:
                if p[0].lstrip('-').isdigit() and len(p) in(1,9):ref.append(([int(p[0])]*3,[1,0,0]) if len(p)==1 else([int(x) for x in p[:3]],[float(x) for x in p[3:6]]))
                elif p[0]=='delete_verts':on=False
        o=super().proxy(name,path,mt,sub,cut);s.refs[name]=(np.array([r[0] for r in ref]),np.array([r[1] for r in ref]));s.parts[name]=o;return o
    def facekeys(s):
        D={}
        for k,l in UN.items():
            v=np.zeros_like(BV)
            for n,w in l:target(v,X+n,w)
            D[k]=np.stack([v[:,0],-v[:,2],v[:,1]],1)*.1
        s.fo=[]
        for n in('body','brow','lash','teeth','tongue'):
            o=s.parts.get(n)
            if o is None:continue
            ids=np.array(s.ids[n]);o.shape_key_add(name='Basis',from_mix=False);c=raw(o)
            for k,d in D.items():
                if n=='body':dd=d[ids]
                else:r,w=s.refs[n];dd=(d[r]*w[...,None]).sum(1)[ids]
                sk=o.shape_key_add(name=k,from_mix=False);sk.slider_max=1.5;sk.slider_min=-1;sk.data.foreach_set('co',(c+dd).astype('f').ravel())
            s.fo.append(o)
    def face(s,F):
        v={k:0. for k in UN}
        for k,x in F.items():
            if k=='brow':v['browup' if x>0 else 'browdn']=abs(x)
            elif k in v:v[k]=x
        for o in getattr(s,'fo',()):
            for k,x in v.items():o.data.shape_keys.key_blocks[k].value=x
    def setpose(s,q,look=None):
        """q: dict from Act.at (dirs smoothed). direct FK -> bone rotations; returns world matrices"""
        n=len(s.bones);M=[None]*n;d=q['dirs'];R=[None]*n;cl,cr,ct=q['curl'];tl=lambda i:M[i]@Vector((0,s.len[i],0))
        for i in s.order:
            p=s.par[i];N=(M[p]@s.L[p].inverted()@s.L[i]) if p>=0 else s.L[i].copy();nm=s.bones[i].name;Q=None
            if nm in d:Q=(N.to_3x3()@Vector((0,1,0))).normalized().rotation_difference(Vector(d[nm]).normalized())
            elif nm.startswith('finger') and nm[6] in'12345':
                sd=nm[-1];f=int(nm[6]);j=int(nm[8]);w=s.idx['wrist.'+sd];nn=(tl(s.idx['metacarpal2.'+sd])-M[w].translation).cross(tl(s.idx['metacarpal4.'+sd])-M[w].translation).normalized()*s.sg5[sd];dr=(N.to_3x3()@Vector((0,1,0))).normalized();cu=cl if sd=='L' else cr
                if f>1:Q=Quaternion(dr.cross(nn).normalized(),math.radians(cu*(.80,1.25,.75)[j-1]*(.78+.13*(f-2))+(f-3.5)*1.2))
                elif j>1:Q=Quaternion((dr.cross(nn)*.8+nn*(-.6 if sd=='L' else .6)*1).normalized(),math.radians(ct*1.0))
            elif nm in('eye.L','eye.R') and look is not None:
                h=s.idx['head'];e=N.translation;v=(Vector(look)-e).normalized();fr=(M[h].to_3x3()@s.L[h].to_3x3().inverted()@Vector((0,-1,0))).normalized();an=fr.angle(v);v=fr.slerp(v,min(1,math.radians(26)/max(an,1e-3)));cur=(M[h].to_3x3()@s.L[h].to_3x3().inverted()@Vector((0,-1,0))).normalized();Q=cur.rotation_difference(v)
            M[i]=N if Q is None else Matrix.Translation(N.translation)@Q.to_matrix().to_4x4()@Matrix.Translation(-N.translation)@N
            if nm in('neck02','head') and look is not None and q.get('lw',0)>0:
                MM=M[i];h_=(MM.to_3x3()@s.L[i].to_3x3().inverted()@Vector((0,-1,0))).normalized();v=(Vector(look)-MM.translation).normalized();an=h_.angle(v);ax=h_.cross(v)
                if ax.length>1e-4:Q2=Quaternion(ax.normalized(),min(an*(.45 if nm=='neck02' else 1.),math.radians(26 if nm=='neck02' else 40))*q['lw']);M[i]=Matrix.Translation(MM.translation)@Q2.to_matrix().to_4x4()@Matrix.Translation(-MM.translation)@MM;Q=Q2
            if Q is not None:R[i]=(N.inverted()@M[i]).to_quaternion()
        pb=s.arm.pose.bones
        for i,b in enumerate(s.bones):pb[b.name].rotation_quaternion=R[i] if R[i] is not None else (1,0,0,0)
        W=Quaternion((0,0,1),q['yaw'])@Quaternion((0,1,0),q['roll'])@Quaternion((1,0,0),q['pitch']);Wm=W.to_matrix();z=-9
        for b,r in(('foot.L',.036),('foot.R',.036),('toe1-2.L',.022),('toe1-2.R',.022),('spine05',.125),('upperleg01.L',.10),('upperleg01.R',.10),('upperarm01.L',.075),('upperarm01.R',.075),('lowerarm01.L',.045),('lowerarm01.R',.045),('wrist.L',.035),('wrist.R',.035),('lowerleg01.L',.062),('lowerleg01.R',.062),('head',.09)):
            i=s.idx[b];h=Wm@M[i].translation;t=Wm@tl(i)
            z=max(z,r-(h.z if b.startswith(('upper','lower','spine')) else min(h.z,t.z)))
        s.arm.rotation_quaternion=W;s.arm.location=(q['x'],q['y'],z+q['lift']);return M,Matrix.Translation((q['x'],q['y'],z+q['lift']))@W.to_matrix().to_4x4()
