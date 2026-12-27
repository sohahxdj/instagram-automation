const {chromium}=require('playwright');const fs=require('fs');
const SP=process.argv[2]||__dirname+'/slides.json', OUT=process.argv[3]||__dirname+'/out'; fs.mkdirSync(OUT,{recursive:true});
const S=JSON.parse(fs.readFileSync(SP));
const css=`@import url('https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&display=block');
body{margin:0;width:1080px;height:1350px;background:#F0EBE6;font-family:Amiri;color:#6E2A36;direction:rtl;
display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.w{margin-top:-120px}.l{font-size:44px;margin-bottom:6px}.m{font-size:74px;line-height:1.45}
.s{font-size:50px;line-height:1.9;margin-top:24px}.h{position:absolute;bottom:52px;width:100%;font-size:30px;color:#A39791;direction:ltr}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<S.length;i++){const [l,m,s]=S[i];
await p.setContent(`<style>${css}</style><div class=w>${l?`<div class=l>${l}</div>`:''}<div class=m>${m.join('<br>')}</div>${s?`<div class=s>${s.join('<br>')}</div>`:''}</div><div class=h>@sandouq.alshouq</div>`);
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:`${OUT}/${i+1}.png`});}
await b.close();})();
