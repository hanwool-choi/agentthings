"""Pose and ball check against known truth: joints are projected through the true camera, disturbed (measurement noise), partly hidden, then recovered with the camera
found by selftest_cam.py and a plain running animation as first guess. usage: selftest_players.py truth.npz cam.npy player t0 t1 [noise px]"""
import sys,time,numpy as np
from cam import *
from players import *
def tocam(K,w,h):d=K[:,3:6]-K[:,:3];d/=np.linalg.norm(d,axis=1)[:,None];return Cam(K[0,:3],np.arctan2(d[:,0],d[:,2]),np.arcsin(d[:,1]),np.log(h/2/np.tan(np.radians(K[:,6])/2)),float(K[0,7]),0,w,h)
Z=np.load(sys.argv[1]);w,h=720,540;tr=tocam(Z['cam'],w,h);so=tocam(np.load(sys.argv[2]),w,h);who=int(sys.argv[3]);t0,t1=float(sys.argv[4]),float(sys.argv[5]);sig=float(sys.argv[6]) if len(sys.argv)>6 else 1.5
rng=np.random.default_rng(who);tm=Z['t'];f=np.where((tm>=t0)&(tm<=t1))[0];T=tm[f];Jt=Z['joints'][f,who];mi=[IX[m] for m in MARK];hgt=[1.75,1.84,1.78,1.78,1.86,1.88,1.80,1.91][who]
uvt=tr.proj(np.repeat(f,14).reshape(-1,14),Jt[:,mi]);uv=uvt+rng.normal(0,sig,uvt.shape);vis=(rng.random(uvt.shape[:2])>.12)*1.
low=np.minimum(Jt[:,15,1],Jt[:,18,1]);ft=(Jt[:,15]+Jt[:,18])/2*[1,0,1];k=np.arange(0,len(f),6);g=tr.proj(f[k],ft[k])+rng.normal(0,sig,(len(k),2))
path=foot_path(so,[(f[i],T[i],*g[a]) for a,i in enumerate(k)]);sh=Jt[:,IX['uarmL']]-Jt[:,IX['uarmR']];yw=np.degrees(np.unwrap(np.arctan2(-sh[:,2],sh[:,0])))[k]+rng.normal(0,10,len(k))
s0=time.time();pl=Player(path,list(zip(T[k],yw)),t0=T[0],t1=T[-1],h=hgt);
def score(pl,nm):
    i=np.clip(((T-pl.t0)*60).round().astype(int),0,pl.n-1);P=pl.fk()[i];q=so.proj(np.repeat(f,14).reshape(-1,14),P[:,mi]);e=np.linalg.norm(q-uvt,axis=-1);H=np.linalg.norm(tr.proj(f,Jt[:,0]*[1,0,1]+[0,hgt,0])-tr.proj(f,Jt[:,0]*[1,0,1]),axis=1);r=e/H[:,None];d=np.linalg.norm(P[:,mi]-Jt[:,mi],axis=-1)
    a=pl.fk()[:,[15,18]];on=a[...,1]<.10*pl.sc;v=np.linalg.norm(np.gradient(a[...,[0,2]],1/60,axis=0),axis=-1);print(f'{nm:22s} height {np.median(H):.0f} px | joint error median {np.median(e):.2f} px, within 10% of height {100*(r<.10).mean():.0f}% | in space median {np.median(d)*100:.0f} cm | planted foot drift {np.median(v[on])/60*100 if on.any() else 0:.2f} cm per frame');return (r<.10).mean()
def plants(pl):
    a=pl.fk()[:,[15,18]];o=[]
    for k in(0,1):
        on=(a[:,k,1]<.105*pl.sc)&(np.linalg.norm(np.gradient(a[:,k][:,[0,2]],1/60,axis=0),axis=1)<1.5);i=0
        while i<len(on):
            if on[i]:
                j=i
                while j+1<len(on) and on[j+1]:j+=1
                if j-i>=4:o.append(np.linalg.norm(a[i:j+1,k][:,[0,2]]-np.median(a[i:j+1,k][:,[0,2]],0),axis=1).max()*100)
                i=j
            i+=1
    return np.array(o)
score(pl,'first guess (gait only)');fit_pose(pl,so,f,T,uv,vis,every=3 if tm[1]-tm[0]>.03 else 6);pl.ground();a=score(pl,'after fitting');pl.footlock();b=score(pl,'fitting + foot lock');q=plants(pl);print(f'foot travel per plant: {len(q)} plants, median {np.median(q):.1f} cm, worst {q.max():.1f} cm (limit 3 cm)');print('PASS' if b>=.90 else 'FAIL','(limit: 90% of joints within 10% of body height)',f'{time.time()-s0:.0f} s')
