// On-screen display in the layout of the PS2 era (clock and score on top, cursor name, name bars + radar at the bottom, goal captions, replay mark). Fonts: Liberation Sans (free), widened, dark outline.
import {Menu,swirl} from './menu.js';
export class Hud{
  constructor(m){this.m=m;this.cv=document.createElement('canvas');this.cv.width=m.w;this.cv.height=m.h;this.x=this.cv.getContext('2d');this.k=m.w/512;}
  async init(){await document.fonts.ready;this.img={};for(const n of new Set([...(this.m.himg||[]),...(this.m.teams||[]).map(t=>t.crest).filter(Boolean)])){const i=new Image();i.src='/assets/'+n;await i.decode();this.img[n]=i;}}
  back(p){return swirl(this.m.w,this.m.h,p);}
  // text on the 512-wide grid
  t(s,x,y,h,o={}){const c=this.x,k=this.k;c.save();c.translate(x*k,y*k);c.scale((o.sx||1.2),1);c.font=`${o.w||700} ${h*k}px "Liberation Sans","Noto Sans CJK KR",sans-serif`;c.textAlign=o.a||'left';c.textBaseline='middle';c.lineJoin='round';if(o.ol!==0){c.lineWidth=(o.ol||2.2)*k;c.strokeStyle=o.oc||'rgba(10,12,20,.92)';c.strokeText(s,0,0);}c.fillStyle=o.c||'#f4f6f8';c.fillText(s,0,0);const w=c.measureText(s).width*(o.sx||1.2)/k;c.restore();return w;}
  r(x,y,w,h,c){const k=this.k;this.x.fillStyle=c;this.x.fillRect(Math.round(x*k),Math.round(y*k),Math.round(w*k),Math.round(h*k));}
  grad(x,y,w,h,st){const k=this.k,g=this.x.createLinearGradient(0,y*k,0,(y+h)*k);st.forEach(([p,c])=>g.addColorStop(p,c));this.x.fillStyle=g;this.x.fillRect(Math.round(x*k),Math.round(y*k),Math.round(w*k),Math.round(h*k));}
  // club emblem: the picture named in team.crest, else a plain two-colour shield
  crest(x,y,s,t){const c=this.x,k=this.k,im=t.crest&&this.img[t.crest];if(im){const h=s*k*1.16,w=h*im.width/im.height;c.imageSmoothingQuality='high';c.drawImage(im,x*k-w/2,y*k-h/2,w,h);return;}c.save();c.translate(x*k,y*k);c.scale(s*k/24,s*k/24);const p=()=>{c.beginPath();c.moveTo(-11,-12);c.lineTo(11,-12);c.lineTo(11,2);c.quadraticCurveTo(10,9,0,13);c.quadraticCurveTo(-10,9,-11,2);c.closePath();};p();c.fillStyle=t.c1;c.fill();c.save();p();c.clip();c.fillStyle=t.c2;if(t.pat==='half')c.fillRect(0,-12,12,26);else if(t.pat==='band')c.fillRect(-12,-3,24,8);else c.fillRect(-4,-12,8,26);c.restore();p();c.lineWidth=2;c.strokeStyle='rgba(12,12,16,.95)';c.stroke();c.lineWidth=.8;c.strokeStyle='rgba(255,255,255,.85)';c.stroke();c.restore();}
  pos(p,x,y,w=22,h=11){const col={GK:'#d8b020',CB:'#2f6fd0',SB:'#2f6fd0',DMF:'#2f9f4a',CMF:'#2f9f4a',SMF:'#2f9f4a',AMF:'#2f9f4a',MF:'#2f9f4a',WF:'#c8322c',SS:'#c8322c',CF:'#c8322c'}[p]||'#888';this.r(x,y,w,h,'#101216');this.r(x,y+h-2,w,2,col);this.t(p,x+w/2,y+h/2-.6,8.5,{a:'center',ol:0,sx:1.05});}
  draw(f,pes){
    const c=this.x,m=this.m,W=512,H=m.h/this.k;c.clearRect(0,0,this.cv.width,this.cv.height);const T=m.teams||[];const S=m.safe||{top:26,bottom:H-26};
    for(const e of m.hud||[]){if(f<e.f0||f>=e.f1)continue;const u=f-e.f0,q=e.f1-f,al=Math.min(1,(u+1)/(e.in||6),q/(e.out||6));c.globalAlpha=/^(play|flash|wipe|editp|lineup|load|save|metre)$/.test(e.type)?1:al;this[e.type]&&this[e.type](e,u,f,pes,S,H,T);c.globalAlpha=1;}
  }
  play(e,u,f,pes,S,H,T){const m=this.m;
    const y=S.top+14;const tt=e.t0+(e.run===0?0:u/this.m.fps*(e.rate||1));const mm=String(Math.floor(tt/60)).padStart(2,'0'),ss=String(Math.floor(tt%60)).padStart(2,'0');
    if(m.h>m.w){this.r(12,y-13,122,26,'rgba(8,10,18,.50)');this.r(366,y-13,132,26,'rgba(8,10,18,.50)');}this.t(e.half||'2nd',24,y,15);this.t(`${mm}:${ss}`,66,y,17,{sx:1.16});
    this.crest(384,y,21,T[0]);this.t(`${e.score[0]} - ${e.score[1]}`,432,y,17,{a:'center'});this.crest(480,y,21,T[1]);
    if(e.radar!==0)this.radar(f,pes,S);
    if(e.cur){let id=null;for(const[f0,i]of e.cur)if(f>=f0)id=i;if(id!=null){const p=pes.pl[id],h=this.proj(pes,p,2.12);if(h){const c=this.x,k=this.k;c.fillStyle='rgb(60,130,232)';c.strokeStyle='rgba(8,14,40,.95)';c.lineWidth=1.4*k;c.beginPath();c.moveTo(h[0]-6*k,h[1]-9*k);c.lineTo(h[0]+6*k,h[1]-9*k);c.lineTo(h[0],h[1]);c.closePath();c.stroke();c.fill();this.t(p.p.nm||p.p.name,h[0]/k,h[1]/k-16,12,{a:'center',sx:1.12});}
      const b=S.bottom-14;this.bar(p.p,24,b,1);const o=e.opp?e.opp.reduce((a,[f0,i])=>f>=f0?i:a,null):null;if(o!=null)this.bar(pes.pl[o].p,356,b,-1);}}
  }
  proj(pes,p,y){const r=p.U.root.value,v=pes.cam.position.clone().set(r.x,y*p.U.sc.value,r.z).project(pes.cam);if(v.z>1)return null;const m=this.m,k1=m.k1&&m.k1[pes.fi]||0;let x=v.x*.5,Y_=v.y*.5;if(k1){const vw=m.view&&m.view[pes.fi],w=vw?[(vw[1]-960)/1920,(540-vw[2])/1920,m.w*vw[0]/1920,m.h*vw[0]/1920]:[0,0,1,m.h/m.w];const a=w[0]+x*w[2],b=w[1]+Y_*w[3],f=1+k1*(a*a+b*b);x=(a*f-w[0])/w[2];Y_=(b*f-w[1])/w[3];}return[(x+.5)*m.w,(-Y_+.5)*m.h];}
  bar(p,x,y,d){const w=132;this.r(x,y-9,w,19,'rgba(16,17,20,.42)');const g=d>0?x+4:x+w-17;this.r(g,y-5,13,11,'rgba(230,232,236,.9)');this.r(g+1.5,y-3.5,10,8,'#23262c');this.r(g+1.5,y+.5,10,4,'#e6c02c');const bx=d>0?x+20:x+w-44;this.pos(p.pos||'CMF',bx,y-5.5,24,11.5);const nm=p.nm||p.name;if(d>0)this.t(nm,x+48,y,11.5,{sx:1.08});else this.t(nm,x+w-48,y,11.5,{a:'right',sx:1.08});}
  radar(f,pes,S){const c=this.x,k=this.k,w=122,h=78,x=256-w/2,y=S.bottom-h-2;c.save();c.translate(x*k,y*k);c.scale(k,k);c.strokeStyle='rgba(10,12,18,.55)';const L=()=>{c.strokeRect(0,0,w,h);c.beginPath();c.moveTo(w/2,0);c.lineTo(w/2,h);c.moveTo(w/2+10,h/2);c.arc(w/2,h/2,10,0,7);c.stroke();for(const s of[0,1]){c.strokeRect(s?w-19:0,h/2-22,19,44);c.strokeRect(s?w-6:0,h/2-10,6,20);}};c.lineWidth=2.6;L();c.strokeStyle='rgba(240,244,248,.92)';c.lineWidth=1.1;L();
    // screen right = attack direction of the camera side
    const d=this.m.camside||1,pr=(X,Z)=>[w/2+d*(Z+52.5)/52.5*w/2,h/2+(this.m.camx===-1?-1:1)*d*X/34*h/2];const dot=(X,Z,r,col)=>{const[a,b]=pr(X,Z);c.beginPath();c.arc(a,b,r,0,7);c.fillStyle='rgba(8,8,12,.9)';c.fill();c.beginPath();c.arc(a,b,r-.8,0,7);c.fillStyle=col;c.fill();};
    for(const p of pes.pl)if(p.mesh.visible&&p.p.team!=null&&p.p.team<2)dot(p.U.root.value.x,p.U.root.value.z,3,(this.m.teams[p.p.team].dot));const b=pes.ball.position;if(pes.ball.visible)dot(b.x,b.z,2.7,'#ffe94a');c.restore();}
  // goal caption strip: shield, position, number, name, height, age / goals today
  scorer(e,u,f,pes,S,H,T){const y=e.y??S.bottom-72,x=46,w=420;this.grad(x,y-3,w,4,[[0,'rgba(0,0,0,.35)'],[1,'rgba(0,0,0,.92)']]);this.grad(x,y+1,w,21,[[0,'rgba(236,243,238,.90)'],[.5,'rgba(216,226,219,.86)'],[1,'rgba(196,208,201,.86)']]);this.grad(x,y+22,w,17,[[0,'rgba(0,0,0,.95)'],[1,'rgba(20,20,22,.72)']]);
    this.crest(x+26,y+14,36,T[e.team]);this.pos(e.pos,x+62,y+5.5,27,12.5);const o={ol:0,c:'#15181c',w:700};this.t(String(e.no),x+97,y+12,14,o);this.t(e.name,x+122,y+12,14,o);this.t(e.cm+'cm',x+w-128,y+12,12.5,o);this.t('Age',x+w-66,y+12,12.5,o);this.t(String(e.age),x+w-32,y+12,12.5,o);
    this.t('Goals today',x+w/2-22,y+31,12.5,{a:'center'});this.t(String(e.goals||1),x+w/2+52,y+31,12.5,{a:'center'});}
  // score panel after a goal
  panel(e,u,f,pes,S,H,T){const y=e.y??S.bottom-118,x=41,w=430;this.r(x,y,w,17,'rgba(12,13,16,.72)');this.r(x,y+18,w,50,'rgba(18,19,24,.52)');this.grad(x,y+68,w,18,[[0,'rgba(214,220,226,.95)'],[1,'rgba(150,157,166,.93)']]);
    const sc_=e.late&&u>=e.flip?e.late:e.scorers;if(sc_)for(const[t,n,mi]of sc_)this.t(mi===''?n:`${n}  ${mi}'`,t?x+w-16:x+16,y+9,11.5,{a:t?'right':'left',sx:1.1});
    this.crest(x+96,y+43,40,T[0]);this.crest(x+w-96,y+43,40,T[1]);const g=e.flip!=null&&u>=e.flip?e.to:e.score;const pz=e.flip!=null&&u>=e.flip?1+.7*Math.exp(-(u-e.flip)/5):1;this.t(String(g[0]),x+w/2-34,y+44,36*pz,{a:'center',c:pz>1.02?'#ffd24a':undefined});this.t('-',x+w/2,y+42,26,{a:'center'});this.t(String(g[1]),x+w/2+34,y+44,36,{a:'center'});
    const o={a:'center',ol:0,c:'#14171c',sx:1.08};this.t(T[0].name,x+96,y+77.5,12,o);this.t(T[1].name,x+w-96,y+77.5,12,o);}
  mark(e,u,f,pes,S){this.t(e.text||'Replay',34,S.top+14,17,{sx:1.18});}
  buttons(e,u,f,pes,S){const y=S.bottom-9;let x=28;for(const[b,l]of e.items||[['✕','View'],['□','Save'],['L2 R2','Ctrl'],['SELECT','End']]){const w=l.length*7.2+(b.length>1?b.length*4.6+10:18)+8;this.r(x,y-7,w,14,'rgba(28,104,200,.86)');if(b.length>1)this.t(b,x+4,y+.3,6.4,{ol:0,c:'#dfe9f8',sx:1});else{this.r(x+3,y-5,10,10,'#1a1d26');this.t(b,x+8,y+.4,8,{a:'center',ol:0,sx:1});}this.t(l,x+w-5,y+.3,10.5,{a:'right',ol:1.4,sx:1.05});x+=w+4;}}
  text(e,u,f,pes,S,H){this.t(e.s,e.x??256,e.y??H/2,e.h||24,{a:e.a||'center',c:e.c,sx:e.sx||1.12,ol:e.ol});}
  title(e,u,f,pes,S,H){const y=e.y??S.top+44;this.grad(0,y-15,512,30,[[0,'rgba(14,30,84,.0)'],[.12,'rgba(14,30,84,.86)'],[.88,'rgba(10,20,60,.86)'],[1,'rgba(10,20,60,0)']]);this.t(e.s,256,y,16,{a:'center',sx:1.12});}
}
for(const k of Object.keys(Menu))Hud.prototype[k]=Menu[k];
