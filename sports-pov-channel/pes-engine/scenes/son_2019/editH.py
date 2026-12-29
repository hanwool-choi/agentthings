"""16:9 film: the five shots of the broadcast edit in their order and exact length (949 frames at 25 per second)"""
import json,subprocess as sp,sys,os,numpy as np
from timeD import tA
P=os.getcwd();E=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ORD=[('sA',0),('sB',356),('sE',424),('sC',471),('sD',699),('',949)];T={s:f/25 for s,f in ORD};END=949/25
ev=[];e=lambda k,t,**o:ev.append(dict(k=k,t=round(float(t),3),**o))
TOU=[(12,.5),(39,.45),(67.5,.5),(89.5,.5),(114,.6),(143.5,.55),(165,.55),(172.5,.8),(215.5,.75),(262,.65),(283.5,.5),(302.5,1.25)]
for q,g in TOU:e('kick',q/25,g=g*.75)
e('oh',172/25,len=2.,g=.45);e('oh',215/25,len=2.2,g=.55);e('oh',262/25,len=1.8,g=.6);e('roar',12.,len=2.,g=.45);e('net',319.5/25,g=1.2);e('roar',317/25,len=9.,g=1.75);e('clap',330/25,len=8.,g=1.)
for q,g in TOU:
    if q>=110 and (q-110)<227:e('kick',T['sC']+(q-110)/25,g=g*.8)
e('net',T['sC']+209.5/25,g=1.1);e('oh',T['sC']+(262-110)/25,len=1.8,g=.5);e('roar',T['sC']+207/25,len=3.,g=1.);e('swish',T['sC']-.25,g=.9)
ks=np.arange(250);tt=np.array([float(tA(k)) for k in ks])
for q,g in TOU:
    if tt[0]<=q<=tt[-1]:e('kick',T['sD']+np.interp(q,tt,ks)/25,g=g*.95,slow=1.1)
e('swish',T['sD']-.2,g=.5)
calm=[[0,.9],[3,1.],[7,1.35],[10.5,1.8],[12.2,2.1],[13,2.6],[T['sB'],2.4],[T['sC'],1.5],[T['sD'],1.4],[END-1,1.2],[END,.6]]
json.dump(dict(events=ev,calm=calm),open('evH.json','w'))
if __name__=='__main__':
    sp.run(['python3',E+'/build/sound.py','sndH.wav',str(END),'evH.json'],check=True)
    if 'join' in sys.argv:
        k=[(s,2*(ORD[i+1][1]-f)) for i,(s,f) in enumerate(ORD[:-1])];fc=''.join(f'[{i}:v]tpad=stop_mode=clone:stop=4,trim=end_frame={n},setpts=N/50/TB[v{i}];' for i,(s,n) in enumerate(k))+''.join(f'[v{i}]' for i in range(5))+'concat=n=5:v=1[v]'
        sp.run(['ffmpeg','-y','-v','error']+[x for s,_ in k for x in('-i',f'ren/{s}.mkv')]+['-filter_complex',fc,'-map','[v]','-r','50','-c:v','libx264','-qp','8','-preset','veryfast','-pix_fmt','yuv444p','ren/allH.mkv'],check=True)
        sp.run(['bash',E+'/post.sh','ren/allH.mkv','sndH.wav','son_h.mp4','1920:1080'],check=True)
