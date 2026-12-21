const {chromium}=require('playwright');(async()=>{const [,,url,out,...ts]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
const errs=[];p.on('pageerror',e=>errs.push(e.message));await p.goto(url);await p.waitForTimeout(1500);await p.evaluate(()=>document.fonts.ready);
for(const t of ts){await p.evaluate(t=>render(+t),t);await p.screenshot({path:`${out}_${t}.png`,omitBackground:true});}console.log('errs',errs);await b.close()})()
