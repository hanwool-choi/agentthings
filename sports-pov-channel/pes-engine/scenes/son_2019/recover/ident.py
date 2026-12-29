"""who is who: (track id, first, last) per view; time axis = frames of shot A. C frame k = A frame k+OFF"""
import pickle,numpy as np
from scipy.ndimage import gaussian_filter1d as G
OFF=110.0
# team, shirt number (read from the picture where visible), segments
P={
'SON':('S',7,dict(A=[(4,0,158),(32,159,217),(38,218,320),(40,322,355)],C=[(11,0,10),(22,17,47),(26,49,104),(38,111,227)])),
'S20':('S',20,dict(A=[(2,0,279),(44,338,355)],C=[(2,0,38),(29,39,202)])),
'S27':('S',27,dict(A=[(3,0,355)],C=[(0,0,227)])),
'S17':('S',17,dict(A=[(8,0,126),(31,127,200)],C=[])),
'S10':('S',10,dict(A=[(11,0,172)],C=[(8,0,110)])),
'S15':('S',15,dict(A=[(5,0,139)],C=[(12,0,54)])),
'S4':('S',4,dict(A=[(7,0,121)],C=[])),
'S5':('S',5,dict(A=[(18,0,134)],C=[(9,0,98)])),
'S6':('S',6,dict(A=[(10,0,77)],C=[])),
'S24':('S',24,dict(A=[(15,0,87)],C=[])),
'S22':('K',22,dict(A=[(16,0,40)],C=[])),
'B2':('B',2,dict(A=[(24,44,172),(36,173,240),(40,241,320),(38,322,355)],C=[(7,0,57),(32,58,144),(41,145,150),(43,158,227)])),
'B11':('B',11,dict(A=[(29,109,199),(6,201,230)],C=[(5,0,71),(34,78,82),(1,84,133)])),
'B5':('B',5,dict(A=[(17,0,166),(4,169,175),(35,176,231),(30,229,355)],C=[(1,0,71),(5,73,77),(23,79,117),(3,121,204)])),
'B12':('B',12,dict(A=[(13,0,158),(33,163,256)],C=[(35,73,157)])),
'B13':('B',13,dict(A=[(6,0,168),(34,169,266)],C=[(10,0,14),(31,51,98),(37,99,114),(39,117,136)])),
'B23':('B',23,dict(A=[(30,112,217),(32,219,277)],C=[(3,0,105),(26,109,171)])),
'B6':('B',6,dict(A=[(0,0,355)],C=[(4,0,210),(45,211,226)])),
'B4':('B',4,dict(A=[(1,0,355)],C=[(15,0,177)])),
'B19':('B',19,dict(A=[(9,0,20),(26,58,135)],C=[(6,0,14),(25,36,62)])),
'B9':('B',9,dict(A=[(20,0,57)],C=[])),
'BGK':('G',1,dict(A=[(41,269,355)],C=[(42,155,227)])),
'REF':('R',0,dict(A=[(12,0,282),(43,307,355)],C=[(13,0,138)])),
'LIN':('L',0,dict(A=[(14,0,14),(22,18,96),(28,97,146)],C=[(16,0,36),(28,37,66),(33,68,101)])),
}
def load():
    T={s:{t['id']:t for t in pickle.load(open(f'trk{s}.pkl','rb'))} for s in'AC'};O={s:pickle.load(open(f'obs{s}.pkl','rb')) for s in'AC'};R={}
    for n,(tm,no,sg) in P.items():
        B={'A':{},'C':{}};X=[]
        for s in'AC':
            for tid,a,b in sg.get(s,[]):
                t=T[s][tid]
                for k,j in zip(t['f'],t['o']):
                    if a<=k<=b:o=O[s][k][j];B[s][k]=o[2:6];X.append((k+(OFF if s=='C' else 0),o[0],o[1],0 if s=='A' else 1,k))
        X=np.array(sorted(X));R[n]=dict(team=tm,no=no,box=B,X=X)
    return R
def track(X,ts,sg=4.,it=4):
    """robust smooth ground track at times ts"""
    w=np.ones(len(X));t=X[:,0]
    for _ in range(it):
        K=np.exp(-((ts[:,None]-t[None])/sg)**2/2)*w;s=K.sum(1);m0=K@t/s
        # local linear fit
        dx=t[None]-ts[:,None];S0,S1,S2=K.sum(1),(K*dx).sum(1),(K*dx*dx).sum(1);D=S0*S2-S1*S1+1e-3*S0;Y=np.stack([(S2*(K@X[:,1+i])-S1*((K*dx)@X[:,1+i]))/D for i in(0,1)],1)
        e=np.hypot(np.interp(t,ts,Y[:,0])-X[:,1],np.interp(t,ts,Y[:,1])-X[:,2]);w=1/(1+(e/.25)**2)
    return Y,e
if __name__=='__main__':
    R=load();ts=np.arange(0,356.)
    for n,r in R.items():
        X=r['X'];m=(ts>=X[0,0]-1)&(ts<=X[-1,0]+1);Y,e=track(X,ts[m]);v=np.hypot(*np.gradient(Y,axis=0).T)*25;g=np.diff(X[:,0]);a=X[:,3]==0
        # A/C agreement
        ag=np.nan
        if (~a).sum()>20 and a.sum()>20:
            ya,_=track(X[a],ts[m]);yc,_=track(X[~a],ts[m]);ov=(ts[m]>max(X[a][0,0],X[~a][0,0]))&(ts[m]<min(X[a][-1,0],X[~a][-1,0]));ag=np.median(np.hypot(*(ya-yc)[ov].T)) if ov.any() else np.nan
        print(f"{n:4s} {X[0,0]:6.1f}-{X[-1,0]:6.1f} n={len(X):4d} resid med {np.median(e):.2f} p95 {np.percentile(e,95):.2f} vmax {np.percentile(v,98):.1f} m/s  A-C {ag:.2f}  gaps>12: {[(X[i,0],X[i+1,0]) for i in np.where(g>12)[0]]}")
