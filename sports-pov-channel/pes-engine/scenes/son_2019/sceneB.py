"""celebration close-up, original frames 356-423: sceneB.py V|H"""
import sys;from sceneAll import *
MODE=sys.argv[1] if len(sys.argv)>1 else 'V';FPS=int(os.environ.get('FPS',50));cam=pickle.load(open('camB.pkl','rb'));k=np.arange(0,67.01,25/FPS);n=len(k);g=2*k
def clear_arms(X,fr=.205,side=.20):
    """keep elbows and hands in front of the shirt instead of inside it"""
    X=X.copy();S=X[:,3:5].mean(1);H=X[:,9:11].mean(1);u=S-H;L=np.linalg.norm(u,axis=1);u/=L[:,None];r=X[:,4]-X[:,3];r-=(r*u).sum(1)[:,None]*u;r/=np.linalg.norm(r,axis=1)[:,None];f=np.cross(u,r);nose=X[:,0]-S;f*=np.sign(np.median((f*nose).sum(1)))
    for j in(5,6,7,8):
        d=X[:,j]-H;a,b,c=(d*r).sum(1),(d*u).sum(1),(d*f).sum(1);w=np.clip((side+.05-np.abs(a))/.05,0,1)*np.clip((b+.12)/.08,0,1)*np.clip((L*1.08-b)/.08,0,1);need=(fr if j>6 else fr*.75);push=G(np.maximum(0,need-c)*w*(c>-.10),2.0,mode='nearest');X[:,j]+=f*push[:,None]
        print('arm',j,'max push cm',round(push.max()*100,1))
    return X
z=dict(np.load('fit_B.npz'));z['X']=clear_arms(z['X']);p=retarget(z['X'],float(z['h']),nmax=24.);i=np.clip(np.round(g).astype(int),0,p.n-1);f=356+k
# frames 388-397: he drops below the picture; move him towards the lens by the measured pixels
dyp=G(np.interp(k,[28,30,32,34,36,38,40,42,43],[0,20,60,110,235,255,170,0,0]),1.2*FPS/25);cp_=cam.C;v_=cp_-p.root[i];ds=np.linalg.norm(v_,axis=1);hv=v_*[1,0,1];hn=np.linalg.norm(hv,axis=1);fpx=np.exp(np.interp(k,np.arange(len(cam.lf)),cam.lf));Bo=p.root[i]+hv/hn[:,None]*(dyp*ds/fpx/(np.abs(v_[:,1])/ds))[:,None]
ex=np.interp(f,[356,360,366,380,392,403,410,416,424],[.75,.9,1,1,1,.8,.7,.6,.6])
gd=lambda f_,u,v:cam.ground(np.array([f_-356]),np.array([[u,v]],float)*3.84)[0]
A1,A2=gd(392,480,108),gd(396,395,50);B1,B2=gd(419,372,62),gd(423,345,66)
from anim import Player
m2=Player([(0,A1[0]+(A1[0]-A2[0])*4,-(A1[2]+(A1[2]-A2[2])*4)),(36/25,A1[0],-A1[2]),(40/25,A2[0],-A2[2]),(63/25,B1[0],-B1[2]),(67.5/25,B2[0],-B2[2])],fps=FPS,t1=(n-1)/FPS,h=1.78,name='S27');print('mate',A1.round(1),A2.round(1),B1.round(1),B2.round(1))
P=[(p.R[i],Bo,ex,np.ones(n)),(m2.R[:n],m2.root[:n],np.ones(n)*.8,(f>388)*1.)]
meta=dict(neck=.55,shA=.6,shLen=.7,fps=FPS,aa=1,players=player_meta(['SON','S27'],['SON','S27']),stadium=STAD,pitch=PIT,gain=1.2,hud=[],teams=[],ball='ball_yel.png',fog=[.52,.56,.60,.0002],bst=[boards(355)]*n)
if MODE=='V':
    S=np.stack([np.interp(k,np.arange(68),cam.proj(np.arange(68),z['X'][::2][:,[3,4]].mean(1))[:,j]) for j in(0,1)],1);cx=G(np.clip(S[:,0],330,1500),9,mode='nearest');meta.update(w=1080,h=1920,view=np.stack([k*0+.92,cx,k*0+560],1).tolist())
else:meta.update(w=1920,h=1080)
import hudson;hudson.B(meta,k)   # HUDB
write(('v' if MODE=='V' else 's')+'B',meta,upcam(cam,k),np.tile([0,-9,0,0,0,0,1.],(n,1)),np.tile([0,0,0,1.],(n,1)),P,np.stack([k,k*0+1],1))
