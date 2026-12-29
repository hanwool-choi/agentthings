"""Park Ji-sung's first goal for Manchester United (Birmingham City 1-3 Man Utd, League Cup, 20 Dec 2005) in PES6-era graphics.
STATUS: style demo. Positions are the estimated choreography of park_choreo.py, not yet solved from the footage (needs the original clip, see sync/)."""
import sys,os,json,math,numpy as np
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../build']
import park_choreo as C
from anim import *
from tex import kit
FPS=60;f24=24.
OUT=sys.argv[1] if len(sys.argv)>1 else H+'/park_2005';W,HH=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '720x1280').split('x'));GENERIC='--generic' in sys.argv   # generic faces and names instead of likenesses
MU=dict(shirt=(158,14,32),trim=(236,236,238),shorts=(30,30,34),sock=(28,28,32),numc=(246,246,246),sockband=(158,14,32),style='red04');BI=dict(shirt=(28,62,150),trim=(236,238,242),shorts=(236,238,242),sock=(236,238,242),numc=(240,242,246),style='blue')
def K(t,no,label=None):
    n=f'{t}_{no}';kit(n,**(MU if t=='mu' else BI),num=no,label=label,seed=no);return n
kit('gkb',(66,70,78),(210,214,220),(40,42,48),(40,42,48),num=1,numc=(240,240,240),style='gk',seed=2);kit('gkm',(40,120,70),(20,24,22),(24,26,26),(24,26,26),num=1,style='gk',seed=1)
T0=C.HEAD/f24-1.0;T1=13.9
def A(n,f0,f1,st=4,dt=0.):
    a=C.A[n];F=np.arange(f0,f1+1,st);return [(f/f24+dt,float(a.x(f)),float(a.y(f))) for f in F],[(f/f24+dt,math.degrees(a.yw[int(np.clip(f-a.f0,0,len(a.yw)-1))])) for f in F]
def ballp(t):return np.array(C.ball(min(t*f24,C.END)),float)
def E_(p):p=np.asarray(p,float);return np.stack([p[...,0],p[...,2],-p[...,1]],-1)
look=lambda t:E_(ballp(t))
ts=lambda f:f/f24
SHOT,GOAL,NET=ts(C.SHOT),ts(C.GOAL),ts(C.NET)
P=[];META=[]
def Q(*a,**k):return a,k
def add(pl,ex=None,**m):
    if isinstance(pl,tuple):pl=Player(*pl[0],h=m['height'],**pl[1])
    P.append(pl);pl.ex=ex;META.append(m);return pl
# --- scorer
p,y=A('hero',0,C.END,3)
y=[(t,v) for t,v in y if t<7.6]+[(7.9,-118),(8.5,-128),(9.3,-126),(10.2,-120),(11.2,-100),(13.9,-98)]
wing=dirs(sp=(.04,1,-.02),hd=(.20,.10,1),aL=((.93,-.10,.10),(.88,-.42,.20)),aR=((-.95,.02,.05),(-.97,-.10,.18)))
wing2=dirs(sp=(-.05,1,.02),hd=(.28,.16,1),aL=((.95,-.24,-.02),(.90,-.38,.18)),aR=((-.90,.12,.12),(-.95,-.02,.25)))
fist=dirs(sp=(0,1,.02),hd=(.22,.22,1),aL=((.55,-.80,.05),(.45,-.55,.60)),aR=((-.72,-.48,.42),(-.30,.62,.70)))
fist2=dirs(sp=(.02,1,.08),hd=(.16,.12,1),aL=((.50,-.84,.02),(.42,-.62,.55)),aR=((-.66,-.66,.36),(-.42,.30,.84)))
hug=dirs(sp=(0,1,.10),hd=(.30,-.02,1),aL=((.62,-.50,.60),(-.62,.22,.75)),aR=((-.62,-.42,.66),(.55,.30,.78)))
over=dirs(sp=(0,1,.12),hd=(.30,-.10,1),aL=((.36,.20,.91),(-.55,-.05,.83)),aR=((-.40,.10,.91),(.60,-.12,.79)))
back_=dirs(sp=(0,1,.14),hd=(-.2,.05,1),aL=((.42,.22,.88),(-.62,-.25,.74)),aR=((-.45,.12,.88),(.62,-.30,.72)))
hero=Player(p,y,h=1.75,t1=T1,t0=T0,look=lambda t:look(t) if t<7.5 else E_((-34,34,6)) if t<10.9 else E_((-19,27.3,1.6)),
  acts=[dict(clip='shot/walk/angled/D045_20_header',at=ts(C.HEAD),key=.33,pre=.30,post=.18,fin=.12,fout=.2),dict(clip='shot/sprint/010_close',at=SHOT,key=.15,pre=.13,post=.36,fin=.14,fout=.30)],
  poses=[dict(at0=7.95,at1=9.75,fin=.45,fout=.25,part='up',keys=[(7.9,wing),(8.4,wing2),(8.9,wing),(9.35,wing2),(9.8,wing)]),dict(at0=9.95,at1=10.75,fin=.22,fout=.25,part='up',keys=[(9.9,fist2),(10.05,fist),(10.25,fist2),(10.42,fist),(10.62,fist2),(10.8,fist)]),dict(at0=11.95,at1=99,fin=.45,part='up',keys=[(11,hug)])])
b=ballp(SHOT);hero.reach(15,SHOT,E_(b)+np.array([.03,.03,-.13]),.07)
add(hero,[(T0,0),(SHOT-.15,1),(SHOT+.5,0),(6.75,1),(T1,1)],kit=K('mu',13,None if GENERIC else 'JI SUNG'),head=7 if GENERIC else 8,hair='shag',boot='white',sleeve='long',glove=[30,30,34],height=1.75,hand='fist',name='No.13' if GENERIC else 'Park Ji Sung',pos='SMF',team=1)
# --- assist: Saha holds the centre-back off
p,y=A('mate',0,196,4);p+=[(9.5,-1.5,17),(11.5,-10,23),(13.9,-15.2,25.6)];y+=[(9.5,-120),(13.9,-130)]
sh=dirs(sp=(.04,1,.26),hd=(0,.02,1),aL=((.88,-.30,-.25),(.55,.05,.70)),aR=((-.88,-.30,-.25),(-.55,.05,.70)));up=dirs(sp=(0,1,0),hd=(0,.05,1),aL=((.62,.76,.22),(.20,.97,.16)),aR=((-.62,.76,.22),(-.20,.97,.16)))
add(Q(p,y,t1=T1,t0=T0,ph0=.2,look=look,acts=[dict(clip='trip/trip_t1/idle/000_protectback',at=2.3,key=.2,pre=.2,post=.4,fin=.2,fout=.3,part='up',w=.8)],poses=[dict(at0=1.6,at1=2.9,fin=.4,fout=.4,part='up',keys=[(1,sh)]),dict(at0=6.95,at1=8.6,fin=.25,fout=.4,part='arms',keys=[(1,up)])]),[(T0,0),(6.8,1)],kit=K('mu',9),head=5 if GENERIC else 9,hair='buzz' if GENERIC else 'none',boot='red',sleeve='long',height=1.84,name='No.9' if GENERIC else 'Saha',pos='CF',team=1)
# --- first team-mate to reach him
p,y=A('pal',168,244,4,.7);p=[(0,-4,42),(3.5,-7,36)]+p+[(11.45,-18.55,27.45),(11.95,-18.10,27.12),(14.6,-18.07,27.10)];add(Q(p,None,t1=T1,t0=T0,ph0=.3,look=lambda t:look(t) if t<7.2 else E_((-17.6,26.8,1.6)),poses=[dict(at0=7.1,at1=10.2,fin=.3,fout=.3,part='arms',keys=[(1,up)]),dict(at0=11.85,at1=99,fin=.45,part='up',keys=[(11,over)])]),[(T0,0),(6.8,1)],kit=K('mu',8),head=1 if GENERIC else 10,hair='crop' if GENERIC else 'none',boot='black',sleeve='short',height=1.78,name='No.8' if GENERIC else 'Rooney',pos='CF',team=1)
p=[(0,6,40),(4,4.5,30),(7,2.5,23),(9.4,-6.5,21.6),(10.8,-13.2,24.0),(11.9,-16.5,26.0),(12.6,-17.22,26.62),(14.6,-17.24,26.64)];add(Q(p,None,t1=T1,t0=T0,ph0=.1,look=lambda t:look(t) if t<7.2 else E_((-17.6,26.8,1.6)),poses=[dict(at0=8.2,at1=11.4,fin=.3,fout=.3,part='arms',keys=[(1,up)]),dict(at0=12.55,at1=99,fin=.5,part='up',keys=[(11,back_)])]),[(T0,0),(6.8,1)],kit=K('mu',18),head=6,hair='short',boot='black',sleeve='long',height=1.78,name='No.18',pos='CMF',team=1)
# --- defenders
pr=dirs(sp=(0,1,.30),hd=(0,-.1,1),aL=((.62,-.42,.62),(.05,.10,.98)),aR=((-.62,-.45,.55),(-.05,.05,.98)));sad=dirs(sp=(0,1,.16),hd=(0,-.45,1),aL=((.45,-.88,.10),(-.35,-.40,.75)),aR=((-.45,-.88,.10),(.35,-.40,.75)))
p,y=A('def1',0,196,4);p+=[(9.2,-7.2,18.4),(11,-8.6,17.6),(13.9,-10,14)];y+=[(9.2,60),(11,60),(13.9,40)]
add(Q(p,y,t1=T1,t0=T0,ph0=.6,look=lambda t:look(t) if t<8 else E_((0,10,0)),poses=[dict(at0=1.5,at1=2.9,fin=.4,fout=.4,part='up',keys=[(1,pr)]),dict(at0=7.4,at1=8.6,fin=.4,fout=.6,part='up',keys=[(1,sad)])]),None,kit=K('bir',4),head=0+4,hair='short',boot='black',sleeve='short',height=1.86,name='No.4',pos='CB',team=0)
p,y=A('def2',0,196,4);p+=[(10,2,14),(13.9,4,17)];y+=[(10,60),(13.9,20)]
add(Q(p,y,t1=T1,t0=T0,ph0=.1,look=look,style='crouch',acts=[dict(clip='interfere/walk/'+'000' if os.path.exists(GF+'interfere/walk/000.anim') else 'sliding/idle/000',at=SHOT+.05,key=.22,pre=.16,post=.20,fin=.2,fout=.35)],poses=[dict(at0=7.3,at1=9,fin=.4,fout=.6,part='up',keys=[(1,sad)])]),None,kit=K('bir',15),head=3,hair='crop',boot='blue',sleeve='long',height=1.88,name='No.15',pos='CB',team=0)
p,y=A('def3',0,C.SHOT-6,4);
add(Q(p+[(SHOT,-3.05,11.55),(T1,-3.05,11.55)],y+[(SHOT,-122),(T1,-122)],t1=T1,t0=T0,ph0=.4,look=look,feetlock=False,acts=[dict(clip='sliding/sprint/000_ballside',at=SHOT+.04,key=.18,pre=.18,post=9,fin=.16,root=1,rscale=.55,free=1)]),None,kit=K('bir',2),head=2,hair='buzz',boot='white',sleeve='short',height=1.80,name='No.2',pos='SB',team=0)
# --- keeper (his left = -x)
g=[(0,1.0,3.9),(60/f24,-.55,3.6),(90/f24,-.95,3.5),(112/f24,-1.25,3.35),(130/f24,-1.45,3.2),(SHOT+.12,-1.60,2.7),(T1,-1.60,2.7)];add(Q(g,[(0,176),(3.7,156),(5,160),(SHOT,163),(T1,163)],t1=T1,t0=T0,style='keeper',look=look,feetlock=False,acts=[dict(clip='deflect/idle/090_high_deflect_far',at=SHOT+.38,key=.31,pre=.31,post=9,fin=.10,mir=1,root=1,rscale=1.0,free=1)]),[(T0,0),(SHOT+.1,1),(7.4,0)],kit='gkb',head=3,hair='short',boot='black',sleeve='long',glove=[232,232,226],height=1.91,hand='open',name='No.1',pos='GK',team=0)
# --- the others: loose positional runs
rng=np.random.default_rng(4)
def ex(team,no,pos,k,head,hair,h,sl='short',boot='black'):
    k=[(t,x+rng.uniform(-.4,.4),yy) for t,x,yy in k];add(Q(k,None if pos!='GK' else [(0,0 if team else 180)],t1=T1,t0=T0,ph0=rng.random(),look=look),None,kit=('gkm' if pos=='GK' else K('mu' if team else 'bir',no)),head=head,hair=hair,boot=boot,sleeve=sl,height=h,name=f'No.{no}',pos=pos,team=team)
ex(1,7,'SMF',[(0,19,38),(3,17,30),(6.2,11,15),(7.5,9,13.5),(10,2,18),(13.9,-8,24)],4,'side',1.84,'long','white')
ex(1,16,'CMF',[(0,-3,47),(3,-6,41),(6.2,-9,29),(8,-9,27.5),(13.9,-14,28)],1,'short',1.78);ex(1,22,'SB',[(0,-25,52),(3,-25,46),(6.2,-22,33),(8,-21,31),(13.9,-19,30)],6,'crop',1.8,'long');ex(1,27,'SB',[(0,25,55),(6,22,42),(13.9,16,38)],2,'buzz',1.77);ex(1,5,'CB',[(0,-7,66),(6,-6,54),(13.9,-5,50)],5,'buzz',1.89,'long');ex(1,6,'CB',[(0,9,66),(6,8,55),(13.9,6,50)],3,'short',1.83);ex(1,1,'GK',[(0,0,92),(8,0,88),(13.9,0,88)],1,'crop',1.9,'long')
ex(0,3,'SB',[(0,-15,27),(3,-13,24),(6.1,-9.5,17.5),(7.4,-9,16),(9,-8.2,17.4),(13.9,-8,14)],7,'short',1.78,'long');ex(0,19,'SB',[(0,14,24),(3,11,19),(6.1,5.5,10.5),(7.5,5,9.5),(13.9,3,14)],5,'curl',1.8);ex(0,8,'CMF',[(0,-3,37),(3,-5,31),(6.1,-7,21),(7.6,-6.5,19.5),(10,-6,20),(13.9,-3,26)],1,'side',1.82);ex(0,10,'CMF',[(0,8,39),(3,6,32),(6.1,3,19.5),(7.6,3,18.5),(13.9,4,30)],6,'short',1.75,'long');ex(0,11,'SMF',[(0,21,42),(6,16,27),(13.9,12,36)],3,'crop',1.8);ex(0,14,'SMF',[(0,-21,44),(3,-20,38),(6.1,-15,27),(8,-14.5,26),(13.9,-12,34)],2,'buzz',1.76,'long');ex(0,9,'CF',[(0,3,60),(6,2,50),(13.9,1,52)],4,'crop',1.86,'long')
# ---------- shots: (name, source t0, t1, speed)
aspect=W/HH
def vf(h):return math.degrees(2*math.atan(math.tan(math.radians(h)/2)/aspect))
def cam(e,l,h,r=0):return [*e,*l,vf(h),math.radians(r)]
tt=np.arange(T0,T1,1/60);bb=G1(np.array([ballp(t) for t in tt]),16,axis=0,mode='nearest');bt=lambda t:np.array([np.interp(t,tt,bb[:,i]) for i in range(3)])
hs=lambda t:np.array([np.interp(t,hero.T,G1(hero.root[:,i],9)) for i in range(3)])
def wide(t):b=bt(min(t,6.7));k=sm(1.2,5.6,t);x=np.array([b[0]*.62-1.2,0,-(b[1]*.90-1.5*k)]);h=np.interp(t,[T0,3.6,6.0,7.2,8.4],[24.5,20.5,17.5,17.5,16.5]);
def wide(t):
    b=bt(min(t,6.7));kb=sm(SHOT-.05,NET+.1,t);b=b*(1-.36*kb)+np.array([-4.4,12.6,0])*.36*kb;a=sm(6.9,8.2,t);q=np.array([b[0]*.62-1.0,.2,-(b[1]*.86+.6)]);hh=hs(t);q=q*(1-a)+np.array([hh[0],.6,hh[2]])*a;return cam((-59,18.5,-47),q,float(np.interp(t,[T0,3.4,5.9,6.9,8.3],[20.5,15.6,12.6,12.8,11.2])))
def close(t):h=hs(t);return cam((-57,13.0,-46),(h[0]+.02,1.20,h[2]),float(np.interp(t,[8.3,9.4,10.9],[2.02,1.92,1.96])))
def rep1(t):b=bt(t);h=hs(min(t,SHOT+.2));e=np.array([h[0]-3.6,1.35,h[2]-4.6]);u=sm(SHOT-.1,GOAL+.1,t);l=np.array([h[0]+.9,.95,h[2]+1.6])*(1-u)+np.array([-2.8,1.35,-.5])*u;return cam(e,l,44-10*u)
def rep2(t):u=sm(SHOT-.7,NET,t);return cam((-1.0-.3*u,1.30+.1*u,5.6),(-2.9+.1*u,1.15+.25*u,-6.0),42)
def hugc(t):h=hs(13.2);a=(t-12.)*.12;return cam((h[0]-3.0-.5*a,1.62,h[2]+3.1-a),(h[0]-.22,1.18,h[2]+.0),35)
SH=[('wide',wide,T0,8.05,1.),('close',close,8.45,10.85,1.),('rep1',rep1,SHOT-1.25,NET+.18,.50),('rep2',rep2,SHOT-.62,NET+.42,.42),('hug',hugc,11.45,13.88,1.)]
fr=[];cut=[]
for n,c,a,b_,sp in SH:cut.append((n,len(fr)));N=int(round((b_-a)/sp*FPS));fr+=[(n,c,a+i*sp/FPS) for i in range(N)]
cut.append(('end',len(fr)));N=len(fr);print(cut,N/FPS,'s');CU=dict(cut)
tf=np.array([x[2] for x in fr])
cams=np.array([c(t) for _,c,t in fr]);bp=E_(np.array([ballp(t) for t in tf]));dense=np.arange(T0,T1,1/120);dq=spin(E_(np.array([ballp(t) for t in dense])));bq=dq[np.clip(((tf-T0)*120).round().astype(int),0,len(dq)-1)]
nb=np.array([ballp(NET+.02)[k] for k in(0,2)]);am=lambda t:0 if t<GOAL+.02 else .62*(sm(GOAL,NET+.05,t))*math.exp(-(t-GOAL)*1.7)*(1+.25*math.sin((t-GOAL)*17)) if t>GOAL else 0
net=np.array([[nb[0],nb[1],am(t),.85] for t in tf]);cr=np.array([[t*7,1. if t>GOAL+.15 else 0.] for t in tf])
def sampP(pl):
    i=(tf-T0)*60;i0=np.clip(i.astype(int),0,pl.n-1);i1=np.minimum(i0+1,pl.n-1);u=i-i0;return nl(pl.R[i0],pl.R[i1],u),pl.root[i0]*(1-u[:,None])+pl.root[i1]*u[:,None]
out=[]
for pl in P:
    R,r=sampP(pl);e=np.zeros(N)
    if pl.ex:
        for t0,v in pl.ex:e=np.where(tf>=t0,v,e)
    out.append((R,r,e,np.ones(N)))
fade=np.zeros(N)
HM=HH/(W/512);S=dict(top=108,bottom=HM-150) if aspect<.7 else dict(top=8,bottom=HM-8)
nm=('No.13' if GENERIC else 'Park Ji Sung');cd=lambda n:CU[n]
hud=[dict(type='play',f0=0,f1=cd('close'),t0=49*60+21,rate=1,half='2nd',score=[0,1],cur=[[0,2],[int((1.0)*60),0],[int((1.95)*60),1],[int((C.PICK/f24-T0-.35)*60),0]],opp=[[0,8],[int(3.2*60),5]]),
 dict(type='scorer',f0=cd('close')+16,f1=cd('rep1')-2,team=1,pos='SMF',no=13,name=nm,cm=175,age=24,goals=1,**({'y':S['bottom']-70})),
 dict(type='mark',f0=cd('rep1'),f1=cd('hug'),text='Replay'),dict(type='buttons',f0=cd('rep1'),f1=cd('hug')),
 dict(type='panel',f0=cd('hug')+10,f1=N+30,score=[0,1],to=[0,2],flip=34,scorers=[[1,'No.9' if GENERIC else 'Saha',46],[1,'',''] ][:1])]
meta=dict(w=W,h=HH,fps=FPS,aa=0,light='night',camside=1,safe=S,players=META,cuts=cut,teams=[dict(name='West Midlands City',c1='#2348b0',c2='#f0f0f4',pat='half',dot='#4a7cff'),dict(name='Man Red',c1='#b81428',c2='#f4d040',pat='pale',dot='#ff3b40')],
 stadium=dict(crowd=dict(E=[[0,.30,'red'],[.30,1.01,'blue']],W='mix',N='blue'),rows=22,tier=dict(N=26),roof='EWN',cheer='red',fascia=[.12,.20,.46],seat=[.13,.20,.46],empty=.05),hud=hud)
write(OUT,meta,cams,np.concatenate([bp,bq],1),net,out,cr,fade)
np.savez_compressed(OUT+'_truth.npz',cam=cams,ball=bp,t=tf,joints=np.stack([p_.fk(o[0],o[1]) for p_,o in zip(P,out)],1),w=W,h=HH)
# ---------- sound cues on the edited timeline
def at(shot,t):
    i=[k for k,x in enumerate(fr) if x[0]==shot and x[2]>=t-1e-6];return i[0]/FPS if i else None
c=lambda n:CU[n]/FPS
ev=[dict(t=at('wide',ts(C.HEAD)),k='header',g=.7),dict(t=at('wide',ts(54)),k='kick',g=.5),dict(t=at('wide',ts(70)),k='kick',g=.45),dict(t=at('wide',ts(97)),k='kick',g=.35),dict(t=at('wide',ts(115)),k='kick',g=.35),dict(t=at('wide',ts(133)),k='kick',g=.35),dict(t=at('wide',ts(C.PICK)),k='oh',g=.35,len=2.2),
 dict(t=at('wide',SHOT),k='kick',g=1.15),dict(t=at('wide',NET),k='net',g=1.),dict(t=at('wide',GOAL)+.10,k='roar',g=1.15,len=7.),dict(t=at('wide',NET)+.75,k='whistle',g=.8,len=.6),dict(t=c('close')+16/FPS,k='tick',g=.8,f=990),dict(t=c('close')+.4,k='clap',g=1.,len=5.),
 dict(t=c('rep1')-.20,k='swish',g=1.),dict(t=at('rep1',SHOT),k='kick',g=.9,slow=1.7),dict(t=at('rep1',NET),k='net',g=.8,slow=1.5),dict(t=c('rep2')-.22,k='swish',g=.8),dict(t=at('rep2',SHOT),k='kick',g=.6,slow=1.9),dict(t=at('rep2',NET),k='net',g=1.3,slow=1.7),
 dict(t=c('hug')-.20,k='swish',g=1.),dict(t=c('hug')+10/FPS,k='tick',g=.8,f=880),dict(t=c('hug')+44/FPS,k='tick',g=1.1,f=1320),dict(t=c('hug')+.3,k='clap',g=.8,len=2.3),dict(t=c('hug')+.55,k='roar',g=.45,len=2.6)]
g=at('wide',GOAL);json.dump(dict(events=ev,calm=[[0,.8],[at('wide',ts(C.PICK)),1.],[at('wide',SHOT),1.25],[g+.2,1.9],[c('close'),2.1],[c('rep1')-.1,1.7],[c('rep1')+.2,.75],[c('hug')-.1,.75],[c('hug')+.2,1.7],[N/FPS,1.4]]),open(OUT+'_sound.json','w'))
# foot slide check: how far a planted foot travels
for i in(0,1):
    a=P[i].fk()[:,[15,18]];g=[];
    for k in(0,1):
        on=(a[:,k,1]<.105);v=np.linalg.norm(np.gradient(a[:,k][:,[0,2]],1/60,axis=0),axis=1);g.append(np.median(v[on]))
    print(META[i]['name'],'median planted-foot speed m/s',np.round(g,2))
