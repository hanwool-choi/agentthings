"""renderall.py scene,scene,... [workers] : near-lossless pieces, joined per scene"""
import sys,json,subprocess as sp,os,time
from concurrent.futures import ThreadPoolExecutor as TP
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../engine/render.cjs');S=sys.argv[1].split(',');W=int(sys.argv[2]) if len(sys.argv)>2 else 3;C=int(os.environ.get('CH',130));os.makedirs('ren',exist_ok=True);T=[]
for s in S:
    n=json.load(open(s+'.json'))['n'];k=max(1,round(n/C));T+=[(s,i,n*i//k,n*(i+1)//k-1,k) for i in range(k)]
def go(j):
    s,i,a,b,k=j;f=f'ren/{s}.{i}.mkv'
    for tr in range(2):
        r=sp.run(['node',R,s,f,f'{a}-{b}'],capture_output=True,text=True)
        if r.returncode==0 and os.path.exists(f):break
    print(time.strftime('%H:%M:%S'),s,i,k,r.stdout.strip()[-60:],r.stderr[-200:],flush=True);return r.returncode
with TP(W) as p:rc=list(p.map(go,T))
for s in S:
    k=[j[4] for j in T if j[0]==s][0];open(f'ren/{s}.txt','w').write(''.join(f"file '{s}.{i}.mkv'\n" for i in range(k)));sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'ren/{s}.txt','-c','copy',f'ren/{s}.mkv'])
print('DONE',rc)
