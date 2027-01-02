// Molduras verticais. Uso: node tiktok.cjs <pasta de saida>
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
(async()=>{const d=path.join(__dirname,'src'),s=http.createServer((q,r)=>fs.readFile(path.join(d,q.url.split('?')[0]),(e,b)=>{r.writeHead(e?404:200,q.url.includes('.html')?{'content-type':'text/html'}:{});r.end(b)})).listen(0);
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});for(let i=1;i<6;i++)for(const f of['','1']){await p.goto(`http://localhost:${s.address().port}/tiktok.html?i=${i}&f=${f}`);await p.waitForFunction(()=>window.READY);await p.screenshot({path:`${process.argv[2]}/m${i}${f?'f':''}.png`})}await b.close();s.close()})()
