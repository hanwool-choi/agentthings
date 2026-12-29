"""prepare.py WORK : unpack the measured motion, cameras and ball into a work folder; run the scene scripts from there"""
import sys,os,pickle,numpy as np;H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H+'/../../sync'];from cam import Cam
W=sys.argv[1];os.makedirs(W,exist_ok=True);z=np.load(H+'/data/motion.npz')
for n in sorted({k.rsplit('_',1)[0] for k in z}):np.savez(f'{W}/fit_{n}.npz',X=z[n+'_X'].astype(float),g0=z[n+'_g0'],h=z[n+'_h'])
c=np.load(H+'/data/cameras.npz')
for s in 'ABCD':pickle.dump(Cam(c[s+'_C'],c[s+'_pan'],c[s+'_tilt'],c[s+'_lf'],float(c[s+'_roll']),float(c[s+'_k1']),1920,1080),open(f'{W}/cam{s}.pkl','wb'))
b=np.load(H+'/data/ball.npz');pickle.dump(b['ball'],open(W+'/ballfull.pkl','wb'));np.save(W+'/net4.npy',b['net']);print('ready',W)
