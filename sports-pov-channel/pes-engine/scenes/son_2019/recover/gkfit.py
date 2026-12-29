from run1 import *
def ang(t):return np.interp(t,[300,303,306,308,311,333,338,344,350,356],[0,5,25,45,85,85,60,40,25,10])
def gk():
    l=[o for o in obs('BGK') if o[1]+(110 if o[0]=='C' else 0)<303]
    for m in('rtmw3d','p26'):
        G_=pickle.load(open(f'poseGK_{m}.pkl','rb'))
        for sh,off in(('A',0),('C',110)):
            for k,(q,b) in G_[sh].items():
                if k+off>=303:l.append((sh,k,2*(k+off),fit.from_w3d(q) if m=='rtmw3d' else fit.from_26(q),0 if m=='rtmw3d' else 1))
    gs=[o[2] for o in l];g0,g1=min(gs),max(gs);h=HT['BGK'];Y,yaw,sp=init('BGK',l,g0,g1,h);X0=fit.init_pose(Y,yaw,h);t=np.arange(g0,g1+1)/2
    cA=cams['A']
    for i,tt in enumerate(t):
        a=np.radians(ang(tt));k=int(round(tt));Rm=K.Rm(cA.pan[k],cA.tilt[k],cA.roll);f=Rm[2]*[1,0,1];f/=np.linalg.norm(f);r=np.cross([0,1,0],f);r=r*np.sign(r@Rm[0]);p=X0[i];c=np.array([Y[i,0],0,Y[i,1]])
        if a>.02:   # face the camera, tipped over towards the picture's right
            yw=np.arctan2(-f[0],-f[2]);p=fit.init_pose(Y[i:i+1],np.array([yw]),h)[0];q=p-c;x_,y_,z_=q@r,q[:,1],q@f;w=min(1,a/.6);y_=y_-.9*w;X_=x_*np.cos(a)+y_*np.sin(a);Y_=-x_*np.sin(a)+y_*np.cos(a)+.9*w*(np.cos(a)*.85+.15);X0[i]=c+X_[:,None]*r+Y_[:,None]*[0,1,0]+z_[:,None]*f
    X0=G(X0,2,axis=0);f=fit.Fit(cams,l,g0,g1,h,X0)
    for k in range(20):f.step(sig=.14*(.03/.14)**min(1,k/10),rob=3.,allow_swap=k>8,depth=.12)
    f.find_contacts()
    for k in range(10):
        st=f.step(sig=.03,rob=2.5,depth=.15)
        if k%3==2:f.find_contacts()
    print('BGK',g0,g1,{str(k):round(v,3) for k,v in st.items()});np.savez('fit_BGK.npz',X=f.X,g0=g0,h=h)
if __name__=='__main__':gk()
