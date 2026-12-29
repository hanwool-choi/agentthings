"""link.py A|C : observations -> tracks in metres"""
import sys,pickle,numpy as np
from scipy.optimize import linear_sum_assignment as LSA
sh=sys.argv[1];O=pickle.load(open(f'obs{sh}.pkl','rb'));n=len(O)
def team(o):   # rough shirt class from the median colour (BGR)
    b,g,r=o[8:11]
    if min(b,g,r)>125:return 0          # white
    if r>g+18 and r>b+8:return 1        # claret
    if g>r+25 and b>r+25:return 3       # turquoise keeper
    return 2                            # dark
T=[];act=[]
for k in range(n):
    o=O[k];cl=[team(q) for q in o]
    if act and len(o):
        C=np.zeros((len(act),len(o)))
        for i,t in enumerate(act):
            dt=k-t['f'][-1];v=t['v'];p=t['x'][-1]+v*dt;d=np.hypot(o[:,0]-p[0],(o[:,1]-p[1]));px=np.hypot((o[:,2]+o[:,4])/2-t['b'][-1][0]-t['bv'][0]*dt,(o[:,5]-t['b'][-1][1]-t['bv'][1]*dt))/np.maximum(20,o[:,5]-o[:,3])
            C[i]=d+px*1.2+[1.2*(c!=max(set(t['c']),key=t['c'].count)) for c in cl]+(d>1.5+.25*dt)*50
        a,b=LSA(C);used=set()
        for i,j in zip(a,b):
            if C[i,j]<4.:
                t=act[i];dt=k-t['f'][-1];x=o[j,:2];nv=(x-t['x'][-1])/dt;t['v']=t['v']*.85+nv*.15 if len(t['f'])>3 else t['v']*.6+nv*.4;c=np.array([(o[j,2]+o[j,4])/2,o[j,5]]);t['bv']=t['bv']*.6+(c-t['b'][-1])/dt*.4;t['b'].append(c);t['x'].append(x);t['f'].append(k);t['o'].append(j);t['c'].append(cl[j]);used.add(j)
    else:used=set()
    for j in range(len(o)):
        if j not in used and o[j,6]>.4:
            t=dict(f=[k],x=[o[j,:2]],v=np.zeros(2),b=[np.array([(o[j,2]+o[j,4])/2,o[j,5]])],bv=np.zeros(2),o=[j],c=[cl[j]]);T.append(t);act.append(t)
    act=[t for t in act if k-t['f'][-1]<12]
T=[t for t in T if len(t['f'])>=8]
for i,t in enumerate(T):t['id']=i;t['team']=max(set(t['c']),key=t['c'].count)
pickle.dump(T,open(f'trk{sh}.pkl','wb'))
for t in T:print(t['id'],'WCDK'[t['team']],t['f'][0],t['f'][-1],len(t['f']),np.round(t['x'][0],1),np.round(t['x'][-1],1))
