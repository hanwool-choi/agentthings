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
    const m=this.m,r=this.r=new T.WebGLRenderer({canvas:this.c,antialias:!!m.aa,preserveDrawingBuffer:true,stencil:true,powerPreference:'low-power'});r.debug.checkShaderErrors=true;r.setPixelRatio(1);r.setSize(m.w,m.h,false);const P2=this.p2=m.look==='ps2';this.rw=P2?Math.round(m.w*(m.ir||1)):m.w;this.rh=P2?Math.round(m.h*(m.ir||1)):m.h;r.outputColorSpace=T.LinearSRGBColorSpace;r.autoClear=false;
    T.ColorManagement.enabled=false;
    const s=this.s=new T.Scene();this.cam=new T.PerspectiveCamera(20,m.w/m.h,.15,400);
    this.body=await J('body.json');if(this.m.players.some(p=>p.hd))this.bodyhd=await J(this.p2?'body_ps2.json':'body_hd.json');this.heads={};this.tx={};
    const need=new Set(['grass.png','mow.png','worn.png','boards.png','hair.png','hairw.png','skin.png','ball.png','net.png','concrete.png']);
    for(const p of m.players){need.add('kit_'+p.kit+'.png');need.add('boot_'+p.boot+'.png');for(const e of(p.exprs||['n','o']))need.add(`face_${p.head}_${e}.png`);if(isNaN(p.head))need.add(`hair_${p.head}.png`);}
    if(m.stadium.kind==='thfc')for(const n of['boards19.png','boards19b.png','extras.png'])need.add(n);if(m.ball)need.add(m.ball);if(m.net)need.add(m.net);if(m.stadium.ribbon)need.add(m.stadium.ribbon);if(m.flag)need.add(m.flag.tex);
    for(const c of Object.values(m.stadium.crowd))for(const z of(Array.isArray(c)?c:[[0,1,c]]))need.add('crowd_'+z[2]+'.png');
    this.has2=new Set(this.p2?await J('ps2/list.json'):[]);
    await Promise.all([...need].map(async n=>{this.tx[n]=await tex(this.p2&&/^(kit_|face_|hair_|crowd_(tot|bur))/.test(n)&&this.has2.has(n)?'ps2/'+n:n,{rep:/grass|mow|worn|boards|net|concrete|crowd|ribbon|hair(?!_)/.test(n),top:/kit_|face_|hair|skin|boot_/.test(n),an:/grass|kit|boards|net|ribbon|flag/.test(n)?4:1});}));
    await Promise.all([...new Set(m.players.map(p=>p.head))].map(async h=>{this.heads[h]=await J(`head_${h}.json`);}));
    const day=m.light==='day';
    const N=(...a)=>new T.Vector3(...a).normalize();
    this.lu=day?{L0:{value:N(...(m.sun||[.55,.75,.35]))},L1:{value:N(-.5,.5,.6)},L2:{value:N(0,.2,-1)},C0:{value:new T.Color(.62,.60,.54)},C1:{value:new T.Color(.12,.13,.15)},C2:{value:new T.Color(.05,.06,.08)},AM:{value:new T.Color(.52,.54,.58)}}
      :{L0:{value:N(.62,.60,.50)},L1:{value:N(-.62,.60,.50)},L2:{value:N(.1,.55,-.83)},C0:{value:new T.Color(.44,.45,.46)},C1:{value:new T.Color(.33,.34,.36)},C2:{value:new T.Color(.30,.31,.33)},AM:{value:new T.Color(.44,.45,.49)}};
    if(P2&&!m.lights){const q=m.sun||[-.42,.80,.72];this.lu.L0.value=N(...q);this.lu.C0.value=new T.Color(.70,.67,.59);this.lu.L1.value=N(-q[0]*.6-.5,.25,-q[2]);this.lu.C1.value=new T.Color(.10,.12,.16);this.lu.L2.value=N(0,-1,0);this.lu.C2.value=new T.Color(.03,.05,.02);this.lu.AM.value=new T.Color(.47,.48,.52);}
    if(m.lights){const q=m.lights;[0,1,2].forEach(i=>{this.lu['L'+i].value=N(...q[i][0]);this.lu['C'+i].value=new T.Color(...q[i][1]);});this.lu.AM.value=new T.Color(...q[3]);}
    this.sh=day?[[-(m.sun||[.55,.75,.35])[0]/(m.sun||[.55,.75,.35])[1],-(m.sun||[.55,.75,.35])[2]/(m.sun||[.55,.75,.35])[1],.42]]:[[.62,.62,.235],[-.62,.62,.235],[.62,-.62,.235],[-.62,-.62,.235]].map(q=>[q[0]*(m.shLen||1),q[1]*(m.shLen||1),q[2]*(m.shA||1)]);
    if(P2){const q=m.sun||[-.42,.80,.72];this.sh=[[-q[0]/q[1],-q[2]/q[1],m.shA2??.62]];}
    if(m.stadium.kind!=='none'){this.pitch();if(m.stadium.kind==='thfc')this.thfc();else this.stands();this.goal(0);this.goal(-105,-1);}else this.anim=[];
    this.pl=m.players.map((p,i)=>this.player(p,i));this.mkball();
    this.hud=new Hud(m);await this.hud.init();if(P2&&this.rw<m.w)this.out();if(m.back){const b=new T.CanvasTexture(this.hud.back(m.back));b.colorSpace=T.NoColorSpace;this.bs=new T.Scene();this.bs.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.MeshBasicMaterial({map:b,depthTest:false,depthWrite:false})));}
    // overlay
    this.ov=new T.Scene();this.oc=new T.OrthographicCamera(-1,1,1,-1,0,1);this.ht=new T.CanvasTexture(this.hud.cv);this.ht.colorSpace=T.NoColorSpace;this.ht.minFilter=this.ht.magFilter=P2?T.LinearFilter:T.NearestFilter;this.ht.generateMipmaps=false;this.ht.premultiplyAlpha=true;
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
    if(m.stadium.mowZ){x.fillStyle='rgb(0,150,0)';for(const[a,b_]of m.stadium.mowZ)x.fillRect(X(-36),Z(b_),72*S,(b_-a)*S);x.fillStyle='rgb(0,70,0)';for(const[a,b_]of m.stadium.mowX||[])x.fillRect(X(a),Z(2),(b_-a)*S,109*S);}
    else for(let i=0;i<20;i++){const z=-i*b-(i>9.5?0:0);if(i%2)x.fillStyle='rgb(0,128,0)',x.fillRect(X(-37),Z(z),74*S,b*S);}
    if(ml==='checker'&&!m.stadium.mowZ)for(let i=-7;i<7;i++)if(i&1)x.fillStyle='rgb(0,127,0)',x.fillRect(X(i*b),Z(3),b*S,111*S);
    // wear: centre, goal mouths, touchline of the linesman
    const g=(cx,cz,rx,rz,a)=>{x.save();x.translate(X(cx),Z(cz));x.scale(rx*S,rz*S);const q=x.createRadialGradient(0,0,0,0,0,1);q.addColorStop(0,`rgba(0,0,255,${a})`);q.addColorStop(1,'rgba(0,0,255,0)');x.fillStyle=q;x.fillRect(-1,-1,2,2);x.restore();};
    const wk=m.stadium.wear??1;if(wk>0){x.globalAlpha=wk;g(0,-3,7,4,.75);g(0,-11,3,2.4,.6);g(0,-102,7,4,.7);g(0,-52.5,12,22,.42);g(0,-26,14,16,.30);g(0,-79,14,16,.30);g(0,-52.5,3,3,.4);x.globalAlpha=1;}
    // lines
    x.strokeStyle='rgb(255,0,0)';x.fillStyle='rgb(255,0,0)';x.lineWidth=.13*S;const R=(a,b_,w,h)=>x.strokeRect(X(a),Z(b_),w*S,h*S),C=(cx,cz,r,a0=0,a1=7)=>{x.beginPath();x.arc(X(cx),Z(cz),r*S,a0,a1);x.stroke();};
    R(-34,0,68,105);x.beginPath();x.moveTo(X(-34),Z(-52.5));x.lineTo(X(34),Z(-52.5));x.stroke();C(0,-52.5,9.15);C(0,-52.5,.16);
    for(const s of[0,1]){const z0=s?-105:0,d=s?-1:1;const rr=(w,h)=>x.strokeRect(X(-w/2),d>0?Z(0):Z(-105+h),w*S,h*S);rr(40.32,16.5);rr(18.32,5.5);C(0,z0-d*11,.14);const a=Math.acos(5.5/9.15);const mid=s?-Math.PI/2:Math.PI/2;C(0,z0-d*11,9.15,mid-a,mid+a);}
    for(const[cx,cz,a]of[[-34,0,0],[34,0,Math.PI/2],[34,-105,Math.PI],[-34,-105,-Math.PI/2]])C(cx,cz,1,a,a+Math.PI/2);
    const t=new T.CanvasTexture(cv);t.colorSpace=T.NoColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=6;t.flipY=false;t.wrapS=t.wrapT=T.ClampToEdgeWrapping;
    const P=m.pitch||{};const V=a=>`vec3(${a.map(v=>(v/255).toFixed(4)).join(',')})`;
    const mat=new T.ShaderMaterial({uniforms:{a:{value:t},g:{value:this.tx['grass.png']},mw:{value:this.tx['mow.png']},wr:{value:this.tx['worn.png']}},vertexShader:`varying vec2 w;varying float d;void main(){w=position.xz;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
      fragmentShader:`uniform sampler2D a,g,mw,wr;varying vec2 w;varying float d;${this.fogU()}
      float bd(float v,float px){return 1.-smoothstep(.06-px*.5,.06+px*.5,abs(v));}
      float lines(vec2 w){float px=max(length(fwidth(w))*.75,.004);float x=abs(w.x),z=min(-w.y,105.+w.y),o=0.;
        o=max(o,bd(x-34.,px)*step(-.06,z));o=max(o,bd(z,px)*step(x,34.06));o=max(o,bd(w.y+52.5,px)*step(x,34.));o=max(o,bd(length(w-vec2(0.,-52.5))-9.15,px));
        o=max(o,bd(x-20.16,px)*step(0.,z)*step(z,16.56));o=max(o,bd(z-16.5,px)*step(x,20.22));o=max(o,bd(x-9.16,px)*step(0.,z)*step(z,5.56));o=max(o,bd(z-5.5,px)*step(x,9.22));
        o=max(o,1.-smoothstep(.11-px*.5,.11+px*.5,length(vec2(x,z-11.))));o=max(o,1.-smoothstep(.11-px*.5,.11+px*.5,length(w-vec2(0.,-52.5))));o=max(o,bd(length(vec2(x,z-11.))-9.15,px)*step(16.5,z));o=max(o,bd(length(vec2(x-34.,z))-1.,px)*step(x,34.)*step(0.,z));
        return o*mix(1.,.72,smoothstep(.05,.30,px));}
      void main(){float j=texture2D(mw,w/7.3).r-.5,j2=texture2D(mw,w.yx/5.1+.37).r-.5;vec2 uv=vec2((w.x+44.)/88.,(10.-w.y)/125.);float in_=step(abs(w.x),43.9)*step(w.y,9.9)*step(-114.9,w.y);
      vec3 q=texture2D(a,uv).rgb;float mo=texture2D(a,uv+vec2(j*.010,j2*.0072)*${m.stadium.mowZ?'.22':'1.'}).g;
      ${this.p2?`// comb edges between the mown strips, painted blotches
      float tx=abs(fract(w.y/.30)-.5)*2.+(texture2D(mw,vec2(floor(w.y/.30)*.137,.3)).r-.5)*1.1,tz=abs(fract(w.x/.30)-.5)*2.+(texture2D(mw,vec2(.7,floor(w.x/.30)*.151)).r-.5)*1.1;
      float mr=texture2D(a,uv+vec2((tx-.5)*.0034,(tz-.5)*.0021)).g;float bl=texture2D(wr,w/13.).r*.6+texture2D(wr,w.yx/4.7+.3).r*.4-.5;
      vec3 c=mix(${V(P.light)},${V(P.dark)},clamp(mr*${(1/.863).toFixed(3)},0.,1.)*in_);c*=1.+bl*.13;`:`vec3 c=mix(${V(P.light||[108,126,74])},${V(P.dark||[88,105,62])},smoothstep(.18,.82,mo)*in_);`}
      float n=texture2D(g,w/2.3).r*.62+texture2D(g,w.yx/6.1+.21).r*.38-.5;float nb=texture2D(wr,w/21.).r;
      float we=clamp(q.b*in_*(.35+1.3*nb),0.,1.);${this.p2?`we=clamp(q.b*in_*2.1*smoothstep(.30,.60,nb*.55+texture2D(wr,w/5.3+.4).r*.45),0.,1.);`:''}c=mix(c,${V(P.worn||[128,124,78])},we*${this.p2?'.78':'.62'});c*=1.+n*${(P.grain||.95).toFixed(2)};c*=.93+.14*nb;
      float ln=lines(w);c=mix(c,${V(P.line||[196,206,186])},ln*${(P.lineA||.74).toFixed(2)}*(.90+.5*n));${P.strip?`float o1=max(abs(w.x)-34.,max(w.y,-105.-w.y));vec3 s1=${V(P.strip)}*(1.+n*.35);c=mix(c,s1,smoothstep(${(P.stripAt||1.15).toFixed(2)},${((P.stripAt||1.15)+.12).toFixed(2)},o1));float o2=max(abs(w.x)-36.55,max(w.y-3.62,-109.2-w.y));c=mix(c,vec3(.20,.205,.215)*(.95+.25*n),step(0.,o2));`:''}
      float out_=${P.strip?'0.*':''}max(step(42.6,abs(w.x)),max(step(10.6,w.y),step(w.y,-115.6)));c=mix(c,vec3(.075,.08,.095)*(.9+.3*n),out_);gl_FragColor=vec4(fg(c,d),1.);}`});
    const geo=new T.PlaneGeometry(150,190,1,P.strip?190:1);geo.rotateX(-Math.PI/2);geo.translate(0,0,-52.5);if(P.strip){const q=geo.attributes.position;for(let i=0;i<q.count;i++)q.setY(i,-Math.min(.48,Math.max(0,q.getZ(i)-1.5)*.225));}this.mesh(geo,mat,0);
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
  // rounded bowl with one path for boards, parapet, rows and crowd; measured from the 7 Dec 2019 footage
  thfc(){
    const S=this.m.stadium,r=rnd(S.seed||5),X0=36.6,Z0=3.66,Z1=-109.2,R=4.5,path=[];this.anim=[];
    const add=(x,z,nx,nz)=>{const q=path[path.length-1];path.push({x,z,nx,nz,s:q?q.s+Math.hypot(x-q.x,z-q.z):0});};
    const line=(a,b,n,st)=>{const L=Math.hypot(b[0]-a[0],b[1]-a[1]),k=Math.ceil(L/st);for(let i=0;i<=k;i++)add(a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k,...n);};const arc=(cx,cz,a0)=>{for(let i=1;i<8;i++){const a=a0+i/8*Math.PI/2;add(cx+R*Math.cos(a),cz+R*Math.sin(a),Math.cos(a),Math.sin(a));}};
    line([X0,Z1+R],[X0,Z0-R],[1,0],7.15);arc(X0-R,Z0-R,0);line([X0-R,Z0],[-X0+R,Z0],[0,1],7.15);arc(-X0+R,Z0-R,Math.PI/2);line([-X0,Z0-R],[-X0,Z1+R],[-1,0],7.15);arc(-X0+R,Z1+R,Math.PI);line([-X0+R,Z1],[X0-R,Z1],[0,-1],7.15);arc(X0-R,Z1+R,Math.PI*1.5);add(X0,Z1+R,1,0);
    const gs=q=>Math.max(0,q.nz)**2,at=(q,d,y)=>{const g=gs(q),e=d-(d>1?Math.min(d-1,1.5)*.85*g:0);return[q.x+q.nx*e,y-(.46+(y>1?.18:0))*g,q.z+q.nz*e];};const seg=(f)=>{for(let i=0;i+1<path.length;i++)f(path[i],path[i+1],i);};
    const con=[],flat=[],bd=[],ex=[],by={},byM={};con.M=[];flat.M=[];ex.M=[];const nearSide=q=>q.nx<-.02;   // main-stand side: hidden while its own gantry camera is on air
    const strip=(l,d0,y0,d1,y1,t,us=3,v0=0,v1=.5)=>seg((a,b)=>(nearSide(a)&&nearSide(b)&&l.M?l.M:l).push([at(a,d0,y0),at(b,d0,y0),at(b,d1,y1),at(a,d1,y1),a.s/us,v0,b.s/us,v1,t,0]));
    // LED boards: panel coordinate along the path (measured panel edges), content decided per frame in the shader
    const kn=[],pcAt=(f,v)=>{let best=null;for(let i=0;i+1<path.length;i++){const a=path[i],b=path[i+1];if(f(a,b)){const t=v(a,b);if(t>=-1e-6&&t<=1+1e-6){best=a.s+(b.s-a.s)*t;break;}}}return best;};
    const farS=z=>pcAt((a,b)=>a.nx>.99&&b.nx>.99,(a,b)=>(z-a.z)/(b.z-a.z||1e9)),goalS=x=>pcAt((a,b)=>a.nz>.99&&b.nz>.99,(a,b)=>(x-a.x)/(b.x-a.x||1e9));
    kn.push([path[0].s,(path[0].z+29.8)/8.6],[farS(-4),3],[goalS(31.66),4],[goalS(-31.66),4+63.32/8.75]);{const e=path[path.length-1].s,l=kn[3];kn.push([e,l[1]+(e-l[0])/8.6]);}
    const pc=s=>{for(let i=0;i+1<kn.length;i++)if(s<=kn[i+1][0]+1e-6)return kn[i][1]+(s-kn[i][0])/(kn[i+1][0]-kn[i][0])*(kn[i+1][1]-kn[i][1]);return kn[4][1];};
    seg((a,b)=>{if(b.s-a.s<1e-6)return;const cuts=[a.s,...kn.map(k=>k[0]).filter(v=>v>a.s+1e-4&&v<b.s-1e-4),b.s];for(let i=0;i+1<cuts.length;i++){const t0=(cuts[i]-a.s)/(b.s-a.s),t1=(cuts[i+1]-a.s)/(b.s-a.s),mm=(t,dd,yy)=>{const A_=at(a,dd,yy),B_=at(b,dd,yy);return A_.map((w,j)=>w+(B_[j]-w)*t);};const h=.95-.09*Math.max(0,a.nz)**2;bd.push([mm(t0,0,.02),mm(t1,0,.02),mm(t1,.03,h),mm(t0,.03,h),pc(cuts[i]),0,pc(cuts[i+1]),1,[1,1,1],0]);}});
    strip(flat,.05,.95,.35,.95,[.12,.12,.13]);strip(flat,2.6,0,2.6,1.28,[.44,.445,.46]);strip(flat,2.6,1.28,3.1,1.28,[.56,.565,.58]);strip(flat,2.62,1.56,2.64,1.60,[.66,.68,.71]);strip(flat,2.62,1.42,2.64,1.44,[.5,.52,.55]);
    let y=1.02,d=3.1;const rows=S.rows||30,dy=.42,dn=.80,ais=17.2;
    const tier=(n0,n1,dy)=>{for(let i=n0;i<n1;i++){const sh=.92-.30*Math.min(1,i/26);
        strip(con,d,y,d+dn,y,[.34*sh,.36*sh,.42*sh]);strip(con,d+dn,y,d+dn,y+dy,[.22*sh,.25*sh,.38*sh],3,.5,1);
        seg((a,b)=>{const L=(b.s-a.s);if(L<.05)return;const w0=Math.hypot(at(b,d,0)[0]-at(a,d,0)[0],at(b,d,0)[2]-at(a,d,0)[2]);const side=a.nz>.5?'E':a.nz<-.5?'W':a.nx>0?'N':'M';const cr=S.crowd[side];if(!cr)return;
          // split at the stairways
          const k=Math.floor(a.s/ais),e=(k+1)*ais;const parts=e<b.s&&L>3?[[0,(e-a.s)/L-.09],[(e-a.s)/L+.09,1]]:[[0,1]];
          for(const[p0,p1]of parts){if(p1-p0<.08)continue;const l=(q,t)=>q;const mix=(t,yy)=>{const A_=at(a,d+.40,yy),B_=at(b,d+.40,yy);return A_.map((v,j)=>v+(B_[j]-v)*t);};const B_y=nearSide(a)&&nearSide(b)?byM:by,q=B_y[cr]||(B_y[cr]=[]);const w=w0*(p1-p0),u0=Math.floor(r()*26)/26,t=sh*(1.18+.34*r());if(r()<(S.empty??.02))continue;q.push([mix(p0,y),mix(p1,y),mix(p1,y+1.32),mix(p0,y+1.32),u0,0,u0+w/14.3,1,[t,t,t*1.04],r()]);}
          if(parts.length>1){const t0=(e-a.s)/L;const m2=(t,dd,yy)=>{const A_=at(a,dd,yy),B_=at(b,dd,yy);return A_.map((v,j)=>v+(B_[j]-v)*t);};(nearSide(a)?con.M:con).push([m2(t0-.085,d,y+.01),m2(t0+.085,d,y+.01),m2(t0+.085,d+dn,y+.01),m2(t0-.085,d+dn,y+.01),0,0,.4,.3,[.52*sh,.54*sh,.60*sh],0],[m2(t0-.085,d+dn-.01,y),m2(t0+.085,d+dn-.01,y),m2(t0+.085,d+dn-.01,y+dy),m2(t0-.085,d+dn-.01,y+dy),0,0,.4,.3,[.30*sh,.32*sh,.37*sh],0]);}
        });
        y+=dy;d+=dn;}};
    tier(0,rows,dy);strip(flat,d,y,d,y+3.2,[.16,.17,.21]);if(S.ribbon){const rb=[];strip(rb,d-.1,y+1.75,d-.1,y+2.95,[1,1,1],10,0,1);this.mesh(this.quads(rb),this.flat(this.tx[S.ribbon]),1);}else strip(flat,d-.1,y+2.0,d-.1,y+2.9,S.fascia||[.10,.13,.30]);y+=3.2;d-=2.5;tier(rows,rows+14,.55);strip(flat,d,y,d,y+9,[.06,.065,.085]);strip(flat,d,y+7,8,y+9.5,[.15,.16,.19]);strip(flat,8,y+9.5,7.6,y+10.9,[.80,.82,.86]);seg((a,b)=>{const L=b.s-a.s;if(L<2)return;for(let i=0;i<2;i++){const m2=(t,dd,yy)=>{const A_=at(a,dd,yy),B_=at(b,dd,yy);return A_.map((v,k)=>v+(B_[k]-v)*t);};const c=.25+.5*i;(nearSide(a)?flat.M:flat).push([m2(c-.13,9.2,y+8.55),m2(c+.13,9.2,y+8.55),m2(c+.13,8.7,y+9.2),m2(c-.13,8.7,y+9.2),0,0,1,1,[1.25,1.25,1.22],0]);}});
    // way-outs: grey boxes in the lower tier
    for(let k=1;k<path.length;k++){const q=path[k];if(k%6!==3||q.nz>.5||Math.abs(q.nx)+Math.abs(q.nz)>1.01)continue;const dd=3.1+8*.8,yy=1.02+8*.42,tx=-q.nz,tz=q.nx,P=(a,dd,y)=>[q.x+q.nx*dd+tx*a,y,q.z+q.nz*dd+tz*a];
      const cn=nearSide(q)?con.M:con,fl_=nearSide(q)?flat.M:flat;cn.push([P(-1.7,dd-2.4,yy-.6),P(1.7,dd-2.4,yy-.6),P(1.7,dd-2.4,yy+2.2),P(-1.7,dd-2.4,yy+2.2),0,0,1,.5,[.80,.82,.85],0]);fl_.push([P(-.8,dd-2.44,yy-.6),P(.8,dd-2.44,yy-.6),P(.8,dd-2.44,yy+1.6),P(-.8,dd-2.44,yy+1.6),0,0,1,1,[.05,.055,.07],0]);cn.push([P(-1.7,dd-2.4,yy+2.2),P(1.7,dd-2.4,yy+2.2),P(1.7,dd+1,yy+2.4),P(-1.7,dd+1,yy+2.4),0,0,1,.4,[.62,.64,.68],0]);}
    // stewards and photographers between boards and parapet (extras.png: 8 people)
    for(let i=0;i<64;i++){const s=(i+.5+.6*(r()-.5))*path[path.length-1].s/64;let j=0;while(path[j+1].s<s)j++;const a=path[j],b=path[j+1],t=(s-a.s)/(b.s-a.s);const pm=r()<.42?Math.floor(r()*3):3+Math.floor(r()*5);const P=(o,yy)=>{const A_=at(a,1.95,yy),B_=at(b,1.95,yy),L=b.s-a.s;return A_.map((v,k)=>v+(B_[k]-v)*(t+o/L));};(nearSide(a)?ex.M:ex).push([P(-.36,.02),P(.36,.02),P(.36,1.46),P(-.36,1.46),pm/8,0,(pm+1)/8,1,[.95,.95,.95],0]);}
    // corner flags
    for(const[x,z]of[[34,0],[34,-105],[-34,0],[-34,-105]]){flat.push([[x-.02,0,z],[x+.02,0,z],[x+.02,1.5,z],[x-.02,1.5,z],0,0,1,1,[.9,.9,.92],0],[[x,1.12,z],[x-.34*Math.sign(x),1.16,z+.05],[x-.34*Math.sign(x),1.44,z+.05],[x,1.48,z],0,0,1,1,[.12,.17,.40],0]);}
    const cm=this.flat(this.tx['concrete.png']),fm=this.flat(null);this.mesh(this.quads(con),cm,1);this.mesh(this.quads(flat),fm,1);this.near=[this.mesh(this.quads(con.M),cm,1),this.mesh(this.quads(flat.M),fm,1),this.mesh(this.quads(ex.M),this.flat(this.tx['extras.png'],{at:.5}),2)];
    const bm=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{a:{value:this.tx['boards19.png']},b:{value:this.tx['boards19b.png']},st:{value:new T.Vector4(0,0,1,0)},li:{value:0}},vertexShader:`attribute vec3 tint;attribute float ph;varying vec2 u;varying float d;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
      // st: even panels (state, progress), odd panels (state, progress); 0 white, 1 red, 2 white to red (rises), 3 red to white (falls)
      fragmentShader:`uniform sampler2D a,b;uniform vec4 st;uniform float li;varying vec2 u;varying float d;${this.fogU()}
      vec3 des(float f,float v,float red,vec2 gx,vec2 gy){return textureGrad(a,vec2((f+red)*.5,v),gx,gy).rgb;}
      void main(){float p=floor(u.x),f=u.x-p,o=mod(p,2.);vec2 q=o<.5?st.xy:st.zw;vec2 gx=dFdx(u)*vec2(.5,1.),gy=dFdy(u)*vec2(.5,1.);vec3 c;
        if(q.x<.5)c=des(f,u.y,0.,gx,gy);else if(q.x<1.5)c=des(f,u.y,1.,gx,gy);
        else if(q.x<2.5)c=u.y<q.y?des(f,u.y-q.y+1.,1.,gx,gy):des(f,u.y-q.y,0.,gx,gy);
        else c=u.y>1.-q.y?des(f,u.y-1.+q.y,0.,gx,gy):des(f,u.y+q.y,1.,gx,gy);
        if(li>0.){vec3 l=textureGrad(b,vec2(u.x*.5,u.y),gx,gy).rgb;c=mix(c,l,li);}
        c*=mix(1.,.965+.035*cos(u.y*150.),clamp(1.-abs(gy.y)*60.,0.,1.));gl_FragColor=vec4(fg(c,d),1.);}`});this.bdm=bm;this.mesh(this.quads(bd),bm,1);
    this.mesh(this.quads(ex),this.flat(this.tx['extras.png'],{at:.5}),2);
    for(const[b_,ns]of[[by,0],[byM,1]])for(const[c,q]of Object.entries(b_)){const m=this.flat(this.tx['crowd_'+c+'.png'],{anim:1,at:.5});const h=this.mesh(this.quads(q),m,2);m.cn=c;this.anim.push(m);if(ns)this.near.push(h);}
    const sk=new T.Mesh(new T.SphereGeometry(300,16,12),new T.ShaderMaterial({side:T.BackSide,depthWrite:false,vertexShader:`varying float h;void main(){h=normalize(position).y;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying float h;void main(){float t=clamp(h*1.5,0.,1.);gl_FragColor=vec4(mix(vec3(.66,.66,.68),vec3(.26,.33,.46),sqrt(t)),1.);}`}));sk.renderOrder=-1;this.s.add(sk);
  }
  goal(z,d=1){
    const box=this.m.stadium.kind==='thfc';
    const y=2.44,x=3.72,r=.06,m=new T.MeshBasicMaterial({color:new T.Color(.90,.92,.93)}),m2=new T.MeshBasicMaterial({color:new T.Color(.62,.65,.68)});
    const bar=(a,b,rr,mt)=>{const v=new T.Vector3().subVectors(b,a),g=new T.CylinderGeometry(rr,rr,v.length(),6);const o=new T.Mesh(g,mt);o.position.copy(a).addScaledVector(v,.5);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),v.clone().normalize());o.renderOrder=3;this.s.add(o);};const V=(...a)=>new T.Vector3(...a);
    bar(V(-x,0,z),V(-x,y+r,z),r,m);bar(V(x,0,z),V(x,y+r,z),r,m);bar(V(-x-r,y+r,z),V(x+r,y+r,z),r,m);
    const D=(box?2:1.9)*d,D1=(box?2.15:.95)*d,yb=box?2.5:y-.05,wx=box?.16:0;if(box){const wm=new T.MeshBasicMaterial({color:new T.Color(.86,.88,.90)}),nv_=new T.MeshBasicMaterial({color:new T.Color(.13,.17,.34)});for(const s of[-1,1]){bar(V(s*x,.04,z),V(s*(x+.04),.04,z+D),.04,wm);bar(V(s*6.75,-.3,z+D+.55*d),V(s*6.75,2.75,z+D+.55*d),.06,nv_);bar(V(s*6.75,2.70,z+D+.55*d),V(s*(x+wx),yb,z+D1),.008,m2);}bar(V(-x-.04,.04,z+D),V(x+.04,.04,z+D),.04,wm);}
    else for(const s of[-1,1]){bar(V(s*x,y,z),V(s*x,y-.05,z+D1),.022,m2);bar(V(s*x,y-.05,z+D1),V(s*x,0,z+D),.022,m2);}
    // net: grid mesh deformed on the CPU
    const nu=24,nv=16,g=new T.PlaneGeometry(1,1,nu,nv),p=g.attributes.position,uv=g.attributes.uv,base=[];
    const prof=box?[[0,y,0],[.44,yb,D1],[1,.04,D]]:[[0,y,0],[.32,y-.03,D1],[1,.02,D]];for(let j=0;j<=nv;j++)for(let i=0;i<=nu;i++){const u=i/nu,v=j/nv,k=j*(nu+1)+i;let a,b,w;if(v<prof[1][0]){w=v/prof[1][0];a=prof[0];b=prof[1];}else{w=(v-prof[1][0])/(1-prof[1][0]);a=prof[1];b=prof[2];}{const top=v<prof[1][0],sg=box?(top?.16*Math.sin(Math.PI*u)*Math.sin(Math.PI*w*.5+.0)+.05*Math.sin(Math.PI*w):0):.05*Math.sin(Math.PI*u)*Math.sin(Math.PI*v);base.push([(u*2-1)*(x+wx*(top?w:1-w)),a[1]+(b[1]-a[1])*w-sg,z+a[2]+(b[2]-a[2])*w+(box?(top?0:.10*d*Math.sin(Math.PI*w)*Math.sin(Math.PI*u)):.10*d*Math.sin(Math.PI*v))]);}uv.setXY(k,u*2*x/.24,v*3.5/.24);}
    base.forEach((q,i)=>p.setXYZ(i,...q));const mt=this.flat(this.tx[this.m.net||'net.png'],{at:box?.02:.35,tr:1,c:box?[1.02,1.04,1.06]:[.86,.88,.9]});mt.depthWrite=false;const tn=new Float32Array(base.length*3).fill(1);g.setAttribute('tint',new T.BufferAttribute(tn,3));g.setAttribute('ph',new T.BufferAttribute(new Float32Array(base.length),1));const back=this.mesh(g,mt,12);
    if(z===0)this.net={p,base,d};
    const l=[];for(const s of[-1,1]){const q=[[s*x,0,z],[s*x,.02,z+D],[s*(x+wx),yb,z+D1],[s*x,y,z]];l.push(q);}
    for(const q of l){const g2=new T.BufferGeometry();g2.setAttribute('position',new T.BufferAttribute(new Float32Array(q.flat()),3));g2.setAttribute('uv',new T.BufferAttribute(new Float32Array(q.flatMap(v=>[(v[2]-z)/.24,v[1]/.24])),2));g2.setAttribute('tint',new T.BufferAttribute(new Float32Array(12).fill(1),3));g2.setAttribute('ph',new T.BufferAttribute(new Float32Array(4),1));g2.setIndex([0,1,2,0,2,3]);this.mesh(g2,mt,12);}
  }
  player(p,id){
    const b=p.hd?this.bodyhd:this.body,h=this.heads[p.head],pos=[...b.pos],uv=[...b.uv],bi=[],bw=[];for(let i=0;i<b.skin.length;i+=3){bi.push(b.skin[i],b.skin[i+1]);bw.push(b.skin[i+2],1-b.skin[i+2]);}
    const nb=pos.length/3,ix=[],gr=[];const add=(l,mi)=>{const s=ix.length;for(const t of l)ix.push(t);gr.push([s,l.length,mi]);};
    const t=b.tri;add([...t.kit,...(p.sleeve==='long'?t.long:t.short)],0);const hd=[...t.hand,...(p.hand==='fist'?t.hand_fist:t.hand_open)];const sk=[...(p.sleeve==='long'?[]:t.arm),...(p.trousers?[]:t.leg)];add(sk,1);if(p.trousers)add(t.leg,2);add(hd,p.glove?5:1);add(t.boot,2);
    const hv=v=>{const y=v;let a=(y-1.455)/.05;a=Math.min(1,Math.max(0,a));let c=(y-1.50)/.075;c=Math.min(1,Math.max(0,c));return y<1.50?[2,3,1-a,a]:[3,4,1-c,c];};
    const addh=(P,U,TT,mi,pin)=>{const o=pos.length/3;for(let i=0;i<P.length;i+=3){pos.push(P[i],P[i+1],P[i+2]);const w=pin?[4,4,1,0]:hv(P[i+1]);bi.push(w[0],w[1]);bw.push(w[2],w[3]);}for(const q of U)uv.push(q);add(TT.map(q=>q+o),mi);return o;};
    const fo=addh(h.n,h.uv,h.t,3);const fh=h.n.length;const hs=h.hair[p.hair];if(hs&&!p.cap)addh(hs.p,hs.uv,hs.t,4,1);
    if(p.cap){const P=[],U=[],Q=[],bn=p.capk==='beanie',rx=bn?.098:.094,ry=bn?.128:.112,rz=bn?.119:.114,cy=1.682,cz=-.004,N=20,M=7,tl=bn?.02:.18;for(let a=0;a<=M;a++)for(let i=0;i<=N;i++){const f=a/M*1.40-.0,th=i/N*2*Math.PI,lo=.10+tl*Math.sin(th)*.9,e=lo+(Math.PI/2-lo)*(a/M);P.push(rx*Math.cos(e)*Math.cos(th),cy+ry*Math.sin(e),cz+rz*Math.cos(e)*Math.sin(th));U.push(.05,.05);}
      for(let a=0;a<M;a++)for(let i=0;i<N;i++){const k=a*(N+1)+i;Q.push(k,k+N+1,k+1,k+1,k+N+1,k+N+2);}
      if(!bn){const o=P.length/3;for(let i=0;i<=10;i++){const th=Math.PI*(.12+.76*i/10),y0=cy+ry*Math.sin(.10+tl*Math.sin(th)*.9)+.002,q=Math.sin((i/10)*Math.PI);P.push(rx*1.0*Math.cos(th),y0,cz+rz*.97*Math.sin(th),rx*1.02*Math.cos(th),y0-.012*q,cz+rz*Math.sin(th)+.072*q);U.push(.05,.05,.05,.05);}for(let i=0;i<10;i++){const k=o+i*2;Q.push(k,k+1,k+2,k+2,k+1,k+3,k,k+2,k+1,k+2,k+3,k+1);}}
      addh(P,U,Q,6,1);}
    const g=new T.BufferGeometry(),pa=new T.BufferAttribute(new Float32Array(pos),3);g.setAttribute('position',pa);g.setAttribute('uv',new T.BufferAttribute(new Float32Array(uv),2));g.setAttribute('bi',new T.BufferAttribute(new Float32Array(bi),2));g.setAttribute('bw',new T.BufferAttribute(new Float32Array(bw),2));g.setIndex(ix);g.computeVertexNormals();
    // weld normals of coincident vertices (uv seams)
    const nm=g.attributes.normal,mp=new Map();for(let i=0;i<nm.count;i++){const k=[0,1,2].map(c=>Math.round(pos[i*3+c]*2500)).join();(mp.get(k)||mp.set(k,[]).get(k)).push(i);}for(const l of mp.values())if(l.length>1){const s=[0,0,0];for(const i of l){s[0]+=nm.getX(i);s[1]+=nm.getY(i);s[2]+=nm.getZ(i);}const q=Math.hypot(...s)||1;for(const i of l)nm.setXYZ(i,s[0]/q,s[1]/q,s[2]/q);}
    if(h.nf)for(const j of h.nf)nm.setXYZ(fo+j,0,.72,.69);
    for(const[s,c,mi]of gr)g.addGroup(s,c,mi);
    const bq=Array.from({length:19},()=>new T.Vector4(0,0,0,1)),bp=b.joint.map(j=>new T.Vector3(...j)),bj=b.joint.map(j=>new T.Vector3(...j)),U={bq:{value:bq},bp:{value:bp},bj:{value:bj},sc:{value:(p.height||1.8)/1.8},root:{value:new T.Vector3()},...this.lu};
    const tone=p.tone||h.tone||[205,160,130];const mk=(map,tint,o={})=>new T.ShaderMaterial({side:o.ds?T.DoubleSide:T.FrontSide,uniforms:{...U,m:{value:map},ti:{value:new T.Color(...tint)}},vertexShader:VS+LIT+`varying vec2 u;varying vec3 l;varying float d;void main(){u=uv;vec3 w=sk(position),n=sn(normal);l=lit(n,normalize(cameraPosition-w));${o.sp?`vec3 h_=normalize(L0+normalize(cameraPosition-w));l+=vec3(${o.sp})*pow(max(0.,dot(n,h_)),14.);`:''}vec4 p=viewMatrix*vec4(w,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,
      fragmentShader:`uniform sampler2D m;uniform vec3 ti;varying vec2 u;varying vec3 l;varying float d;${this.fogU()}void main(){vec4 c=texture2D(m,u);${o.at?'if(c.a<.5)discard;':''}gl_FragColor=vec4(fg(min(vec3(1.),c.rgb*ti*l*${(this.m.gain||1.12).toFixed(2)}),d),1.);}`});
    const hc=h.hairc,face=mk(this.tx[`face_${p.head}_n.png`],[1.16,1.13,1.10],{sp:.05,ds:1,fc:1});const mats=[mk(this.tx['kit_'+p.kit+'.png'],[1,1,1],p.hd?{ds:1}:{}),mk(this.tx['skin.png'],tone.map(v=>v/205),{sp:.05}),mk(this.tx['boot_'+p.boot+'.png'],[1,1,1],{sp:.18}),face,h.hairtex?mk(this.tx[`hair_${p.head}.png`],[1.08,1.08,1.08],{ds:1,at:1,sp:.06}):mk(this.tx[/shag|curl/.test(p.hair)?'hairw.png':'hair.png'],hc.map(v=>v/255*2.1),{ds:1,at:1,sp:.10}),mk(this.tx['skin.png'],(p.glove||[30,30,34]).map(v=>v/205)),mk(this.tx['skin.png'],(p.cap||[30,30,34]).map(v=>v/205),{ds:1})];
    const mesh=this.mesh(g,mats,5);
    const sh=this.sh.map(([lx,lz,a],k)=>{const mt=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:U,vertexShader:VS+`varying float a;void main(){vec3 w=sk(position);a=${a.toFixed(3)}*clamp(1.12-w.y*.42,0.15,1.);float y=max(w.y,0.);w=vec3(w.x+y*${lx.toFixed(3)},.012,w.z+y*${lz.toFixed(3)});gl_Position=projectionMatrix*viewMatrix*vec4(w,1.);}`,fragmentShader:`varying float a;void main(){gl_FragColor=vec4(.02,.035,.03,a);}`,
      stencilWrite:true,stencilRef:(id*this.sh.length+k)%254+1,stencilFunc:T.NotEqualStencilFunc,stencilZPass:T.ReplaceStencilOp,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2});const s=this.mesh(g,mt,4);return s;});
    const sg=g;return{p,mesh,sh,U,h,pa,fo,face,ex:'n',on:true};
  }
  // cloth held by its two top corners between the hands of one player; hangs with a sag, two travelling waves
  mkflag(){const f=this.m.flag,g=new T.PlaneGeometry(1,1,36,24);const U=this.lu;this.fl=this.mesh(g,new T.ShaderMaterial({side:T.DoubleSide,uniforms:{...U,m:{value:this.tx[f.tex]}},vertexShader:LIT+`varying vec2 u;varying vec3 l;varying float d;void main(){u=uv;vec3 n=normalize(normal);if(dot(n,cameraPosition-position)<0.)n=-n;l=lit(n,n)*.55+.45;vec4 p=viewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}`,fragmentShader:`uniform sampler2D m;varying vec2 u;varying vec3 l;varying float d;${this.fogU()}void main(){gl_FragColor=vec4(fg(min(vec3(1.),texture2D(m,u).rgb*l*1.05),d),1.);}`}),6);}
  drawflag(){const f=this.m.flag,p=this.pl[f.holder],P=p.U.bp.value,s=p.U.sc.value,R=p.U.root.value,t=this.fi/this.m.fps,h=k=>P[k].clone().multiplyScalar(s).add(R),q=k=>{const v=p.U.bq.value[k];return new T.Vector3(.0,-.075,0).applyQuaternion(new T.Quaternion(v.x,v.y,v.z,v.w));};const A=h(12).add(q(11)),B=h(8).add(q(7)),e=B.clone().sub(A),L=e.length(),X=e.clone().divideScalar(L),N=new T.Vector3().crossVectors(X,new T.Vector3(0,1,0)).normalize(),D=new T.Vector3().crossVectors(N,X).normalize().multiplyScalar(-.55).add(new T.Vector3(0,-1,0)).normalize();
    const a=this.fl.geometry.attributes.position,w=f.w,slack=Math.sqrt(Math.max(0,w*w-L*L))*.5;for(let j=0;j<=24;j++)for(let i=0;i<=36;i++){const u=i/36,v=j/24,sag=slack*4*u*(1-u)*(1-.55*v)*.30,o=.035*Math.sin(u*7.5-t*7+v*2.2)*(.25+v)+.022*Math.sin(u*15+t*9.+v*5)*(.2+v)+.10*v*Math.sin(t*2.6+.6)+.05*Math.sin(Math.PI*u)*v;const x=(u-.5)*L*(1-.05*v)+L*.5,k=j*37+i,y=v*f.h+sag;a.setXYZ(k,A.x+X.x*x+D.x*y+N.x*o,A.y+X.y*x+D.y*y+N.y*o,A.z+X.z*x+D.z*y+N.z*o);}
    a.needsUpdate=true;this.fl.geometry.computeVertexNormals();}
  mkball(){const g=new T.SphereGeometry(.112,14,10);const U=this.lu,m_=this.m;const m=new T.ShaderMaterial({uniforms:{...U,m:{value:this.tx[m_.ball||'ball.png']}},vertexShader:LIT+`varying vec2 u;varying vec3 l;varying float d;void main(){u=uv;vec3 n=normalize(mat3(modelMatrix)*normal);vec4 w=modelMatrix*vec4(position,1.);l=lit(n,n);vec4 p=viewMatrix*w;d=-p.z;gl_Position=projectionMatrix*p;}`,fragmentShader:`uniform sampler2D m;varying vec2 u;varying vec3 l;varying float d;${this.fogU()}void main(){gl_FragColor=vec4(fg(min(vec3(1.),texture2D(m,u).rgb*l*1.12),d),1.);}`});
    this.ball=this.mesh(g,m,5);this.bsh=this.sh.map(([lx,lz,a])=>{const s=this.mesh(new T.CircleGeometry(.115,12).rotateX(-Math.PI/2),new T.MeshBasicMaterial({color:new T.Color(.02,.03,.025),transparent:true,opacity:a*1.25,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2}),4);s.l=[lx,lz,a];return s;});}
  // F: Float32Array of one frame
  draw(F,i){
    this.fi=i;const m=this.m;let o=0;const c=this.cam;c.fov=F[6];c.position.set(F[0],F[1],F[2]);c.up.set(0,1,0);c.lookAt(F[3],F[4],F[5]);if(F[7])c.rotateZ(F[7]);c.updateProjectionMatrix();if(m.vs)c.projectionMatrix.elements[5]*=m.vs,c.projectionMatrixInverse.copy(c.projectionMatrix).invert();o=8;
    this.ball.position.set(F[o],F[o+1],F[o+2]);this.ball.quaternion.set(F[o+3],F[o+4],F[o+5],F[o+6]);this.ball.visible=F[o+1]>-5;this.bsh.forEach(s=>{const y=Math.max(0,F[8+1]-.11);s.position.set(F[8]+y*s.l[0],.013,F[10]+y*s.l[1]);s.visible=this.ball.visible;s.material.opacity=s.l[2]*1.3*Math.max(.1,1-y*.16);});o=15;
    // net bulge: centre x,y, depth
    const n=this.net;if(n){const bx=F[o],by=F[o+1],bz=F[o+2],w=F[o+3];n.base.forEach((q,k)=>{const e=Math.exp(-((q[0]-bx)**2/(w*w)+(q[1]-by)**2/(w*w*.8)));const free=Math.min(1,(2.44-q[1])*2.2)*Math.min(1,(3.66-Math.abs(q[0]))*1.6)*Math.min(1,q[1]*4+.1);n.p.setXYZ(k,q[0],q[1]+bz*e*.18*free,q[2]+n.d*bz*e*free);});n.p.needsUpdate=true;}o=19;
    const cele=F[o+1];this.anim.forEach(a=>{a.uniforms.fr.value=F[o];a.uniforms.dz.value=cele>.5&&(m.stadium.cheer||'').includes(a.cn)?1:0;});o=21;
    const J=this.body.joint,PA=this.body.parent;
    for(const p of this.pl){const vis=F[o]>.5;p.mesh.visible=vis;p.sh.forEach(s=>s.visible=vis&&F[o]<1.5);const e=F[o+1]>.5?'o':'n';if(e!==p.ex){p.ex=e;p.face.uniforms.m.value=this.tx[`face_${p.p.head}_${e}.png`];const a=p.pa.array;a.set(p.h[e],p.fo*3);p.pa.needsUpdate=true;}
      if(vis){const q=p.U.bq.value,P=p.U.bp.value;for(let k=0;k<19;k++){const b=o+5+k*4;q[k].set(F[b],F[b+1],F[b+2],F[b+3]);}p.U.root.value.set(F[o+2],0,F[o+4]);const s=p.U.sc.value;P[0].set(0,F[o+3]/s,0);const v=new T.Vector3(),Q=new T.Quaternion();for(let k=1;k<19;k++){const a=PA[k];v.set(J[k][0]-J[a][0],J[k][1]-J[a][1],J[k][2]-J[a][2]);if(m.neck){if(k===4)v.multiplyScalar(m.neck);if(k===6||k===10)v.y-=.022;}Q.set(q[a].x,q[a].y,q[a].z,q[a].w);v.applyQuaternion(Q);P[k].copy(P[a]).add(v);}}
      o+=81;}
    if(this.m.flag){if(!this.fl)this.mkflag();this.drawflag();}
    const fade=F[o]||0;if(this.bdm&&m.bst){const q=m.bst[i];this.bdm.uniforms.li.value=q[0];this.bdm.uniforms.st.value.set(q[1],q[2],q[3],q[4]);}
    const vw=m.view&&m.view[i],kk=m.k1?m.k1[i]:0;const gan=c.position.x<-45&&c.position.y>9;if(this.near)this.near.forEach(o=>o.visible=!gan);const nr=gan?24:c.position.y>9?3:.15;if(c.near!==nr){c.near=nr;c.far=nr>1?420:400;c.updateProjectionMatrix();}
    // off-axis window on the measured picture: [px of the original per output px, centre x, centre y] of a 1920x1080 frame
    if(vw){const fp=540/Math.tan(c.fov*Math.PI/360),[z,cx,cy]=vw,n_=c.near;c.projectionMatrix.makePerspective((cx-960-m.w/2*z)/fp*n_,(cx-960+m.w/2*z)/fp*n_,(540-cy+m.h/2*z)/fp*n_,(540-cy-m.h/2*z)/fp*n_,n_,c.far,T.WebGLCoordinateSystem);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();}
    if(kk){if(!this.rt){this.rt=new T.WebGLRenderTarget(this.rw,this.rh,{samples:m.aa&&this.rw===m.w?4:0,stencilBuffer:true,depthBuffer:true,colorSpace:T.NoColorSpace});this.rt.texture.generateMipmaps=false;this.ws=new T.Scene();this.wm=new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{m:{value:this.rt.texture},k:{value:0},wa:{value:new T.Vector4()}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`uniform sampler2D m;uniform float k;uniform vec4 wa;varying vec2 u;void main(){vec2 p=wa.xy+(u-.5)*wa.zw,q=p;for(int i=0;i<5;i++)q=p/(1.+k*dot(q,q));gl_FragColor=vec4(texture2D(m,(q-wa.xy)/wa.zw+.5).rgb,1.);}`});this.ws.add(new T.Mesh(new T.PlaneGeometry(2,2),this.wm));}
      this.wm.uniforms.k.value=kk;if(vw)this.wm.uniforms.wa.value.set((vw[1]-960)/1920,(540-vw[2])/1920,m.w*vw[0]/1920,m.h*vw[0]/1920);else this.wm.uniforms.wa.value.set(0,0,1,m.h/m.w);this.r.setRenderTarget(this.rt);this.r.clear();this.r.render(this.s,c);this.r.setRenderTarget(this.o1||null);this.r.clear();this.r.render(this.ws,this.oc);}
    else{this.r.setRenderTarget(this.o1||null);this.r.clear();if(this.bs){this.r.render(this.bs,this.oc);this.r.clearDepth();}this.r.render(this.s,this.cam);}
    this.hud.draw(i,this);this.ht.needsUpdate=true;this.r.render(this.ov,this.oc);if(fade>0){this.fade.material.opacity=fade;this.r.render(this.fs,this.oc);}
    if(this.o1){this.r.setRenderTarget(null);this.r.clear();this.r.render(this.os,this.oc);}
  }
  // console output: a small frame buffer with 16-bit colour (4x4 ordered dither per game pixel), then stretched to the picture size
  out(){const m=this.m;this.o1=new T.WebGLRenderTarget(this.rw,this.rh,{stencilBuffer:true,depthBuffer:true,colorSpace:T.NoColorSpace});this.o1.texture.minFilter=this.o1.texture.magFilter=T.NearestFilter;this.o1.texture.generateMipmaps=false;this.os=new T.Scene();
    this.os.add(new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{m:{value:this.o1.texture},s:{value:new T.Vector2(this.rw,this.rh)}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`,fragmentShader:`uniform sampler2D m;uniform vec2 s;varying vec2 u;
      float by(vec2 p){vec2 a=mod(p,2.),b=mod(floor(p*.5),2.);float f=mod(a.x*2.+a.y*3.,4.),g=mod(b.x*2.+b.y*3.,4.);return (f*4.+g+.5)/16.;}
      vec3 px(vec2 p){vec3 c=texture2D(m,(p+.5)/s).rgb;return floor(c*${(m.lev||31).toFixed(1)}+by(p))/${(m.lev||31).toFixed(1)};}
      void main(){vec2 p=u*s-.5,i=floor(p),f=clamp((p-i-.5)*${(m.sharp||1.35).toFixed(2)}+.5,0.,1.);gl_FragColor=vec4(mix(mix(px(i),px(i+vec2(1.,0.)),f.x),mix(px(i+vec2(0.,1.)),px(i+vec2(1.,1.)),f.x),f.y),1.);}`})));}

}
