"""crowd cut-away with the Korean flag, original frames 424-470; everybody is invented"""
from sceneAll import *
sys.path.append(H+'/recover');import fit
FPS=int(os.environ.get('FPS',50));MODE=sys.argv[1] if len(sys.argv)>1 else 'V';k=np.arange(0,46.01,25/FPS);n=len(k);T=np.arange(int(46*2)+1)/50.
base_=fit.init_pose(np.zeros((1,2)),np.zeros(1),1.78)[0]
def fan(kind,ph,pos,yaw,jump=0.):
    X=np.repeat(base_[None],len(T),0);s=np.sin(2*np.pi*(T*2.1+ph));s1=np.sin(2*np.pi*(T*1.05+ph));c=np.abs(np.sin(np.pi*(T*2.1+ph)))
    def arm(side,el,wr):   # side +1 left
        i=(5,7) if side>0 else (6,8);X[:,i[0]]=np.stack([side*np.broadcast_to(el[0],T.shape),np.broadcast_to(el[1],T.shape),np.broadcast_to(el[2],T.shape)],1);X[:,i[1]]=np.stack([side*np.broadcast_to(wr[0],T.shape),np.broadcast_to(wr[1],T.shape),np.broadcast_to(wr[2],T.shape)],1)
    up=lambda sd,a,q:arm(sd,(.33+.03*q,1.60+.05*q,.12),(.34+.05*q,1.84+.09*q,.16+.03*a))
    if kind=='flag':
        for sd in(1,-1):arm(sd,(.42,1.36+.03*s1,.20),(.70,1.52+.05*s1*sd+.02*s,.34))
    elif kind=='both':up(1,s,s);up(-1,s,s)
    elif kind=='one':up(-1,s,s);arm(1,(.24,1.18,.10),(.16,1.22,.32))
    elif kind=='left':up(1,s,s);arm(-1,(.24,1.18,.10),(.16,1.22,.32))
    elif kind=='clap':
        for sd in(1,-1):arm(sd,(.28,1.22,.18),(.03+.12*c,1.40,.36))
    elif kind=='film':arm(-1,(.26,1.36,.20),(.10,1.62,.30));arm(1,(.26,1.32,.20),(.02,1.58,.30))
    X[:,:9,2]+=(.03*s1)[:,None];X[:,:9,0]+=(.035*np.sin(2*np.pi*(T*.6+ph)))[:,None]
    X[...,1]+=(jump*np.maximum(0,np.sin(2*np.pi*(T*2.1+ph))))[:,None];cy,sy=np.cos(yaw),np.sin(yaw);x,z=X[...,0].copy(),X[...,2].copy();X[...,0]=x*cy+z*sy;X[...,2]=-x*sy+z*cy;return X+np.array(pos)
Cx,Cz,Y0=16.,-7.,2.9;F=[]   # sx, dz, dy, kind, head, kit, cap, capk, jump, yaw
L=[(.06,0,0,'flag','fan1','fan_black',[26,26,28],'cap',.02,.0),(-.62,.95,.28,'both','fan2','fan_navy',[34,42,70],'cap',.05,-.12),(.62,.90,.26,'one','b12','fan_black',None,'',.05,.1),(1.12,.80,.22,'left','b13','fan_purple',None,'',.06,.15),(-1.02,.05,-.42,'clap','fan3','fan_grey',[120,122,126],'beanie',.0,-.15),(-1.28,1.15,.30,'film','b23','fan_knit',None,'',.0,-.2),
 (.18,1.75,.55,'both','b23','fan_olive',None,'',.05,0),(-.30,1.85,.60,'clap','b5','fan_blue',None,'',.03,0),(1.02,1.85,.58,'both','s27','fan_grey',None,'',.06,.1),(-.98,2.0,.62,'one','b2','fan_wine',None,'',.05,-.1),(1.45,.1,-.15,'clap','b6','fan_navy',[30,36,60],'beanie',.0,.25),(-1.62,1.9,.55,'both','s10','fan_black',None,'',.06,-.2),(1.62,1.7,.5,'one','s27','fan_blue',None,'',.06,.2),(.60,2.7,.95,'both','fan2','fan_navy',[60,20,30],'beanie',.05,0),(-.62,2.8,.95,'both','b6','fan_purple',None,'',.05,0),(-1.02,.9,-.25,'one','b2','fan_olive',None,'',.04,-.1),(1.30,.6,-.35,'clap','s20','fan_grey',None,'',.03,.2),(-1.5,.4,-.3,'both','b12','fan_navy',None,'',.04,-.2),(0.0,2.9,1.0,'clap','b13','fan_knit',None,'',.03,0)]
import json
meta_p=[];P=[]
for i,(sx,dz,dy,kd,h,kt,cap,ck,j,yw) in enumerate(L):
    X=fan(kd,i*.37%1,(Cx-sx,Y0+dy,Cz+dz),np.pi+yw,j);X[...,1]-=0;p=retarget(X-np.array([0,Y0+dy,0]),1.78,nmax=24.);p.root[:,1]+=Y0+dy
    ix=np.clip(np.round(k*2).astype(int),0,p.n-1);hd=json.load(open(E+f'/assets/head_{h}.json'));meta_p.append(dict(name=f'fan{i}',hd=int(i<6),kit=kt,boot='dk',head=h,hair=('own' if 'own' in hd['hair'] else list(hd['hair'])[0]),trousers=1,sleeve='long',height=1.78,hand='fist' if kd in('both','one','left','flag') else 'open',**(dict(cap=cap,capk=ck) if cap else {})));P.append((p.R[ix],p.root[ix],np.ones(n),np.ones(n)))
STAD2=dict(STAD,ribbon='ribbon.png');t=np.full(n,355.);tt=k/25
m=base([],fps=FPS,bst=[boards(q) for q in t]);m['players']=meta_p;m['stadium']=STAD2;m['flag']=dict(holder=0,tex='flag_kr.png',w=1.47,h=.98);m['shA']=0
sway=.05*np.sin(tt*2.3);cp=np.stack([Cx+.10+.10*tt+sway,Y0+1.12+.02*np.sin(tt*5),Cz-3.9+0*tt],1)
if MODE=='V':m.update(w=1080,h=1920);lk=np.stack([Cx-.02+sway*.5,Y0+1.80-.07*tt,Cz+0*tt],1);fov=np.interp(tt,[0,1.84],[41,38.5])
else:m.update(w=1920,h=1080);lk=np.stack([Cx-.02+sway*.5,Y0+1.30-.08*tt,Cz+0*tt],1);fov=0*tt+16.5
import hudson;hudson.E(m,k)
cm=np.concatenate([cp,lk,fov[:,None],0.01*np.sin(tt*3)[:,None]],1);write(('v' if MODE=='V' else 's')+'E',m,cm,np.tile([0,-9,0,0,0,0,1.],(n,1)),np.tile([0,0,0,1.],(n,1)),P,np.stack([k,k*0+1],1))
