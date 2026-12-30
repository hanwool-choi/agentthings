"""timeline, sound events and final join: edit.py [V|H] [join]   the wide film has the same parts plus the two broadcast replays of the original"""
import json,subprocess as sp,sys,os,numpy as np
P=os.getcwd();E=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');H='H' in sys.argv;p_='s' if H else 'v';ORD=['R_hook','M1','M2','A','B','E']+(['C','D'] if H else [])+['R_low','R_chase','R_high','R_net','M3']
T={};t=0.
for s in ORD:n=json.load(open(f'{P}/{p_}{s}.json'))['n'];T[s]=t;t+=n/50
END=t;ev=[];e=lambda k,t,**o:ev.append(dict(k=k,t=round(t,3),**o))
TOU=[(12,.5),(39,.45),(67.5,.5),(89.5,.5),(114,.6),(143.5,.55),(165,.55),(172.5,.8),(215.5,.75),(262,.65),(283.5,.5),(302.5,1.25)]
# hook
e('boom',.02,g=.8);e('boom',T['R_hook']+.85,g=1.0);e('swish',T['M1']-.22,g=.7)
# menus
m=T['M1'];e('music',m,len=T['A']-m-.12,g=.85)
for f in(17,31):e('tick',m+f/50,f=1320,g=1.)
e('rise',m+80/50,len=.42);e('ok',m+100/50,g=1.1);e('boom',m+100/50,g=.55)
m=T['M2']
for f in(28,36,44):e('tick',m+f/50,g=1.)
e('ok',m+66/50,g=1.3);e('swish',T['A']-.25,g=.7);e('whistle',T['A']+.05,len=.35,g=.0)
# match
m=T['A']
for q,g in TOU:e('kick',m+q/25,g=g*.75)
e('oh',m+172/25,len=2.0,g=.45);e('oh',m+215/25,len=2.2,g=.55);e('oh',m+262/25,len=1.8,g=.6);e('roar',m+300/25,len=2.0,g=.45)
e('net',m+319.5/25,g=1.2);e('roar',m+317/25,len=9.,g=1.75);e('boom',m+317.5/25,g=.8);e('clap',m+330/25,len=8.,g=1.)
e('tick',T['B']+.22,f=990,g=.8);e('ok',T['E']+.63,g=1.2);e('swish',T['C' if H else 'R_low']-.28,g=1.1)
# replays (time runs at their own rate)
def rep(s,a,r,g=1.):
    for q,w in TOU:
        x=(q-a)/25/r;n=json.load(open(f'{P}/{p_}{s}.json'))['n']/50
        if 0<=x<n:e('kick',T[s]+x,g=w*g,slow=round(1/r,2))
rep('R_low',106,.70);rep('R_chase',206,1.05,.8);rep('R_high',262,1.,.8);rep('R_net',291,.42,1.2)
if H:
    from timeD import tA
    for q,g in TOU:
        if 110<=q<337:e('kick',T['C']+(q-110)/25,g=g*.8)
    e('net',T['C']+209.5/25,g=1.1);e('oh',T['C']+(262-110)/25,len=1.8,g=.5);e('roar',T['C']+207/25,len=3.,g=1.)
    ks=np.arange(250);tt=np.array([float(tA(k)) for k in ks])
    for q,g in TOU:
        if tt[0]<=q<=tt[-1]:e('kick',T['D']+np.interp(q,tt,ks)/25,g=g*.95,slow=1.1)
    for s in('D','R_low'):e('swish',T[s]-.2,g=.5)
for s in('R_chase','R_high','R_net'):e('swish',T[s]-.12,g=.5)
e('net',T['R_high']+(319.5-262)/25,g=.9);e('net',T['R_net']+(320-291)/25/.42,g=1.5,slow=2.);e('boom',T['R_net']+(302.5-291)/25/.42,g=.7);e('oh',T['R_chase']+1.5,len=2.5,g=.5);e('roar',T['R_net']+(317-291)/25/.42-.1,len=3.,g=1.)
e('swish',T['M3']-.28,g=1.1)
m=T['M3'];e('music',m+.1,len=END-m-.1,g=.75,bar0=1);e('ok',m+34/50,g=1.2);e('save',m+66/50,g=1.2);e('tick',m+66/50,f=1760,g=.6)
a=T['A'];calm=[[0,.9],[1.6,.9],[1.9,.22],[a-.1,.22],[a+.1,.9],[a+3,1.0],[a+7,1.35],[a+10.5,1.8],[a+12.2,2.1],[a+13,2.6],[T['B'],2.4],[T['C' if H else 'R_low'],1.5],[T['R_chase']+3,1.5],[T['R_net']+3,1.4],[T['M3']-.1,1.1],[T['M3']+.3,.25],[END,.2]]
json.dump(dict(events=ev,calm=calm),open(f'{P}/ev{p_}.json','w'));print('length',round(END,2),{k:round(v,2) for k,v in T.items()})
if __name__=='__main__':
    sp.run(['python3',E+'/build/sound.py',P+f'/snd{p_}.wav',str(END),P+f'/ev{p_}.json'],check=True)
    if 'join' in sys.argv:
        open(P+'/ren/all'+p_+'.txt','w').write(''.join(f"file '{p_}{s}.mkv'\n" for s in ORD));sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',P+'/ren/all'+p_+'.txt','-c','copy',P+'/ren/all'+p_+'.mkv'],check=True)
        sp.run(['bash',E+'/post.sh',P+'/ren/all'+p_+'.mkv',P+f'/snd{p_}.wav',P+('/son_h.mp4' if H else '/son_v.mp4')]+(['1920:1080'] if H else []),check=True)
