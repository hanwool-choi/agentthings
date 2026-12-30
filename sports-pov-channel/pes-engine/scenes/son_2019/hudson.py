"""on-screen layer of the Son episode: frame-exact entries for every part"""
import numpy as np,os
from scipy.ndimage import gaussian_filter1d as G
SP=dict(name='Tottenham Hotspur',crest='crest_tot.png',c1='#f2f4f8',c2='#16204f',pat='band',dot='#4aa3ff');BU=dict(name='Burnley',crest='crest_bur.png',c1='#7a1f35',c2='#8fc9e8',pat='half',dot='#ff5a4a')
SAFE=dict(top=104,bottom=726)            # clear of the app's own buttons (512-wide grid of a 1080x1920 picture)
CLOCK=30*60+55-20/25                     # he takes the ball with 30:55 on the clock (frame 20 of the shot)
WIPE=.26   # half length of the replay wipe in seconds
def wipe(m,n,where,s='REPLAY'):w=int(round(WIPE*m['fps']));m['hud'].append(dict(type='wipe',s=s,**(dict(f0=n-w,f1=n+w) if where=='out' else dict(f0=-w,f1=w))))
def V(m):return m['h']>m['w']
def setup(m):
    m['teams']=[SP,BU];m['camx']=-1
    if V(m):m['safe']=SAFE
def run():
    z=np.load('fit_SON.npz');X=G(z['X'][:,[9,10]].mean(1),6,axis=0);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X[:,[0,2]],axis=0),axis=1))];return s-(s[605]-71.4)
def opp(t,names):
    """marker of the nearest opponent, changed at most once a second"""
    P={n:np.load(f'fit_{n}.npz') for n in names if n[0]=='B'};S=np.load('fit_SON.npz')['X'][:,9:11].mean(1);at=lambda X,g0,g:X[int(np.clip(g-g0,0,len(X)-1))];cur=None;last=-1e9;o=[]
    for i,q in enumerate(t):
        g=2*q;d={n:np.linalg.norm(at(z['X'][:,9:11].mean(1),int(z['g0']),g)-at(S,0,g)) for n,z in P.items() if int(z['g0'])<=g<=int(z['g0'])+len(z['X'])-1}
        if not d:continue
        n=min(d,key=d.get)
        if n!=cur and (cur is None or q-last>25):cur=n;last=q;o.append([i,names.index(n)])
    return o
def fr(t,x):return int(np.argmin(np.abs(np.asarray(t)-x)))
def A(m,k,t,names):
    setup(m);n=len(t);fps=m['fps'];m['hud']=[dict(type='play',f0=0,f1=n,t0=CLOCK+float(t[0])/25,rate=float((t[1]-t[0])*fps/25),half='1st',score=[2,0],cur=[[0,names.index('SON')]],opp=opp(t,names))]
    if 1:   # wide picture: date and distance stand over his name bar, clear of the runner at the top; GOAL!! between clock and score
        W=not V(m);Y=dict(tag=862,run=790,goal=128) if W else dict(tag=400,run=425,goal=440);r=np.clip(np.interp(2*np.asarray(t),np.arange(711),run()),0,71.4);m['metre']=np.round(np.where(np.asarray(t)>302.5,71.4,r),2).tolist();a,g=fr(t,64),fr(t,317.5)
        m['hud']+=[dict(type='tagline',f0=4,f1=a-6,s='7 Dec 2019  ·  2–0 up',y=Y['tag'],h=40,**(dict(a='left',x=90) if W else {})),dict(type='metre',f0=a,f1=g,y=Y['run'],max=71.4,**(dict(x=338) if W else {})),dict(type='flash',f0=g,f1=g+9,a=.55),dict(type='hook',f0=g,f1=n,s=['GOAL!!'],y=Y['goal'],h=160 if W else 190,c='#ffd24a',pop=4,**{'in':1,'out':1})]
def B(m,k):
    setup(m);n=len(k)
    m['hud']=[dict(type='scorer',f0=10,f1=n,team=0,pos='LMF',no=7,name='Son',cm=183,age=27,goals=1,**{'in':8,'out':1},y=126 if V(m) else 239)]
def E(m,k):
    setup(m);n=len(k);m['hud']=[dict(type='panel',f0=0,f1=n,score=[2,0],to=[3,0],flip=int(n*.34),scorers=[[0,"Kane 5'   Lucas 9'",'']],late=[[0,"Kane 5'   Lucas 9'   Son 32'",'']],**{'in':4,'out':1},**(dict(y=122) if V(m) else {}))]
    wipe(m,n,'out')
def C(m,k,t,names):
    setup(m);n=len(t);m['hud']=[dict(type='mark',f0=0,f1=n,text='Replay',**{'in':1,'out':1}),dict(type='rbar',f0=0,f1=n,cam='Camera 1  Broadcast',rate='x 1.0',p0=0,p1=1,**{'in':1,'out':1})]
    wipe(m,n,'in')
def D(m,k,t,names):
    setup(m);n=len(t);m['hud']=[dict(type='mark',f0=0,f1=n,text='Replay',**{'in':1,'out':1}),dict(type='rbar',f0=0,f1=n,cam='Camera 2  Close',rate='x 0.9',p0=0,p1=1,**{'in':1,'out':1})]
CAM=dict(low=('Camera 1  Pitch side','x 0.7'),chase=('Camera 2  Behind the run','x 1.0'),high=('Camera 3  High behind goal','x 1.0'),net=('Camera 4  Inside the net','x 0.4'),hook=('',''),D=('Camera 5  Broadcast',''))
def R(m,nm,t):
    setup(m);n=len(t)
    if nm=='hook':
        h=int(n*.50);y1,y2=(430,420) if V(m) else (150,160);m['hud']=[dict(type='hook',f0=0,f1=h,s=['HE WAS LOOKING','FOR A PASS.'],y=y1,h=104,slam=1,cols=['#ffffff','#ffd24a'],stag=6,pop=4,**{'in':1,'out':1}),dict(type='hook',f0=h,f1=n,s=['NOBODY','WAS FREE.'],y=y2,h=124,cols=['#ffffff','#ffd24a'],stag=5,pop=4,**{'in':1,'out':1})];return
    c,r=CAM[nm]
    if not V(m):c=f'Camera {int(c[7])+2}'+c[8:]   # cameras 1 and 2 of the wide film are the two broadcast replays
    m['hud']=[dict(type='mark',f0=0,f1=n,text='Replay',**{'in':1,'out':1}),dict(type='rbar',f0=0,f1=n,cam=c,rate=r,p0=float((t[0]-100)/230),p1=float(min(1,(t[-1]-100)/230)),**{'in':1,'out':1}),dict(type='flash',f0=0,f1=max(2,int(m['fps']*.12)),a=.5)]
    if nm=='low' and V(m):m['hud'].pop();wipe(m,n,'in')
    if nm=='net':wipe(m,n,'out','SAVE GOAL')
