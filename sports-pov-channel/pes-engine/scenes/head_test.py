"""Contact sheet of heads for judging likeness: head_test.py out key[,key..] [kit]"""
import sys,os,json,math,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../build']
from anim import write
OUT=sys.argv[1];keys=sys.argv[2].split(',');kit=sys.argv[3] if len(sys.argv)>3 else 'mu_13';W=int(os.environ.get('W',640));yaws=[float(x) for x in os.environ.get('YAW','0,-35,-90,150').split(',')];dist=float(os.environ.get('DIST',2.2));fov=float(os.environ.get('FOV',9.5));cy=float(os.environ.get('CY',1.66));pitch=float(os.environ.get('PITCH',6))
n=len(keys)*len(yaws)*2;cam=np.zeros((n,8));P=[(np.tile([0,0,0,1.],(n,19,1)),np.zeros((n,3)),np.zeros(n),np.zeros(n)) for _ in keys];i=0
for k,_ in enumerate(keys):
    for e in(0,1):
        for y in yaws:
            a=math.radians(y);p=math.radians(pitch);t=np.array([0,cy,-40.]);cam[i]=[*(t+dist*np.array([math.sin(a)*math.cos(p),math.sin(p),math.cos(a)*math.cos(p)])),*t,fov,0];P[k][1][i]=[0,.965,-40];P[k][2][i]=e;P[k][3][i]=1;i+=1
q=[]
for k in keys:
    h=json.load(open(H+f'/../assets/head_{k}.json'));q.append(dict(name=k,kit=kit,boot=os.environ.get('BOOT','white'),head=k,hair=list(h['hair'])[0] if h['hair'] else 'none',sleeve='long',height=1.8))
meta=dict(w=W,h=W,fps=25,aa=1,players=q,stadium=dict(crowd={}),hud=[],teams=[])
write(OUT,meta,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],P,np.zeros((n,2)));print(n)
