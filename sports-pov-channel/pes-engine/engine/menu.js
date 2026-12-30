// Menu screens in the grammar of a PS2 football game, laid out for 1080x1920 and, with their own places, 1920x1080. Everything is drawn here with canvas paths and free fonts; no game files.
const F='"DejaVu Sans","Noto Sans CJK KR",sans-serif';
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v)),ease=u=>{u=clamp(u);return u*u*(3-2*u);},out=u=>1-(1-clamp(u))**3;
const LINE={FW:'#9b1b1b',MF:'#1b8f2a',DF:'#1c46b4',GK:'#b48a14'},POSC={GK:'#c79a18',CB:'#2a62c8',LB:'#2a62c8',RB:'#2a62c8',SB:'#2a62c8',DMF:'#1f9a3a',CMF:'#1f9a3a',RMF:'#1f9a3a',LMF:'#1f9a3a',AMF:'#1f9a3a',SMF:'#1f9a3a',WF:'#c1241f',SS:'#c1241f',CF:'#c1241f'};
// warm swirl background: flames, dots and faint pitch lines
export function swirl(w,h,pal='gold'){
  const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');let s=7;const r=()=>{s=(s*16807)%2147483647;return s/2147483647;};
  const P={gold:['#6a3a12','#b77622','#e9b13c','#ffd978','#4b2609'],navy:['#0c1540','#1d2f7c','#3f63c8','#a9c2ff','#070b22']}[pal];
  const g=x.createLinearGradient(0,0,w,h);g.addColorStop(0,P[0]);g.addColorStop(.45,P[1]);g.addColorStop(.75,P[0]);g.addColorStop(1,P[4]);x.fillStyle=g;x.fillRect(0,0,w,h);
  x.globalAlpha=.10;x.fillStyle='#fff';for(let y=0;y<h;y+=9)x.fillRect(0,y,w,1.5);for(let q=0;q<w;q+=9)x.fillRect(q,0,1.5,h);
  x.globalAlpha=.16;x.strokeStyle='#ffe9b0';x.lineWidth=5;x.beginPath();x.arc(w*.3,h*.52,w*.32,0,7);x.moveTo(0,h*.52);x.lineTo(w,h*.52);x.stroke();
  const curl=(cx,cy,R,a0,dir,col,al)=>{x.save();x.translate(cx,cy);x.rotate(a0);x.scale(dir,1);x.globalAlpha=al;x.fillStyle=col;x.beginPath();x.moveTo(0,0);x.bezierCurveTo(R*.2,-R*.9,R*1.1,-R*1.05,R*1.35,-R*.35);x.bezierCurveTo(R*1.45,R*.10,R*.98,R*.22,R*.88,-R*.08);x.bezierCurveTo(R*.86,-R*.28,R*1.06,-R*.30,R*1.08,-R*.18);x.bezierCurveTo(R*1.12,-R*.52,R*.66,-R*.50,R*.62,-R*.06);x.bezierCurveTo(R*.60,R*.42,R*1.25,R*.62,R*1.9,R*.30);x.bezierCurveTo(R*1.3,R*.98,R*.25,R*.86,0,0);x.fill();x.restore();};
  for(let i=0;i<26;i++){const R=w*(.10+.24*r());curl(w*(r()*1.2-.1),h*(r()*1.1-.05),R,r()*6.3,r()<.5?1:-1,P[2+Math.floor(r()*2)],.16+.30*r());}
  x.globalAlpha=.5;x.fillStyle=P[2];for(let i=0;i<40;i++){x.beginPath();x.arc(w*.04+i*27,h*.36,5,0,7);x.fill();}
  x.globalAlpha=1;const v=x.createRadialGradient(w/2,h*.42,w*.2,w/2,h*.45,h*.62);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(10,4,0,.55)');x.fillStyle=v;x.fillRect(0,0,w,h);return c;}
export const Menu={
  mt(s,x,y,h,o={}){const c=this.x;c.save();c.translate(x,y);c.scale(o.sx||1.06,1);c.font=`${o.w||400} ${h}px ${F}`;c.textAlign=o.a||'left';c.textBaseline='middle';c.lineJoin='round';if(o.max){const w=c.measureText(s).width*(o.sx||1.06);if(w>o.max)c.scale(o.max/w,1);}if(o.ol){c.lineWidth=o.ol;c.strokeStyle=o.oc||'rgba(16,18,24,.95)';c.strokeText(s,0,0);}c.fillStyle=o.c||'#15181c';c.fillText(s,0,0);if(o.b){c.lineWidth=o.b;c.strokeStyle=o.c||'#15181c';c.strokeText(s,0,0);}const w=c.measureText(s).width*(o.sx||1.06);c.restore();return w;},
  mr(x,y,w,h,c){this.x.fillStyle=c;this.x.fillRect(x,y,w,h);},
  mg(x,y,w,h,...st){const g=this.x.createLinearGradient(0,y,0,y+h);st.forEach((c,i)=>g.addColorStop(i/(st.length-1),c));this.x.fillStyle=g;this.x.fillRect(x,y,w,h);},
  // pale plate with a dark rim and a light inner edge
  plate(x,y,w,h){this.mr(x-5,y-5,w+10,h+10,'rgba(18,20,22,.9)');this.mr(x-2,y-2,w+4,h+4,'#f2f7f0');this.mg(x,y,w,h,'#eaf3ea','#cfdfd4','#b7cabd');},
  wide(){return this.m.w>this.m.h;},
  unit(){return Math.min(this.m.w,this.m.h)/1080;},
  title_(s,H=216){const W=this.m.w;this.mg(0,0,W,H,'#0b0b0d','#2c2c31','#35353b');this.mr(0,H,W,5,'rgba(0,0,0,.75)');this.mt(s,76,H-52,50,{c:'#f0f0f2',ol:9,sx:1.12});},
  tag(p,x,y,w=86,h=40){this.mr(x,y,w,h,'#0f1114');this.mr(x+4,y+4,w-8,h-12,'#e9ece9');this.mr(x+4,y+h-7,w-8,4,POSC[p]||'#777');this.mt(p,x+w/2,y+h/2-1,h*.62,{a:'center',w:700,sx:p.length>2?.92:1.12,c:'#0f1114'});},
  arrow(x,y,s,d,c){const g=this.x;g.fillStyle=c;g.beginPath();g.moveTo(x+d*s,y);g.lineTo(x,y-s);g.lineTo(x,y+s);g.closePath();g.fill();},
  sel(x,y,w,h,u){const p=.82+.18*Math.sin(u*.32);this.mg(x,y,w,h,`rgba(255,236,150,${p})`,`rgba(226,184,64,${p})`,`rgba(196,146,34,${p})`);const c=this.x;c.strokeStyle='#5a4108';c.lineWidth=3;c.strokeRect(x+2,y+2,w-4,h-4);c.strokeStyle='#fff6cf';c.lineWidth=2;c.strokeRect(x+5,y+5,w-10,h-10);},
  val(v,x,y,h){const col=v>=95?'#ff4b33':v>=90?'#ff9a2a':v>=80?'#ffe45c':v>=75?'#bfe84a':null;if(col)this.mt(String(v),x,y,h,{a:'right',c:col,ol:h*.26,w:700,sx:1.1});else this.mt(String(v),x,y,h,{a:'right',sx:1.1});},
  flag(k,x,y,w,h){const c=this.x;if(k==='kr'){const im=this.img['flag_kr.png'];if(im)c.drawImage(im,x,y,w,h);}else if(k==='en'){this.mr(x,y,w,h,'#f4f4f4');this.mr(x+w*.42,y,w*.16,h,'#c8102e');this.mr(x,y+h*.40,w,h*.2,'#c8102e');}else if(k==='br'){this.mr(x,y,w,h,'#1a9440');c.fillStyle='#ffd900';c.beginPath();c.moveTo(x+w/2,y+3);c.lineTo(x+w-4,y+h/2);c.lineTo(x+w/2,y+h-3);c.lineTo(x+4,y+h/2);c.fill();c.fillStyle='#14307c';c.beginPath();c.arc(x+w/2,y+h/2,h*.22,0,7);c.fill();}c.lineWidth=1.5;c.strokeStyle='rgba(0,0,0,.5)';c.strokeRect(x,y,w,h);},
  // ---- ability hexagon: e.hex = [[attack, technique, stamina, defence, strength, speed] per listed player], clockwise from the top; e.hexBoost: {i, f0, f1, from, to}
  hexa(e,u,x,y,w,h){
    const c=this.x,NM=['ATT','TEC','STA','DEF','STR','SPD'],cx=x+w/2,cy=y+h/2+2,R=Math.min(w*.315,h*.31),lv=v=>clamp((v-22)/77,.04,1.02),pt=(i,r)=>[cx+Math.sin(i*Math.PI/3)*R*r,cy-Math.cos(i*Math.PI/3)*R*r];
    const poly=f=>{c.beginPath();for(let i=0;i<6;i++){const[a,b]=pt(i,f(i));i?c.lineTo(a,b):c.moveTo(a,b);}c.closePath();};
    let i0=0,ft=0,pv=-1;for(const[f,i]of e.keys)if(u>=f){pv=f?i0:-1;i0=i;ft=f;}
    const T=e.hex[i0],S=pv<0?T.map(()=>22):e.hex[pv],q=clamp((u-ft)/9),k=out(q)+.10*Math.sin(q*Math.PI)*(1-q),b=e.hexBoost,on=b&&u>=b.f0,bv=on?b.from+(b.to-b.from)*clamp((u-b.f0)/(b.f1-b.f0)):0,hit=b&&u>=b.f1?Math.exp(-(u-b.f1)/9):0,V=T.map((v,i)=>on&&b.i===i?bv:S[i]+(v-S[i])*k);
    this.mr(x-6,y-6,w+12,h+12,'rgba(14,16,20,.9)');this.mg(x,y,w,h,'#16264f','#0d1733','#070c1e');c.save();c.beginPath();c.rect(x,y,w,h);c.clip();
    const g0=c.createRadialGradient(cx,cy,4,cx,cy,R*1.7);g0.addColorStop(0,'rgba(120,170,255,.34)');g0.addColorStop(1,'rgba(120,170,255,0)');c.fillStyle=g0;c.fillRect(x,y,w,h);
    // board: alternating rings, spokes, rim
    ['rgba(228,238,255,.20)','rgba(10,18,44,.72)','rgba(228,238,255,.15)','rgba(10,18,44,.72)','rgba(228,238,255,.12)'].forEach((col,i)=>{poly(()=>1-i*.2);c.fillStyle=col;c.fill();c.strokeStyle=i?'rgba(190,210,250,.45)':'#e9eefb';c.lineWidth=i?2:5;c.stroke();});
    c.strokeStyle='rgba(190,210,250,.5)';c.lineWidth=2;c.beginPath();for(let i=0;i<6;i++){c.moveTo(cx,cy);c.lineTo(...pt(i,1));}c.stroke();
    if(pv>=0&&u-ft<10){poly(i=>lv(S[i]));c.strokeStyle=`rgba(255,255,255,${.5*(1-(u-ft)/10)})`;c.lineWidth=3;c.stroke();}
    // the player
    const g=c.createLinearGradient(cx,cy-R,cx,cy+R);g.addColorStop(0,`rgba(255,${230-70*hit|0},90,.88)`);g.addColorStop(1,'rgba(240,126,24,.80)');poly(i=>lv(V[i]));c.fillStyle=g;c.fill();c.lineJoin='round';c.strokeStyle='#5a2c04';c.lineWidth=9;c.stroke();c.strokeStyle='#fff3b8';c.lineWidth=4;c.stroke();
    for(let i=0;i<6;i++){const[a,d]=pt(i,lv(V[i]));c.fillStyle='#5a2c04';c.beginPath();c.arc(a,d,10,0,7);c.fill();c.fillStyle=on&&b.i===i?'#ff5a3a':'#fffbe0';c.beginPath();c.arc(a,d,6.5,0,7);c.fill();}
    if(on){const[a,d]=pt(b.i,lv(V[b.i])),z=clamp((u-b.f0)/6),r=R*(.16+.10*Math.sin(u*.5))+R*.75*hit;const f=c.createRadialGradient(a,d,1,a,d,r);f.addColorStop(0,`rgba(255,250,210,${.95*z})`);f.addColorStop(.35,`rgba(255,150,50,${.55*z})`);f.addColorStop(1,'rgba(255,90,20,0)');c.fillStyle=f;c.beginPath();c.arc(a,d,r,0,7);c.fill();if(hit>.03){c.strokeStyle=`rgba(255,240,180,${hit})`;c.lineWidth=5;poly(()=>1+.55*(1-hit));c.stroke();}}
    c.restore();
    NM.forEach((n,i)=>{const[a,d]=pt(i,1),hot=on&&b.i===i,z=hot?1+.45*hit+.06*Math.sin(u*.5):1,v=Math.round(V[i]),col=v>=95?'#ff5a3a':v>=90?'#ffa63a':v>=80?'#ffe45c':v>=75?'#c8ee58':'#f2f5fa';
      if(i%3===0){const Y=d+(i?36:-34);this.mt(n,cx-8,Y,32,{a:'right',w:700,c:'#eef3ff',ol:7});this.mt(String(v),cx+8,Y,42,{w:700,c:col,ol:9});}
      else{const X=a+(i<3?1:-1)*46,s=i===1||i===5?-1:1,Y=d+s*8;this.mt(n,X,Y-22,32,{a:'center',w:700,c:hot?'#ffe9a0':'#eef3ff',ol:7});this.mt(String(v),X,Y+20,42*z,{a:'center',w:700,c:col,ol:9*z});}});
  },
  // ---- edit player: ability hexagon (e.hex) or portrait hole left, list right, abilities below. e.keys: [[frame, list index]], e.boost: {row, f0, f1, from, to}
  editp(e,u){
    const k=u/this.m.fps,L=e.list;let i0=0,ft=0;for(const[f,i]of e.keys)if(u>=f){i0=i;ft=f;}
    const wd_=this.wide();this.title_(e.title||'Edit player',wd_?118:216);if(wd_){this.plate(40,146,1840,72);this.crest3(98,182,50,e.team);this.mt(e.team.name,152,184,42);}else{this.plate(34,254,1012,82);this.crest3(92,295,56,e.team);this.mt(e.team.name,150,297,45);}
    // list
    const[X,Y,W,RH,N]=wd_?[580,246,430,56,13]:[560,372,478,57,13];this.mr(X-6,Y-6,W+36,N*RH+12,'rgba(14,16,20,.88)');let row=0;const c=this.x;c.save();c.beginPath();c.rect(X,Y,W,N*RH);c.clip();
    const rows=[];let li=0;for(const g of e.groups){rows.push(['h',g[0]]);for(const n of g[1])rows.push(['p',n,li++]);}const sr=rows.findIndex(q=>q[0]==='p'&&q[2]===i0);const prev=e.keys.filter(q=>q[0]<ft).pop();const sp=prev?rows.findIndex(q=>q[0]==='p'&&q[2]===prev[1]):sr;const top=clamp(Math.max(0,(sp+(sr-sp)*out((u-ft)/5))-7),0,Math.max(0,rows.length-N));
    rows.forEach((q,i)=>{const y=Y+(i-top)*RH;if(y>Y+N*RH||y<Y-RH)return;if(q[0]==='h'){this.mg(X,y,W,RH,'#454f60','#2c3442');this.mr(X,y+RH-8,W,6,LINE[q[1]]);this.mt(q[1],X+W/2,y+RH/2-3,33,{a:'center',c:'#eef1f4',sx:1.15});}else{this.mg(X,y+2,W,RH-4,'rgba(236,241,234,.93)','rgba(200,211,201,.93)');if(q[2]===i0)this.sel(X,y+2,W,RH-4,u);this.mt(q[1],X+18,y+RH/2+1,37,{max:W-34});}});c.restore();
    this.mr(X+W+8,Y,16,N*RH,'#20242c');const th=N/rows.length;this.mg(X+W+10,Y+top/rows.length*N*RH,12,Math.min(1,th)*N*RH,'#ffe07a','#b98a1e');
    if(e.hex)this.hexa(e,u,...(wd_?[42,246,488,480]:[36,372,488,496]));
    // plate under the portrait
    const[px,py]=wd_?[40,742]:[34,878];const I=e.infos?e.infos[i0]:e.info;const inf=[['Height',I.cm+' cm'],['Age',I.age],['Nationality','flag'],['Foot',I.foot]];this.mr(px-4,py-4,500,240,'rgba(20,22,26,.85)');inf.forEach(([a,b],i)=>{const y=py+i*43;this.mg(px,y,492,41,'rgba(240,244,238,.94)','rgba(204,214,205,.94)');this.mt(a,px+14,y+22,30);if(b==='flag')this.flag(I.flag,px+416,y+5,48,31);else this.mt(String(b),px+478,y+22,30,{a:'right'});});
    this.mg(px,py+172,492,60,'#3b4454','#232a36');this.tag(I.pos,px+10,py+182,84,42);this.mt(I.name,px+112,py+203,39,{c:'#f4f6f8'});
    // abilities
    const[ax,aw,ay,ah]=wd_?[1064,816,248,51]:[34,1012,1150,45],A=e.stats,am=ax+aw/2;this.mr(ax-6,ay-8,aw+12,A.length*ah+74,'rgba(14,16,20,.88)');this.mg(ax,ay-2,aw,58,'#454f60','#2c3442');this.arrow(am-130,ay+27,17,-1,'#ff9a2a');this.arrow(am+130,ay+27,17,1,'#ff9a2a');this.mt('L1',am-110,ay+28,28,{c:'#dfe4ea'});this.mt('1/5',am,ay+28,34,{a:'center',c:'#f4f6f8'});this.mt('R1',am+66,ay+28,28,{c:'#dfe4ea'});
    A.forEach(([n,v],i)=>{if(typeof v==='string')v=I.pos;const y=ay+58+i*ah;this.mg(ax,y+1,aw,ah-2,'rgba(238,243,236,.94)','rgba(206,216,207,.94)');const b=e.boost;const hot=b&&b.row===i&&u>=b.f0-4;if(hot)this.sel(ax,y+1,aw,ah-2,u*2);this.mt(n,ax+22,y+ah/2+1,33);if(typeof v==='string'){this.tag(v,ax+aw-112,y+3,92,ah-6);return;}
      let w=v;if(e.statsBy&&!(b&&b.row===i&&u>=b.f0)){const p0=prev?prev[1]:i0,z=out((u-ft-i*.5)/8);w=Math.round(e.statsBy[p0][i]+(e.statsBy[i0][i]-e.statsBy[p0][i])*z);}else if(b&&b.row===i&&u>=b.f0)w=Math.round(b.from+(b.to-b.from)*clamp((u-b.f0)/(b.f1-b.f0)));else{const r=clamp((u-(e.roll||0)-i*1.2)/16);w=Math.round((b&&b.row===i?b.from:v)*(.55+.45*out(r)));}
      const pop=hot&&u>=b.f1?1+.55*Math.exp(-(u-b.f1)/7):1;const wd=250;this.mr(ax+aw-406,y+15,wd,ah-28,'rgba(20,24,28,.35)');this.mr(ax+aw-406,y+15,wd*clamp((w-40)/59),ah-28,w>=95?'#ff4b33':w>=90?'#ff9a2a':w>=80?'#f2cf3c':w>=75?'#9fcf3c':'#7d8a88');this.val(w,ax+aw-24,y+ah/2+1,35*pop);});
    const by=wd_?998:ay+58+A.length*ah+34,fy=wd_?42:52;this.mr(0,by,this.m.w,this.m.h-by,'rgba(8,8,10,.92)');this.mr(0,by,this.m.w,6,'#c9ccce');if(e.hex){this.mt('△',62,by+fy,36,{c:'#7fe0a0',w:700,ol:7});this.mt('Back',116,by+fy,36,{c:'#f0f0f2',ol:7});}else{this.mr(62,by+34,34,34,'#d9d437');this.mr(70,by+42,18,18,'#0a0a0c');this.mt('Camera',116,by+fy,36,{c:'#f0f0f2',ol:7});}this.mt('✕',340,by+fy,36,{c:'#8fb0ff',w:700,ol:7});this.mt('Decide',392,by+fy,36,{c:'#f0f0f2',ol:7});
  },
  crest3(x,y,s,t){const k=this.k;this.crest(x/k,y/k,s/k,t);},
  // ---- pre-match: two formations, two lists, the start menu
  lineup(e,u){
    const c=this.x,wd=this.wide(),MW=this.m.w;this.title_(e.title||'Pre-match menu',wd?118:200);const slide=s=>(1-out((u-2)/9))*700*s;
    const g_=wd?{x:[34,1326],W:560,y:142,h:58,th:42,ph:262,sh:36,rh:38.5,f:27,box:844,my:560,mw:620,fy:998,ft:42}:{x:[18,552],W:510,y:238,h:66,th:46,ph:300,sh:40,rh:48.5,f:31,box:1012,my:1290,mw:760,fy:1690,ft:56};
    e.sides.forEach((T,s)=>{const X=g_.x[s]+slide(s?1:-1),W=g_.W,hd=s?['#6d2b2b','#3c1414']:['#2d4684','#14214a'],y0=g_.y,ty=y0+g_.h+2,py=ty+g_.th+4,ph=g_.ph,ly=py+ph+g_.sh+6,rh=g_.rh,fs=g_.f;this.mr(X-6,y0-6,W+12,g_.box,'rgba(10,12,16,.9)');this.mg(X,y0,W,g_.h,'#2b2d33','#131417');this.crest3(X+40,y0+g_.h/2,g_.h*.76,T.team);this.mt(T.team.name,X+78,y0+g_.h/2+1,34,{c:'#f4f6f8',max:W-94});
      this.mg(X,ty,W,g_.th,...hd);this.arrow(X+16,ty+g_.th/2,12,-1,'#fff');this.arrow(X+W-16,ty+g_.th/2,12,1,'#fff');this.mt(T.shape,X+W/2,ty+g_.th/2+1,fs,{a:'center',c:'#eef1f6'});
      // pitch
      this.mg(X,py,W,ph,'#2f7a3a','#246630');for(let i=0;i<8;i+=2)this.mr(X+i*W/8,py,W/8,ph,'rgba(255,255,255,.05)');c.strokeStyle='rgba(232,244,232,.8)';c.lineWidth=3;c.strokeRect(X+8,py+8,W-16,ph-16);c.beginPath();c.moveTo(X+W/2,py+8);c.lineTo(X+W/2,py+ph-8);c.moveTo(X+W/2+42,py+ph/2);c.arc(X+W/2,py+ph/2,42,0,7);c.stroke();for(const q of[0,1]){c.strokeRect(q?X+W-80:X+8,py+ph/2-80,72,160);c.strokeRect(q?X+W-34:X+8,py+ph/2-38,26,76);}
      T.men.forEach(([n,no,p,a,b],i)=>{const t=out((u-8-i*1.1)/8);if(t<=0)return;const dx=s?X+W-16-a*(W-32):X+16+a*(W-32),dy=py+14+b*(ph-28);c.fillStyle='rgba(0,0,0,.5)';c.beginPath();c.ellipse(dx+3,dy+8,13,7,0,0,7);c.fill();const g=c.createRadialGradient(dx-4,dy-5,2,dx,dy,14*t);const col=POSC[p]||'#ccc';g.addColorStop(0,'#fff');g.addColorStop(.35,col);g.addColorStop(1,'#101418');c.fillStyle=g;c.beginPath();c.arc(dx,dy,13*t,0,7);c.fill();if(e.hero&&no===e.hero&&!s){c.strokeStyle='#ffe45c';c.lineWidth=5;c.beginPath();c.arc(dx,dy,22+4*Math.sin(u*.4),0,7);c.stroke();}});
      this.mr(X,py+ph,W,g_.sh,'#0b0c0e');this.mt('Strat.MA',X+W-14,py+ph+g_.sh/2+1,28,{a:'right',c:'#f0f0f2'});for(let i=0;i<6;i++){c.fillStyle=['#e24','#fa3','#fe5','#5d5','#5af','#a7f'][i];c.beginPath();c.arc(X+22+i*24,py+ph+g_.sh/2+1,8,0,7);c.fill();}
      // list
      T.men.forEach(([n,no,p],i)=>{const y=ly+i*rh,h=e.hero&&no===e.hero&&!s;this.mg(X,y,W,rh-2,'rgba(238,242,238,.95)','rgba(204,212,206,.95)');if(h&&u>=(e.fh||20))this.sel(X,y,W,rh-2,u);if(s){this.tag(p,X+4,y+3,84,rh-8);this.mt(String(no),X+134,y+rh/2,fs,{a:'right'});this.mt(n,X+150,y+rh/2,fs,{max:W-160});}else{this.mt(n,X+14,y+rh/2,fs,{max:W-160});this.mt(String(no),X+W-98,y+rh/2,fs,{a:'right'});this.tag(p,X+W-88,y+3,84,rh-8);}});});
    // the wide picture has room for the two emblems between the lists
    if(wd){const z=out((u-4)/9);c.save();c.globalAlpha*=z;this.crest3(MW/2-210-90*(1-z),335,196,e.sides[0].team);this.crest3(MW/2+210+90*(1-z),335,196,e.sides[1].team);this.mt('VS',MW/2,339,74,{a:'center',w:700,c:'#ffd24a',ol:16});c.restore();}
    // start menu
    const mw=g_.mw,mx=(MW-mw)/2,my=g_.my+(1-out((u-6)/9))*700;this.mr(mx-8,my-8,mw+16,362,'rgba(10,12,16,.92)');this.mg(mx,my,mw,56,'#7a2f2f','#3f1616');this.mt(e.menuTitle||'Home team',mx+mw/2,my+29,34,{a:'center',c:'#f4f0ee'});this.mr(mx,my+58,mw,288,'rgba(226,232,226,.95)');let cur=0;for(const[f,i]of e.keys)if(u>=f)cur=i;
    e.items.forEach((s,i)=>{const y=my+68+i*68;if(i===cur){const fl=e.ok!=null&&u>=e.ok?(Math.floor((u-e.ok)/2)%2?0:1):1;if(fl)this.sel(mx+30,y,mw-60,62,u);}this.mt(s,mx+mw/2,y+32,40,{a:'center'});});
    this.mr(0,g_.fy,MW,this.m.h-g_.fy,'rgba(8,8,10,.92)');this.mr(0,g_.fy,MW,6,'#c9ccce');this.mt(e.foot||'',MW/2,g_.fy+g_.ft,36,{a:'center',c:'#f0f0f2',ol:7});
  },
  // ---- loading strip with a memory card
  load(e,u){const c=this.x,W=this.cv.width,H=this.cv.height,p=clamp(u/(e.n||20));this.mr(0,0,W,H,'#050608');const x=W/2,y=H*.44;c.save();c.translate(x,y);c.fillStyle='#17181c';c.strokeStyle='#5b6070';c.lineWidth=5;c.beginPath();c.moveTo(-120,-160);c.lineTo(80,-160);c.lineTo(120,-120);c.lineTo(120,160);c.lineTo(-120,160);c.closePath();c.fill();c.stroke();c.fillStyle='#2a3f8c';c.fillRect(-84,-110,168,120);c.restore();this.mt('8MB',x,y-50,58,{a:'center',c:'#eef2ff',w:700});this.mt(e.s||'Now loading…',x,y+240,40,{a:'center',c:'#e8eaf0'});this.mr(x-260,y+290,520,20,'#1d2028');this.mr(x-256,y+294,512*p,12,'#ffd24a');},
  // distance counter of a run: e.v = metres per frame
  metre(e,u,f,pes,S){const v=this.m.metre[f];if(v==null)return;const k=this.unit(),x=e.x!=null?e.x*k:this.m.w/2,y=(e.y??430)*k,c=this.x,h=(e.h||120)*k;const s=String(Math.floor(v));c.save();c.font=`700 ${h}px ${F}`;const w=c.measureText(s).width*1.05;c.restore();this.mt(s,x-h*.18,y,h,{a:'center',w:700,sx:1.05,c:'#ffd24a',ol:h*.2,oc:'rgba(8,10,20,.95)'});this.mt('m',x-h*.18+w/2+h*.10,y+h*.16,h*.55,{w:700,c:'#fff',ol:h*.13,oc:'rgba(8,10,20,.95)'});const W=440*k,q=clamp(v/(e.max||71));this.mr(x-W/2-4*k,y+h*.66-4*k,W+8*k,20*k,'rgba(8,10,20,.85)');this.mr(x-W/2,y+h*.66,W*q,12*k,'#ffd24a');if(e.s)this.mt(e.s,x,y-h*.80,34*k,{a:'center',w:700,c:'#fff',ol:9*k,oc:'rgba(8,10,20,.95)',sx:1.08});},
  // ---- save screen: goal written to a memory card slot
  save(e,u){const c=this.x,wd=this.wide();this.title_(e.title||'Save goal data',wd?118:216);const t=out(u/10),o=-(1-t)*900;
    // plate, picture, table and dialog: x, y, width
    const g=wd?{p:[60,146,1800],i:[60,246,1000,680],r:[1100,246,760],a:1480,am:760,ay:214}:{p:[60,262,960],i:[60,386,960,600],r:[60,1010,960],a:540,am:1000,ay:282};this.plate(g.p[0]+o,g.p[1],g.p[2],wd?72:84);this.mt(e.name,g.p[0]+o+26,g.p[1]+(wd?38:44),44,{max:g.p[2]-50});
    const im=this.img[e.img],[ix,iy,iw,ih]=g.i;this.mr(ix+o-6,iy-6,iw+12,ih+12,'rgba(14,16,20,.92)');if(im){const s=Math.max(iw/im.width,ih/im.height),sw=iw/s,sh=ih/s;c.drawImage(im,(im.width-sw)/2,(im.height-sh)*(e.iy??.5),sw,sh,ix+o,iy,iw,ih);}
    const X=g.r[0]+(wd?-o:o),W=g.r[2],mx=X+W/2;e.rows.forEach(([a,b],i)=>{const y=g.r[1]+i*56;this.mg(X,y,W,54,'rgba(240,244,238,.95)','rgba(204,214,205,.95)');this.mt(a,X+22,y+28,34);this.mt(b,X+W-22,y+28,34,{a:'right',w:700});});
    const y0=g.r[1]+e.rows.length*56+34,ok=e.ok,d=clamp((u-ok-8)/(e.dur||30));this.mr(X-6,y0-6,W+12,196,'rgba(14,16,20,.92)');this.mg(X,y0,W,54,'#7a2f2f','#3f1616');
    if(u<ok+8){this.mt('Save to memory card slot 1?',mx,y0+28,34,{a:'center',c:'#f4f0ee'});this.mr(X,y0+56,W,128,'rgba(226,232,226,.95)');const bw=wd?280:320,b0=wd?70:120,bs=wd?340:400;['Yes','No'].forEach((s,i)=>{const x=X+b0+i*bs;if(i===0&&(u<ok||Math.floor((u-ok)/2)%2===0))this.sel(x,y0+86,bw,70,u);this.mt(s,x+bw/2,y0+122,42,{a:'center'});});}
    else{this.mt(d<1?'Saving… do not remove the card':'Saved',mx,y0+28,34,{a:'center',c:'#f4f0ee'});this.mr(X,y0+56,W,128,'rgba(20,24,34,.95)');this.mr(X+60,y0+104,W-120,34,'#0a0c12');const cw=(W-124)/20;for(let i=0;i<20;i++)if(d*20>i)this.mg(X+64+i*cw,y0+108,cw-4.8,26,'#ffe07a','#c8921e');}
    if(u>=e.cta){const z=1+.25*Math.exp(-(u-e.cta)/3);const y=y0+g.ay+(wd?66:0);c.save();c.translate(g.a,y);c.scale(z,z);this.mt(e.ask[0],0,0,58,{a:'center',w:700,c:'#fff',ol:14,max:g.am});this.mt(e.ask[1],0,78,46,{a:'center',w:700,c:'#ffd24a',ol:12,max:g.am});c.restore();}
    if(wd){this.mr(0,998,1920,82,'rgba(8,8,10,.92)');this.mr(0,998,1920,6,'#c9ccce');this.mt('△',62,1040,36,{c:'#7fe0a0',w:700,ol:7});this.mt('Back',116,1040,36,{c:'#f0f0f2',ol:7});this.mt('✕',340,1040,36,{c:'#8fb0ff',w:700,ol:7});this.mt('Decide',392,1040,36,{c:'#f0f0f2',ol:7});}
  },
  // ---- editorial layer: big line, side line, flash, wipe
  hook(e,u,f){const c=this.x,k=this.unit(),y=(e.y??430)*k;const L=[].concat(e.s);L.forEach((s,i)=>{const t=(u-(e.stag??5)*i)/(e.pop||5);if(t<=0)return;const z=1+.35*Math.exp(-t*2.2)*(e.slam===0?0:1),h=(e.h||84)*k;c.save();c.globalAlpha*=clamp(t*1.5);c.translate(this.m.w*(e.x??.5),y+i*h*1.22);c.scale(z,z);const o={a:'center',w:700,sx:e.sx||1.02,c:(e.cols&&e.cols[i])||e.c||'#ffffff',ol:h*.24,oc:'rgba(6,8,16,.96)',max:this.m.w*.93};this.mt(s,0,0,h,o);c.restore();});},
  tagline(e,u){const k=this.unit(),y=(e.y??300)*k,h=(e.h||46)*k,c=this.x;c.save();c.font=`700 ${h}px ${F}`;const w=c.measureText(e.s).width*1.05+h*1.4,t=out(u/6),W=w*t;c.restore();const x=e.a==='left'?(e.x??40)*k:(this.m.w-w)/2;this.mr(x,y-h*.85,W,h*1.7,e.bg||'rgba(10,18,56,.88)');this.mr(x,y-h*.85,Math.min(W,h*.22),h*1.7,e.bar||'#ffd24a');c.save();c.beginPath();c.rect(x,y-h,W,h*2);c.clip();this.mt(e.s,x+h*.75,y+1,h,{w:700,sx:1.05,c:e.c||'#fff'});c.restore();},
  flash(e,u){const n=e.f1-e.f0;this.mr(0,0,this.cv.width,this.cv.height,`rgba(255,255,255,${(e.a||.9)*(1-u/n)**1.6})`);},
  // replay wipe: diagonal bars with the channel's card, covers the cut at half time
  wipe(e,u){const c=this.x,W=this.cv.width,H=this.cv.height,n=e.f1-e.f0,p=u/(n-1),d=W+H*.35,cx=-d+(2*d+W)*ease(p);const bar=(o,w,col)=>{c.fillStyle=col;c.beginPath();const a=cx+o;c.moveTo(a-w/2+H*.17,0);c.lineTo(a+w/2+H*.17,0);c.lineTo(a+w/2-H*.17,H);c.lineTo(a-w/2-H*.17,H);c.closePath();c.fill();};const k=W/1080;bar(0,d*1.32,'#0d1436');bar(-d*.60,90*k,'#ffd24a');bar(d*.60,90*k,'#ffd24a');bar(-d*.72,46*k,'#e9edf6');bar(d*.72,46*k,'#e9edf6');c.save();c.translate(cx,H/2);this.mt('8MB MEMORIES',0,-46*k,82*k,{a:'center',w:700,c:'#fff',sx:1.05});this.mt(e.s||'REPLAY',0,62*k,92*k,{a:'center',w:700,c:'#ffd24a',sx:1.15});c.restore();},
  // slow-motion bar of the replay screen
  rbar(e,u,f,pes,S){const k=this.k,W=512,y=S.bottom-12;this.r(28,y,456,7,'rgba(10,12,18,.72)');const n=e.f1-e.f0;this.r(29.5,y+1.5,453*clamp((e.p0||0)+((e.p1??1)-(e.p0||0))*u/n),4,'#ffd24a');const z=this.m.look==='ps2'&&this.m.w>this.m.h?9:12;if(e.rate)this.t(e.rate,484,y-9,z,{a:'right',sx:1.08});if(e.cam)this.t(e.cam,28,y-9,z,{sx:1.08});},
};
