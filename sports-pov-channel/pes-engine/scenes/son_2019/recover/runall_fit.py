import sys,os;os.environ.setdefault('OPENBLAS_NUM_THREADS','1');from multiprocessing import Pool
def job(n):
    import run1,numpy as np
    try:
        f,g0,g1,h=run1.solve(n,verbose=False);np.savez(f'fit_{n}.npz',X=f.X,g0=g0,h=h);st=f.step();return n,g0,g1,{str(k):round(v,3) for k,v in st.items() if 'err' in str(k)}
    except Exception as e:return n,repr(e)
if __name__=='__main__':
    import run1
    with Pool(2) as p:
        for r in p.imap_unordered(job,sys.argv[1:] or list(run1.R)):print(*r,flush=True)
