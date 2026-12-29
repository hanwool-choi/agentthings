"""free replay cameras: sceneR.py NAME   (writes vR_NAME)"""
import sys,ext;from sceneAll import *
FPS=int(os.environ.get('FPS',50))
Z=np.load('fit_SON.npz');SX_=G(Z['X'][:,[9,10]].mean(1),14,axis=0,mode='nearest');at=lambda t:np.stack([np.interp(2*t,np.arange(len(SX_)),SX_[:,j]) for j in(0,1,2)],1)
def hd(t):d=at(t+3)-at(t-3);d[:,1]=0;return d/np.linalg.norm(d,axis=1)[:,None]
sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def hook(t):   # low, in front of the runner
    p=at(t);d=hd(t);s=np.stack([d[:,2],0*t,-d[:,0]],1);d=G(d,20,axis=0,mode='nearest');u=sm(t[0],t[-1],t)[:,None];return p*[1,0,1]+d*(5.6-1.6*u)+s*(1.6-.8*u)+[0,.42,0],p*[1,0,1]*.6+ball(t)[:,:3]*[1,0,1]*.4+[0,1.22,0],48.,'SON,B2,B5,B12,B13,S20'
def low(t):    # beside the runner at grass height
    p=at(t);d=G(hd(t),30,axis=0,mode='nearest');s=np.stack([d[:,2],0*t,-d[:,0]],1);u=sm(t[0],t[-1],t)[:,None];return p*[1,0,1]+d*(3.4-3.0*u)-s*(5.2)+[0,.55,0],p*[1,0,1]+d*.7+[0,1.02,0],42.,'SON,B2,B12,B13,B19'
def chase(t):  # behind the runner, goal ahead
    p=at(t);d=G(hd(t),45,axis=0,mode='nearest');u=sm(t[0],t[-1],t)[:,None];return p*[1,0,1]-d*(5.6-.9*u)+[0,2.8,0],p*[1,0,1]+d*5.+[0,.95,0],50.,'SON,B2,B5,B12,B13,B6,B23'
def high(t):   # high behind the goal
    p=at(t);b=ball(t)[:,:3];u=sm(t[0],t[-1],t)[:,None];c=np.array([-4.5,8.5,14.])+u*np.array([1.5,-1.2,-2.]);return np.broadcast_to(c,p.shape),G(p*[1,0,1]*.7+b*[1,0,1]*.3,18,axis=0,mode='nearest')+[0,.8,0],None,'SON,B5,B6,BGK,B2'
def netc(t):   # low behind the net: the ball comes at the lens
    p=at(t);b=ball(t)[:,:3];u=sm(300,316,t)[:,None];return np.broadcast_to(np.array([-3.0,.95,4.7]),p.shape),(p*[1,0,1]+[0,.95,0])*(1-.45*u)+u*.45*np.array([-1.2,1.1,-.5]),None,'SON,BGK,B5,B6,B11,S27'
R=dict(hook=(hook,214,256,1.),low=(low,106,152,.70),chase=(chase,206,300,1.05),high=(high,262,324,1.),net=(netc,291,327,.42))
def make(nm,mode='V'):
    fn,a,b,r=R[nm];t=np.arange(a,b+.001,25/FPS*r);pos,look,fov,fine=fn(t);pos=np.array(pos);look=np.array(look)
    if fov is None:
        h=dict(high=3.6,net=2.5)[nm];dd=np.linalg.norm(at(t)-pos,axis=1);f=np.degrees(2*np.arctan(h*1.5/dd))
        f=G(np.clip(f,16,58),25,mode='nearest')
    else:f=np.full(len(t),fov)
    names=[x for x in N_ if os.path.exists(f'fit_{x}.npz') and x not in('S22','S6','S24','B9','S4')];m=base(names,fine.split(','),fps=FPS,bst=[boards(q) for q in t]);m['pitch']=PITA;m['fog']=[.52,.56,.60,.0003];m['gain']=1.18
    if nm=='net':m['net']='net_thin.png'
    m.update(w=1080,h=1920) if mode=='V' else m.update(w=1920,h=1080)
    import hudson;hudson.R(m,nm,t);P=ext.get(names,t)
    for i,n_ in enumerate(names):   # a player too close to the lens would only be a blur of polygons
        if nm!='chase' and n_!='SON' and np.linalg.norm((P[i][1]-pos)[:,[0,2]],axis=1).min()<1.75:P[i]=(*P[i][:3],P[i][3]*0);print('hidden',nm,n_)
    write(('v' if mode=='V' else 's')+'R_'+nm,m,np.concatenate([pos,look,f[:,None],f[:,None]*0],1),ball(t),net(t),P,np.stack([t*0,(t>318)*1.],1));print(nm,len(t));return m,t
if __name__=='__main__':
    for x in sys.argv[1].split(','):make(x,sys.argv[2] if len(sys.argv)>2 else 'V')
