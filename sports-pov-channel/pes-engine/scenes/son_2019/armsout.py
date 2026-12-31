"""armsout.py scene,... [out prefix] : lift arms that run through the body just far enough to clear the shirt (works on finished scene files)"""
import sys,json;from common import *
from anim import J,mul,rot,inv,axqs
from scipy.ndimage import maximum_filter1d as MX
def lift(R,sc=1.,tol=.012,name=''):
    """R (n,19,4) world rotations. The upper arm turns about the front axis of the chest, away from the body"""
    n=len(R);R=R.copy();J_=np.array(J);ic=inv(R[:,2]);st=[]
    for u,sd in((6,1),(10,-1)):
        S=J_[u]-J_[2];a=rot(mul(ic,R[:,u]),np.tile(J_[u+1]-J_[u],(n,1)));f=rot(mul(ic,R[:,u+1]),np.tile(J_[u+2]-J_[u+1],(n,1)));h=rot(mul(ic,R[:,u+2]),np.tile((J_[u+2]-J_[u+1])*.35,(n,1)))
        th=np.radians(np.arange(0,56,2.5))
        pts=np.stack([a*k for k in(.55,.7,.85,1.)]+[a+f*k for k in(.25,.5,.75,1.)]+[a+f+h],1);rad=np.array([.048,.048,.047,.047,.045,.042,.036,.032,.028])
        pen=[]
        for t in th:
            c,s=np.cos(t),np.sin(t)*sd;x=pts[...,0]*c-pts[...,1]*s+S[0];y=pts[...,0]*s+pts[...,1]*c+S[1];z=pts[...,2]+S[2]
            A=.170+rad;B_=.114+rad;q=1-np.sqrt((x/A)**2+(z/B_)**2);w=np.clip((y+.40)/.06,0,1)*np.clip((.17-y)/.05,0,1);pen.append((np.maximum(q,0)*B_*w).max(1))
        pen=np.array(pen);ok=pen<=tol;k=np.where(ok.any(0),ok.argmax(0),pen.argmin(0));t=G(MX(th[k],11,mode='nearest'),4.,mode='nearest');ax=rot(R[:,2],np.tile([0,0,1.],(n,1)));q=axqs(ax,t*sd)
        for b in(u,u+1,u+2):R[:,b]=mul(q,R[:,b])
        st.append((pen[0].max()*100,np.degrees(t.max()),(pen[0]>.03).mean()*100))
    if name and max(s[1] for s in st)>5:print(name,' '.join('in %.1f cm (%.0f%% of frames), lifted %.0f deg'%(s[0],s[2],s[1]) for s in st))
    return R
if __name__=='__main__':
    for s in sys.argv[1].split(','):
        m=json.load(open(s+'.json'));o=(sys.argv[2] if len(sys.argv)>2 else '')+s;print('==',s)
        if m.get('arms')=='clear' or not m['players']:continue
        D=np.fromfile(s+'.bin','f4').reshape(m['n'],-1)
        for i,p in enumerate(m['players']):
            c=21+i*81+5;v=D[:,21+i*81]>.5
            if v.sum()<3:continue
            D[:,c:c+76]=lift(D[:,c:c+76].reshape(-1,19,4).astype(float),name=p['name']).reshape(-1,76)
        m['arms']='clear';D.tofile(o+'.bin');json.dump(m,open(o+'.json','w'))
