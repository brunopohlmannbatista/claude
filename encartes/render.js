const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
for(const s of JSON.parse(fs.readFileSync(__dirname+'/lista.json'))){await p.goto('file://'+__dirname+'/'+s+'.html');await p.waitForTimeout(1500);
const ov=await p.evaluate(()=>document.body.scrollHeight);console.log(s,ov);
await p.screenshot({path:__dirname+'/encarte-'+s+'.jpg',type:'jpeg',quality:90});}
await b.close();})();
