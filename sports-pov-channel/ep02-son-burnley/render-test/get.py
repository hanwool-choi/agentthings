import json,urllib.request as u,os,sys
from concurrent.futures import ThreadPoolExecutor as T
op=u.build_opener();op.addheaders=[('User-Agent','curl/8')]
g=lambda x:op.open(x,timeout=60).read()
jobs=[]
for n,res in(('grass_bermuda_01','2k'),('football','2k'),('dirty_football','2k'),('garden_gloves_01','1k')):
    d=json.loads(g(f'https://api.polyhaven.com/files/{n}'))['blend'][res]['blend']
    jobs.append((d['url'],f'a/{n}/{n}.blend'));jobs+=[(v['url'],f'a/{n}/{k}') for k,v in d['include'].items()]
d=json.loads(g('https://api.polyhaven.com/files/leafy_grass'));
for m in('Diffuse','nor_gl','Rough'):
    jobs.append((d[m]['2k']['jpg']['url'],f'a/leafy/{m}.jpg'))
for n in('stadium_01','suburban_football_field','orlando_stadium'):
    jobs.append((f'https://cdn.polyhaven.com/asset_img/thumbs/{n}.png?width=800',f'a/th_{n}.png'))
jobs.append(('https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/4k/stadium_01_4k.hdr','a/stadium.hdr'))
def dl(j):
    os.makedirs(os.path.dirname(j[1]),exist_ok=True)
    try:b=g(j[0]);open(j[1],'wb').write(b);return j[1],len(b)
    except Exception as e:return j[1],str(e)
for r in T(8).map(dl,jobs):print(r)
