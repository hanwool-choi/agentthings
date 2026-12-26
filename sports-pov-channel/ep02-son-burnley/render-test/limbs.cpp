// Close-up surface synthesis for hands, goalkeeper gloves, legs and boots, evaluated in rest-pose 3D space and baked to UV.
// g++ -O3 -march=native -fopenmp limbs.cpp -o limbs ; limbs <hand|glove|leg|boot> in.bin outprefix W H seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <cstdint>
#include <algorithm>
#include <cstring>
using namespace std;struct V{double x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};}static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};}static inline V operator*(V a,double s){return{a.x*s,a.y*s,a.z*s};}
static inline double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}static inline double len(V a){return sqrt(dot(a,a));}static inline V nrm(V a){return a*(1/(len(a)+1e-12));}static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline uint32_t H(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);}static inline double r(uint32_t h){return h/4294967295.0;}
static double vn(V p){int i=floor(p.x),j=floor(p.y),k=floor(p.z);double u=p.x-i,v=p.y-j,w=p.z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);double s=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++)s+=r(H(i+a,j+b,k+c))*(a?u:1-u)*(b?v:1-v)*(c?w:1-w);return s;}
static double fbm(V p,int o){double s=0,a=.5,t=0;for(int i=0;i<o;i++){s+=a*vn(p);t+=a;p=p*2.03+V{3.1,1.7,5.3};a*=.5;}return s/t;}
static void wor(V p,double&d1,double&d2){int i=floor(p.x),j=floor(p.y),k=floor(p.z);d1=d2=9;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){uint32_t h=H(i+a,j+b,k+c);double x=i+a+r(h)-p.x,y=j+b+r(h*7919u)-p.y,z=k+c+r(h*104729u)-p.z,d=x*x+y*y+z*z;if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}d1=sqrt(d1);d2=sqrt(d2);}
static double ss(double a,double b,double x){x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x);}static double G(double x,double s){return exp(-x*x/(s*s));}
struct O{double h=0;V c{1,1,1};double ro=.5;};static V mix(V a,V b,double t){t=t<0?0:t>1?1:t;return a*(1-t)+b*t;}
static vector<V> J;static int seed;
struct Hd{V W,E,D;V f[6][5];V n[6];};static Hd hd[2];
static void setH(){for(int s=0;s<2;s++){V*q=&J[s*28];hd[s].W=q[0];for(int f=1;f<6;f++){for(int j=1;j<5;j++)hd[s].f[f][j]=q[(f-1)*4+j];hd[s].n[f]=q[20+f];}hd[s].D=q[26];hd[s].E=q[27];}}
static double skinmicro(V q,double f){double a,b,s=0;wor(q*f,a,b);s+=.30*min(1.,(b-a)*2.4);wor(q*(f*.55)+V{9,2,4},a,b);s+=.16*min(1.,(b-a)*2.6);return s+.22*fbm(q*160,4);}
// axial coordinate at joint j of finger f
static double ax(const Hd&h,int f,int j,V p){V a=j>1?nrm(h.f[f][j]-h.f[f][j-1]):V{0,0,0},b=j<4?nrm(h.f[f][j+1]-h.f[f][j]):V{0,0,0};return dot(p-h.f[f][j],nrm(a+b));}
static O hand(V p,V N,int lab){O o;const Hd&h=hd[lab/10];int f=lab%10;o.h=skinmicro(p,1250);double red=0,vein=0,dk=0;
 if(f>=1&&f<=5){double d=dot(N,h.n[f]),dd=ss(.05,.55,d),pp=ss(.0,.5,-d);int a=f==1?2:2,b=f==1?3:3;V T=nrm(h.f[f][4]-h.f[f][1]),L=nrm(cross(T,h.n[f]));double l=dot(p-h.f[f][a],L);int j9=0;
  double s2=ax(h,f,a,p),s3=ax(h,f,b,p),wv=.0007*(fbm(p*420,3)-.5)*2;
  auto cr=[&](double s,double w,double per,double amp){double e=s*(1+14*fabs(l))+wv*1.6,k=G(s,w)*dd*amp,m=0;for(int i=-2;i<3;i++){double rr=r(H(i+9,f*13+j9,lab)),c0=(i+(rr-.5)*.7)*per,wd=.00028+.00022*r(H(i,f,lab+77)),br=ss(.25,.55,fbm(p*260+V{i*5.,0,0},2));m=max(m,G(e-c0,wd)*(.45+.55*rr)*br);}o.h-=k*m*.9;o.h+=k*.16*fbm(p*420,2);dk+=G(s,w)*dd*m*.42;j9++;};
  if(f!=1)cr(s2,.0060,.0024,1.05);cr(s3,.0042,.0020,.85);red+=dd*(.55*G(s2,.0085)+.40*G(s3,.0060));
  for(double c:{s2-.0012,s2+.0016,s3,ax(h,f,1,p)-.019}){double k=G(c+wv*.8,.00055)*pp;o.h-=1.25*k;dk+=.6*k;}
  double tip=ss(-.004,.012,s3);red+=.55*tip*(1-.35*dd);double fp=dot(p,T)*1.0+l*l*30;o.h+=pp*tip*.10*sin(6.2832*(fp+.0004*fbm(p*300,2))/.00055);}
 else{double d=dot(N,h.D),dd=ss(.05,.6,d),pp=ss(.0,.5,-d);double tv=fabs(fbm(p*46+V{(double)(lab/10)*7+1,4,2},3)-.5),pr=ss(.42,.60,fbm(p*30+V{8,1,3},2));vein=G(tv,.022)*pr*dd;o.h+=.75*vein;
  for(int k=2;k<6;k++){double q=len(p-h.f[k][1]);red+=.50*dd*G(q,.011);double s=ax(h,k,1,p);double c=.5+.5*cos(6.2832*(s*(1+10*q)+.0008*fbm(p*300,3))/.0030);o.h-=.35*dd*G(q,.010)*pow(c,2);}
  double ww=dot(p-h.W,nrm(h.W-h.E));for(double c:{.000,.0042,-.0050}){double k=G(ww-c+.0016*(fbm(p*120,2)-.5),.0006)*pp;o.h-=1.0*k;dk+=.45*k;}o.h-=pp*.25*pow(1-min(1.,fabs(fbm(p*85,3)-.5)*9),3);red+=.18*pp;}
 V c{1,1,1};double mott=fbm(p*75+V{5,5,5},4)-.5;c=c*(1+.16*mott);c=V{c.x,c.y*(1-.26*red-.05*mott),c.z*(1-.30*red)};c=V{c.x*(1-.16*vein),c.y*(1-.06*vein),c.z*(1+.03*vein)};c=c*(1-.34*min(1.,dk));o.c=c*.5;o.ro=.50-.08*red+.08*(o.h<0);return o;}
static double stitch(double d,double t,double per){return G(d,.00045)*(.35+.65*(fmod(fabs(t)/per,1.)<.68));}
static O glove(V p,V N,int lab){O o;const Hd&h=hd[lab/10];int f=lab%10;V nd=(f>=1&&f<=5)?h.n[f]:h.D;double d=dot(N,nd);V blk{.012,.013,.016},pal{.40,.41,.39},wht{.62,.63,.62},acc{.75,.13,.03};
 double foam=.5*fbm(p*2600,2)+.35*fbm(p*700,3);V T;double t,l;if(f==1){V T1=nrm(h.f[1][4]-h.f[1][1]);nd=nrm(mix(h.D,h.n[1],ss(-.012,.030,dot(p-h.f[1][1],T1))));d=dot(N,nd);}if(f>=1&&f<=5){T=nrm(h.f[f][4]-h.f[f][1]);}else T=nrm(h.f[3][1]-h.W);V L=nrm(cross(T,nd));V C=(f>=1&&f<=5)?h.f[f][2]:h.W;t=dot(p-C,T);l=dot(p-C,L);
 double e=d+.10*(fbm(p*60,2)-.5)*0;
 if(e<-.12){ // latex palm
  o.c=pal*(.86+.28*fbm(p*300,3));o.h=.55+.35*foam;o.ro=.93;double cr=0;if(f>=1&&f<=5)for(int j=2;j<4;j++)cr+=G(ax(h,f,j,p)+.001*fbm(p*200,2),.0011);else cr+=1.1*pow(1-min(1.,fabs(fbm(p*38,3)-.5)*8),4);o.h-=.8*cr;o.c=o.c*(1-.25*min(1.,cr));
  double st=ss(.50,.70,fbm(p*42+V{seed*3.,1,1},4));o.c=mix(o.c,V{.12,.15,.045},.70*st);o.c=mix(o.c,V{.13,.09,.05},.55*ss(.56,.72,fbm(p*70+V{4,seed*2.,8},4)));}
 else if(e<.16){ // gusset mesh
  double u=dot(p,T),w=dot(p,cross(T,N));double m=pow(fabs(sin(u*2200)*sin(w*2200)),.5);o.c=blk*(1.6-.9*m);o.h=.25+.35*m;o.ro=.8;double k=stitch((e+.12)*.010,u,.0032)+stitch((e-.16)*.010,u,.0032);o.c=mix(o.c,wht*.75,min(1.,k)*.8);o.h+=.35*k;}
 else{o.c=blk;o.ro=.62;o.h=.35+.25*foam;double u=dot(p,T),w=dot(p,L);o.h+=.10*sin(u*2600)*sin(w*2600);
  if(f>=1&&f<=5){double s2=ax(h,f,2,p),s3=ax(h,f,3,p),wd=ss(.42,.55,d);double g=max(G(s2,.0016),G(s3,.0015));double bar=wd*(1-g);double rib=.5+.5*tanh(6*sin(6.2832*(s2+.35*fabs(l))/.0105));o.h+=.75*bar*(.45+.55*rib);o.c=mix(o.c,V{.075,.078,.085},.92*bar*rib);{double bd=G(d-.40,.035);o.c=mix(o.c,f==1?acc:wht*.7,.8*bd*(1-g));}o.ro=.55;o.h-=.5*g;}
  else if(f==0){double tt=t/len(h.f[3][1]-h.W);double in=ss(.20,.30,tt)*(1-ss(.90,1.0,tt))*ss(.30,.45,d);double ph=(t+.55*fabs(l))/.0150;double rib=.5+.5*tanh(7*sin(6.2832*ph));o.h+=.85*in*rib;o.c=mix(o.c,(fmod(floor(ph)+40,3)==0)?acc:V{.085,.088,.095},.92*in*rib);double ed=stitch((tt-.17)*.07,l,.0032);o.c=mix(o.c,wht*.7,ed*.8);}
  else{double u2=dot(p-h.W,nrm(h.W-h.E));o.h=.3+.35*(.5+.5*sin(u2*2400));o.ro=.8;}
  double st=ss(.58,.74,fbm(p*50+V{seed*5.,7,1},4));o.c=mix(o.c,V{.10,.13,.04},.5*st);}
 return o;}
static O leg(V p,V N,int lab){O o;V K=J[lab/10];double u=p.z-K.z,v=p.x-K.x,fr=ss(-.1,.6,-N.y),bk=ss(.1,.7,N.y);double a,b;o.h=skinmicro(p,820);wor(p*430+V{2,2,2},a,b);o.h-=.28*exp(-a*a*60);
 double pat=ss(1.25,.75,sqrt(pow(u/.030,2)+pow(v/.026,2)))*fr;double wr=0;double wn=fbm(p*110,3)-.5;for(double c:{.034,.027,.040,-.034,-.040})wr+=G(u-c-10*v*v+.006*wn,.0009)*G(v,.024)*fr;wr+=.8*pow(1-min(1.,fabs(fbm(V{p.x*60,p.y*60,p.z*210},3)-.5)*7),3)*pat;for(double c:{.004,-.006,.013})wr+=1.2*G(u-c+.004*wn,.0010)*bk;
 o.h-=.55*wr;double tv=fabs(fbm(p*17+V{1,9,2},3)-.5);double vein=G(tv,.018)*ss(.45,.6,fbm(p*9,2));o.h+=.10*vein;double mott=fbm(p*48,4)-.5;V c{1,1,1};c=c*(1+.20*mott);c=mix(c,V{.98,.80,.74},.55*pat*(.6+.8*fbm(p*90,3)));c=V{c.x*(1-.035*vein),c.y,c.z*(1+.01*vein)};c=c*(1-.11*min(1.,wr));
 double sc=ss(.52,.86,fbm(V{p.x*55,p.y*55,p.z*130}+V{seed*3.,0,1},4))*ss(.075,.02,fabs(u+.01))*fr;c=mix(c,V{.62,.50,.33},.50*sc);double gs=ss(.50,.84,fbm(p*38+V{seed*7.,3,1},5))*ss(.11,.03,fabs(u))*fr;c=mix(c,V{.34,.38,.16},.50*gs);o.h+=.25*(sc+gs)*fbm(p*900,2);o.c=c*.5;o.ro=.55+.16*pat+.2*max(sc,gs);return o;}
static O boot(V p,V N,int lab){O o;V A=J[(lab/10)*2],B=J[(lab/10)*2+1];double sd=lab/10?-1:1;double f=(A.y-p.y),l=(p.x-B.x)*sd,z=p.z-J[4].z;V up=J[5],ac=J[6],pl=J[7];// f: forward from ankle, l>0 lateral
 double top=ss(.25,.75,N.z);double kn=sin(6.2832*p.y/.0017+1.5*sin(6.2832*(p.z+p.x*.7)/.0034))*sin(6.2832*(p.z+p.x*.7)/.0017);o.c=up*(.90+.16*fbm(p*500,3));o.h=.40+.16*kn+.10*fbm(p*220,3);o.ro=.50;
 double thr=ss(.030,.040,f)*(1-ss(.118,.126,f)),hw=.0165+.05*max(0.,.07-f)*.2;double inth=thr*(1-ss(hw,hw+.0012,fabs(l)))*ss(.1,.4,N.z);
 double sz=ss(.095,.112,f)*(1-ss(.182,.192,f))*ss(.10,.35,N.z)*(1-inth);double ph=(f+.9*l*l/.03+.25*l)/.0068;double rib=pow(.5+.5*cos(6.2832*ph),3);o.h+=.60*sz*rib;o.c=o.c*(1-.22*sz*(1-rib));
 double hc=ss(-.002,-.016,f-.9*max(0.,z-.030)*-.6)*ss(.058,.046,z);o.h=o.h*(1-hc)+hc*(.55+.05*fbm(p*300,2));o.ro=o.ro*(1-hc)+.28*hc;o.c=mix(o.c,up*.45,.85*hc);double hb=G((f+.013)*1.,.0011)*ss(.062,.050,z);o.h-=.5*hb;
 double sl=(1-top)*ss(.012,.022,f)*(1-ss(.094,.104,f))*ss(.014,.018,z)*(1-ss(.046,.052,z));double pf=pow(.5+.5*cos(6.2832*f/.0055),4)*pow(.5+.5*cos(6.2832*z/.0055),4);o.h-=.35*sl*pf;o.c=o.c*(1-.45*sl*pf);
 o.c=mix(o.c,up*.35+V{.01,.01,.01},.85*inth);o.h-=.45*inth;double eb=thr*G(fabs(l)-hw-.0035,.0007)*ss(.1,.4,N.z);o.h-=.4*eb*(fmod(f/.003,1.)<.65);
 for(int i=0;i<7;i++){double ff=.044+.0125*i;double q=hypot(f-ff,fabs(l)-hw-.0045);double ho=ss(.0024,.0018,q)*ss(.1,.3,N.z);o.c=mix(o.c,V{.01,.01,.01},ho);o.h-=.9*ho;double rg=G(q-.0032,.0006)*ss(.1,.3,N.z);o.h+=.5*rg;}
 double col=ss(.066,.069,z+.10*max(0.,-f)*0);o.h=o.h*(1-col)+col*(.4+.3*sin(6.2832*(p.x+p.y)/.0022));o.c=mix(o.c,up*.45,.8*col);
 double so=1-ss(.0098,.0108,z);o.c=mix(o.c,pl,so);o.ro=o.ro*(1-so)+.22*so;o.h=o.h*(1-so)+so*(.62+.03*fbm(p*200,2));o.h-=.8*G(z-.0103,.0006);
 double di=ss(.055,.004,z)*ss(.50,.68,fbm(p*55+V{seed*3.,2,9},5));o.c=mix(o.c,V{.10,.115,.04},.75*di);o.c=mix(o.c,V{.09,.06,.035},.55*ss(.58,.7,fbm(p*110+V{3,seed*2.,1},4))*ss(.05,.0,z));o.ro+=.3*di;o.h+=.22*di*fbm(p*1100,2);
 double cz=fabs(fbm(V{p.x*60,p.y*190,p.z*60},3)-.5);double bend=G(f-.123,.014)*top;o.h-=.55*bend*pow(1-min(1.,cz*8),3);return o;}
int main(int c,char**v){string m=v[1];FILE*f=fopen(v[2],"rb");int W=atoi(v[4]),Hh=atoi(v[5]);seed=atoi(v[6]);int n[2];if(fread(n,4,2,f)!=2)return 1;vector<float>a(n[0]*3),t((size_t)n[1]*25);if(fread(a.data(),4,a.size(),f)!=a.size()||fread(t.data(),4,t.size(),f)!=t.size())return 2;fclose(f);for(int i=0;i<n[0];i++)J.push_back({a[i*3],a[i*3+1],a[i*3+2]});if(m=="hand"||m=="glove")setH();
 vector<uint16_t>hh((size_t)W*Hh,26000);vector<uint8_t>cc((size_t)W*Hh*3,128),rr((size_t)W*Hh,128);vector<uint8_t>done((size_t)W*Hh,0);
 for(int pass=0;pass<2;pass++){
 #pragma omp parallel for schedule(dynamic,64)
 for(int i=0;i<n[1];i++){float*q=&t[(size_t)i*25];double u[3],w[3];V p[3],N[3];for(int k=0;k<3;k++){u[k]=q[k*8]*W;w[k]=(1-q[k*8+1])*Hh;p[k]={q[k*8+2],q[k*8+3],q[k*8+4]};N[k]={q[k*8+5],q[k*8+6],q[k*8+7]};}int lab=q[24];double D=(u[1]-u[0])*(w[2]-w[0])-(u[2]-u[0])*(w[1]-w[0]);if(fabs(D)<1e-9)continue;double pad=pass?0:4;
  int x0=max(0.,floor(min({u[0],u[1],u[2]})-pad)),x1=min(W-1.,ceil(max({u[0],u[1],u[2]})+pad)),y0=max(0.,floor(min({w[0],w[1],w[2]})-pad)),y1=min(Hh-1.,ceil(max({w[0],w[1],w[2]})+pad));double mxs=max({hypot(u[1]-u[0],w[1]-w[0]),hypot(u[2]-u[1],w[2]-w[1]),hypot(u[0]-u[2],w[0]-w[2])}),mr=pass?1e-4:min(.8,3*mxs/fabs(D));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){double px=x+.5,py=y+.5,b=((px-u[0])*(w[2]-w[0])-(u[2]-u[0])*(py-w[0]))/D,g=((u[1]-u[0])*(py-w[0])-(px-u[0])*(w[1]-w[0]))/D,al=1-b-g;if(al<-mr||b<-mr||g<-mr)continue;size_t k=y*(size_t)W+x;if(!pass&&done[k])continue;
   V P=p[0]*al+p[1]*b+p[2]*g,Nn=nrm(N[0]*al+N[1]*b+N[2]*g);O o=m=="hand"?hand(P,Nn,lab):m=="glove"?glove(P,Nn,lab):m=="leg"?leg(P,Nn,lab):boot(P,Nn,lab);done[k]=1;hh[k]=65535*min(1.,max(0.,(o.h+1.4)/3.6));double cl[3]={o.c.x,o.c.y,o.c.z};for(int j=0;j<3;j++){double z=min(1.,max(0.,cl[j]));if(m=="glove"||m=="boot")z=z<=.0031308?z*12.92:1.055*pow(z,1/2.4)-.055;cc[k*3+j]=255*z;}rr[k]=255*min(1.,max(0.,o.ro));}}}
 string o=v[3];for(auto&x:hh)x=(x>>8)|(x<<8);f=fopen((o+"_h.pgm").c_str(),"wb");fprintf(f,"P5\n%d %d\n65535\n",W,Hh);fwrite(hh.data(),2,hh.size(),f);fclose(f);f=fopen((o+"_c.ppm").c_str(),"wb");fprintf(f,"P6\n%d %d\n255\n",W,Hh);fwrite(cc.data(),1,cc.size(),f);fclose(f);f=fopen((o+"_r.pgm").c_str(),"wb");fprintf(f,"P5\n%d %d\n255\n",W,Hh);fwrite(rr.data(),1,rr.size(),f);fclose(f);printf("%s %d tris\n",m.c_str(),n[1]);}
