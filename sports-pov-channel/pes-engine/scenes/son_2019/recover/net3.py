import os
import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync')];import numpy as np,pickle
from scipy.optimize import least_squares
A=pickle.load(open('camA.pkl','rb'));C=pickle.load(open('camC.pkl','rb'))
o=dict(A={317:(1474.6,417.4),318:(1505.8,408.6),319:(1537.8,400.8),320:(1567.3,395.3),321:(1598,390.3),322:(1614.4,386.8),323:(1612.5,384),324:(1607,376),327:(1565.7,361.8),328:(1548.6,359.7),329:(1531,359.5),330:(1515,357.6),331:(1503.5,360),334:(1458,370),339:(1385.8,411.4),345:(1316.4,502.6)},
 C={207:(1388.8,545.4),208:(1436.9,538.8),209:(1485,534),210:(1534,532),211:(1586.6,530.3),212:(1617.7,529),213:(1623.4,524.3),214:(1619,516),215:(1608,507),216:(1591.2,501),217:(1572,492),218:(1545.8,487.2),219:(1526.2,479.9),220:(1503.8,477.7),221:(1482,474),224:(1413.8,474),226:(1370.5,480.5),227:(1341.5,484.7)})
g=np.arange(634,699);n=len(g)   # half frames of A from 317
def res(p):
    X=p.reshape(n,3);r=[]
    for s,c,off in(('A',A,0),('C',C,110)):
        k=np.array(sorted(o[s]));uv=np.array([o[s][q] for q in k]);r.append(((c.proj(k,X[(k+off)*2-634])-uv)/2.).ravel())
    a=(X[2:]-2*X[1:-1]+X[:-2])/.02**2+np.array([0,9.8,0]);w=np.where(np.abs(g[1:-1]-644)<5,400.,12.)[:,None];r.append((a/w).ravel());return np.concatenate(r)
x0=np.tile([-2,.6,1.],(n,1));q=least_squares(res,x0.ravel(),x_scale=1.,max_nfev=60);X=q.x.reshape(n,3);np.save('ballnet.npy',np.c_[g/2,X])
for i in range(0,n,2):print(g[i]/2,X[i].round(2),end='  ')
r=res(q.x)[:2*(16+18)]*2;print('\npx rms',np.sqrt((r**2).mean()).round(2),'max',abs(r).max().round(1))
print('rear ground frame',A.ground([323],np.array([[1662.5,453.7]]),.05)[0].round(2),C.ground([213],np.array([[1613,618.8]]),.05)[0].round(2))
f=lambda p:np.r_[A.proj([323],p[None])[0]-(1686.5,283.3),C.proj([213],p[None])[0]-(1639,418.8)]
s=least_squares(f,[-3.6,2.4,1.5]);print('rear top',s.x.round(2),s.fun.round(1))
