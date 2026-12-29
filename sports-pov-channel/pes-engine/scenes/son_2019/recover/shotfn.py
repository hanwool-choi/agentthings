import numpy as np
g=np.array([0,-9.81,0])
def pos(x,t):
    P0,V,t0,kd=x[:3],x[3:6],x[6],.010;s=np.clip((np.asarray(t,float)-t0)/25,0,None)[:,None];v=np.linalg.norm(V);e=(1-np.exp(-kd*v*s))/(kd*v);return P0+V*e+.5*(g+x[7:10])*s*s
