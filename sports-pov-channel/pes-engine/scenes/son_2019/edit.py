"""timeline of the vertical film, its sound events and the final join"""
import json,subprocess as sp,sys,os
P=os.getcwd();E=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../..');ORD=['vR_hook','vM1','vM2','vA','vB','vE','vR_low','vR_chase','vR_high','vR_net','vM3']
T={};t=0.
for s in ORD:n=json.load(open(f'{P}/{s}.json'))['n'];T[s]=t;t+=n/50
END=t;ev=[];e=lambda k,t,**o:ev.append(dict(k=k,t=round(t,3),**o))
TOU=[(12,.5),(39,.45),(67.5,.5),(89.5,.5),(114,.6),(143.5,.55),(165,.55),(172.5,.8),(215.5,.75),(262,.65),(283.5,.5),(302.5,1.25)]
# hook
e('boom',.02,g=.8);e('boom',T['vR_hook']+.85,g=1.0);e('swish',T['vM1']-.22,g=.7)
# menus
m=T['vM1'];e('music',m,len=T['vA']-m-.12,g=.85)
for f in(17,31):e('tick',m+f/50,f=1320,g=1.)
e('rise',m+80/50,len=.42);e('ok',m+100/50,g=1.1);e('boom',m+100/50,g=.55)
m=T['vM2']
for f in(28,36,44):e('tick',m+f/50,g=1.)
e('ok',m+66/50,g=1.3);e('swish',T['vA']-.25,g=.7);e('whistle',T['vA']+.05,len=.35,g=.0)
# match
m=T['vA']
for q,g in TOU:e('kick',m+q/25,g=g*.75)
e('oh',m+172/25,len=2.0,g=.45);e('oh',m+215/25,len=2.2,g=.55);e('oh',m+262/25,len=1.8,g=.6);e('roar',m+300/25,len=2.0,g=.45)
e('net',m+319.5/25,g=1.2);e('roar',m+317/25,len=9.,g=1.75);e('boom',m+317.5/25,g=.8);e('clap',m+330/25,len=8.,g=1.)
e('tick',T['vB']+.22,f=990,g=.8);e('ok',T['vE']+.63,g=1.2);e('swish',T['vR_low']-.28,g=1.1)
# replays (time runs at their own rate)
def rep(s,a,r,g=1.):
    for q,w in TOU:
        x=(q-a)/25/r;n=json.load(open(f'{P}/{s}.json'))['n']/50
        if 0<=x<n:e('kick',T[s]+x,g=w*g,slow=round(1/r,2))
rep('vR_low',106,.70);rep('vR_chase',206,1.05,.8);rep('vR_high',262,1.,.8);rep('vR_net',291,.42,1.2)
for s in('vR_chase','vR_high','vR_net'):e('swish',T[s]-.12,g=.5)
e('net',T['vR_high']+(319.5-262)/25,g=.9);e('net',T['vR_net']+(320-291)/25/.42,g=1.5,slow=2.);e('boom',T['vR_net']+(302.5-291)/25/.42,g=.7);e('oh',T['vR_chase']+1.5,len=2.5,g=.5);e('roar',T['vR_net']+(317-291)/25/.42-.1,len=3.,g=1.)
e('swish',T['vM3']-.28,g=1.1)
m=T['vM3'];e('music',m+.1,len=END-m-.1,g=.75,bar0=1);e('ok',m+34/50,g=1.2);e('save',m+66/50,g=1.2);e('tick',m+66/50,f=1760,g=.6)
a=T['vA'];calm=[[0,.9],[1.6,.9],[1.9,.22],[a-.1,.22],[a+.1,.9],[a+3,1.0],[a+7,1.35],[a+10.5,1.8],[a+12.2,2.1],[a+13,2.6],[T['vB'],2.4],[T['vR_low'],1.5],[T['vR_chase']+3,1.5],[T['vR_net']+3,1.4],[T['vM3']-.1,1.1],[T['vM3']+.3,.25],[END,.2]]
json.dump(dict(events=ev,calm=calm),open(f'{P}/ev.json','w'));print('length',round(END,2),{k:round(v,2) for k,v in T.items()})
if __name__=='__main__':
    sp.run(['python3',E+'/build/sound.py',P+'/snd.wav',str(END),P+'/ev.json'],check=True)
    if 'join' in sys.argv:
        open(P+'/ren/all.txt','w').write(''.join(f"file '{s}.mkv'\n" for s in ORD));sp.run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',P+'/ren/all.txt','-c','copy',P+'/ren/all.mkv'],check=True)
        sp.run(['bash',E+'/post.sh',P+'/ren/all.mkv',P+'/snd.wav',P+'/son_v.mp4'],check=True)
