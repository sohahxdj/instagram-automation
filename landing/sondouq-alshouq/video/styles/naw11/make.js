// node make.js t/1.json out/1.png
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const d=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+path.resolve(__dirname,'page.html'));await p.evaluate(()=>document.fonts.ready);
const fsz=await p.evaluate(d=>window.build(d),d);await p.waitForTimeout(300);
await p.screenshot({path:process.argv[3]});console.log('font',fsz);await b.close();})();
