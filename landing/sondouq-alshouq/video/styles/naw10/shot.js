const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:1});
await p.goto('http://localhost:8765/page.html?c=c.json&bg='+process.argv[2]);await p.evaluate(()=>READY);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const t of process.argv.slice(3)){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`p${t}.png`});}await b.close();})();
