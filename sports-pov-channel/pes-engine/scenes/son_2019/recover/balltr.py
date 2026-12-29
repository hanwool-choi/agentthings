import os
import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import cv2,numpy as np,pickle,cam as K
def run(sh,near=None):
    c=pickle.load(open(f'cam{sh}.pkl','rb'));B=pickle.load(open(f'bc{sh}.pkl','rb'));T=[]
    for k in range(len(c.pan)):
        l=[]
        for x,y,a,w,h in B[c.f0+k]:
            g=c.ground([k],np.array([[x,y]]),.11)[0] if hasattr(c,'ground') else None
            if g is None or not(-34<g[0]<34 and -106<g[-1]<4):continue
            G=np.array([g[0],.11,g[-1]]);p=c.proj([k]*2,np.array([G,G+[0,.22,0]]));d=np.hypot(*(p[1]-p[0]));q=np.sqrt(a*4/np.pi)/d
            if not .45<q<2.2:continue
            if near is not None and k in near and np.hypot(G[0]-near[k][0],G[2]-near[k][1])>1.6:continue
            l.append((x,y,G[0],G[2],q,abs(np.log(q))))
        T.append(l)
    # Viterbi, candidates may be skipped for up to 14 frames
    best=[];n=len(T)
    for k in range(n):
        r=[]
        for j,b in enumerate(T[k]):
            s=(b[5]*1.5-3.,None)
            for g in range(1,15):
                if k-g<0:break
                for i,a in enumerate(T[k-g]):
                    v=np.hypot(b[2]-a[2],b[3]-a[3])/g*25
                    if v>38:continue
                    e=best[k-g][i][0]+.55*(g-1)+(v/22)**2*.5+b[5]*1.5-3.
                    if e<s[0]:s=(e,(k-g,i))
            r.append(s)
        best.append(r)
    e=min(((s[0],k,j) for k,r in enumerate(best) for j,s in enumerate(r)));k,j=e[1:];P=[]
    while True:
        P.append((k,)+T[k][j]);q=best[k][j][1]
        if q is None:break
        k,j=q
    P=np.array(P[::-1]);pickle.dump(P,open(f'ball{sh}.pkl','wb'));return P
if __name__=='__main__':
    C=run('C');cc={int(r[0]):r[3:5] for r in C};near={}
    for t in range(110,338):
        i=int(np.floor(t-109.5));a=[cc[j] for j in(i,i+1) if j in cc]
        if a:near[t]=np.mean(a,0)
    for sh in sys.argv[1:]:
        P=run(sh,near if sh=='A' else None);print(sh,len(P),'frames',P[0,0],P[-1,0]);print(np.round(P[::6][:,[0,1,2,3,4,5]],2).tolist())
