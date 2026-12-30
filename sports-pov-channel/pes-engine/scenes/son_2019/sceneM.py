"""menu screens: sceneM.py [edit,pre,save] [V|H] -> M1 (edit player), M2 (pre-match menu), M3 (save screen); v = 1080x1920, s = 1920x1080"""
import sys,math;from common import *
FPS=int(os.environ.get('FPS',50));K=FPS/50
SP=dict(name='Tottenham Hotspur',crest='crest_tot.png',c1='#f2f4f8',c2='#16204f',pat='band',dot='#4aa3ff');BU=dict(name='Burnley',crest='crest_bur.png',c1='#7a1f35',c2='#8fc9e8',pat='half',dot='#ff5a4a')
TEAMS=[SP,BU];MODE=sys.argv[2] if len(sys.argv)>2 else 'V';PRE='v' if MODE=='V' else 's';SIZE=dict(w=1080,h=1920,safe=dict(top=26,bottom=870)) if MODE=='V' else dict(w=1920,h=1080)
SPX=[('Gazzaniga',22,'GK',.03,.5),('Alderweireld',4,'CB',.19,.62),('D. Sánchez',6,'CB',.17,.40),('Vertonghen',5,'LB',.25,.14),('Aurier',24,'RB',.27,.88),('Dier',15,'DMF',.40,.36),('Sissoko',17,'CMF',.44,.64),('Son',7,'LMF',.68,.14),('Dele',20,'AMF',.66,.50),('Lucas',27,'RMF',.68,.86),('Kane',10,'CF',.87,.5)]
BUX=[('Pope',1,'GK',.03,.5),('Tarkowski',5,'CB',.17,.62),('Mee',6,'CB',.17,.38),('Pieters',23,'LB',.24,.13),('Lowton',2,'RB',.24,.87),('Cork',4,'CMF',.45,.38),('Hendrick',13,'CMF',.45,.62),('McNeil',11,'LMF',.58,.12),('Brady',12,'RMF',.58,.88),('Rodriguez',19,'SS',.80,.36),('Wood',9,'CF',.86,.62)]
GR=[('FW',['Kane','Lucas','Son']),('MF',['Dele','Sissoko','Dier','Eriksen','Lo Celso','Winks']),('DF',['Alderweireld','Vertonghen','D. Sánchez','Aurier','Rose','Davies']),('GK',['Gazzaniga','Lloris'])]
STATS=[('Position','WF'),('Attack',88),('Body balance',78),('Stamina',86),('Top speed',93),('Acceleration',94),('Response',84),('Agility',89),('Dribble accuracy',88),('Dribble speed',95),('Shot accuracy',89),('Shot power',86),('Shot technique',91)]
# the same rows for the two names the cursor passes (all numbers are ours); hexagon: attack, technique, stamina, defence, strength, speed
BY=[[0,92,88,84,78,76,90,74,81,79,94,92,91],[0,82,70,78,91,92,80,90,85,90,77,79,84],[0]+[v for _,v in STATS[1:]]]
HEX=[[r[1],r[12],r[3],d,r[2],max(r[4],r[5],r[9])] for r,d in zip(BY,(48,36,45))]
def edit(n=int(156*K)):
    sw=[0,int(17*K),int(31*K)];b=dict(f0=int(80*K),f1=int(100*K),**{'from':95,'to':99})
    m=dict(**SIZE,fps=FPS,aa=1,players=[],stadium=dict(kind='none',crowd={}),teams=TEAMS,back='gold',himg=['flag_kr.png'])
    infos=[dict(cm=188,age=26,foot='R',pos='CF',name='Kane',flag='en'),dict(cm=172,age=27,foot='R',pos='WF',name='Lucas',flag='br'),dict(cm=183,age=27,foot='R',pos='WF',name='Son',flag='kr')]
    m['hud']=[dict(type='editp',f0=0,f1=n,team=SP,infos=infos,groups=GR,keys=[[0,0],[sw[1],1],[sw[2],2]],stats=STATS,roll=sw[2],boost=dict(row=9,**b),hex=HEX,statsBy=BY,hexBoost=dict(i=5,**b))]
    cam=np.tile([0,1.6,3.0,0,1.6,0,14,0.],(n,1));write(PRE+'M1',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],[],np.zeros((n,2)));print('M1',n)
def pre(n=int(92*K)):
    m=dict(**SIZE,fps=FPS,aa=1,players=[],stadium=dict(kind='none',crowd={}),teams=TEAMS,back='navy')
    s=lambda T,X,sh:dict(team=T,shape=sh,men=X)
    m['hud']=[dict(type='lineup',f0=0,f1=n,title='Pre-match menu',sides=[s(SP,SPX,'4-2-3-1'),s(BU,BUX,'4-4-2')],hero=7,fh=int(20*K),keys=[[0,3],[int(28*K),2],[int(36*K),1],[int(44*K),0]],ok=int(66*K),items=['Match start','Formation settings','Select kit','Exit'],menuTitle='7 Dec 2019   London',foot='✕ Decide     △ Back     Matchday 16')]
    cam=np.tile([0,1.6,3.0,0,1.6,0,14,0.],(n,1));write(PRE+'M2',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],[],np.zeros((n,2)));print('M2',n)
def save(n=int(150*K)):
    m=dict(**SIZE,fps=FPS,aa=1,players=[],stadium=dict(kind='none',crowd={}),teams=TEAMS,back='gold',himg=['thumb_son.png'])
    m['hud']=[dict(type='save',f0=0,f1=n,name='Goal 001  ·  Son, 2019',img='thumb_son.png',iy=.62,rows=[['Date','7 Dec 2019'],['Run','71 m in 11 s'],['Award','FIFA Puskás 2020']],ok=int(34*K),dur=int(24*K),cta=int(66*K),ask=['Rate this goal 1–99','Which goal do we load next?'])]
    import hudson;hudson.wipe(m,n,'in','SAVE GOAL')
    cam=np.tile([0,1.6,3.0,0,1.6,0,14,0.],(n,1));write(PRE+'M3',m,cam,np.tile([0,-20.,0,0,0,0,1],(n,1)),np.zeros((n,4))+[0,0,0,1],[],np.zeros((n,2)));print('M3',n)
if __name__=='__main__':[dict(edit=edit,pre=pre,save=save)[x]() for x in (sys.argv[1] if len(sys.argv)>1 else 'edit,pre,save').split(',')]
