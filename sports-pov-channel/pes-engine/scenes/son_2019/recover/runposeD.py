import sys;sys.path[:0]=['.'];import pose,pickle,cv2,numpy as np,time
m,th=sys.argv[1],int(sys.argv[2]);T=pickle.load(open('trkD.pkl','rb'))
S={'SON':[(0,699,833),(14,834,925)],'B12':[(1,699,795),(10,798,811)],'B5':[(3,717,841)],'B13':[(4,725,786),(8,789,799)],'REF':[(5,775,786),(4,790,802)],'B11':[(6,785,801)],'B2':[(7,786,845),(15,846,886),(17,887,915),(18,916,923)],'S27':[(12,819,881),(15,896,910)],'B23':[(13,819,834),(0,835,842)],'B6':[(16,864,926)]}
P=pose.Pose(f'models/{m}.onnx',th);out={k:{} for k in S};t=time.time();N=0
for f in range(699,930):
    l=[]
    for nm,sg in S.items():
        for i,a,b in sg:
            if a<=f<=b and f in T[i]['f']:l.append((nm,T[i]['b'][T[i]['f'].index(f)]));break
    if not l:continue
    im=cv2.imread(f'f/{f:04d}.jpg');im=cv2.copyMakeBorder(im,300,300,300,300,cv2.BORDER_REPLICATE);r=P(im,[b+300 for _,b in l])
    for (nm,b),q in zip(l,r):q=q.copy();q[:,:2]-=300;out[nm][f-699]=(q.astype(np.float32),b)
    N+=len(l)
    if f%40==0:print(f,N,round(time.time()-t),flush=True)
pickle.dump(out,open(f'pose_D_{m}_0.pkl','wb'));print('done',N,time.time()-t)
