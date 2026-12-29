"""Original stadium sound, synthesised: crowd bed, roar, kicks, net, whistle, replay whoosh, menu ticks. usage: sound.py out.wav seconds events.json
events: [{"t":seconds,"k":"kick|header|net|roar|oh|whistle|swish|tick|bounce|clap","g":gain}] ; "calm":[[t,level],...] crowd bed level"""
import sys,json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000;rng=np.random.default_rng(7)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=SR,output='sos'),x);hp=lambda x,a,o=2:sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def env(n,a,d):t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-np.maximum(t-a,0)/d)
def voices(n,f0,k,vow,glide=0.,sp=.10):
    """many people holding a vowel: detuned pulse sources through two formants"""
    t=np.arange(n)/SR;o=np.zeros(n)
    for _ in range(k):
        f=f0*2**rng.normal(0,sp*2.4)*(1+glide*np.clip(t/(n/SR),0,1))*(1+.012*np.sin(2*np.pi*rng.uniform(4,6.5)*t+rng.uniform(0,6)));ph=np.cumsum(f)/SR+rng.random();x=(ph%1)*2-1;st=rng.uniform(0,.35);w=np.clip((t-st)/.18,0,1)*np.clip((n/SR*rng.uniform(.6,1.05)-t)/.7,0,1);o+=x*w
    o/=np.sqrt(k);return sum(bp(o,c*.82,c*1.2)*g for c,g in vow)
AH=[(720,1.),(1180,.8),(2600,.25)];OH=[(480,1.),(860,.7),(2400,.12)]
def rev(x,T=1.5,mix=.35):
    n=int(T*SR);r=rng.normal(size=(2,n))*np.exp(-np.arange(n)/SR/(T/5));r=np.stack([lp(q,3800) for q in r]);r/=np.sqrt((r**2).sum(1))[:,None];return np.stack([x[i]+mix*fftconvolve(x[i],r[i])[:x.shape[1]] for i in(0,1)])
def bed(n):
    o=[]
    for c in(0,1):
        w=rng.normal(size=n);x=bp(w,250,1000)*1.+bp(rng.normal(size=n),900,2600)*.35;m=lp(rng.normal(size=n),.9,1);m/=m.std();b=lp(rng.normal(size=n),7,1);b/=b.std();x*=(1+.20*m+.12*b);o.append(x/x.std())
    return np.array(o)
def groove(L,bpm=122,bar0=0):
    """original menu loop: four-on-the-floor, off-beat hats, plucked bass, two-chord stabs"""
    n=int(L*SR);o=np.zeros((2,n+SR));b=60/bpm;r=np.random.default_rng(11);hz=lambda m:440*2**((m-69)/12)
    def put(x,t,g,p=0.):
        i=int(t*SR)
        if i<n:m=min(len(x),o.shape[1]-i);o[0,i:i+m]+=x[:m]*g*(1-max(0,p));o[1,i:i+m]+=x[:m]*g*(1+min(0,p))
    T=lambda d:np.arange(int(d*SR))/SR;saw=lambda f,t:2*((f*t)%1)-1
    kick=np.sin(2*np.pi*(46*T(.28)+70*(1-np.exp(-T(.28)*38))/38))*np.exp(-T(.28)*11);hat=hp(r.normal(size=int(.06*SR)),7000)*np.exp(-T(.06)*70);snr=bp(r.normal(size=int(.2*SR)),900,6000)*np.exp(-T(.2)*20)+.4*np.sin(2*np.pi*190*T(.2))*np.exp(-T(.2)*28)
    bass=[(0,40),(.75,40),(1.5,43),(2.,45),(2.75,45),(3.25,47),(3.5,38)];ch=[[64,67,71,74,78],[61,67,69,73,76]]
    for k in range(int(L/b)+1):
        q=k+bar0*4;t=k*b;put(kick,t,.95);put(hat,t+b/2,.30,.25);put(hat,t+b/4,.10,-.3);put(hat,t+3*b/4,.13,-.3)
        if q%4 in(1,3):put(snr,t,.42)
    for bar in range(int(L/b/4)+1):
        for a,m in bass:x=T(.30);f=hz(m);put(lp((saw(f,x)+.5*saw(f*1.005,x))*np.exp(-x*7),760),(bar*4+a)*b,.55)
        for a in(.5,1.75,2.5,3.75):
            x=T(.34)
            for i,m in enumerate(ch[(bar+bar0)%2]):f=hz(m);put(lp(saw(f,x)*np.exp(-x*12),2600),(bar*4+a)*b,.085,(i-2)*.25)
    w=int(.02*SR);o=o[:,:n];o[:,-w:]*=np.linspace(1,0,w);return np.tanh(o*1.1)
def make(sec,ev,calm):
    n=int(sec*SR);t=np.arange(n)/SR;lv=np.interp(t,*zip(*calm));y=bed(n)*.055*lv
    mur=np.stack([voices(n,150,26,OH,0,.16),voices(n,170,26,OH,0,.16)]);y+=mur/mur.std()*.020*lv
    dry=np.zeros((2,n))
    def add(x,at,g,pan=0.):
        i=int(at*SR);x=np.atleast_2d(x);x=np.repeat(x,2,0) if len(x)==1 else x;m=min(x.shape[1],n-i)
        if m>0:dry[0,i:i+m]+=x[0,:m]*g*(1-max(0,pan));dry[1,i:i+m]+=x[1,:m]*g*(1+min(0,pan))
    for e in ev:
        k,at,g=e['k'],e['t'],e.get('g',1.);sl=e.get('slow',1.)
        if k in('kick','header','bounce'):
            m=int(.30*SR*sl);tt=np.arange(m)/SR/sl;f={'kick':105,'header':150,'bounce':85}[k];x=np.sin(2*np.pi*(f*tt/sl+38/sl*(1-np.exp(-tt*45))/45*4))*np.exp(-tt*26)+bp(rng.normal(size=m),700/sl,3800/sl)*np.exp(-tt*110)*(1.1 if k=='kick' else .5);add(x,at,.62*g)
        elif k=='net':m=int(.7*SR*sl);tt=np.arange(m)/SR/sl;x=bp(rng.normal(size=m),1800/sl,7500/sl)*(np.exp(-tt*9)*(1-np.exp(-tt*90)))*(1+.5*np.sin(2*np.pi*31*tt));add(x,at,.42*g)
        elif k in('roar','oh'):
            L=e.get('len',5.);m=int(L*SR);x=np.stack([voices(m,215,46,AH if k=='roar' else OH,.10 if k=='roar' else -.25,.15) for _ in(0,1)]);x/=x.std();ns=np.stack([bp(rng.normal(size=m),500,3600) for _ in(0,1)]);ns/=ns.std();a=env(m,.22 if k=='roar' else .15,L*.42)*np.clip((m-np.arange(m))/SR/.8,0,1);add((x*.6+ns*.55)*a,at,.17*g)
        elif k=='whistle':
            m=int(e.get('len',.55)*SR);tt=np.arange(m)/SR;tr=np.sign(np.sin(2*np.pi*34*tt))*.5+.5;x=(np.sin(2*np.pi*2830*tt)+.7*np.sin(2*np.pi*3010*tt)+.12*rng.normal(size=m))*(.55+.45*lp(tr,300))*np.clip(tt/.015,0,1)*np.clip((m/SR-tt)/.05,0,1);add(x,at,.055*g)
        elif k=='swish':
            m=int(.55*SR);tt=np.arange(m)/m;x=np.zeros(m);w=rng.normal(size=m)
            for a in range(8):s=slice(a*m//8,(a+1)*m//8);c=500+2600*np.sin(np.pi*(a+.5)/8);x[s]=bp(w,c*.7,c*1.4)[s]
            x=lp(x,6000)*np.sin(np.pi*tt)**1.5;add(np.stack([x*(1-tt*.7),x*(.3+tt*.7)]),at,.16*g)
        elif k=='tick':m=int(.09*SR);tt=np.arange(m)/SR;x=(np.sin(2*np.pi*e.get('f',1320)*tt)+.4*np.sin(2*np.pi*2*e.get('f',1320)*tt))*np.exp(-tt*48);add(x,at,.10*g)
        elif k=='ok':m=int(.22*SR);tt=np.arange(m)/SR;x=sum(np.sin(2*np.pi*f*np.maximum(tt-o,0))*np.exp(-np.maximum(tt-o,0)*20)*(tt>=o) for f,o in((1175,0),(1760,.055)));add(x,at,.10*g)
        elif k=='rise':
            L=e.get('len',.4);m=int(L*SR);tt=np.arange(m)/SR;st=np.floor(tt/L*9);x=np.sign(np.sin(2*np.pi*np.cumsum(520*2**(st*2/12))/SR))*.35*(1-.6*((tt/L*9)%1));add(lp(x,5200),at,.09*g)
        elif k=='boom':m=int(1.3*SR);tt=np.arange(m)/SR;x=np.sin(2*np.pi*(34*tt+30*(1-np.exp(-tt*16))/16*2.4))*np.exp(-tt*3.6)+bp(rng.normal(size=m),90,1400)*np.exp(-tt*17)*.6;add(x,at,.46*g)
        elif k=='save':
            for i,f in enumerate((784,988,1175,1568)):m=int(.5*SR);tt=np.arange(m)/SR;add(np.sin(2*np.pi*f*tt)*np.exp(-tt*9)*np.clip(tt/.004,0,1),at+i*.075,.075*g)
        elif k=='music':add(groove(e['len'],e.get('bpm',122),e.get('bar0',0)),at,.44*g)
        elif k=='clap':
            L=e.get('len',4.);m=int(L*SR);x=np.zeros((2,m))
            for _ in range(int(L*170)):
                i=rng.integers(0,m-2400);c=bp(rng.normal(size=1600),900,3200)*np.exp(-np.arange(1600)/260);p=rng.random();x[0,i:i+1600]+=c*p;x[1,i:i+1600]+=c*(1-p)
            add(x*env(m,.6,L*.6),at,.030*g)
    y=y+rev(dry);y=np.tanh(y*1.25);f=int(.05*SR);y[:,:f]*=np.linspace(0,1,f);f=int(.5*SR);y[:,-f:]*=np.linspace(1,0,f)**1.5;return y/np.abs(y).max()*.86
if __name__=='__main__':
    d=json.load(open(sys.argv[3]));y=make(float(sys.argv[2]),d['events'],d['calm']);wavfile.write(sys.argv[1],SR,(y.T*32767).astype('i2'));print('peak',np.abs(y).max().round(2),'rms',np.sqrt((y**2).mean()).round(3))
