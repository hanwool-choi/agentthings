"""original shots in the game look: sceneAll.py A|C|D  H|V   (H = the original 16:9 picture, V = 1080x1920 around it)"""
import sys;from common import *
from timeD import tA
from anim import nl
def players(names,t,fade_out=True):
    """poses at main-shot time t (25 fps frames, any fraction); short gaps at the ends are held out of the picture"""
    P=[];g=2*np.asarray(t)
    for x in names:
        src=f'arm_{x}.npz' if os.path.exists(f'arm_{x}.npz') else f'fit_{x}.npz';z=np.load(src);g0=int(z['g0']);f=f'rt_{x}.npz'
        if not os.path.exists(f) or os.path.getmtime(f)<os.path.getmtime(src):p=retarget(z['X'],float(z['h']));np.savez(f,R=p.R,root=p.root)
        q=np.load(f);R,ro=q['R'],q['root'];n=len(R);u=np.clip(g-g0,0,n-1);i=np.minimum(u.astype(int),n-2);a=(u-i);v=((g>=g0-.01)&(g<=g0+n-1+.01)).astype(float);P.append((nl(R[i],R[i+1],a[:,None]),ro[i]*(1-a[:,None])+ro[i+1]*a[:,None],np.zeros(len(g)),v))
    return P
BF=pickle.load(open('ballfull.pkl','rb'));NET=np.load('net4.npy')
def ball(t):bp=np.stack([np.interp(t,BF[:,0],BF[:,j]) for j in(1,2,3)],1);return np.concatenate([bp,spin(bp)],1)
def net(t):return np.stack([np.interp(t,np.arange(711)/2,NET[:,j]) for j in range(4)],1)
PIT=dict(PITCH,light=[98,142,46],dark=[87,129,38],worn=[112,130,56]);PITA=dict(PITCH,light=[107,151,46],dark=[95,137,39],worn=[118,136,58])
SH=dict(A=(355,lambda k:k,'camA.pkl'),C=(227,lambda k:k+110,'camC.pkl'),D=(249,tA,'camD.pkl'))
def base(names,fine=(),**k):return dict(neck=.55,shA=.6,shLen=.7,aa=1,players=player_meta(names,fine),stadium=STAD,pitch=PITCH,hud=[],teams=[],ball='ball_yel.png',fog=[.52,.56,.60,.0007],**k)
def track_window(cam,k,t,z,cy=500,lead=.55,W=1080,H=1920,lo=None,hi=None,sg=9,w2=None):
    """vertical window of the original picture that keeps the runner, the ball and the space ahead"""
    kk=np.arange(len(cam.pan));tt=np.interp(kk,k,t);S=np.load('fit_SON.npz');X=S['X'][:,9:11].mean(1);g0=int(S['g0']);px=lambda P:cam.proj(kk,P)[:,0]
    son=px(np.stack([np.interp(2*tt,np.arange(len(X))+g0,X[:,j]) for j in range(3)],1));bl=px(np.stack([np.interp(tt,BF[:,0],BF[:,j]) for j in(1,2,3)],1));c=lead*son+(1-lead)*bl
    if w2 is not None:c=w2(tt,son,bl,c)
    c=G(c,sg,mode='nearest');z=G(np.broadcast_to(np.asarray(z,float),k.shape),12,mode='nearest');h=W*np.interp(kk,k,z)/2;c=np.clip(c,h if lo is None else lo,1920-h if hi is None else hi);c=G(c,5,mode='nearest');return np.stack([z,np.interp(k,kk,c),np.broadcast_to(cy,k.shape)],1)
def shot(sh,mode,FPS=50,k0=0,k1=None,fine=(),name=None,hud=None):
    N,tf,cf=SH[sh];cam=pickle.load(open(cf,'rb'));k=np.arange(k0,(N if k1 is None else k1)+.01,25/FPS);t=tf(k);names=[x for x in N_ if os.path.exists(f'fit_{x}.npz')]
    if sh=='D':names=[x for x in names if x in('SON','B2','B5','B12','B13','B23','B6','S27','REF','B11','BGK','B4','S20','S10')]
    m=base(names,fine,fps=FPS,camx=-1,k1=[float(cam.k1)]*len(k),bst=[boards(q) for q in t])
    m['pitch']=PITA
    if sh=='D':m['pitch']=PIT;m['fog']=[.52,.56,.60,.0001];m['gain']=1.2
    if mode=='V':
        g=lambda tt,s,b,c:np.where(tt>318,s*.75+b*.25,c)
        m.update(w=1080,h=1920,view=track_window(cam,k,t,np.interp(t,[0,30,80,286,306],[.86,.84,.64,.64,.74]) if sh!='D' else 1.0,cy=np.interp(t,[0,80,286,306],[470,410,400,440]) if sh!='D' else 520,lead=.55 if sh!='D' else .62,w2=g if sh!='D' else (lambda tt,s,b,c:np.where(tt<303,c,b))).tolist())
    else:m.update(w=1920,h=1080)
    if hud:hud(m,k,t,names)
    write(name or ('v' if mode=='V' else 's')+sh,m,upcam(cam,k),ball(t+(np.clip((t-302.5)*2,0,1)*.35 if sh=='C' else 0)),net(t),players(names,t),np.stack([t*0,(t>318)*1.],1));return k,t
if __name__=='__main__':
    import hudson;shot(sys.argv[1],sys.argv[2],int(os.environ.get('FPS',50)),fine=os.environ.get('FINE',dict(A='SON,B5,B2',C='SON,B5,B2',D='SON,S27,B2,B5,B12,B13,B23,B6,B11').get(sys.argv[1],'SON')).split(',')   # who gets the close-up body
        ,hud=None if os.environ.get('CLEAN') else getattr(hudson,sys.argv[1],None))
