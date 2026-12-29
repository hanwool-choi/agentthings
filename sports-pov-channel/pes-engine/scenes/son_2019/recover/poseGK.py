"""keeper on the ground: detector run on the picture turned so that his head is up"""
import os

import sys;sys.path[:0]=[os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'),'.'];import ident,pose,pickle,cv2,numpy as np
m=sys.argv[1];R=ident.load()['BGK'];P=pose.Pose(f'models/{m}.onnx',2);out={}
def ang(t):return float(np.interp(t,[300,303,306,308,311,333,338,344,350,356],[-10,5,25,45,85,85,60,40,25,10]))   # head direction, clockwise from up
for sh,off in(('A',0),('C',110)):
    c=pickle.load(open(f'cam{sh}.pkl','rb'));B=R['box'][sh];ks=sorted(B);o={}
    for t in range(300,356,1):
        k=t-off
        if not 0<=k<len(c.pan):continue
        kk=min(ks,key=lambda q:abs(q-k));b=np.array(B[kk],float);w,h=b[2]-b[0],b[3]-b[1];x,y=(b[0]+b[2])/2,(b[1]+b[3])/2;a=np.radians(ang(t));im=cv2.imread(f'f/{c.f0+k:04d}.jpg');S=3.;N=560
        # turn the picture by -a about the box centre
        M2=S*np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]);M=np.c_[M2,np.array([N/2,N/2])-M2@[x,y]];cr=cv2.warpAffine(im,M,(N,N),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        L=max(np.abs(np.cos(a))*h+np.abs(np.sin(a))*w,60)*S;Wd=max(np.abs(np.cos(a))*w+np.abs(np.sin(a))*h,30)*S;q=P(cr,[np.array([N/2-Wd/2,N/2-L/2,N/2+Wd/2,N/2+L/2])])[0].astype(float)
        q[:,:2]=(q[:,:2]-M[:,2])@np.linalg.inv(M2).T;o[k]=(q.astype('f4'),b)
    out[sh]=o
pickle.dump(out,open(f'poseGK_{m}.pkl','wb'));print({k:len(v) for k,v in out.items()})
