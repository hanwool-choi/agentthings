"""menu intro: sceneM.py -> vM1 (edit player), vM2 (pre-match menu)"""
import sys,math;from common import *
from anim import Player
FPS=int(os.environ.get('FPS',50));K=FPS/50
SP=dict(name='North London White',c1='#f2f4f8',c2='#16204f',pat='band',dot='#4aa3ff');BU=dict(name='Lancashire Claret',c1='#7a1f35',c2='#8fc9e8',pat='half',dot='#ff5a4a')
TEAMS=[SP,BU]
SPX=[('Gazzaniga',22,'GK',.03,.5),('Alderweireld',4,'CB',.19,.62),('D. Sánchez',6,'CB',.17,.40),('Vertonghen',5,'LB',.25,.14),('Aurier',24,'RB',.27,.88),('Dier',15,'DMF',.40,.36),('Sissoko',17,'CMF',.44,.64),('Son',7,'LMF',.68,.14),('Dele',20,'AMF',.66,.50),('Lucas',27,'RMF',.68,.86),('Kane',10,'CF',.87,.5)]
BUX=[('Pope',1,'GK',.03,.5),('Tarkowski',5,'CB',.17,.62),('Mee',6,'CB',.17,.38),('Pieters',23,'LB',.24,.13),('Lowton',2,'RB',.24,.87),('Cork',4,'CMF',.45,.38),('Hendrick',13,'CMF',.45,.62),('McNeil',11,'LMF',.58,.12),('Brady',12,'RMF',.58,.88),('Rodriguez',19,'SS',.80,.36),('Wood',9,'CF',.86,.62)]
GR=[('FW',['Kane','Lucas','Son']),('MF',['Dele','Sissoko','Dier','Eriksen','Lo Celso','Winks']),('DF',['Alderweireld','Vertonghen','D. Sánchez','Aurier','Rose','Davies']),('GK',['Gazzaniga','Lloris'])]
STATS=[('Position','WF'),('Attack',88),('Body balance',78),('Stamina',86),('Top speed',93),('Acceleration',94),('Response',84),('Agility',89),('Dribble accuracy',88),('Dribble speed',95),('Shot accuracy',89),('Shot power',86),('Shot technique',91)]
def idle(n,yaw):
    p=Player([(0,0,0),(n/FPS+1,0,0)],fps=FPS,t1=(n-1)/FPS,h=1.83,name='SON');return p
def edit(n=int(156*K)):
    names=['S10','S27','SON'];sw=[0,int(17*K),int(31*K)];f=np.arange(n);P=[];hd=['kane']
    for j,x in enumerate(names):
        p=idle(n,0);R=p.R[:n].copy();ro=p.root[:n].copy();a=sw[j];b=sw[j+1] if j<2 else n
        # portrait turns slowly like the game's edit screen
        yaw=np.radians(np.interp(f,[a,a+22*K,a+70*K,a+125*K],[-24,-4,22,2])) if j==2 else np.radians(np.interp(f,[a,a+40*K],[-14,10]));q=np.stack([yaw*0,np.sin(yaw/2),yaw*0,np.cos(yaw/2)],1)
        from scipy.spatial.transform import Rotation as RR
        Y=RR.from_quat(q);R2=np.stack([(Y*RR.from_quat(R[:,b_])).as_quat() for b_ in range(19)],1);ro2=ro.copy();ro2[:,0]=0;ro2[:,2]=0;P.append((R2,ro2,((f>112*K)&(j==2))*1.,((f>=a)&(f<b))*1.))
    m=dict(neck=.55,w=1080,h=1920,fps=FPS,aa=1,players=player_meta(names,names),stadium=dict(kind='none',crowd={}),teams=TEAMS,back='gold',himg=['flag_kr.png'],view=[[1.,1215,870]]*n,safe=dict(top=26,bottom=870))
    infos=[dict(cm=188,age=26,foot='R',pos='CF',name='Kane',flag='en'),dict(cm=172,age=27,foot='R',pos='WF',name='Lucas',flag='br'),dict(cm=183,age=27,foot='R',pos='WF',name='Son',flag='kr')];m['lights']=[[[-.45,.55,.75],[.40,.39,.37]],[[.7,.25,.55],[.20,.20,.21]],[[.2,.6,-.7],[.25,.25,.27]],[.50,.50,.52]]
    m['hud']=[dict(type='editp',f0=0,f1=n,team=SP,infos=infos,groups=GR,keys=[[0,0],[sw[1],1],[sw[2],2]],stats=STATS,roll=sw[2],boost=dict(row=9,f0=int(80*K),f1=int(100*K),**{'from':95,'to':99}))]
    cam=np.tile([0,1.60,3.0,0,1.60,0,14.2,0.],(n,1));write('vM1',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],P,np.zeros((n,2)));print('M1',n)
def pre(n=int(92*K)):
    m=dict(w=1080,h=1920,fps=FPS,aa=1,players=[],stadium=dict(kind='none',crowd={}),teams=TEAMS,back='navy',safe=dict(top=26,bottom=870))
    s=lambda T,X,sh:dict(team=T,shape=sh,men=X)
    m['hud']=[dict(type='lineup',f0=0,f1=n,title='Pre-match menu',sides=[s(SP,SPX,'4-2-3-1'),s(BU,BUX,'4-4-2')],hero=7,fh=int(20*K),keys=[[0,3],[int(28*K),2],[int(36*K),1],[int(44*K),0]],ok=int(66*K),items=['Match start','Formation settings','Select kit','Exit'],menuTitle='7 Dec 2019   London',foot='✕ Decide     △ Back     Matchday 16')]
    cam=np.tile([0,1.6,3.0,0,1.6,0,14,0.],(n,1));write('vM2',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],[],np.zeros((n,2)));print('M2',n)
def save(n=int(150*K)):
    m=dict(w=1080,h=1920,fps=FPS,aa=1,players=[],stadium=dict(kind='none',crowd={}),teams=TEAMS,back='gold',himg=['thumb_son.png'],safe=dict(top=26,bottom=870))
    m['hud']=[dict(type='save',f0=0,f1=n,name='Goal 001  ·  Son, 2019',img='thumb_son.png',iy=.62,rows=[['Date','7 Dec 2019'],['Run','71 m in 11 s'],['Award','FIFA Puskás 2020']],ok=int(34*K),dur=int(24*K),cta=int(66*K),ask=['Rate this goal 1–99','Which goal do we load next?'])]
    import hudson;hudson.wipe(m,n,'in','SAVE GOAL')
    cam=np.tile([0,1.6,3.0,0,1.6,0,14,0.],(n,1));write('vM3',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],[],np.zeros((n,2)));print('M3',n)
if __name__=='__main__':[dict(edit=edit,pre=pre,save=save)[x]() for x in (sys.argv[1] if len(sys.argv)>1 else 'edit,pre,save').split(',')]
