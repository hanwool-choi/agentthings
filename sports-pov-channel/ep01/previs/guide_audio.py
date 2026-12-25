"""Synthetic guide track (no sampled or broadcast audio). usage: guide_audio.py out.wav"""
import sys,wave,numpy as np
sr=44100;D=21;n=sr*D;t=np.arange(n)/sr;g=np.random.default_rng(3)
def band(lo,hi):
    f=np.fft.rfft(g.standard_normal(n));w=np.fft.rfftfreq(n,1/sr);f[(w<lo)|(w>hi)]=0;x=np.fft.irfft(f,n);return x/abs(x).max()
crowd=band(180,1400);roar=band(250,2600);wind=band(80,500)
env=np.interp(t,[0,2.45,2.5,5.5,5.55,9.5,12.5,14.2,14.95,15.05,17.4,17.6,21],[.16,.2,.02,.02,.24,.4,.55,.34,.3,1,.85,.0,.0])
x=crowd*env*.5+roar*np.interp(t,[0,14.98,15.03,17.4,17.55,21],[0,0,.7,.55,0,0])*.7
def hit(at,f,dec,a):
    i=int(at*sr);m=min(int(.35*sr),n-i)
    if m>0:u=np.arange(m)/sr;x[i:i+m]+=a*np.sin(2*np.pi*f*u*(1-u))*np.exp(-u*dec)
for a,b,k in[(0,2.5,.32),(5.5,7.5,.24),(7.5,9.5,.28),(12.5,13.7,.12),(13.7,14.45,.36)]:   # footsteps on runner-mounted shots
    for s in np.arange(a+.1,b,.33):hit(s,72,26,k)
for s in(2.55,3.45,4.35,5.2):hit(s,46,12,.5);hit(s+.16,40,14,.3)       # heartbeat in freeze
for s in(.45,14.15):hit(s,170,32,.6)                                    # first touch, shot
x+=wind*np.interp(t,[0,.1,2.4,2.5,13.7,13.8,15,15.1,21],[.12,.12,.12,0,0,.18,.18,0,0])
x=np.tanh(x*1.15)*.85
w=wave.open(sys.argv[1],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes())
