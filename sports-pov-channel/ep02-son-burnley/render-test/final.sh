# real-time pass (frames 1-46) + slow replay of the strike built from rendered half-frames (12..33), tail at normal speed
set -e; cd "$(dirname "$0")"; rm -rf v2p vhp seq; node post/run.js v2 v2p; node post/run.js vh vhp; mkdir seq
python3 - <<'P'
import os,wave,numpy as np
n=0;fr=[]
def put(d,i,t):
    global n
    os.symlink(os.path.abspath(f'{d}/{i:03d}.png'),f'seq/{n:04d}.png');fr.append(t);n+=1
for i in range(1,47):put('v2p',i,i)
R=n
for i in range(12,34):put('v2p',i,i);put('vhp',i,i+.5)
for i in range(34,47):put('v2p',i,i)
sr=48000;N=int(n/24*sr);t=np.arange(N)/sr;g=np.random.default_rng(5);fr=np.array(fr);at=lambda k,a:next(j for j in range(a,n) if fr[j]>=k)/24
def band(lo,hi,seed):
    q=np.random.default_rng(seed).standard_normal(N);f=np.fft.rfft(q);w=np.fft.rfftfreq(N,1/sr);f[(w<lo)|(w>hi)]=0;x=np.fft.irfft(f,N);return x/np.sqrt((x**2).mean())
k1,g1,k2,g2=at(16,0),at(33,0),at(16,R),at(33,R);env=np.interp(t,[0,k1,k1+.35,g1,g1+.12,R/24-.01,R/24+.03,k2,k2+.5,g2-.05,g2+.18,n/24],[.10,.15,.09,.12,.34,.36,.08,.10,.06,.09,.40,.36]);x=(band(180,900,1)*.75+band(900,3200,2)*.30)*env*(1+.12*np.interp(t,np.arange(0,n/24+.2,.1),g.normal(0,1,int(n/2.4)+3)[:len(np.arange(0,n/24+.2,.1))]))
def hit(T,f,dec,a,noise=.25):
    i=int(T*sr);m=min(int(.35*sr),N-i);u=np.arange(m)/sr;x[i:i+m]+=a*np.sin(2*np.pi*f*u*(1-.8*u))*np.exp(-u*dec)+a*noise*g.standard_normal(m)*np.exp(-u*120)
for s in(3,9,13):hit(at(s,0),70,30,.22)
hit(k1,150,30,.75);hit(g1,95,14,.35,.6);hit(k2,95,16,.8);hit(g2,75,9,.4,.5)
x=np.tanh(x*1.1)*.9;f=int(.25*sr);x[-f:]*=np.linspace(1,0,f);w=wave.open('t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes());print('frames',n,'sec',round(n/24,2))
P
FT=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
ffmpeg -v error -y -framerate 24 -i seq/%04d.png -i t.wav -vf "scale=1080:1920:flags=lanczos,drawtext=fontfile=$FT:text='CG recreation':fontcolor=white@0.8:fontsize=30:x=42:y=60:shadowcolor=black@0.5:shadowx=1:shadowy=1,format=yuv420p" -c:v libx264 -preset medium -crf 17 -c:a aac -b:a 160k -shortest -movflags +faststart hcut.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 hcut.mp4; ffmpeg -hide_banner -i hcut.mp4 -af volumedetect -vn -f null - 2>&1 | grep -E "mean_v|max_v"
