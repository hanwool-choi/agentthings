set -e; cd "$(dirname "$0")"
python3 - <<'P'
import wave,numpy as np
sr=44100;D=46/24*3;n=int(sr*D);t=np.arange(n)/sr;g=np.random.default_rng(5)
def band(lo,hi):
    f=np.fft.rfft(g.standard_normal(n));w=np.fft.rfftfreq(n,1/sr);f[(w<lo)|(w>hi)]=0;x=np.fft.irfft(f,n);return x/abs(x).max()
R=46/24;x=band(200,1500)*np.interp(t,[0,.6,1.4,1.62,R,R+.01,R+1.3,R+3,D],[.22,.32,.45,.9,.95,.22,.34,.9,.7])*.6
def hit(at,f,dec,a):
    i=int(at*sr);m=min(int(.3*sr),n-i);u=np.arange(m)/sr;x[i:i+m]+=a*np.sin(2*np.pi*f*u*(1-u))*np.exp(-u*dec)+a*.25*g.standard_normal(m)*np.exp(-u*90)
for s in(.02,.27,.42,.56):hit(s,75,28,.3);hit(R+2*s,60,18,.25)
hit(15/24,165,30,.8);hit(R+30/24,110,16,.8)
x=np.tanh(x)*.85;w=wave.open('t.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((x*32767).astype('<i2').tobytes())
P
FT=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
rm -rf v2p; node post/run.js v2 v2p
L="drawtext=fontfile=$FT:text='CG recreation':fontcolor=white@0.8:fontsize=21:x=28:y=40:shadowcolor=black@0.5:shadowx=1:shadowy=1"
ffmpeg -v error -y -framerate 24 -start_number 1 -i v2p/%03d.png -framerate 24 -start_number 1 -i v2p/%03d.png -i t.wav -filter_complex "[1]minterpolate=fps=48:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,setpts=2*PTS,fps=24[b];[0][b]concat=n=2:v=1,$L,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset slow -crf 16 -c:a aac -b:a 128k -shortest -movflags +faststart hcut.mp4
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 hcut.mp4
