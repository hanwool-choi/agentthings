"""Ball check: true flight -> noisy marks -> recovered. usage: selftest_ball.py truth.npz cam.npy"""
import sys,numpy as np
from cam import *
from players import *
Z=np.load(sys.argv[1]);w,h=720,540
def tocam(K):d=K[:,3:6]-K[:,:3];d/=np.linalg.norm(d,axis=1)[:,None];return Cam(K[0,:3],np.arctan2(d[:,0],d[:,2]),np.arcsin(d[:,1]),np.log(h/2/np.tan(np.radians(K[:,6])/2)),float(K[0,7]),0,w,h)
tr,so=tocam(Z['cam']),tocam(np.load(sys.argv[2]));tm=Z['t'];rng=np.random.default_rng(5);SHOT,GOAL=146/24,159/24
for nm,a,b in(('cross to the first header',tm[0],34/24),('shot to goal line',SHOT,GOAL)):
    f=np.where((tm>=a-1e-6)&(tm<=b+1e-6))[0];P=Z['ball'][f];uv=tr.proj(f,P)+rng.normal(0,1.5,(len(f),2));Q=fit_ball(so,f,tm[f],uv,P[0]+rng.normal(0,.1,3),P[-1]+rng.normal(0,.12,3));e=np.linalg.norm(so.proj(f,Q)-tr.proj(f,P),axis=1);d=np.linalg.norm(Q-P,axis=1);print(f'{nm}: {len(f)} frames, picture error median {np.median(e):.2f} px, worst {e.max():.2f} | in space median {np.median(d)*100:.0f} cm','PASS' if np.median(e)<=2 else 'FAIL')
