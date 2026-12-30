"""second set of textures for the PS2 look (assets/ps2): small, few colours, light and shade painted in. Run after the normal ones."""
import os,glob,subprocess as sp,sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets/');O=A+'ps2/';os.makedirs(O,exist_ok=True)
sp.run([sys.executable,os.path.dirname(os.path.abspath(__file__))+'/kits19.py'],env=dict(os.environ,PS2='1'),check=True)
def sat(a,k):g=a.mean(2,keepdims=True);return g+(a-g)*k
def save(a,n,q):Image.fromarray(np.clip(a,0,255).astype('uint8')).quantize(q,dither=Image.NONE).convert('RGB').save(O+n)
for f in glob.glob(A+'face_*_?.png'):
    a=np.asarray(Image.open(f).convert('RGB')).astype('f');k=a.shape[1]/512;b=np.stack([G(a[...,i],9*k) for i in range(3)],2);c=np.stack([G(a[...,i],2.2*k) for i in range(3)],2)
    a=a+(a-b)*.55+(a-c)*.35;y,x=np.mgrid[0:a.shape[0],0:a.shape[1]]/a.shape[1];u=np.abs(x-.435)/.33;sh=1-.20*np.clip(u,0,1.1)**2.2-.10*np.exp(-((y-.93)/.09)**2)+.05*np.exp(-((x-.435)/.10)**2-((y-.28)/.10)**2)
    sh=np.where(x>.86,.92,sh);a=sat(a*sh[...,None],1.06)*[1.13,1.09,1.06];im=Image.fromarray(np.clip(a,0,255).astype('uint8')).resize((256,int(256*a.shape[0]/a.shape[1])),Image.LANCZOS);save(np.asarray(im),os.path.basename(f),160)
for f in glob.glob(A+'hair_*.png'):
    im=Image.open(f).convert('RGBA');a=np.asarray(im).astype('f').copy();m=a[...,:3][a[...,3]>128].mean();a[...,:3]=np.clip(m*.85+(a[...,:3]-m)*1.55,0,255);im=Image.fromarray(a.astype('uint8'));im.resize((im.width//2,im.height//2),Image.LANCZOS).save(O+os.path.basename(f))
for f in glob.glob(A+'crowd_tot*.png')+glob.glob(A+'crowd_bur.png'):
    im=Image.open(f).convert('RGBA');im=im.resize((im.width//2,im.height//2),Image.LANCZOS);a=np.asarray(im).astype('f').copy();a[...,:3]=np.clip((sat(a[...,:3],1.35)-90)*1.12+88,0,255);a[...,3]=np.where(a[...,3]>120,255,0);Image.fromarray(a.astype('uint8')).save(O+os.path.basename(f))
print(len(os.listdir(O)),'files')
import json;json.dump(sorted(n for n in os.listdir(O) if n.endswith('.png')),open(O+'list.json','w'))
