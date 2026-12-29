from solveD3 import *
x,c=pickle.load(open('camD0.pkl','rb'));t=time.time()
fr=sorted(set(range(78,90))|set(range(182,250)));cv2.setNumThreads(2)
class Lz(dict):
    def __missing__(s,i):
        a=cv2.imread(f'f/{699+i:04d}.jpg');g=K.grey(a);g[90:210,1390:1760]=0
        for nme,d in D['p26'].items():
            if i in d:b=d[i][1];g[max(0,int(b[1])-10):int(b[3])+10,max(0,int(b[0])-10):int(b[2])+10]=0
        s[i]=g;return g
G=Lz()
def snapf(c,rg,stp):
    o=[]
    for i in fr:
        ci=K.Cam(c.C,c.pan[i:i+1],c.tilt[i:i+1],c.lf[i:i+1],c.roll,0.,1920,1080);D_={k:v for k,v in DN.items() if k in('half','box_front','arc','six_front','six_R','six_L','goal','post_L','post_R','bar','circle')};o+=[(i,)+q[1:] for q in K.snap(ci,[G[i]],D_,rg,stp,mc=14.)]
    return o
for rg,stp in((36,24),(20,20),(12,16)):
    S=snapf(c,rg,stp);s,res=run(x,S,nf=14,wl=6.);x=s.x;c=cam_(x);SI=np.array([q[0] for q in S]);SP=np.array([DN[q[1]][q[2]] for q in S]);SU=np.array([q[3:5] for q in S]);SN=np.array([q[5:7] for q in S]);a=np.abs(((c.proj(SI,SP)-SU)*SN).sum(1));e=np.linalg.norm(c.proj(F,Pw)-uv,axis=1);print(rg,len(S),'line med %.1f 90%% %.1f'%(np.median(a),np.percentile(a,90)),'joints %.1f'%np.median(e[w>.5]),'C',x[:4].round(3),'%.0fs'%(time.time()-t),flush=True)
c.report=None;pickle.dump(c,open('camD.pkl','wb'));o=[]
for k in(60,80,84,150,186,200,208,216,224,230,238,249):
    a=K.overlay(c,k,cv2.imread(f'f/{699+k:04d}.jpg'),col=(255,0,255));o.append(cv2.resize(a,(800,450),interpolation=3))
cv2.imwrite('v.jpg',np.vstack([np.hstack(o[i:i+3]) for i in range(0,12,3)]))
