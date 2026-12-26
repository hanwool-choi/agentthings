// Position-based garment solver: stretch/shear/bend, body contact with friction, aerodynamic drag, self collision, leash to skinned pose.
// g++ -O3 -march=native -ffast-math -fopenmp cloth.cpp -o cloth ;  cloth in.bin out.bin substeps iters kbend excess drag
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <map>
#include <unordered_map>
#include <algorithm>
#include <chrono>
using namespace std;
struct V{float x,y,z;};
static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};}
static inline float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} static inline float len(V a){return sqrtf(dot(a,a));}
static V closest(V p,V a,V b,V c,float&u,float&v,float&w){V ab=b-a,ac=c-a,ap=p-a;float d1=dot(ab,ap),d2=dot(ac,ap);if(d1<=0&&d2<=0){u=1;v=w=0;return a;}V bp=p-b;float d3=dot(ab,bp),d4=dot(ac,bp);if(d3>=0&&d4<=d3){v=1;u=w=0;return b;}
 float vc=d1*d4-d3*d2;if(vc<=0&&d1>=0&&d3<=0){v=d1/(d1-d3);u=1-v;w=0;return a+ab*v;}V cp=p-c;float d5=dot(ab,cp),d6=dot(ac,cp);if(d6>=0&&d5<=d6){w=1;u=v=0;return c;}
 float vb=d5*d2-d1*d6;if(vb<=0&&d2>=0&&d6<=0){w=d2/(d2-d6);u=1-w;v=0;return a+ac*w;}float va=d3*d6-d5*d4;if(va<=0&&(d4-d3)>=0&&(d5-d6)>=0){w=(d4-d3)/((d4-d3)+(d5-d6));v=1-w;u=0;return b+(c-b)*w;}
 float q=1/(va+vb+vc);v=vb*q;w=vc*q;u=1-v-w;return a+ab*v+ac*w;}
struct Grid{float h;unordered_map<long long,vector<int>> m;static long long key(int a,int b,int c){return((long long)(a+100000)<<40)^((long long)(b+100000)<<20)^(c+100000);}};
struct C{int a,b;float l,k;};
int main(int argc,char**av){auto T0=chrono::steady_clock::now();FILE*f=fopen(av[1],"rb");int h[5];if(fread(h,4,5,f)!=5)return 1;int nv=h[0],nt=h[1],nb=h[2],nbt=h[3],nf=h[4];int S=atoi(av[3]),I=atoi(av[4]);float kb=atof(av[5]),ex=atof(av[6]),dr=atof(av[7]);
 auto rd=[&](void*p,size_t n){if(fread(p,4,n,f)!=n){puts("short");exit(1);}};
 vector<V>R(nv);rd(R.data(),nv*3);vector<int>t(nt*3);rd(t.data(),nt*3);vector<float>pin(nv),md(nv);rd(pin.data(),nv);rd(md.data(),nv);vector<int>bt(nbt*3);rd(bt.data(),nbt*3);vector<int>quad(nt);rd(quad.data(),nt);vector<V>K((size_t)nf*nv),B((size_t)nf*nb);rd(K.data(),K.size()*3);rd(B.data(),B.size()*3);fclose(f);
 map<pair<int,int>,vector<pair<int,int>>>E;for(int i=0;i<nt;i++)for(int j=0;j<3;j++){int a=t[i*3+j],b=t[i*3+(j+1)%3],o=t[i*3+(j+2)%3];E[{min(a,b),max(a,b)}].push_back({o,quad[i]});}
 vector<C>c;for(auto&e:E){int a=e.first.first,b=e.first.second;bool diag=e.second.size()==2&&e.second[0].second==e.second[1].second;c.push_back({a,b,len(R[a]-R[b])*ex,diag?.10f:.92f});if(e.second.size()==2){int p=e.second[0].first,q=e.second[1].first;c.push_back({p,q,len(R[p]-R[q])*ex,diag?.10f:kb});}}
 {unsigned s=7;for(size_t i=c.size()-1;i>0;i--){s=s*1664525u+1013904223u;swap(c[i],c[(s>>8)%(i+1)]);}}
 vector<V>x(K.begin(),K.begin()+nv),v(nv,V{0,0,0}),p(nv),n(nv),bn(nb),bp(nb),bq(nb);FILE*o=fopen(av[2],"wb");float dt=1.f/24/S;const float th=.0035f,rs=.0045f;
 for(int fr=0;fr<nf;fr++){int f0=max(0,fr-1);V*k0=&K[(size_t)f0*nv],*k1=&K[(size_t)fr*nv],*b0=&B[(size_t)f0*nb],*b1=&B[(size_t)fr*nb];
  Grid g;g.h=.03f;for(int i=0;i<nbt;i++){V lo{1e9,1e9,1e9},hi{-1e9,-1e9,-1e9};for(int j=0;j<3;j++)for(V q:{b0[bt[i*3+j]],b1[bt[i*3+j]]}){lo={min(lo.x,q.x),min(lo.y,q.y),min(lo.z,q.z)};hi={max(hi.x,q.x),max(hi.y,q.y),max(hi.z,q.z)};}(void)lo;(void)hi;}
  vector<vector<int>>cand(nv);
  for(int s=0;s<S;s++){float a=(s+1.f)/S;if(fr==0)a=1;
   #pragma omp parallel for
   for(int i=0;i<nb;i++)bp[i]=b0[i]*(1-a)+b1[i]*a;
   if(s%3==0){g.m.clear();for(auto&q:bn)q={0,0,0};for(int i=0;i<nbt;i++){V A=bp[bt[i*3]],Bb=bp[bt[i*3+1]],Cc=bp[bt[i*3+2]];V N=cross(Bb-A,Cc-A);for(int j=0;j<3;j++)bn[bt[i*3+j]]=bn[bt[i*3+j]]+N;V m=(A+Bb+Cc)*(1/3.f);g.m[Grid::key(floorf(m.x/g.h),floorf(m.y/g.h),floorf(m.z/g.h))].push_back(i);}
    #pragma omp parallel for
    for(int i=0;i<nv;i++){auto&q=cand[i];q.clear();int X=floorf(x[i].x/g.h),Y=floorf(x[i].y/g.h),Z=floorf(x[i].z/g.h);vector<pair<float,int>>w;for(int l=-1;l<2;l++)for(int m=-1;m<2;m++)for(int r=-1;r<2;r++){auto it=g.m.find(Grid::key(X+l,Y+m,Z+r));if(it==g.m.end())continue;for(int tr:it->second){V A=(bp[bt[tr*3]]+bp[bt[tr*3+1]]+bp[bt[tr*3+2]])*(1/3.f)-x[i];w.push_back({dot(A,A),tr});}}size_t kk=min<size_t>(14,w.size());partial_sort(w.begin(),w.begin()+kk,w.end());for(size_t j=0;j<kk;j++)q.push_back(w[j].second);}}
   for(auto&q:n)q={0,0,0};for(int i=0;i<nt;i++){V N=cross(x[t[i*3+1]]-x[t[i*3]],x[t[i*3+2]]-x[t[i*3]]);for(int j=0;j<3;j++)n[t[i*3+j]]=n[t[i*3+j]]+N;}
   #pragma omp parallel for
   for(int i=0;i<nv;i++){V sv=fr?(k1[i]-k0[i])*24.f:V{0,0,0};float l=len(n[i]);V N=l>1e-12f?n[i]*(1/l):V{0,0,1};float vn=dot(v[i],N);V ac=N*(-dr*vn*fabsf(vn));float al=len(ac);if(al>160)ac=ac*(160/al);v[i]=v[i]+(ac+V{0,0,-9.81f})*dt;v[i]=v[i]*(1-1.2f*dt)+sv*(1.2f*dt);p[i]=x[i]+v[i]*dt;}
   // self collision pairs
   vector<C>sc;{unordered_map<long long,vector<int>>m;float hh=.009f;m.reserve(nv);for(int i=0;i<nv;i++)m[Grid::key(floorf(p[i].x/hh),floorf(p[i].y/hh),floorf(p[i].z/hh))].push_back(i);if(s%2==0)for(int i=0;i<nv;i++){int X=floorf(p[i].x/hh),Y=floorf(p[i].y/hh),Z=floorf(p[i].z/hh);for(int l=0;l<2;l++)for(int q=-1;q<2;q++)for(int r=-1;r<2;r++){auto it=m.find(Grid::key(X+l,Y+q,Z+r));if(it==m.end())continue;for(int j:it->second)if(j>i){V d=p[i]-p[j];if(dot(d,d)<rs*rs){V e=R[i]-R[j];if(dot(e,e)>.012f*.012f)sc.push_back({i,j,rs,1});}}}}}
   for(int it=0;it<I;it++){for(auto&q:c){V d=p[q.a]-p[q.b];float l=len(d)+1e-9f,wa=1-pin[q.a],wb=1-pin[q.b],w=wa+wb;if(w<1e-6f)continue;float e=(l-q.l);float k=q.k;V m=d*(e*k/(l*w));p[q.a]=p[q.a]-m*wa;p[q.b]=p[q.b]+m*wb;}
    for(auto&q:sc){V d=p[q.a]-p[q.b];float l=len(d)+1e-9f;if(l<q.l){V m=d*((l-q.l)*.5f/l);p[q.a]=p[q.a]-m;p[q.b]=p[q.b]+m;}}
    #pragma omp parallel for
    for(int i=0;i<nv;i++){V sk=k0[i]*(1-a)+k1[i]*a;V d=p[i]-sk;float l=len(d);if(l>md[i])p[i]=sk+d*(md[i]/l);if(pin[i]>0)p[i]=p[i]*(1-pin[i])+sk*pin[i];
     float best=1e9;V bc{0,0,0},bN{0,0,1};for(int tr:cand[i]){float u,vv,w;int A=bt[tr*3],Bb=bt[tr*3+1],Cc=bt[tr*3+2];V q=closest(p[i],bp[A],bp[Bb],bp[Cc],u,vv,w);V e=p[i]-q;float dd=dot(e,e);if(dd<best){best=dd;bc=q;bN=bn[A]*u+bn[Bb]*vv+bn[Cc]*w;}}
     if(best<.0025f){float nl=len(bN)+1e-12f;bN=bN*(1/nl);float sd=dot(p[i]-bc,bN);if(sd<th&&pin[i]<.99f){p[i]=p[i]+bN*(th-sd);V rel=(p[i]-x[i])-(fr?(k1[i]-k0[i])*(1.f/S):V{0,0,0});V tn=rel-bN*dot(rel,bN);p[i]=p[i]-tn*.30f;}}}}
   #pragma omp parallel for
   for(int i=0;i<nv;i++){v[i]=(p[i]-x[i])*(1/dt);x[i]=p[i];}
  }
  fwrite(x.data(),12,nv,o);}
 fclose(o);printf("cloth nv=%d c=%zu frames=%d %.1fs\n",nv,c.size(),nf,chrono::duration<double>(chrono::steady_clock::now()-T0).count());}
