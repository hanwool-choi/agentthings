"""outline overlap of the players between the broadcast picture and the rebuilt one"""
import sys;from sceneAll import *
import cv2,json,subprocess as sp
from run1 import HT
s=sys.argv[1];F={'A':[60,100,140,180,220,250,280,300],'C':[20,60,100,140,170,190],'D':[30,60,100,130,160,186,205]}[s];f0=dict(A=0,C=471,D=699)[s];off=dict(A=0,C=110)
if not os.path.exists(f'c{s}.d'):
    shot(s,'H',25,name='c'+s);sp.run(['node',E+'/engine/render.cjs','c'+s,f'c{s}.d',','.join(map(str,F))],capture_output=True)
def mask(a):
    h=cv2.cvtColor(cv2.GaussianBlur(a,(3,3),0),cv2.COLOR_BGR2HSV);g=(h[...,0]>=30)&(h[...,0]<=62)&(h[...,1]>75);return cv2.morphologyEx((~g).astype('uint8'),cv2.MORPH_OPEN,np.ones((3,3),'uint8'))
c=pickle.load(open(f'cam{s}.pkl','rb'));o=[]
for k in F:
    a=mask(cv2.imread(f'f/{f0+k:04d}.jpg'));b=mask(cv2.imread(f'c{s}.d/{k:05d}.png'));t=float(tA(k)) if s=='D' else k+off[s]
    for n in('SON','B2','B5','B12','B13','B23','B6','B4','S27','S20','B11','REF'):
        z=np.load(f'fit_{n}.npz');g=int(round(2*t))-int(z['g0'])
        if not 0<=g<len(z['X']):continue
        u=c.proj(np.full(19,k),z['X'][g]);x0,y0=np.nanmin(u,0);x1,y1=np.nanmax(u,0);p=.10*(y1-y0);x0,y0,x1,y1=[int(v) for v in(x0-p,y0-p*1.3,x1+p,y1+p*.4)]
        if x0<4 or y0<4 or x1>1916 or y1>1076 or (x1>1430 and y0<200):continue
        q,r=a[y0:y1,x0:x1],b[y0:y1,x0:x1]
        if s!='D' and y0<430 and False:continue
        # keep the parts that belong to the player: components touching the skeleton box centre
        o.append((n,k,float((q&r).sum()/max(1,(q|r).sum())),y1-y0))
v=np.array([x[2] for x in o]);main=np.array([x[2] for x in o if x[0] in('SON','B2','B5','B12','B13','B23','B6')]);print(s,'n',len(v),'median',np.median(v).round(3),'main median',np.median(main).round(3),'share>=.7',(main>=.7).mean().round(2),{n:round(float(np.median([x[2] for x in o if x[0]==n])),2) for n in sorted({x[0] for x in o})},'height',int(np.median([x[3] for x in o])))
