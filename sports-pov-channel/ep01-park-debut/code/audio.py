"""Synthetic stereo match sound locked to act.edl(): voiced crowd, steps, touches, strike, net, slow-motion bed."""
import numpy as np,wave,sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import act
sr=48000;ED=act.edl();n=len(ED);N=n*sr//24;t=np.arange(N)/sr;src=np.array([e[1] for e in ED]);cam=np.array([e[0] for e in ED]);cuts=[i for i in range(1,n) if cam[i]!=cam[i-1]];a0,a1=cuts[0],cuts[1]
def out(f,part):
    idx=np.arange(0,a0) if part==0 else np.arange(a0,a1) if part==1 else np.arange(a1,n);return (idx[0]+np.interp(f,src[idx],np.arange(len(idx))))/24
def filt(x,H):F=np.fft.rfft(x);w=np.fft.rfftfreq(len(x),1/sr);return np.fft.irfft(F*H(w),len(x))
form=lambda w,fs:sum(g*np.exp(-.5*((w-f)/b)**2) for f,b,g in fs)+.004
AH=[(720,130,1.),(1150,170,.7),(2550,320,.28),(3500,500,.12)];OH=[(480,110,1.),(860,130,.6),(2450,300,.15)];EH=[(620,120,1.),(1750,220,.6),(2600,320,.35)]
def norm(x):return x/np.sqrt((x**2).mean()+1e-12)
def voices(k,seed,shape,glide,rate):
    """k voices: saw-like pulse trains, wandering pitch, syllable gating; summed then vowel-filtered"""
    r=np.random.default_rng(seed);x=np.zeros(N);m=int(t[-1]*6)+4;tt=np.linspace(0,t[-1],m)
    for i in range(k):
        f0=r.choice([r.normal(150,28),r.normal(235,40)],p=[.78,.22])*glide(t+r.normal(0,.12));wob=np.interp(t,tt,np.cumsum(r.normal(0,.018,m)));ph=np.cumsum(f0*np.exp(np.clip(wob,-.3,.3)))/sr+r.random();s=(ph%1)-.5
        q=np.interp(t,np.linspace(0,t[-1],int(t[-1]*rate)+3),np.clip(r.normal(.55,.5,int(t[-1]*rate)+3),0,None));x+=s*q*r.lognormal(0,.6)
    return norm(filt(x,lambda w:form(w,shape)*(w>90)))
tg=out(act.GOAL,0);rise=lambda u:1+.42*np.interp(u,[0,tg-.9,tg+.05,tg+.7,a0/24,a1/24,a1/24+2,16],[0,.05,.55,1,.8,.7,.5,.4])
noise=lambda s,H:norm(filt(np.random.default_rng(s).standard_normal(N),H))
def side(s):
    mur=.62*voices(46,s,OH,lambda u:1+0*u,2.6)+.5*noise(s+1,lambda w:form(w,OH)*(w>120));roar=.75*voices(90,s+2,AH,rise,1.2)+.42*voices(50,s+3,EH,rise,2.4)+.62*noise(s+4,lambda w:(form(w,AH)+.10*np.exp(-((w-3600)/2200)**2))*(w>150))
    clap=np.zeros(N);r=np.random.default_rng(s+5);c=(r.random(9000)*N).astype(int);np.add.at(clap,c,r.normal(0,1,9000));clap=norm(filt(clap,lambda w:np.exp(-((w-1900)/1100)**2)))
    e_m=np.interp(t,[0,.8,2.6,4.2,tg-.3,tg,16],[.16,.17,.18,.23,.26,.10,.08]);e_r=np.interp(t,[0,3.2,5.2,tg-.05,tg+.10,tg+.5,a0/24,a0/24+.12,a1/24-.35,a1/24,a1/24+.4,12.2,13.4,16],[0,.015,.09,.13,.40,.52,.52,.10,.13,.50,.56,.46,.50,.42]);return mur*e_m+roar*e_r+clap*np.interp(t,[0,a1/24,a1/24+.8,16],[0,0,.05,.09])
L=side(10);R=side(60);M=np.zeros((2,N))+0.;M[0]=.80*L+.20*R;M[1]=.80*R+.20*L
g=np.random.default_rng(3)
def hit(T,f,dec,a,ns=.25,hp=200,pan=0.,glide=.8,dur=.5):
    i=int(T*sr)
    if i<0 or i>=N-10:return
    m=min(int(dur*sr),N-i);u=np.arange(m)/sr;b=np.sin(2*np.pi*f*u*(1-glide*np.minimum(u,.3)))*np.exp(-u*dec);k=g.standard_normal(m)*np.exp(-u*dec*4)
    k=k-np.convolve(k,np.ones(9)/9,'same') if hp>400 else k;s=a*(b+ns*k);M[0,i:i+m]+=s*(1-max(0,pan));M[1,i:i+m]+=s*(1+min(0,pan))
def swish(T,a,d=.45,f=3200):
    i=int(T*sr);m=min(int(d*sr),N-i);u=np.arange(m)/sr;k=g.standard_normal(m);F=np.fft.rfft(k);w=np.fft.rfftfreq(m,1/sr);k=np.fft.irfft(F*np.exp(-((w-f)/1700)**2),m);k/=k.std();s=a*k*np.minimum(1,u*60)*np.exp(-u*9);M[:,i:i+m]+=s
H=act.A['hero']                                                                # footfalls at contact phase of either leg, louder with pace
for j in range(1,len(H.t)):
    if np.floor(H.ph[j]*2)!=np.floor(H.ph[j-1]*2) and H.sp[j]>1.2:
        f=H.t[j];p=0 if f<176 else 2 if f>=178 else None
        if p is not None and not(27<f<43 or 227<f<247) and (p==2 or f>=14):hit(out(f,p),66,34,.050+.020*H.sp[j],.55,300,.25*(-1)**j)
hit(out(act.HEAD,0),165,30,.62,.30)                                            # header, contest, touches
for f,a in((54,.22),(62,.16),(70,.24),(act.PICK,.30),(108,.26),(126,.27)):hit(out(f,0),130,34,a,.35)
for f,a in((57,.12),(66,.14)):hit(out(f,0),60,20,a,.5)
hit(out(act.SHOT,0),118,17,1.0,.35);hit(out(act.SHOT,0),240,40,.35,.6,500);swish(out(act.GOAL,0)+.05,.13);swish(out(142,0),.10,.5,1500)
# slow motion bed
T0=a0/24;T1=a1/24;hit(out(act.SHOT,1),52,5.,.85,.10,200,0,.4,1.4);u=np.clip((t-T0)/(T1-T0),0,1);on=((t>=T0)&(t<T1)).astype(float);env=on*np.sin(np.pi*u)**.7;wh=noise(90,lambda w:np.exp(-((w-420)/260)**2));wl=norm(np.sin(2*np.pi*np.cumsum(np.interp(t,[T0,T1],[46,34]))/sr));tp=out(155.6,1);M+=env*(.10*wh*(1+2.2*np.exp(-((t-tp)/.20)**2))+.12*wl)
for k in(0,1,2):hit(T0+.35+k*.72,48,13,.42,.03);hit(T0+.53+k*.72,44,15,.26,.03)
swish(out(act.GOAL+1.2,1),.30,.9,2100)
for f,p,fr,a in((228,2,70,.18),(247,2,56,.55),(259,2,85,.42),(297,2,80,.22)):hit(out(f,p),fr,18,a,.4)
# breath
for k in range(26):
    T=1.4+k*.60
    if T0-.1<T<T1 or T>15.4:continue
    i=int(T*sr);m=int(.26*sr);q=g.standard_normal(m);F=np.fft.rfft(q);w=np.fft.rfftfreq(m,1/sr);q=np.fft.irfft(F*(np.exp(-((w-1500)/900)**2)),m);q/=q.std();M[:,i:i+m]+=.020*q*np.sin(np.pi*np.arange(m)/m)**2
M=np.tanh(M*1.05)*.93;f=int(.35*sr);M[:,-f:]*=np.linspace(1,0,f)**.7;M[:,:480]*=np.linspace(0,1,480);w=wave.open(sys.argv[1] if len(sys.argv)>1 else 'ep.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((M.T*32767).astype('<i2').tobytes())
for a,b in((0,2),(4,5.4),(6.1,6.7),(7,9),(9.6,12),(13,16)):q=M[:,int(a*sr):int(b*sr)];print(a,b,'rms dB',round(20*np.log10(np.sqrt((q**2).mean())),1),'peak',round(abs(q).max(),2))
