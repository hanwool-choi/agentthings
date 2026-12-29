import onnxruntime as ort,cv2,numpy as np,sys,time,os
# det.py model a b out threads : people boxes per frame (two square tiles), saved as list
m,a,b,out,th=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int(sys.argv[5])
so=ort.SessionOptions();so.intra_op_num_threads=th;S=ort.InferenceSession(m,so,providers=['CPUExecutionProvider']);nm=S.get_inputs()[0].name
def run(im):
    h,w=im.shape[:2];r=640/max(h,w);q=np.full((640,640,3),114,np.uint8);z=cv2.resize(im,(int(w*r),int(h*r)),interpolation=cv2.INTER_AREA);q[:z.shape[0],:z.shape[1]]=z
    o=S.run(None,{nm:q.transpose(2,0,1)[None].astype(np.float32)})
    return o,r
def nms(B,t=.55):
    if len(B)==0:return B
    B=B[np.argsort(-B[:,4])];k=[]
    while len(B):
        k.append(B[0]);x0=np.maximum(B[0,0],B[1:,0]);y0=np.maximum(B[0,1],B[1:,1]);x1=np.minimum(B[0,2],B[1:,2]);y1=np.minimum(B[0,3],B[1:,3]);i=np.maximum(0,x1-x0)*np.maximum(0,y1-y0);A=lambda q:(q[...,2]-q[...,0])*(q[...,3]-q[...,1]);u=A(B[0])+A(B[1:])-i;B=B[1:][i/u<t]
    return np.array(k)
if __name__=='__main__':
    R={};t=time.time()
    for i in range(a,b):
        im=cv2.imread(f'f/{i:04d}.jpg');L=[]
        for x0 in(0,420,840):
            if x0==420 and os.environ.get('TWO'):continue
            o,r=run(im[:,x0:x0+1080])
            if i==a and x0==0:print([q.shape for q in o],flush=True)
            if o[0].shape[-1]==5:d=o[0][0]
            elif o[0].shape[-1]==4 and len(o)>1:
                d=np.concatenate([o[0][0],o[1][0].reshape(len(o[0][0]),-1).max(1,keepdims=True)],1)
            d=d[d[:,4]>.15].copy();d[:,:4]/=r
            edge=((d[:,0]<4)&(x0>0))|((d[:,2]>1076)&(x0<840));d=d[~edge];d[:,[0,2]]+=x0;L.append(d)
        R[i]=nms(np.concatenate(L))
    np.save(out,R,allow_pickle=True);print('done',a,b,time.time()-t,np.mean([len(v) for v in R.values()]))
