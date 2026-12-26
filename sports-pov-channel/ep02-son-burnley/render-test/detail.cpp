// C++ detail synthesis for believable people: height/roughness maps evaluated in 3D body space, baked to UV.
// build: g++ -O3 -march=native -fopenmp detail.cpp -o detail
// usage: detail skin uvmesh.txt out.pgm size   |  detail jersey out.pgm size
#include <cstdio>
#include <cmath>
#include <vector>
#include <array>
#include <string>
#include <cstdint>
#include <algorithm>
#include <cstdlib>
using namespace std; struct V{double x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator*(V a,double s){return{a.x*s,a.y*s,a.z*s};}
static inline uint32_t H(int x,int y,int z){uint32_t h=x*374761393u+y*668265263u+z*2147483647u;h=(h^(h>>13))*1274126177u;return h^(h>>16);} static inline double r(uint32_t h){return h/4294967295.0;}
static double vn(V p){int i=floor(p.x),j=floor(p.y),k=floor(p.z);double u=p.x-i,v=p.y-j,w=p.z-k;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);double s=0;for(int a=0;a<2;a++)for(int b=0;b<2;b++)for(int c=0;c<2;c++)s+=r(H(i+a,j+b,k+c))*(a?u:1-u)*(b?v:1-v)*(c?w:1-w);return s;}
static double fbm(V p,int o){double s=0,a=.5;for(int i=0;i<o;i++){s+=a*vn(p);p=p*2.03;a*=.5;}return s;}
static void wor(V p,double&d1,double&d2){int i=floor(p.x),j=floor(p.y),k=floor(p.z);d1=d2=9;for(int a=-1;a<2;a++)for(int b=-1;b<2;b++)for(int c=-1;c<2;c++){uint32_t h=H(i+a,j+b,k+c);double x=i+a+r(h)-p.x,y=j+b+r(h*7919u)-p.y,z=k+c+r(h*104729u)-p.z,d=x*x+y*y+z*z;if(d<d1){d2=d1;d1=d;}else if(d<d2)d2=d;}d1=sqrt(d1);d2=sqrt(d2);}
static void pgm(const string&f,vector<uint16_t>&o,int S){FILE*q=fopen(f.c_str(),"wb");fprintf(q,"P5\n%d %d\n65535\n",S,S);for(auto&x:o)x=(x>>8)|(x<<8);fwrite(o.data(),2,o.size(),q);fclose(q);}
int main(int c,char**v){string m=v[1];
 if(m=="skin"){int S=atoi(v[4]);vector<float> h(S*(size_t)S,-1);FILE*f=fopen(v[2],"r");vector<array<double,16>> T;array<double,16>t;
  while(true){int ok=1;for(int i=0;i<16;i++)if(fscanf(f,"%lf",&t[i])!=1){ok=0;break;}if(!ok)break;T.push_back(t);} // 3x(u v x y z) + region(0 body,1 hand,2 face)
  #pragma omp parallel for schedule(dynamic,64)
  for(size_t n=0;n<T.size();n++){auto&t=T[n];double u[3],w[3];V p[3];for(int i=0;i<3;i++){u[i]=t[i*5]*S;w[i]=(1-t[i*5+1])*S;p[i]={t[i*5+2],t[i*5+3],t[i*5+4]};}int rg=t[15];
   double D=(u[1]-u[0])*(w[2]-w[0])-(u[2]-u[0])*(w[1]-w[0]);if(fabs(D)<1e-9)continue;
   int x0=max(0.,floor(min({u[0],u[1],u[2]})-1)),x1=min(S-1.,ceil(max({u[0],u[1],u[2]})+1)),y0=max(0.,floor(min({w[0],w[1],w[2]})-1)),y1=min(S-1.,ceil(max({w[0],w[1],w[2]})+1));
   for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){double px=x+.5,py=y+.5,b=((px-u[0])*(w[2]-w[0])-(u[2]-u[0])*(py-w[0]))/D,g=((u[1]-u[0])*(py-w[0])-(px-u[0])*(w[1]-w[0]))/D,a=1-b-g,e=-.02;if(a<e||b<e||g<e)continue;
    V q=p[0]*a+p[1]*b+p[2]*g;double d1,d2,s=0; // metres
    wor(q*(rg==2?900.:620.),d1,d2);s+=.34*min(1.,(d2-d1)*2.2);            // polygonal skin cells
    double e1,e2;wor(q*(rg==2?520.:330.),e1,e2);s-=.30*exp(-e1*e1*(rg==2?38:55)); // pores
    s+=.30*fbm(q*110.,4);
    if(rg==1){double tv=fabs(fbm(q*38.+V{3,1,7},3)-.47);s+=.55*exp(-tv*tv*900.);s-=.35*pow(vn({q.x*70,q.y*420,q.z*420}),4);} // veins, creases
    if(rg==0){double tv=fabs(fbm(q*16.+V{1,9,2},3)-.47);s+=.16*exp(-tv*tv*700.);}
    h[y*(size_t)S+x]=s;}}
  vector<uint16_t>o(h.size());for(size_t i=0;i<h.size();i++)o[i]=h[i]<-.9?30000:(uint16_t)(65535*min(1.,max(0.,(h[i]+.6)/2.0)));pgm(v[3],o,S);printf("skin %zu tris\n",T.size());}
 else{int S=atoi(v[3]);vector<uint16_t>o(S*(size_t)S); // interlock knit with eyelets, tileable: 32 wales x 32 courses
  #pragma omp parallel for
  for(int y=0;y<S;y++)for(int x=0;x<S;x++){double u=x*32./S,w=y*32./S,fx=u-floor(u),fy=w-floor(w);double s=0;for(int k=0;k<2;k++){double cx=k?.73:.27,sl=k?-1:1;double yy=fy+sl*(fx-cx)*1.1;yy-=floor(yy);double dx=(fx-cx)/.25,dy=(yy-.5)/.52;s=max(s,sqrt(max(0.,1-dx*dx*.8-dy*dy*.75)));}
   int iu=(int)floor(u),iw=(int)floor(w);double ex=(fx-.5),ey=(fy-.5);if((iu%4==0&&iw%4==0)||(iu%4==2&&iw%4==2))s*=min(1.,(ex*ex+ey*ey)*7.);
   s+=.06*r(H(x,y,1));o[y*(size_t)S+x]=65535*min(1.,s*.9);}
  pgm(v[2],o,S);puts("jersey");}
}
