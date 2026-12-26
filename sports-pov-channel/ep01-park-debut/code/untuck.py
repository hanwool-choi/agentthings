"""keep shorts under the shirt. A shorts point is outside when a ray from it, against its own normal, meets a like-facing shirt face within 35 mm.
usage: untuck.py [--write] who...   prints frames where it happened"""
import sys,os,numpy as np;EP='/tmp/claude-0/s/708839520543/scratchpad/ep/';sys.path.insert(0,EP);import bpy,act;from mathutils.bvhtree import BVHTree;from mathutils import Vector
W='--write' in sys.argv;PT=os.environ.get('PART','shorts');UP=os.environ.get('UP','shirt');R=.035;G=float(os.environ.get('GAP','.006'))
def nrm(v,f):
    t=v[f];fn=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);n=np.zeros_like(v)
    for k in range(3):np.add.at(n,f[:,k],fn)
    return n/(np.linalg.norm(n,axis=1)[:,None]+1e-12)
for w in [a for a in sys.argv[1:] if a[0]!='-']:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f'{EP}d/{w}.blend') as(q,d):d.objects=[o for o in q.objects if o.startswith('K_')]
    O={o['src'].split('_')[-1]:o for o in d.objects if o.type=='MESH'};tri=lambda me:np.array([[f.vertices[0],f.vertices[i],f.vertices[i+1]] for f in me.polygons for i in range(1,len(f.vertices)-1)])
    fs=tri(O[UP].data);fp=tri(O[PT].data);fsl=fs.tolist();fpl=fp.tolist();ed=np.array([x.vertices[:] for x in O[PT].data.edges]);S=np.load(f"{EP}d/{w}.{O[UP]['src']}.npy",mmap_mode='r');f=f"{EP}d/{w}.{O[PT]['src']}.npy";P=np.load(f);f0=act.RANGE[w][0];log=[]
    sg=pg=None
    for i in (range(len(P)) if W or not os.environ.get('F') else [int(x)-f0 for x in os.environ['F'].split(',')]):
        s=np.asarray(S[i],float);p=P[i].astype(float);ns=nrm(s,fs)
        if sg is None:sg=np.sign(((s-s.mean(0))*ns).sum(1).mean())
        ns*=sg;T=BVHTree.FromPolygons(s.tolist(),fsl);near=None;cnt=0
        for it in range(6):
            np_=nrm(p,fp)
            if pg is None:pg=np.sign(((p-p.mean(0))*np_)[p[:,2]>np.median(p[:,2])].sum(1).mean())
            np_*=pg;mv=np.zeros(len(p))
            for k in np.where(p[:,2]>s[:,2].min()-.02)[0]:                      # shorts vertices sitting outside the shirt
                n=np_[k];h=T.ray_cast(Vector(p[k]+n*.0005),Vector(-n),R)
                if h[0] is not None and float(np.dot(np.array(h[1])*sg,n))>.35:mv[k]=max(mv[k],h[3]+G)
            Q=BVHTree.FromPolygons(p.tolist(),fpl)
            for k in np.where(s[:,2]<p[:,2].max()+.02)[0]:                      # shirt vertices sitting inside the shorts
                n=ns[k];h=Q.ray_cast(Vector(s[k]),Vector(n),R)
                if h[0] is not None and float(np.dot(np.array(h[1])*pg,n))>.35:
                    for v in fpl[h[2]]:mv[v]=max(mv[v],h[3]+G)
            c=int((mv>G+.0015).sum())
            if it==0:cnt=c
            if not (mv>0).any():break
            for _ in range(2):
                a=np.zeros(len(p));z=np.zeros(len(p));np.add.at(a,ed[:,0],mv[ed[:,1]]);np.add.at(a,ed[:,1],mv[ed[:,0]]);np.add.at(z,ed.ravel(),1.);mv=np.maximum(mv,.6*a/np.maximum(z,1))
            p=p-np_*mv[:,None]
        if cnt:log.append((i+f0,cnt,c))
        P[i]=p
    print(w,PT,'under',UP,sg,pg,'frames',len(log),'(frame, outside before, after passes):',[b for b in log if b[1]>3][::1 if os.environ.get('F') else 5],flush=True)
    if W:np.save(f+'.tmp.npy',P);os.replace(f+'.tmp.npy',f)
