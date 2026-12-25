// usage: node render.js <three build dir> <frames out dir>
const http=require('http'),fs=require('fs'),path=require('path'),{chromium}=require('playwright');
const [,,three,out]=process.argv,FPS=24,DUR=21;fs.mkdirSync(out,{recursive:true});
const s=http.createServer((q,r)=>{const js=/\.js$/.test(q.url);r.setHeader('content-type',js?'text/javascript':'text/html');fs.createReadStream(js?path.join(three,path.basename(q.url)):path.join(__dirname,'scene.html')).pipe(r)}).listen(0,async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:720,height:1280}});
 p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
 await p.goto('http://localhost:'+s.address().port);await p.waitForFunction('window.ready',null,{timeout:30000});
 const only=process.env.AT?process.env.AT.split(',').map(Number):null;
 if(only)for(const t of only){await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${out}/t${t.toFixed(1)}.png`})}
 else for(let i=+(process.env.K||0);i<FPS*DUR;i+=+(process.env.N||1)){await p.evaluate(t=>draw(t),i/FPS);await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92})}
 await b.close();s.close()});
