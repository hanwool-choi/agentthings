import os
import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import pickle,numpy as np,cv2
from scipy.optimize import least_squares
cA=pickle.load(open('camA.pkl','rb'));cC=pickle.load(open('camC.pkl','rb'));M={'A':{304:(127,162),306:(220,149),308:(318,139),310:(399,135),312:(484,135),314:(566,140)},'C':{194:(120,141),196:(210,138),198:(303,140),200:(395,145),202:(488,157),204:(583,173)}}
ob=[]
for sh,c in(('A',cA),('C',cC)):
    for k,(u,v) in M[sh].items():
        p=c.proj([k],np.array([[2.,.5,-7]]))[0];x0=int(np.clip(p[0]-420,0,1080));y0=int(np.clip(p[1]-190,0,700));x,y=x0+u*4/3,y0+v*4/3;im=cv2.imread(f'f/{c.f0+k:04d}.jpg');h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);X,Y=int(x),int(y);w=h[Y-14:Y+15,X-26:X+27];m=((w[...,0]>22)&(w[...,0]<34)&(w[...,1]>105)&(w[...,2]>125)).astype('u1');n,l,s,q=cv2.connectedComponentsWithStats(m)
        fx,fy,sg,ar=x,y,3.,0
        if n>1 and k not in(308,198):
            i=1+np.argmax(s[1:,4]-3*np.hypot(q[1:,0]-26,q[1:,1]-14))
            if s[i][4]>=25 and np.hypot(X-26+q[i][0]-x,Y-14+q[i][1]-y)<8:fx,fy,sg,ar=X-26+q[i][0],Y-14+q[i][1],1.,s[i][4]
        ob.append((sh,k,fx,fy,sg));print(sh,k,round(fx,1),round(fy,1),ar)
g=np.array([0,-9.81,0])
def path(x,t):   # t in A frames
    P0,V,t0,kd=x[:3],x[3:6],x[6],.010;s=np.clip((np.asarray(t)-t0)/25,0,None)[:,None];v=np.linalg.norm(V);e=(1-np.exp(-kd*v*s))/(kd*v);return P0+V*e+.5*(g+x[7:10])*s*s
def res(x):
    r=[]
    for sh,k,u,v,sg in ob:
        t=k if sh=='A' else k+109.5+x[10];c=cA if sh=='A' else cC;p=c.proj([k],path(x,[t]))[0];r+=[(p[0]-u)/sg,(p[1]-v)/sg]
    lo=np.clip(.11-path(x,np.linspace(x[6],316,12))[:,1],0,None)/.01
    return np.r_[r,lo,(x[1]-.13)/.05,(x[2]+11.3)/1.0,x[7]/6,x[8]/4,x[9]/4,x[10]/.3]
s=least_squares(res,[4,.13,-11.5,-4,3,20,302.8,0,0,0,0],loss='soft_l1');x=s.x;print('P0',x[:3].round(2),'V',x[3:6].round(2),'speed',np.linalg.norm(x[3:6]).round(1),'t0',x[6].round(2));print('acc',x[7:10].round(1),'dt',x[10].round(2));print('px res',np.round(res(x)[:24],1))
for t in(303,304,306,308,310,312,314,316):print(t,path(x,[t])[0].round(2))
tt=np.linspace(x[6],340,4000);q=path(x,tt);i=np.argmax(q[:,2]>0);print('crosses line at',tt[i].round(2),q[i].round(2));pickle.dump(x,open('shot.pkl','wb'))
