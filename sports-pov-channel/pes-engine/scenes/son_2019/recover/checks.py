"""measured comparison of the rebuilt scene with the broadcast picture; pixel numbers at 720 px picture width"""
import sys;from sceneAll import *
import cam as K,obs,cv2,json
S=1920/720.;out={}
which=sys.argv[1] if len(sys.argv)>1 else 'all'
grey=K.grey
if which in('cam','all'):
    D=K.dense(K.pitch(105.,68.))
    for s,f0,N in(('A',0,355),('C',471,227),('D',699,249)):
        c=pickle.load(open(f'cam{s}.pkl','rb'));ks=np.arange(2,N,9);sub=K.Cam(c.C,c.pan[ks],c.tilt[ks],c.lf[ks],c.roll,c.k1,1920,1080);G_=[grey(cv2.imread(f'f/{f0+k:04d}.jpg')) for k in ks];sn=K.snap(sub,G_,D,16,24,mc=14.);q=np.array([abs((sub.proj([a[0]],D[a[1]][a[2]][None])[0]-np.array(a[3:5]))@np.array(a[5:7])) for a in sn])/S
        per=[np.median(q[[a[0]==i for a in sn]]) for i in range(len(ks)) if sum(a[0]==i for a in sn)>5];out['cam_'+s]=dict(points=len(q),median=round(float(np.median(q)),2),p95=round(float(np.percentile(q,95)),2),frames_ok=round(float(np.mean(np.array(per)<=2)),3))
        print(s,out['cam_'+s],flush=True)
if which in('joint','all'):
    from anim import Player
    CK=[(5,'L elbow'),(6,'R elbow'),(7,'L wrist'),(8,'R wrist'),(9,'hip'),(10,'hip'),(11,'knee'),(12,'knee'),(13,'ankle'),(14,'ankle'),(3,'shoulder'),(4,'shoulder')];BN={3:6,4:10,5:7,6:11,7:8,8:12,9:13,10:16,11:14,12:17,13:15,14:18}
    tot={};slide=[]
    from run1 import HT
    for n in[x for x in N_ if os.path.exists(f'fit_{x}.npz')]:
        z=np.load(f'fit_{n}.npz');g0=int(z['g0']);p=retarget(z['X'],float(z['h']));P=p.fk();
        for (s,k,g,q,src) in obs.obs(n):
            if src or not 0<=g-g0<len(P):continue
            c=obs.cams[s]
            if k>=len(c.pan):continue
            j=[a for a in BN if q[a,3]>.45]
            if len(j)<6:continue
            u=c.proj(np.full(len(j),k),P[g-g0][[BN[a] for a in j]]);R0=P[g-g0];hh=np.linalg.norm(c.proj([k,k],np.array([R0[0]*[1,0,1],R0[0]*[1,0,1]+[0,float(z['h']),0]])).ptp(0)) if hasattr(np.ndarray,'ptp') else np.linalg.norm(np.ptp(c.proj([k,k],np.array([R0[0]*[1,0,1],R0[0]*[1,0,1]+[0,float(z['h']),0]])),0));e=np.linalg.norm(u-q[j,:2],axis=1)/hh
            tot.setdefault(n,[]).append((s,e))
        an=P[:,[15,18]];v=np.linalg.norm(np.gradient(an,axis=0)*50,axis=2)
        for f in(0,1):
            on=(an[:,f,1]<.115*float(z['h'])/1.8)&(v[:,f]<1.1);i=0
            while i<len(on):
                if on[i]:
                    j=i
                    while j+1<len(on) and on[j+1]:j+=1
                    if j-i>=3:slide.append(np.linalg.norm((an[j,f]-an[i,f])[[0,2]]))
                    i=j
                i+=1
    al=np.concatenate([e for v in tot.values() for _,e in v]);out['joint']=dict(n=len(al),within10=round(float((al<=.10).mean()),3),median_pct=round(float(np.median(al)*100),1),views={s:round(float((np.concatenate([e for v in tot.values() for q,e in v if q==s])<=.10).mean()),3) for s in'ACD'});out['players']={n:round(float((np.concatenate([e for _,e in v])<=.10).mean()),2) for n,v in tot.items()};sl=np.array(slide)*100;out['slide_cm']=dict(steps=len(sl),median=round(float(np.median(sl)),1),p95=round(float(np.percentile(sl,95)),1))
    print(out['joint'],out['players'],out['slide_cm'],flush=True)
if which in('ball','all'):
    for s,off in(('A',0),('C',110)):
        c=pickle.load(open(f'cam{s}.pkl','rb'));b=np.array(pickle.load(open(f'ball{s}.pkl','rb')),float);b=b[b[:,0]<len(c.pan)];i=b[:,0].astype(int);m=(b[:,0]+off<=302);u=c.proj(i,ball(b[:,0]+off)[:,:3]);e=np.linalg.norm(u-b[:,1:3],axis=1)/S;out['ball_'+s]=dict(n=len(e),median=round(float(np.median(e)),2),p90=round(float(np.percentile(e,90)),2));print(s,out['ball_'+s],flush=True)
if which in('cut','all'):
    d=[];p=None
    for i in range(0,949):
        a=cv2.resize(cv2.imread(f'f/{i:04d}.jpg'),(96,54)).astype(float)
        if p is not None:d.append((np.abs(a-p).mean(),i))
        p=a
    v=np.array([x[0] for x in d]);r=[(v[j]/np.median(np.r_[v[max(0,j-4):j],v[j+1:j+5]]),j+1) for j in range(4,len(v)-4)];r.sort(reverse=True);out['cuts']=sorted(i for _,i in r[:4]);print('cuts',out['cuts'],'ours',[356,424,471,699])
json.dump(out,open(f'chk_{which}.json','w'))
