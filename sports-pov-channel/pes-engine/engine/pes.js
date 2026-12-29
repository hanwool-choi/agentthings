// PES6-era renderer: skinned low-poly players, vertex lighting, flattened mesh shadows (4 floodlights), unlit pitch and stands, HUD.
import * as T from 'three';
import {Hud} from './hud.js';
const A='../assets/';
const rnd=s=>()=>((s=Math.imul(s^s>>>15,2246822519)^Math.imul(s^s>>>13,3266489917))>>>0)/4294967296;
const tex=(u,o={})=>new Promise((ok,no)=>new T.TextureLoader().load(A+u,t=>{t.wrapS=t.wrapT=o.rep?T.RepeatWrapping:T.ClampToEdgeWrapping;t.minFilter=o.near?T.NearestFilter:T.LinearMipmapLinearFilter;t.magFilter=T.LinearFilter;t.anisotropy=o.an||1;t.colorSpace=T.NoColorSpace;t.generateMipmaps=!o.near;t.flipY=!o.top;ok(t)},undefined,no));
const J=u=>fetch(A+u).then(r=>r.json());
const VS=`
attribute vec2 bi;attribute vec2 bw;uniform vec4 bq[19];uniform vec3 bp[19];uniform vec3 bj[19];uniform float sc;uniform vec3 root;
vec3 rq(vec4 q,vec3 v){vec3 t=2.*cross(q.xyz,v);return v+q.w*t+cross(q.xyz,t);}
vec3 sk(vec3 p){int a=int(bi.x),b=int(bi.y);return root+sc*(bw.x*(rq(bq[a],p-bj[a])+bp[a])+bw.y*(rq(bq[b],p-bj[b])+bp[b]));}
vec3 sn(vec3 n){int a=int(bi.x),b=int(bi.y);return normalize(bw.x*rq(bq[a],n)+bw.y*rq(bq[b],n));}
`;
const LIT=`uniform vec3 L0,L1,L2,C0,C1,C2,AM;vec3 lit(vec3 n,vec3 v){vec3 c=AM*(.82+.18*n.y);c+=C0*max(0.,dot(n,L0))+C1*max(0.,dot(n,L1))+C2*max(0.,dot(n,L2));return c;}`;
export class Pes{
  constructor(canvas,meta){this.m=meta;this.c=canvas;}
  async init(){
    const m=this.m,r=this.r=new T.WebGLRenderer({canvas:this.c,antialias:!!m.aa,preserveDrawingBuffer:true,stencil:true,powerPreference:'low-power'});r.debug.checkShaderErrors=true;r.setPixelRatio(1);r.setSize(m.w,m.h,false);r.outputColorSpace=T.LinearSRGBColorSpace;r.autoClear=false;
    T.ColorManagement.enabled=false;
    const s=this.s=new T.Scene();this.cam=new T.PerspectiveCamera(20,m.w/m.h,.15,400);
    this.body=await J('body.json');this.heads={};this.tx={};
    const need=new Set(['grass.png','mow.png','worn.png','boards.png','hair.png','hairw.png','skin.png','ball.png','net.png','concrete.png']);
    for(const p of m.players){need.add('kit_'+p.kit+'.png');need.add('boot_'+p.boot+'.png');for(const e of(p.exprs||['n','o']))need.add(`face_${p.head}_${e}.png`);}
    for(const c of Object.values(m.stadium.crowd))for(const z of(Array.isArray(c)?c:[[0,1,c]]))need.add('crowd_'+z[2]+'.png');
    await Promise.all([...need].map(async n=>{this.tx[n]=await tex(n,{rep:/grass|mow|worn|boards|net|concrete|crowd|hair/.test(n),top:/kit_|face_|hair|skin|boot_/.test(n),an:/grass|kit|boards|net/.test(n)?4:1});}));
    await Promise.all([...new Set(m.players.map(p=>p.head))].map(async h=>{this.heads[h]=await J(`head_${h}.json`);}));
    const day=m.light==='day';
    const N=(...a)=>new T.Vector3(...a).normalize();
    this.lu=day?{L0:{value:N(...(m.sun||[.55,.75,.35]))},L1:{value:N(-.5,.5,.6)},L2:{value:N(0,.2,-1)},C0:{value:new T.Color(.62,.60,.54)},C1:{value:new T.Color(.12,.13,.15)},C2:{value:new T.Color(.05,.06,.08)},AM:{value:new T.Color(.52,.54,.58)}}
      :{L0:{value:N(.62,.60,.50)},L1:{value:N(-.62,.60,.50)},L2:{value:N(.1,.55,-.83)},C0:{value:new T.Color(.44,.45,.46)},C1:{value:new T.Color(.33,.34,.36)},C2:{value:new T.Color(.30,.31,.33)},AM:{value:new T.Color(.44,.45,.49)}};
    this.sh=day?[[-(m.sun||[.55,.75,.35])[0]/(m.sun||[.55,.75,.35])[1],-(m.sun||[.55,.75,.35])[2]/(m.sun||[.55,.75,.35])[1],.42]]:[[.62,.62,.235],[-.62,.62,.235],[.62,-.62,.235],[-.62,-.62,.235]];
    this.pitch();this.stands();this.goal(0);this.goal(-105,-1);
    this.pl=m.players.map((p,i)=>this.player(p,i));this.mkball();
    this.hud=new Hud(m);await this.hud.init();
    // overlay
    this.ov=new T.Scene();this.oc=new T.OrthographicCamera(-1,1,1,-1,0,1);this.ht=new T.CanvasTexture(this.hud.cv);this.ht.colorSpace=T.NoColorSpace;this.ht.minFilter=this.ht.magFilter=T.NearestFilter;this.ht.generateMipmaps=false;this.ht.premultiplyAlpha=true;
    this.ov.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.MeshBasicMaterial({map:this.ht,transparent:true,depthTest:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor})));
    this.fade=new T.Mesh(new T.PlaneGeometry(2,2),new T.MeshBasicMaterial({color:0,transparent:true,depthTest:false}));this.fs=new T.Scene();this.fs.add(this.fade);
  }
  mesh(g,m,o=0){const x=new T.Mesh(g,m);x.frustumCulled=false;x.renderOrder=o;this.s.add(x);return x;}
  fogU(){const c=this.m.fog||[.10,.115,.14,.0022];return `uniform vec3 dummyF;vec3 fg(vec3 c,float d){float f=1.-exp(-d*${c[3].toFixed(5)});return mix(c,vec3(${c[0]},${c[1]},${c[2]}),f);}`;}
  pitch(){
    const m=this.m,W=88,Lq=125,S=16,cv=document.createElement('canvas'),k=[W,Lq].map(v=>v*S);cv.width=1408;cv.height=2000;const x=cv.getContext('2d');
    // R: line opacity, G: mowing tint, B: wear. x -44..44, z 10..-115
    const X=v=>(v+44)*S,Z=z=>(10-z)*S;x.fillStyle='rgb(0,0,0)';x.fillRect(0,0,cv.width,cv.height);
    const ml=m.stadium.mow||'checker',b=5.5;x.globalCompositeOperation='lighter';
    for(let i=0;i<20;i++){const z=-i*b-(i>9.5?0:0);if(i%2)x.fillStyle='rgb(0,128,0)',x.fillRect(X(-37),Z(z),74*S,b*S);}
    if(ml==='checker')for(let i=-7;i<7;i++)if(i&1)x.fillStyle='rgb(0,127,0)',x.fillRect(X(i*b),Z(3),b*S,111*S);
    // wear: centre, goal mouths, touchline of the linesman
    const g=(cx,cz,rx,rz,a)=>{x.save();x.translate(X(cx),Z(cz));x.scale(rx*S,rz*S);const q=x.createRadialGradient(0,0,0,0,0,1);q.addColorStop(0,`rgba(0,0,255,${a})`);q.addColorStop(1,'rgba(0,0,255,0)');x.fillStyle=q;x.fillRect(-1,-1,2,2);x.restore();};
    g(0,-3,7,4,.75);g(0,-11,3,2.4,.6);g(0,-102,7,4,.7);g(0,-52.5,12,22,.42);g(0,-26,14,16,.30);g(0,-79,14,16,.30);g(0,-52.5,3,3,.4);
    // lines
    x.strokeStyle='rgb(255,0,0)';x.fillStyle='rgb(255,0,0)';x.lineWidth=.13*S;const R=(a,b_,w,h)=>x.strokeRect(X(a),Z(b_),w*S,h*S),C=(cx,cz,r,a0=0,a1=7)=>{x.beginPath();x.arc(X(cx),Z(cz),r*S,a0,a1);x.stroke();};
    R(-34,0,68,105);x.beginPath();x.moveTo(X(-34),Z(-52.5));x.lineTo(X(34),Z(-52.5));x.stroke();C(0,-52.5,9.15);C(0,-52.5,.16);
    for(const s of[0,1]){const z0=s?-105:0,d=s?-1:1;const rr=(w,h)=>x.strokeRect(X(-w/2),d>0?Z(0):Z(-105+h),w*S,h*S);rr(40.32,16.5);rr(18.32,5.5);C(0,z0-d*11,.14);const a=Math.acos(5.5/9.15);const mid=s?-Math.PI/2:Math.PI/2;C(0,z0-d*11,9.15,mid-a,mid+a);}
    for(const[cx,cz,a]of[[-34,0,0],[34,0,Math.PI/2],[34,-105,Math.PI],[-34,-105,-Math.PI/2]])C(cx,cz,1,a,a+Math.PI/2);
    const t=new T.CanvasTexture(cv);t.colorSpace=T.NoColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=6;t.flipY=false;t.wrapS=t.wrapT=T.ClampToEdgeWrapping;
    const P=m.pitch||{};const V=a=>`vec3(${a.map(v=>(v/255).toFixed(4)).join(',')})`;
    const mat=new T.ShaderMaterial({uniforms:{a:{value:t},g:{value:this.tx['grass.png']},mw:{value:this.tx['mow.png']},wr:{value:this.tx['worn.png']}},vertexShader:`varying vec2 w;varying float d;void main(){w=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
      fragmentShader:`uniform sampler2D a,g,mw,wr;varying vec2 w;varying float d;${this.fogU()}
      void main(){float j=texture2D(mw,w/7.3).r-.5,j2=texture2D(mw,w.yx/5.1+.37).r-.5;vec2 uv=vec2((w.x+44.)/88.,(10.-w.y)/125.);float in_=step(abs(w.x),43.9)*step(w.y,9.9)*step(-114.9,w.y);
      vec3 q=texture2D(a,uv).rgb;float mo=texture2D(a,uv+vec2(j*.010,j2*.0072)).g;
      vec3 c=mix(${V(P.light||[108,126,74])},${V(P.dark||[88,105,62])},smoothstep(.18,.82,mo)*in_);
      float n=texture2D(g,w/2.3).r*.62+texture2D(g,w.yx/6.1+.21).r*.38-.5;float nb=texture2D(wr,w/21.).r;
      float we=clamp(q.b*in_*(.35+1.3*nb),0.,1.);c=mix(c,${V(P.worn||[128,124,78])},we*.62);c*=1.+n*${(P.grain||.95).toFixed(2)};c*=.93+.14*nb;
      c=mix(c,${V(P.line||[196,206,186])},q.r*in_*${(P.lineA||.74).toFixed(2)});
      float out_=max(step(42.6,abs(w.x)),max(step(10.6,w.y),step(w.y,-115.6)));c=mix(c,vec3(.075,.08,.095)*(.9+.3*n),out_);gl_FragColor=vec4(fg(c,d),1.);}`});
    const geo=new T.PlaneGeometry(150,190);geo.rotateX(-Math.PI/2);geo.translate(0,0,-52.5);this.mesh(geo,mat,0);
  }
  uv(g,f){const u=g.attributes.uv;for(let i=0;i<u.count;i++){const[a,b]=f(u.getX(i),u.getY(i));u.setXY(i,a,b);}return g;}
  flat(map,o={}){const c=o.c||[1,1,1];return new T.ShaderMaterial({side:T.DoubleSide,transparent:!!o.tr,depthWrite:!o.tr,uniforms:{m:{value:map},fr:{value:0},dz:{value:0}},vertexShader:`attribute vec3 tint;varying vec2 u;varying vec3 t;varying float d;attribute float ph;uniform float fr,dz;void main(){u=uv;${o.anim?`float k=dz>.5?1.+mod(floor(fr*(.7+.6*fract(ph*7.13))+ph*17.),3.):mod(floor(fr*.12*(.7+.6*fract(ph*7.13))+ph*17.),2.);u.y=(uv.y+k)/4.;`:''}t=tint;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
    fragmentShader:`uniform sampler2D m;varying vec2 u;varying vec3 t;varying float d;${this.fogU()}void main(){vec4 c=${map?'texture2D(m,u)':'vec4(1.)'};${o.at?`if(c.a<${o.at})discard;`:''}c.rgb*=t*vec3(${c.map(v=>v.toFixed(3))});gl_FragColor=vec4(fg(c.rgb,d),${o.tr?'c.a':'1.'});}`});}
  // quads: list of [p0,p1,p2,p3 (ccw from lower left), u0,v0,u1,v1, tint, phase]
  quads(l){const n=l.length,p=new Float32Array(n*12),u=new Float32Array(n*8),t=new Float32Array(n*12),h=new Float32Array(n*4),ix=[];l.forEach((q,i)=>{for(let k=0;k<4;k++){p.set(q[k],i*12+k*3);t.set(q[8]||[1,1,1],i*12+k*3);h[i*4+k]=q[9]||0;}u.set([q[4],q[5],q[6],q[5],q[6],q[7],q[4],q[7]],i*8);const b=i*4;ix.push(b,b+1,b+2,b,b+2,b+3);});
    const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('uv',new T.BufferAttribute(u,2));g.setAttribute('tint',new T.BufferAttribute(t,3));g.setAttribute('ph',new T.BufferAttribute(h,1));g.setIndex(ix);return g;}
  stands(){
    const S=this.m.stadium,rs=S.rows||22,by={},con=[],roof=[],bd=[],fas=[],r=rnd(S.seed||5);this.anim=[];
    // four sides: origin at the front of the stand, u along, n outwards
    const sides={E:{o:[0,0,8.5],u:[1,0,0],n:[0,0,1],L:78},W:{o:[0,0,-113.5],u:[-1,0,0],n:[0,0,-1],L:78},N:{o:[41.5,0,-52.5],u:[0,0,-1],n:[1,0,0],L:118},M:{o:[-41.5,0,-52.5],u:[0,0,1],n:[-1,0,0],L:118}};
    for(const[k,s]of Object.entries(sides)){const cr0=S.crowd[k];if(!cr0)continue;const secs=Array.isArray(cr0)?cr0:[[0,1,cr0]];const P=(a,y,n)=>[s.o[0]+s.u[0]*a+s.n[0]*n,y,s.o[2]+s.u[2]*a+s.n[2]*n],h=s.L/2;const R=(S.tier||{})[k]||rs,two=(S.two||'').includes(k),dy=.40,dn=.80;
      let y=1.25,n=0;con.push([P(-h,0,0),P(h,0,0),P(h,y,0),P(-h,y,0),0,0,s.L/3,.5,[.55,.56,.60],0]);
      for(let i=0;i<R;i++){
        if(two&&i===Math.floor(R*.5)){con.push([P(-h,y,n),P(h,y,n),P(h,y,n+3.5),P(-h,y,n+3.5),0,0,s.L/3,1,[.2,.2,.22],0]);n+=2.2;const y1=y+2.7;fas.push([P(-h,y+1.2,n),P(h,y+1.2,n),P(h,y1+.5,n),P(-h,y1+.5,n),0,0,1,1,S.fascia||[.16,.24,.52],0]);y=y1;}
        const dark=.74+.26*Math.max(0,1-i/R*.9),sh=dark*(two&&i<R*.5&&i>R*.3?.8:1);
        con.push([P(-h,y,n),P(h,y,n),P(h,y,n+dn),P(-h,y,n+dn),0,0,s.L/3,.5,[.30*sh,.32*sh,.38*sh],0]);con.push([P(-h,y,n+dn),P(h,y,n+dn),P(h,y+dy,n+dn),P(-h,y+dy,n+dn),0,.5,s.L/3,1,(S.seat||[.20,.28,.60]).map(v=>v*sh),0]);
        // people: 512 px strip = 26 people, about 14.3 m
        const seg=14.3/2;for(let a=-h;a<h-.1;a+=seg){const fr_=(a+h)/s.L,cr=(secs.find(z=>fr_>=z[0]&&fr_<z[1])||secs[0])[2],q=by[cr]||(by[cr]=[]);const u0=Math.floor(r()*26)/26,w=Math.min(seg,h-a),t=sh*(.86+.2*r());if(r()<(S.empty||.04))continue;q.push([P(a,y,n+.42),P(a+w,y,n+.42),P(a+w,y+1.32,n+.42),P(a,y+1.32,n+.42),u0,0,u0+w/14.3,1,[t,t,t*1.03],r()]);}
        y+=dy;n+=dn;}
      con.push([P(-h,y,n),P(h,y,n),P(h,y+7,n),P(-h,y+7,n),0,0,s.L/6,1,[.13,.14,.18],0]);
      if((S.roof||'EWNM').includes(k)){const yr=y+6.2;roof.push([P(-h,yr,n+1),P(h,yr,n+1),P(h,yr+1.6,n*.10),P(-h,yr+1.6,n*.10),0,0,1,1,[.075,.08,.10],0]);fas.push([P(-h,yr+.9,n*.10),P(h,yr+.9,n*.10),P(h,yr+2.5,n*.10),P(-h,yr+2.5,n*.10),0,0,1,1,S.fascia||[.20,.30,.62],0]);
        for(let a=-h+6;a<h;a+=13)roof.push([P(a-.12,1,n*.42),P(a+.12,1,n*.42),P(a+.12,yr+1,n*.42),P(a-.12,yr+1,n*.42),0,0,1,1,[.30,.32,.38],0]);}
      // boards in front
      const bw=k==='N'||k==='M'?108:74,bn=k==='N'||k==='M'?-3.2:-2.6,bh=.95;if(!(S.noboards||'').includes(k))for(let a=-bw/2,i=0;a<bw/2;a+=36,i++){const w=Math.min(36,bw/2-a),fl=0;bd.push([P(a,0,bn),P(a+w,0,bn),P(a+w,bh,bn+.12),P(a,bh,bn+.12),i*.33+w/36,0,i*.33,1,[.93,.93,.95],0]);}
    }
    this.mesh(this.quads(con),this.flat(this.tx['concrete.png']),1);this.mesh(this.quads(roof.concat(fas)),this.flat(null),1);
    if(S.boards!==false){for(const q of bd){const cx=(q[0][0]+q[1][0])/2;}const m=this.flat(this.tx['boards.png']);m.side=T.DoubleSide;this.mesh(this.quads(bd),m,1);}
    for(const[c,q]of Object.entries(by)){const m=this.flat(this.tx['crowd_'+c+'.png'],{anim:1,at:.5});this.mesh(this.quads(q),m,2);m.cn=c;this.anim.push(m);}
    // sky + floodlights
    const sk=new T.Mesh(new T.SphereGeometry(300,16,12),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,vertexShader:`varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec3 p;void main(){float h=clamp(p.y/300.,0.,1.);gl_FragColor=vec4(mix(${this.m.light==='day'?'vec3(.72,.80,.88),vec3(.36,.55,.80)':'vec3(.085,.10,.145),vec3(.012,.016,.04)'},pow(h,.55)),1.);}`}));sk.renderOrder=-1;this.s.add(sk);
    if(this.m.light!=='day'){const cv=document.createElement('canvas');cv.width=cv.height=64;const x=cv.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.12,'rgba(235,242,255,.85)');g.addColorStop(.35,'rgba(170,195,240,.22)');g.addColorStop(1,'rgba(120,150,220,0)');x.fillStyle=g;x.fillRect(0,0,64,64);const t=new T.CanvasTexture(cv);
      for(const[a,b]of[[52,16],[-52,16],[52,-121],[-52,-121]])for(let i=0;i<4;i++)for(let j=0;j<3;j++){const sp=new T.Sprite(new T.SpriteMaterial({map:t,blending:T.AdditiveBlending,depthWrite:false,transparent:true}));sp.position.set(a+(i-1.5)*1.7,31+j*1.6,b);sp.scale.setScalar(j===1&&i===1?26:6);this.s.add(sp);}}
  }
  goal(z,d=1){
    const y=2.44,x=3.72,r=.06,m=new T.MeshBasicMaterial({color:new T.Color(.90,.92,.93)}),m2=new T.MeshBasicMaterial({color:new T.Color(.62,.65,.68)});
    const bar=(a,b,rr,mt)=>{const v=new T.Vector3().subVectors(b,a),g=new T.CylinderGeometry(rr,rr,v.length(),6);const o=new T.Mesh(g,mt);o.position.copy(a).addScaledVector(v,.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.clone().normalize());o.renderOrder=3;this.s.add(o);};const V=(...a)=>new T.Vector3(...a);
    bar(V(-x,0,z),V(-x,y+r,z),r,m);bar(V(x,0,z),V(x,y+r,z),r,m);bar(V(-x-r,y+r,z),V(x+r,y+r,z),r,m);
    const D=1.9*d,D1=.95*d;for(const s of[-1,1]){bar(V(s*x,y,z),V(s*x,y-.05,z+D1),.022,m2);bar(V(s*x,y-.05,z+D1),V(s*x,0,z+D),.022,m2);}
    // net: grid mesh deformed on the CPU
    const nu=24,nv=16,g=new T.PlaneGeometry(1,1,nu,nv),p=g.attributes.position,uv=g.attributes.uv,base=[];
    const prof=[[0,y,0],[.32,y-.03,D1],[1,.02,D]];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const u=i/nu,v=j/nv,k=j*(nu+1)+i;let a,b,w;if(v<prof[1][0]){w=v/prof[1][0];a=prof[0];b=prof[1];}else{w=(v-prof[1][0])/(1-prof[1][0]);a=prof[1];b=prof[2];}base.push([(u*2-1)*x,a[1]+(b[1]-a[1])*w-.05*Math.sin(Math.PI*u)*Math.sin(Math.PI*v),z+a[2]+(b[2]-a[2])*w+.10*d*Math.sin(Math.PI*v)]);uv.setXY(k,u*2*x/.24,v*3.5/.24);}
    base.forEach((q,i)=>p.setXYZ(i,...q));const mt=this.flat(this.tx['net.png'],{at:.35,tr:1,c:[.86,.88,.9]});mt.depthWrite=false;const tn=new Float32Array(base.length*3).fill(1);g.setAttribute('tint',new T.BufferAttribute(tn,3));g.setAttribute('ph',new T.BufferAttribute(new Float32Array(base.length),1));const back=this.mesh(g,mt,12);
    if(z===0)this.net={p,base,d};
    const l=[];for(const s of[-1,1]){const q=[[s*x,0,z],[s*x,.02,z+D],[s*x,y-.05,z+D1],[s*x,y,z]];l.push(q);}
    for(const q of l){const g2=new T.BufferGeometry();g2.setAttribute('position',new T.BufferAttribute(new Float32Array(q.flat()),3));g2.setAttribute('uv',new T.BufferAttribute(new Float32Array(q.flatMap(v=>[(v[2]-z)/.24,v[1]/.24])),2));g2.setAttribute('tint',new T.BufferAttribute(new Float32Array(12).fill(1),3));g2.setAttribute('ph',new T.BufferAttribute(new Float32Array(4),1));g2.setIndex([0,1,2,0,2,3]);this.mesh(g2,mt,12);}
  }
  player(p,id){
    const b=this.body,h=this.heads[p.head],pos=[...b.pos],uv=[...b.uv],bi=[],bw=[];for(let i=0;i<b.skin.length;i+=3){bi.push(b.skin[i],b.skin[i+1]);bw.push(b.skin[i+2],1-b.skin[i+2]);}
    const nb=pos.length/3,ix=[],gr=[];const add=(l,mi)=>{const s=ix.length;for(const t of l)ix.push(t);gr.push([s,l.length,mi]);};
    const t=b.tri;add([...t.kit,...(p.sleeve==='long'?t.long:t.short)],0);const hd=p.hand==='open'?t.hand_open:p.hand==='fist'?t.hand_fist:t.hand;const sk=[...(p.sleeve==='long'?[]:t.arm),...t.leg];add(sk,1);add(hd,p.glove?5:1);add(t.boot,2);
    const hv=v=>{const y=v;let a=(y-1.455)/.05;a=Math.min(1,Math.max(0,a));let c=(y-1.50)/.075;c=Math.min(1,Math.max(0,c));return y<1.50?[2,3,1-a,a]:[3,4,1-c,c];};
    const addh=(P,U,TT,mi,pin)=>{const o=pos.length/3;for(let i=0;i<P.length;i+=3){pos.push(P[i],P[i+1],P[i+2]);const w=pin?[4,4,1,0]:hv(P[i+1]);bi.push(w[0],w[1]);bw.push(w[2],w[3]);}for(const q of U)uv.push(q);add(TT.map(q=>q+o),mi);return o;};
    const fo=addh(h.n,h.uv,h.t,3);const fh=h.n.length;const hs=h.hair[p.hair];if(hs)addh(hs.p,hs.uv,hs.t,4,1);
    const g=new T.BufferGeometry(),pa=new T.BufferAttribute(new Float32Array(pos),3);g.setAttribute('position',pa);g.setAttribute('uv',new T.BufferAttribute(new Float32Array(uv),2));g.setAttribute('bi',new T.BufferAttribute(new Float32Array(bi),2));g.setAttribute('bw',new T.BufferAttribute(new Float32Array(bw),2));g.setIndex(ix);g.computeVertexNormals();
    // weld normals of coincident vertices (uv seams)
    const nm=g.attributes.normal,mp=new Map();for(let i=0;i<nm.count;i++){const k=[0,1,2].map(c=>Math.round(pos[i*3+c]*2500)).join();(mp.get(k)||mp.set(k,[]).get(k)).push(i);}for(const l of mp.values())if(l.length>1){const s=[0,0,0];for(const i of l){s[0]+=nm.getX(i);s[1]+=nm.getY(i);s[2]+=nm.getZ(i);}const q=Math.hypot(...s)||1;for(const i of l)nm.setXYZ(i,s[0]/q,s[1]/q,s[2]/q);}
    for(const[s,c,mi]of gr)g.addGroup(s,c,mi);
    const bq=Array.from({length:19},()=>new T.Vector4(0,0,0,1)),bp=b.joint.map(j=>new T.Vector3(...j)),bj=b.joint.map(j=>new T.Vector3(...j)),U={bq:{value:bq},bp:{value:bp},bj:{value:bj},sc:{value:(p.height||1.8)/1.8},root:{value:new T.Vector3()},...this.lu};
    const tone=p.tone||h.tone||[205,160,130];const mk=(map,tint,o={})=>new T.ShaderMaterial({side:o.ds?T.DoubleSide:T.FrontSide,uniforms:{...U,m:{value:map},ti:{value:new T.Color(...tint)}},vertexShader:VS+LIT+`varying vec2 u;varying vec3 l;varying float d;void main(){u=uv;vec3 w=sk(position),n=sn(normal);l=lit(n,normalize(cameraPosition-w));${o.sp?`vec3 h_=normalize(L0+normalize(cameraPosition-w));l+=vec3(${o.sp})*pow(max(0.,dot(n,h_)),14.);`:''}vec4 p=viewMatrix*vec4(w,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
      fragmentShader:`uniform sampler2D m;uniform vec3 ti;varying vec2 u;varying vec3 l;varying float d;${this.fogU()}void main(){vec4 c=texture2D(m,u);${o.at?'if(c.a<.5)discard;':''}gl_FragColor=vec4(fg(min(vec3(1.),c.rgb*ti*l*${(this.m.gain||1.12).toFixed(2)}),d),1.);}`});
    const hc=h.hairc,face=mk(this.tx[`face_${p.head}_n.png`],[1.16,1.13,1.10],{sp:.05,ds:1});const mats=[mk(this.tx['kit_'+p.kit+'.png'],[1,1,1]),mk(this.tx['skin.png'],tone.map(v=>v/205),{sp:.05}),mk(this.tx['boot_'+p.boot+'.png'],[1,1,1],{sp:.18}),face,mk(this.tx[/shag|curl/.test(p.hair)?'hairw.png':'hair.png'],hc.map(v=>v/255*2.1),{ds:1,at:1,sp:.10}),mk(this.tx['skin.png'],(p.glove||[30,30,34]).map(v=>v/205))];
    const mesh=this.mesh(g,mats,5);
    const sh=this.sh.map(([lx,lz,a],k)=>{const mt=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:U,vertexShader:VS+`varying float a;void main(){vec3 w=sk(position);a=${a.toFixed(3)}*clamp(1.12-w.y*.42,0.15,1.);float y=max(w.y,0.);w=vec3(w.x+y*${lx.toFixed(3)},.012,w.z+y*${lz.toFixed(3)});gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,fragmentShader:`varying float a;void main(){gl_FragColor=vec4(.02,.035,.03,a);}`,
      stencilWrite:true,stencilRef:(id*this.sh.length+k)%254+1,stencilFunc:T.NotEqualStencilFunc,stencilZPass:T.ReplaceStencilOp,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});const s=this.mesh(g,mt,4);return s;});
    const sg=g;return{p,mesh,sh,U,h,pa,fo,face,ex:'n',on:true};
  }
  mkball(){const g=new T.SphereGeometry(.112,14,10);const U=this.lu;const m=new T.ShaderMaterial({uniforms:{...U,m:{value:this.tx['ball.png']}},vertexShader:LIT+`varying vec2 u;varying vec3 l;varying float d;void main(){u=uv;vec3 n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);l=lit(n,n);vec4 p=viewMatrix*w;d=-p.z;gl_Position=projectionMatrix*p;}`,fragmentShader:`uniform sampler2D m;varying vec2 u;varying vec3 l;varying float d;${this.fogU()}void main(){gl_FragColor=vec4(fg(min(vec3(1.),texture2D(m,u).rgb*l*1.12),d),1.);}`});
    this.ball=this.mesh(g,m,5);this.bsh=this.sh.map(([lx,lz,a])=>{const s=this.mesh(new T.CircleGeometry(.115,12).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:new T.Color(.02,.03,.025),transparent:true,opacity:a*1.25,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),4);s.l=[lx,lz,a];return s;});}
  // F: Float32Array of one frame
  draw(F,i){
    const m=this.m;let o=0;const c=this.cam;c.fov=F[6];c.position.set(F[0],F[1],F[2]);c.up.set(0,1,0);c.lookAt(F[3],F[4],F[5]);if(F[7])c.rotateZ(F[7]);c.updateProjectionMatrix();if(m.vs)c.projectionMatrix.elements[5]*=m.vs,c.projectionMatrixInverse.copy(c.projectionMatrix).invert();o=8;
    this.ball.position.set(F[o],F[o+1],F[o+2]);this.ball.quaternion.set(F[o+3],F[o+4],F[o+5],F[o+6]);this.ball.visible=F[o+1]>-5;this.bsh.forEach(s=>{const y=Math.max(0,F[8+1]-.11);s.position.set(F[8]+y*s.l[0],.013,F[10]+y*s.l[1]);s.visible=this.ball.visible;s.material.opacity=s.l[2]*1.3*Math.max(.1,1-y*.16);});o=15;
    // net bulge: centre x,y, depth
    const n=this.net;if(n){const bx=F[o],by=F[o+1],bz=F[o+2],w=F[o+3];n.base.forEach((q,k)=>{const e=Math.exp(-((q[0]-bx)**2/(w*w)+(q[1]-by)**2/(w*w*.8)));const free=Math.min(1,(2.44-q[1])*2.2)*Math.min(1,(3.66-Math.abs(q[0]))*1.6)*Math.min(1,q[1]*4+.1);n.p.setXYZ(k,q[0],q[1]+bz*e*.18*free,q[2]+n.d*bz*e*free);});n.p.needsUpdate=true;}o=19;
    const cele=F[o+1];this.anim.forEach(a=>{a.uniforms.fr.value=F[o];a.uniforms.dz.value=cele>.5&&(m.stadium.cheer||'').includes(a.cn)?1:0;});o=21;
    const J=this.body.joint,PA=this.body.parent;
    for(const p of this.pl){const vis=F[o]>.5;p.mesh.visible=vis;p.sh.forEach(s=>s.visible=vis&&F[o]<1.5);const e=F[o+1]>.5?'o':'n';if(e!==p.ex){p.ex=e;p.face.uniforms.m.value=this.tx[`face_${p.p.head}_${e}.png`];const a=p.pa.array;a.set(p.h[e],p.fo*3);p.pa.needsUpdate=true;}
      if(vis){const q=p.U.bq.value,P=p.U.bp.value;for(let k=0;k<19;k++){const b=o+5+k*4;q[k].set(F[b],F[b+1],F[b+2],F[b+3]);}p.U.root.value.set(F[o+2],0,F[o+4]);const s=p.U.sc.value;P[0].set(0,F[o+3]/s,0);const v=new T.Vector3(),Q=new T.Quaternion();for(let k=1;k<19;k++){const a=PA[k];v.set(J[k][0]-J[a][0],J[k][1]-J[a][1],J[k][2]-J[a][2]);Q.set(q[a].x,q[a].y,q[a].z,q[a].w);v.applyQuaternion(Q);P[k].copy(P[a]).add(v);}}
      o+=81;}
    const fade=F[o]||0;
    this.r.clear();this.r.render(this.s,this.cam);
    this.hud.draw(i,this);this.ht.needsUpdate=true;this.r.render(this.ov,this.oc);if(fade>0){this.fade.material.opacity=fade;this.r.render(this.fs,this.oc);}
  }
}
