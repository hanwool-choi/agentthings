"""second pass after untuck.py for folds that stick far out: a shorts point is outside when the shirt lies between it and the nearest point of the leg / liner.
usage: inner.py who..."""
import sys,os,numpy as np;EP='/tmp/claude-0/s/708839520543/scratchpad/ep/';sys.path.insert(0,EP);import bpy,act;from mathutils.bvhtree import BVHTree;from mathutils import Vector;from scipy.spatial import cKDTree
for w in sys.argv[1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    with bpy.data.libraries.load(f'{EP}d/{w}.blend') as(q,d):d.objects=[o for o in q.objects if o.startswith('K_')]
    O={o['src'].split('_')[-1]:o for o in d.objects if o.type=='MESH'};ld=lambda p,m='r':np.load(f"{EP}d/{w}.{O[p]['src']}.npy",mmap_mode=m)
    fs=[tuple(f.vertices) for f in O['shirt'].data.polygons];ed=np.array([e.vertices[:] for e in O['shorts'].data.edges]);S=ld('shirt');P=ld('shorts',None);LG=ld('legs');U=np.load(f'{EP}old/shorts/{w}.p_{w}_undersh.npy',mmap_mode='r');f0=act.RANGE[w][0];log=[]
    for i in range(len(P)):
        s=np.asarray(S[i],float);p=P[i].astype(float);I=np.concatenate([np.asarray(LG[i],float),np.asarray(U[i],float)]);T=BVHTree.FromPolygons(s.tolist(),fs);K=cKDTree(I);n0=0
        for it in range(3):
            D,j=K.query(p);q=I[j];mv=np.zeros(len(p));dr=(q-p)/(D[:,None]+1e-9)
            for k in np.where((D>.004)&(p[:,2]>s[:,2].min()-.02))[0]:
                h=T.ray_cast(Vector(p[k]),Vector(dr[k]),float(D[k]))
                if h[0] is not None:mv[k]=min(h[3]+.008,D[k]+.004)
            c=int((mv>0).sum());n0=n0 or c
            if not c:break
            a=np.zeros(len(p));z=np.zeros(len(p));np.add.at(a,ed[:,0],mv[ed[:,1]]);np.add.at(a,ed[:,1],mv[ed[:,0]]);np.add.at(z,ed.ravel(),1.);mv=np.maximum(mv,np.minimum(.5*a/np.maximum(z,1),D*.8));p=p+dr*mv[:,None]
        if n0:log.append((i+f0,n0,c))
        P[i]=p
    print(w,'frames',len(log),log[::12],flush=True);f=f"{EP}d/{w}.{O['shorts']['src']}.npy";np.save(f+'.tmp.npy',P);os.replace(f+'.tmp.npy',f)
