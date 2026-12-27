const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto(process.argv[2]);await p.waitForTimeout(800);
const r=await p.evaluate(()=>({T:TOTAL,S:SFX}));require('fs').writeFileSync(process.argv[3],JSON.stringify(r.S));console.log(r.T);await b.close()})()
