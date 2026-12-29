import os
import sys;sys.path.insert(0,os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../sync'));import cam as K,cv2,numpy as np,pickle,time
sh=sys.argv[1]
if sh=='A':from marksA import A as M;a,b,C0=0,356,(-67,19.4,-52.5)
else:from marksC import C as M,C0;a,b=471,699
cv2.setNumThreads(2);t=time.time();I=[cv2.imread(f'f/{i:04d}.jpg') for i in range(a,b)];print('read',time.time()-t,flush=True)
c=K.solve(1920,1080,{i-a:v for i,v in M.items()},I,C0=C0,use_k1=True,mask=lambda i:[(1430,95,1725,200)]+([(160,850,1275,1000)] if sh=='A' and i<=142 else []));c.f0=a
print('time',time.time()-t,'centre',c.C.round(2),'k1',c.k1,'roll',c.roll,{k:v for k,v in c.report.items() if k!='perframe'});print('worst frames',sorted([(round(v,2),i+a) for i,v in enumerate(c.report['perframe']) if v is not None])[-8:],'no lines',[i+a for i,v in enumerate(c.report['perframe']) if v is None])
pickle.dump(c,open(f'cam{sh}.pkl','wb'))
