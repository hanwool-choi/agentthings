import sys;sys.path[:0]=['.'];import pose,pickle,cv2,numpy as np
m=sys.argv[1];K={356:(165,22,450),359:(165,62,440),362:(150,50,440),365:(140,68,440),368:(150,74,430),371:(190,19,440),374:(240,20,440),378:(270,88,440),382:(275,100,450),386:(240,133,450),389:(215,176,460),391:(205,215,460),398:(232,200,440),399:(235,178,440),402:(250,102,330),405:(270,65,300),408:(285,55,330),412:(295,33,370),416:(285,2,420),420:(270,20,430),423:(275,47,430)}
P=pose.Pose(f'models/{m}.onnx',2);ks=sorted(K);out={}
for f in list(range(356,392))+list(range(398,424)):
    c=[np.interp(f,ks,[K[k][j] for k in ks])*3.84 for j in range(3)];b=np.array([c[0]-.30*c[2],c[1]-.03*c[2],c[0]+.30*c[2],c[1]+c[2]]);im=cv2.copyMakeBorder(cv2.imread(f'f/{f:04d}.jpg'),900,900,900,900,cv2.BORDER_CONSTANT,value=(70,120,85));q=P(im,[b+900])[0].astype(float);q[:,:2]-=900;q[(q[:,1]>1072)|(q[:,0]<6),3 if q.shape[1]>3 else 2]*=.05;out[f]=(q.astype('f4'),b)
pickle.dump({'SON':out},open(f'pose_B_{m}_0.pkl','wb'));print(len(out))
