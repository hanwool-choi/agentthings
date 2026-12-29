// node render.cjs <scene path without extension> <out.mp4 | out_dir> [frames a-b or a,b,c] [--png]
const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process'),{chromium}=require('playwright');
const root=path.resolve(__dirname,'..'),three=process.env.THREE||'/tmp/claude-0/s/708839520543/scratchpad/pv/node_modules/three';
const mt={'.html':'text/html','.js':'text/javascript','.json':'application/json','.png':'image/png','.bin':'application/octet-stream'};
(async()=>{const [sc,out,fr]=process.argv.slice(2);const sp=path.resolve(sc);
 const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/three/')?path.join(three,u.slice(7)):u.startsWith('/scene.')?sp+path.extname(u):path.join(root,u);fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':mt[path.extname(f)]||'text/plain'});r.end(b);});}).listen(0);
 await new Promise(o=>srv.on('listening',o));const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await b.newPage();pg.on('console',m=>{if(m.type()!=='log'&&!/GPU stall/.test(m.text()))console.log('['+m.type()+']',m.text().slice(0,900));});pg.on('pageerror',e=>console.log('ERR',e.message));
 await pg.goto(`http://127.0.0.1:${srv.address().port}/engine/page.html`);await pg.waitForFunction('window.ok');const m=await pg.evaluate(()=>boot('/scene'));
 let l=[];if(!fr)l=[...Array(m.n).keys()];else for(const s of fr.split(',')){const[a,z]=s.split('-').map(Number);for(let i=a;i<=(z??a);i++)l.push(i);}
 const t=Date.now();const vid=out.endsWith('.mkv')||out.endsWith('.mp4');let ff;if(vid){ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','png','-framerate',String(m.fps),'-i','-','-c:v','libx264','-crf','4','-preset','veryfast','-pix_fmt','yuv444p',out],{stdio:['pipe','inherit','inherit']});}else fs.mkdirSync(out,{recursive:true});
 for(const i of l){const d=await pg.evaluate(i=>fr(i),i);const buf=Buffer.from(d.split(',')[1],'base64');if(vid){if(!ff.stdin.write(buf))await new Promise(o=>ff.stdin.once('drain',o));}else fs.writeFileSync(path.join(out,String(i).padStart(5,'0')+'.png'),buf);}
 if(vid){ff.stdin.end();await new Promise(o=>ff.on('close',o));}
 console.log('frames',l.length,'ms/frame',((Date.now()-t)/l.length).toFixed(0));await b.close();srv.close();})();
