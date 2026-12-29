"""Face descriptions for head2.py. Key players follow measured proportions; every one can be replaced by a generic head (--generic in the scenes)."""
X='expression/units/caucasian/'
E2=lambda n,w:{f'eyes/{s}-eye-{n}':w for s in 'lr'}
EA=lambda n,w:{f'ears/{s}-ear-{n}':w for s in 'lr'}
C2=lambda n,w:{f'cheek/{s}-cheek-{n}':w for s in 'lr'}
SMILE={X+'mouth-corner-puller':.70,X+'mouth-upward-retraction':.45,X+'mouth-open':.40,X+'eye-left-closure':.40,X+'eye-right-closure':.40,X+'nose-left-elevation':.2,X+'nose-right-elevation':.2}
SP={
'son':dict(race={'asian':.85,'caucasian':.15},skin='asi',hair=(27,25,27),tone=(216,165,133),iris=(44,27,20),detail=.7,blush=.15,bw=.0052,bk=.86,bh=-.0022,arch=.0012,slant=.0006,crease=.0078,creasek=.10,lipc=(202,120,112),lipu=.0066,lipd=.0098,fade=.09,tu=.0045,
  smile={X+'mouth-corner-puller':.85,X+'mouth-upward-retraction':.75,X+'mouth-open':.40,X+'eye-left-closure':.62,X+'eye-right-closure':.62,X+'nose-left-elevation':.3,X+'nose-right-elevation':.3},
  line=[(0,.815),(18,.815),(32,.80),(42,.765),(50,.71),(57,.655),(63,.61),(68,.56),(73,.52),(78,.55),(81,.60),(84,.615),(98,.625),(106,.55),(116,.40),(130,.25),(150,.15),(180,.11)],
  t={'head/head-rectangular':.20,'head/head-scale-horiz-incr':.08,'head/head-scale-vert-incr':.22,**EA('scale-incr',.35),**EA('wing-incr',.25),'head/head-fat-decr':.20,**E2('height1-decr',.05),**E2('height2-decr',.20),**E2('epicanthus-in',.35),**E2('scale-incr',.25),**E2('corner2-up',.15),**C2('bones-incr',.35),**C2('volume-decr',.15),
     'nose/nose-scale-vert-incr':.10,'nose/nose-width3-incr':.25,'mouth/mouth-scale-horiz-incr':.45,'chin/chin-width-decr':.10,'chin/chin-height-incr':.30,'chin/chin-bones-incr':.35},
  hs=dict(side=.0042,p0=30,p1=46,mid=.020,top=.025,quiff=.010,lump=.16,sweep=.45,fwd=.65,flow=(1.,.25),tufts=110,tl=.026,tw=.012,lift=.40,tj=9.5,tmax=58,edge=.25,fringe=.03,jag=.012,sheen=.30)),
}

# supporting cast: free, plausible faces that only follow what the wide shot shows (skin, hair colour, beard); not portraits
HS=lambda **k:{**dict(side=.0040,p0=30,p1=48,mid=.012,top=.016,quiff=.004,lump=.14,sweep=.30,fwd=.45,flow=(1.,.25),tufts=80,tl=.020,tw=.010,lift=.35,tj=9.5,tmax=58,edge=.25,fringe=.0,jag=.012,sheen=.22),**k}
LN=[(0,.815),(18,.815),(32,.80),(42,.765),(50,.71),(57,.655),(63,.61),(68,.56),(73,.52),(78,.54),(82,.57),(90,.56),(98,.52),(106,.46),(116,.38),(130,.25),(150,.15),(180,.11)]
# cropped at the back and sides
LNS=[(0,.815),(18,.815),(32,.80),(42,.765),(50,.71),(57,.655),(63,.61),(68,.58),(73,.55),(78,.56),(90,.58),(100,.55),(116,.47),(130,.40),(150,.35),(180,.33)]
def cau(hair,tone,t={},hs={},**k):
    return dict(race={'caucasian':1.},skin='cau',hair=hair,tone=tone,shut=1,smile={X+'mouth-corner-puller':.35,X+'eye-left-closure':.15,X+'eye-right-closure':.15},line=LN,iris=(46,42,36),detail=.7,blush=.20,bw=.0048,bk=.62,crease=.0086,creasek=.18,lipc=(196,116,108),lipu=.0058,lipd=.0088,fade=.09,tu=.004,t=dict(t),hs=HS(**hs),**k)
SP.update(
 b2=cau((58,42,32),(224,176,150),{'head/head-rectangular':.30,'chin/chin-width-incr':.20},dict(quiff=.010,top=.020),stub=.35),
 b5=cau((34,27,24),(216,168,142),{'head/head-oval':.35,'nose/nose-scale-vert-incr':.20},dict(quiff=.014,top=.020,sweep=-.35,side=.0022,mid=.0075),stub=.65),
 b12=cau((40,32,28),(226,180,154),{'head/head-round':.35,**E2('scale-incr',.1)},dict(top=.015,quiff=.008,side=.0026,mid=.008),stub=.95),
 b13=cau((66,48,36),(228,180,154),{'head/head-triangular':.30,'nose/nose-width3-incr':.20},dict(quiff=.004,side=.0085,mid=.014,top=.017,lump=.07,sheen=.12),stub=.30),
 b23=cau((44,34,30),(214,166,140),{'head/head-square':.35,'chin/chin-height-incr':.25},dict(quiff=.007,sweep=.1),stub=.55),
 b6=cau((178,146,106),(236,186,160),{'head/head-rectangular':.40,'chin/chin-bones-incr':.30},dict(top=.015,quiff=.006,side=.0024,mid=.007),stub=.30),
 b4=cau((48,38,32),(222,174,148),{'head/head-square':.25},dict(top=.010,mid=.008)),
 bgk=cau((62,44,34),(224,176,148),{'head/head-oval':.30,'nose/nose-scale-vert-incr':.15},dict(quiff=.012,top=.022),stub=.30),
 ref=cau((70,58,50),(218,170,146),{'head/head-round':.20},dict(top=.008,mid=.006,quiff=.0,tufts=30)),
 s20=cau((40,32,28),(222,176,150),{'head/head-oval':.25},dict(quiff=.010)),
 s10=cau((150,110,70),(232,182,154),{'head/head-rectangular':.25},dict(quiff=.008)),
 s27=dict(race={'african':.55,'caucasian':.45},skin='afr',shut=1,smile={X+'mouth-corner-puller':.35},line=LN,hair=(74,54,45),tone=(176,124,94),iris=(40,26,20),detail=.7,blush=.05,bw=.0050,bk=.80,crease=.0084,creasek=.18,lipc=(128,74,64),lipu=.0074,lipd=.0104,fade=.05,tu=.004,scalp=.55,stub=.55,t={'head/head-oval':.30,'nose/nose-width3-incr':.30},hs=HS(top=.0016,mid=.0014,side=.0012,quiff=0,tufts=0,lump=.02,sheen=.05)),
)

import copy
for k_ in('b5','b12','b6','b2','b23','b4'):SP[k_]['line']=LNS
for k_,b_,ch in(('fan1','b4',dict(race={'asian':1.},skin='asi',hair=(26,24,26),tone=(222,176,146),iris=(40,28,22),t={'head/head-round':.35})),('fan2','s27',dict(race={'african':1.},t={'head/head-oval':.1,'nose/nose-width3-incr':.4},tone=(104,70,52))),('fan3','ref',dict(t={'head/head-round':.6},tone=(226,170,146)))):SP[k_]=dict(copy.deepcopy(SP[b_]),**ch)

for k_ in('fan1','fan2','fan3','s20','s27','s10','b12','b23','b6'):SP[k_].update({'open':1,'tu':.0035,'tl':.0075});SP[k_].pop('smile',None)

for k_ in SP:
    if SP[k_].get('open'):SP[k_]['eyes']=.45

SP['son']['eyes']=.62;SP['son']['lift']=.0030
