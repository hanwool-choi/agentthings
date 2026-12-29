"""Check the camera solver on footage whose camera is known: a rendered 4:3 shot, degraded like a 2005 broadcast recording (SD, blur, noise, H.264),
with key-frame marks disturbed like a careful hand. usage: selftest_cam.py clip.mp4 truth.npz"""
import sys,time,numpy as np,cv2
from cam import *
t0=time.time();v=cv2.VideoCapture(sys.argv[1]);I=[]
while True:
    ok,f=v.read()
    if not ok:break
    I.append(f)
T=np.load(sys.argv[2]);K=T['cam'][:len(I)];n=len(I);h,w=I[0].shape[:2];d=K[:,3:6]-K[:,:3];d/=np.linalg.norm(d,axis=1)[:,None]
tr=Cam(K[0,:3],np.arctan2(d[:,0],d[:,2]),np.arcsin(d[:,1]),np.log(h/2/np.tan(np.radians(K[:,6])/2)),0,0,w,h);rng=np.random.default_rng(3);PL=pitch();D=dense(PL,.2);M={}
sig=float(sys.argv[3]) if len(sys.argv)>3 else 2.;every=int(sys.argv[4]) if len(sys.argv)>4 else 25
for i in sorted({*range(0,n,every),n-1}):
    M[i]={}
    for k,P in D.items():
        q=tr.proj(np.full(len(P),i),P);ok=(q[:,0]>6)&(q[:,0]<w-6)&(q[:,1]>6)&(q[:,1]<h-6);q=q[ok]
        if len(q)<6 or np.linalg.norm(q[-1]-q[0])<40:continue
        j=np.linspace(0,len(q)-1,4).astype(int);M[i][k]=(q[j]+rng.normal(0,sig,(4,2))).tolist()
    if len(M[i])<2:del M[i]
print(n,'frames',w,'x',h,'| key frames',list(M),'| marks',sum(len(x) for m in M.values() for x in m.values()),'| hand noise',sig,'px')
c=solve(w,h,M,I,C0=(-50,12,-40))
uv=np.stack(np.meshgrid(np.linspace(60,w-60,7),np.linspace(h*.45,h-40,5)),-1).reshape(-1,2);ep=[];em=[]
for i in range(n):
    g=tr.ground(np.full(len(uv),i),uv);ok=(abs(g[:,0])<36)&(g[:,2]<1)&(g[:,2]>-106);e=np.linalg.norm(c.proj(np.full(ok.sum(),i),g[ok])-uv[ok],axis=1);ep.append(e);em.append(np.linalg.norm(c.ground(np.full(ok.sum(),i),uv[ok])-g[ok],axis=1))
E=np.concatenate(ep);G=np.concatenate(em);print(f'TRUTH CHECK  picture error median {np.median(E):.2f} px, 95% {np.percentile(E,95):.2f} px, worst {E.max():.2f} | on the pitch median {np.median(G)*100:.0f} cm, 95% {np.percentile(G,95)*100:.0f} cm | centre off by {np.linalg.norm(c.C-tr.C):.2f} m | {time.time()-t0:.0f} s')
print('PASS' if np.median(E)<=2 and np.percentile(E,95)<=5 else 'FAIL','(limit: median 2 px, 95% 5 px)')
np.save(sys.argv[1].rsplit('.',1)[0]+'_cam.npy',c.engine());cv2.imwrite(sys.argv[1].rsplit('.',1)[0]+'_overlay.jpg',np.hstack([overlay(c,i,I[i]) for i in(0,n//2,n-1)]))
