import sys,os;H=os.path.dirname(os.path.abspath(__file__));E=os.path.abspath(H+'/../..');sys.path[:0]=[H,E+'/sync',E+'/build'];import numpy as np,pickle
from anim import write,spin
from retarget import retarget
from sonmeta import STAD,PITCH,boards
from scipy.interpolate import PchipInterpolator as PC,CubicSpline
from scipy.ndimage import gaussian_filter1d as G
N_=['SON','S20','S27','S17','S10','S15','S4','S5','S6','S24','S22','B2','B11','B5','B12','B13','B23','B6','B4','B19','B9','BGK','REF']
# kit, boot, head, hair, sleeve
LK=dict(SON=('tot_7','gold','son','own','long'),S20=('tot_20','gold','s20','own','short'),S27=('tot_27','cyan','s27','own','long'),S17=('tot_17','dk',5,'crop','short'),S10=('tot_10','gold','s10','own','long'),S15=('tot_15','dk',1,'short','short'),S4=('tot_4','gold',1,'side','long'),S5=('tot_5','dk',7,'short','short'),S6=('tot_6','cyan',2,'crop','short'),S24=('tot_24','gold',5,'curl','short'),S22=('gkt','dk',0,'short','long'),
 B2=('bur_2','dk','b2','own','short'),B11=('bur_11','gold',8,'short','long'),B5=('bur_5','dk','b5','own','short'),B12=('bur_12','cyan','b12','own','short'),B13=('bur_13','cyan','b13','own','long'),B23=('bur_23','dk','b23','own','short'),B6=('bur_6','dk','b6','own','short'),B4=('bur_4','dk','b4','own','short'),B19=('bur_19','dk',0,'side','short'),B9=('bur_9','cyan',1,'side','short'),BGK=('gkb19','yel','bgk','own','long'),REF=('ref19','dk','ref','own','short'))
DISP=dict(SON=('Son','LMF'),S20=('Dele','AMF'),S27=('Lucas','RMF'),S17=('Sissoko','CMF'),S10=('Kane','CF'),S15=('Dier','DMF'),S4=('Alderweireld','CB'),S5=('Vertonghen','SB'),S6=('D. Sánchez','CB'),S24=('Aurier','SB'),S22=('Gazzaniga','GK'),B2=('Lowton','SB'),B11=('McNeil','SMF'),B5=('Tarkowski','CB'),B12=('Brady','SMF'),B13=('Hendrick','CMF'),B23=('Pieters','SB'),B6=('Mee','CB'),B4=('Cork','CMF'),B19=('Rodriguez','SS'),B9=('Wood','CF'),BGK=('Pope','GK'),REF=('Referee','CMF'))
def player_meta(names,fine=()):
    import json
    from sonmeta import HT
    o=[]
    for n in names:
        k,b,h,hr,sl=LK[n];hd=json.load(open(E+f'/assets/head_{h}.json'));o.append(dict(name=n,nm=DISP[n][0],pos=DISP[n][1],team=2 if n=='REF' else int(n[0]=='B'),hd=int(n in fine),kit=k,boot=b,head=h,hair=hr if hr in hd['hair'] else list(hd['hair'])[0],sleeve=sl,height=HT[n],**(dict(glove=[232,232,236]) if n in('BGK','S22') else {}),hand='open'))
    return o
def upcam(c,fr):
    """engine camera rows at fractional frames"""
    e=c.engine();k=np.arange(len(e));return CubicSpline(k,e,axis=0)(fr)
# ---- PS2 look: colours measured on PES6 pictures, one sun, low-poly bodies, small frame buffer
def look(m):
    m.update(look='ps2',ir=float(os.environ.get('IR',1)),aa=1,sun=[-.42,.80,.72],gain=1.0,shA2=.66)
    m['pitch']=dict(m.get('pitch') or {},light=[121,145,85],dark=[73,91,50],worn=[122,100,62],line=[196,206,176],lineA=.86,grain=.95,strip=[92,108,74]);m['fog']=[.40,.42,.47,.0009]
    if m.get('stadium',{}).get('kind')=='thfc':m['stadium']=dict(m['stadium'],wear=1.35)
    for p in m['players']:p['hd']=1
    return m
_write=write
def write(name,m,cam,ball_,net_,P,*a):
    if os.environ.get('LOOK','ps2')=='ps2':
        look(m)
        if name[1:]=='B':   # close-up: the sun stands beside the camera
            v=np.array(cam[0][:3])-P[0][1][0];r=np.radians(38);x,z=v[0],v[2];s=np.array([x*np.cos(r)+z*np.sin(r),0,-x*np.sin(r)+z*np.cos(r)]);s/=np.linalg.norm(s);m['sun']=[float(s[0]),.95,float(s[2])]
    if P and name[1:2] not in('B','E'):   # arms never run through the shirt (B has its own version)
        from armsout import lift
        P=[(lift(np.asarray(R,float)),)+tuple(r) for R,*r in P];m['arms']='clear'
    return _write(name,m,cam,ball_,net_,P,*a)
