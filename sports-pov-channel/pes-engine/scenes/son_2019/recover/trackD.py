import numpy as np,pickle,cv2,sys
from scipy.optimize import linear_sum_assignment as LSA
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];D=np.load('det_all.npy',allow_pickle=True).item();T=[]
def iou(p,q):x0,y0,x1,y1=max(p[0],q[0]),max(p[1],q[1]),min(p[2],q[2]),min(p[3],q[3]);i=max(0,x1-x0)*max(0,y1-y0);return i/((p[2]-p[0])*(p[3]-p[1])+(q[2]-q[0])*(q[3]-q[1])-i+1e-9)
prev=None;act=[]
for f in range(a,b):
    B=[q for q in D[f] if q[4]>.3 and (q[3]-q[1])>150]
    # global motion between frames (camera): median flow of grass
    im=cv2.resize(cv2.imread(f'f/{f:04d}.jpg',0),(960,540));mv=np.zeros(2)
    if act and B:
        C=np.full((len(act),len(B)),2.)
        for i,t in enumerate(act):
            p=t['b'][-1]+np.r_[t['v'],t['v']]*(f-t['f'][-1])
            for j,q in enumerate(B):C[i,j]=1-iou(p,q)+.3*abs(np.log((q[3]-q[1])/(p[3]-p[1])))
        ii,jj=LSA(C)
    else:ii,jj=[],[]
    us=set()
    for i,j in zip(ii,jj):
        if C[i,j]<.85:
            t=act[i];q=np.array(B[j][:4]);c=lambda z:np.array([(z[0]+z[2])/2,(z[1]+z[3])/2]);t['v']=t['v']*.4+.6*(c(q)-c(t['b'][-1]))/(f-t['f'][-1]);t['b'].append(q);t['f'].append(f);us.add(j)
    for j,q in enumerate(B):
        if j not in us:t=dict(f=[f],b=[np.array(q[:4])],v=np.zeros(2));T.append(t);act.append(t)
    act=[t for t in act if f-t['f'][-1]<8]
T=[t for t in T if len(t['f'])>6];pickle.dump(T,open(out,'wb'))
for i,t in enumerate(T):print(i,t['f'][0],t['f'][-1],len(t['f']),t['b'][0].round(),t['b'][-1].round())
