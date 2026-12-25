"""Fold the part of the sock that sits inside the boot towards the foot centre so it can never poke through the upper."""
import sys,numpy as np
def fold(rest,boot_rest,v):
    """rest (n,3) sock rest coords, boot_rest (m,3), v (frames,n,3) animated sock"""
    v=v.copy();rep=[]
    for sg in(1,-1):
        b=boot_rest[boot_rest[:,0]*sg>0];ank=b[:,2].max();side=rest[:,0]*sg>0
        # local rim height of the boot around the ankle, per angle
        c=np.array([np.median(rest[side&(rest[:,2]>ank)][:,0]),np.median(rest[side&(rest[:,2]>ank)][:,1])]);r=rest[side]
        ang=lambda q:np.arctan2(q[:,1]-c[1],q[:,0]-c[0]);bb=b[np.hypot(b[:,0]-c[0],b[:,1]-c[1])<.062];A=ang(bb);a=ang(r);rim=np.array([bb[np.abs((A-x+np.pi)%(2*np.pi)-np.pi)<.30][:,2].max() if (np.abs((A-x+np.pi)%(2*np.pi)-np.pi)<.30).any() else ank for x in a])
        k=np.clip((rim-.011-r[:,2])/.012,0,1);i=np.where(side)[0];cen=v[:,i[k>0]].mean(1,keepdims=True);v[:,i]+=(cen-v[:,i])*(k*.45)[None,:,None];rep.append((int((k>0).sum()),round(float(ank),3)))
    return v,rep
if __name__=='__main__':
    import bpy
    for w in sys.argv[1:]:
        with bpy.data.libraries.load(w+'.blend') as(q,d):d.objects=[o for o in q.objects if o.startswith('K_') and ('socks' in o or 'boots' in o)]
        R={}
        for o in d.objects:
            a=np.empty(len(o.data.vertices)*3,'f');o.data.attributes['rest'].data.foreach_get('vector',a);R[o['src']]=a.reshape(-1,3)
        D=np.load(w+'.npy',allow_pickle=True).item();n=w.split('_')[0];D['v'][n+'_socks'],rep=fold(R[n+'_socks'],R[n+'_boots'],D['v'][n+'_socks']);np.save(w+'.npy',D,allow_pickle=True);print(w,rep)
