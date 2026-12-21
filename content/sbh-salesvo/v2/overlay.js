// Overlay layer (transparent): kinetic captions + one expressive graphic per line + cut flashes. Composited over bg.mp4 with voice, music, sfx.
const { chromium } = require('playwright'); const fs = require('fs'); const { spawn } = require('child_process');
const D = __dirname, T = JSON.parse(fs.readFileSync(D + '/timing.json')), SC = JSON.parse(fs.readFileSync(D + '/scenes.json'));
const FPS = 30, DUR = T.total + 1.0, N = Math.ceil(DUR * FPS), ONLY = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
const img = f => 'data:image/' + (f.endsWith('png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(D + '/img/' + f).toString('base64');
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:ital,wght@1,700&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:Inter}
#cap{position:absolute;left:60px;right:60px;top:1150px;text-align:center;font-family:Anton;font-size:112px;line-height:1.02;text-transform:uppercase;color:#fff;
 text-shadow:0 6px 0 rgba(0,0,0,.55),0 0 40px rgba(0,0,0,.6)}
#cap span{display:inline-block;margin:0 .12em;transform-origin:50% 70%}#cap span.em{color:#ff2d55}
#cap span.em.box{background:#ff2d55;color:#fff;padding:0 .14em;text-shadow:none;box-shadow:0 10px 30px rgba(255,45,85,.45)}
#flash{position:absolute;inset:0;background:#fff;opacity:0}#red{position:absolute;inset:0;background:#ff2d55;mix-blend-mode:multiply;opacity:0}
#bars{position:absolute;inset:0;background:linear-gradient(#000 0,transparent 13%,transparent 80%,rgba(0,0,0,.85) 100%)}
#handle{position:absolute;bottom:70px;width:100%;text-align:center;font:700 26px Inter;color:rgba(255,255,255,.75);letter-spacing:2px}
.fx{position:absolute;inset:0;opacity:0}.c{position:absolute;left:50%;transform:translateX(-50%)}
.bub{position:absolute;padding:28px 38px;border-radius:44px;font:500 42px Inter}
.lbl{font:800 30px Inter;letter-spacing:8px;color:#ff2d55}
.big{font-family:Anton;color:#fff;text-transform:uppercase;line-height:.9;text-align:center}
.card{background:#f4efe8;color:#141012;border-radius:10px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.stamp{position:absolute;left:50%;font-family:Anton;font-size:120px;color:#ff2d55;border:12px solid #ff2d55;padding:6px 40px;border-radius:14px;text-transform:uppercase;white-space:nowrap;background:rgba(10,8,9,.35)}
</style></head><body>
<div id="red"></div><div id="bars"></div>
<!-- 0 read --><div class="fx" id="f0"><div class="bub" id="b0" style="right:90px;top:420px;background:#0a84ff;color:#fff">hey… are we okay?</div>
 <div id="rd0" style="position:absolute;right:100px;top:560px;font:700 34px Inter;color:#fff;opacity:.9">Read 11:42 PM</div></div>
<!-- 1 loop2 --><div class="fx" id="f1"><svg class="c" style="top:300px" width="560" height="560" viewBox="0 0 100 100"><g id="ring1"><circle cx="50" cy="50" r="40" fill="none" stroke="#ff2d55" stroke-width="5" stroke-dasharray="60 15" stroke-linecap="round"/><path d="M86 38 l4 12 l-12 -2" fill="#ff2d55"/></g></svg>
 <div class="c big" style="top:500px;font-size:110px" id="rp1">REPLAY</div></div>
<!-- 2 strike --><div class="fx" id="f2"><div class="c big" style="top:330px;font-size:330px;color:transparent;-webkit-text-stroke:6px #fff">LOVE</div><div id="st2" style="position:absolute;left:140px;top:500px;height:30px;background:#ff2d55;width:0;transform:rotate(-8deg)"></div></div>
<!-- 3 loop --><div class="fx" id="f3"><svg class="c" style="top:330px" width="900" height="460" viewBox="0 0 200 100"><path id="inf3" d="M100 50 C 70 0, 20 0, 20 50 S 70 100, 100 50 S 130 0, 180 50 S 130 100, 100 50 Z" fill="none" stroke="#ff2d55" stroke-width="9" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg></div>
<!-- 4 exhibit --><div class="fx" id="f4"><div class="card c" id="cd4" style="top:300px;width:800px;padding:50px 56px"><div class="lbl" style="color:#b0102f">PSYCHOLOGY · 1927</div>
 <div style="font:italic 700 84px 'Playfair Display';line-height:1;margin:20px 0">The Zeigarnik<br>Effect</div><div style="font:500 34px Inter;color:#444">Unfinished tasks stay louder in memory than finished ones.</div>
 <div class="stamp" id="sp4" style="font-size:60px;border-width:7px;top:20px;left:auto;right:30px;transform:rotate(12deg)">PROVEN</div></div></div>
<!-- 5 progress --><div class="fx" id="f5"><div class="c" style="top:470px;width:820px"><div class="lbl" style="text-align:center;margin-bottom:24px" id="un5">UNFINISHED</div>
 <div style="height:54px;border:5px solid #fff;border-radius:30px;padding:6px"><div id="pb5" style="height:100%;background:#ff2d55;border-radius:20px;width:0"></div></div>
 <div class="big" id="pc5" style="font-size:150px;margin-top:20px">0%</div></div></div>
<!-- 6 typing --><div class="fx" id="f6"><div class="bub" style="right:90px;top:360px;background:#0a84ff;color:#fff">did I do something wrong?</div>
 <div class="bub" style="right:90px;top:500px;background:#0a84ff;color:#fff">hello??</div><div id="dl6" style="position:absolute;right:100px;top:640px;font:700 32px Inter;color:#fff;opacity:.85">Delivered</div>
 <div class="bub" id="ty6" style="left:90px;top:740px;background:#2c2c2e;color:#bbb;font-size:60px;padding:8px 40px">• • •</div></div>
<!-- 7 move --><div class="fx" id="f7"><div class="c big" style="top:380px;font-size:250px" id="mv7">THE<br><span style="color:#ff2d55">MOVE</span></div></div>
<!-- 8 countdown --><div class="fx" id="f8"><div class="c lbl" style="top:380px;text-align:center;width:900px">DO NOT REPLY</div><div class="c big" id="cd8" style="top:440px;font-size:210px;letter-spacing:4px">72:00:00</div></div>
<!-- 9 day1 --><div class="fx" id="f9"><div class="c big" style="top:300px;font-size:200px">DAY <span style="color:#ff2d55">1</span></div>
 <div class="c" style="top:560px;width:760px"><div class="lbl" style="color:#fff">URGE TO TEXT</div><div style="height:40px;background:rgba(255,255,255,.2);border-radius:20px;margin-top:14px"><div id="m9" style="height:100%;background:#ff2d55;border-radius:20px;width:0"></div></div></div></div>
<!-- 10 day2 --><div class="fx" id="f10"><div class="c big" style="top:300px;font-size:200px">DAY <span style="color:#ff2d55">2</span></div>
 <div class="c" style="top:560px;width:760px"><div class="lbl" style="color:#fff">URGE TO TEXT</div><div style="height:40px;background:rgba(255,255,255,.2);border-radius:20px;margin-top:14px"><div id="m10" style="height:100%;background:#ff2d55;border-radius:20px;width:100%"></div></div></div></div>
<!-- 11 day3 --><div class="fx" id="f11"><div class="c big" style="top:300px;font-size:200px">DAY <span style="color:#ff2d55">3</span></div><div class="c big" id="ch11" style="top:560px;font-size:110px;background:#ff2d55;padding:10px 34px">YOU CHOOSE</div></div>
<!-- 12 half --><div class="fx" id="f12"><svg class="c" style="top:300px" width="520" height="520" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="#fff" stroke-width="4"/><path id="hf12" d="M50 6 A44 44 0 0 1 50 94 Z" fill="#ff2d55"/></svg>
 <div class="c big" style="top:470px;font-size:120px;text-shadow:0 4px 20px #000">50%</div></div>
<!-- 13 envelope --><div class="fx" id="f13"><div class="c lbl" style="top:360px;text-align:center;width:900px;color:#fff">THE DAY 3 TEXT</div>
 <div class="bub" id="bb13" style="left:150px;right:150px;top:440px;background:#fff;color:#111;filter:blur(14px)">That's fine. I'm good either way. Take care of yourself.</div>
 <div class="c big" id="lk13" style="top:520px;font-size:150px">🔒</div></div>
<!-- 14 product --><div class="fx" id="f14"><img id="pa14" src="${img('vault-03.png')}" style="position:absolute;width:470px;left:70px;top:250px;transform:rotate(-7deg);box-shadow:0 30px 80px #000;border-radius:8px">
 <img id="pb14" src="${img('vault-03.png')}" style="position:absolute;width:470px;right:70px;top:300px;transform:rotate(6deg);box-shadow:0 30px 80px #000;border-radius:8px;filter:brightness(.9)">
 <div class="c big" id="n14" style="top:620px;font-size:260px;color:#ff2d55;text-shadow:0 10px 40px #000">0</div></div>
<!-- 15 stamps --><div class="fx" id="f15"><div class="stamp" id="s15a" style="top:300px">CALM</div><div class="stamp" id="s15b" style="top:520px">SHORT</div><div class="stamp" id="s15c" style="top:740px;font-size:84px">IMPOSSIBLE TO IGNORE</div></div>
<!-- 16 cover --><div class="fx" id="f16"><img id="cv16" src="${img('landing_cover.jpg')}" style="position:absolute;width:640px;left:220px;top:230px;box-shadow:0 40px 100px #000;border-radius:16px">
 <div class="c" id="lb16" style="top:1580px;background:#ff2d55;color:#fff;font:800 46px Inter;letter-spacing:4px;padding:26px 56px;border-radius:60px;white-space:nowrap">LINK IN BIO ↗</div></div>
<div id="cap"></div><div id="handle">@she.became_her</div><div id="flash"></div>
<script>
const T=${JSON.stringify(T)},SC=${JSON.stringify(SC)};const segs=T.segs;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-cl(x),3),eb=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
const words=SC.map(s=>s.cap.split(' ').map(w=>({t:w.replace(/\\*/g,''),em:/\\*/.test(w)})));
let cur=-1;
function scene(t){let k=0;for(let i=0;i<segs.length;i++)if(t>=(i?segs[i].t0:0))k=i;return k}
window.R=function(t){const k=scene(t),a=k?segs[k].t0:0,s=segs[k],u=t-a,end=k+1<segs.length?segs[k+1].t0:T.total+1;
 if(k!==cur){cur=k;$('cap').innerHTML=words[k].map(w=>'<span class="'+(w.em?'em'+(k%3==1?' box':''):'')+'">'+w.t+'</span>').join(' ');
  for(let i=0;i<SC.length;i++)$('f'+i).style.opacity=0}
 // captions: word reveal by char share over spoken window
 const sp=[...$('cap').children],tot=words[k].reduce((n,w)=>n+w.t.length+1,0);let acc=0;
 sp.forEach((e,i)=>{const w0=s.t0+(s.t1-s.t0)*acc/tot;acc+=words[k][i].t.length+1;const p=(t-w0)/0.16;
  e.style.opacity=p<0?0:1;e.style.transform='scale('+(p<0?1.6:1+0.6*(1-eb(p)))+') translateY('+(p<0?0:-14*(1-eo(p)))+'px)'});
 // cut flash + punch
 $('flash').style.opacity=k?cl(0.75-u*6,0,0.75):0;
 document.body.style.transform='translate('+(u<0.12&&k?(Math.sin(u*300)*10):0)+'px,0)';
 $('red').style.opacity=SC[k].color?0:0.0;
 const f=$('f'+k);f.style.opacity=cl(u/0.15)*cl((end-t)/0.12);const q=u,L=end-a;
 const fx=SC[k].fx;
 if(fx=='read'){$('b0').style.transform='scale('+eb(q/0.3)+')';$('rd0').style.opacity=q>0.9?1:0}
 if(fx=='loop2'){$('ring1').setAttribute('transform','rotate('+(q*260)+' 50 50)');$('rp1').style.opacity=0.5+0.5*Math.sin(q*14)}
 if(fx=='strike'){$('st2').style.width=(800*eo((q-0.25)/0.25))+'px'}
 if(fx=='loop'){$('inf3').setAttribute('stroke-dashoffset',100-100*eo(q/0.8))}
 if(fx=='exhibit'){$('cd4').style.transform='translateX(-50%) rotate('+(-3+3*eo(q/0.4))+'deg) translateY('+(200*(1-eo(q/0.4)))+'px)';const z=eb((q-0.9)/0.25);$('sp4').style.opacity=q>0.9?1:0;$('sp4').style.transform='rotate(12deg) scale('+(q>0.9?2.2-1.2*z:2)+')'}
 if(fx=='progress'){const p=Math.min(99,Math.floor(99*eo(q/1.6)));$('pb5').style.width=p+'%';$('pc5').textContent=p+'%';$('un5').style.opacity=p>=99?(Math.floor(q*6)%2?1:0.2):1}
 if(fx=='typing'){$('ty6').style.opacity=0.5+0.5*Math.sin(q*9);$('dl6').style.opacity=q>0.6?0.85:0}
 if(fx=='move'){$('mv7').style.transform='translateX(-50%) scale('+(1.8-0.8*eb(q/0.35))+')'}
 if(fx=='countdown'){const r=72*3600*(1-cl(q/(L*0.95)));const h=Math.floor(r/3600),m=Math.floor(r%3600/60),sx=Math.floor(r%60);$('cd8').textContent=[h,m,sx].map(v=>String(v).padStart(2,'0')).join(':')}
 if(fx=='day1'){$('m9').style.width=(100*eo(q/0.7))+'%'}
 if(fx=='day2'){$('m10').style.width=(100-55*eo(q/1.0))+'%'}
 if(fx=='day3'){$('ch11').style.transform='translateX(-50%) scale('+eb((q-0.6)/0.3)+')'}
 if(fx=='half'){$('hf12').style.opacity=0.4+0.6*eo(q/0.5)}
 if(fx=='envelope'){$('bb13').style.filter='blur('+(14+2*Math.sin(q*5))+'px)';$('lk13').style.transform='translateX(-50%) scale('+eb((q-0.4)/0.3)+')';$('lk13').style.opacity=q>0.4?1:0}
 if(fx=='product'){$('pa14').style.transform='rotate(-7deg) translateY('+(300*(1-eo(q/0.4)))+'px)';$('pb14').style.transform='rotate(6deg) translateY('+(380*(1-eo((q-0.1)/0.4)))+'px)';$('n14').textContent=Math.round(120*eo((q-0.3)/1.4))}
 if(fx=='stamps'){[['s15a',0.05],['s15b',0.75],['s15c',1.35]].forEach(([id,t0])=>{const z=eb((q-t0)/0.18);$(id).style.opacity=q>t0?1:0;$(id).style.transform='translateX(-50%) rotate('+(id=='s15b'?4:-5)+'deg) scale('+(q>t0?2.4-1.4*z:2.4)+')'})}
 if(fx=='cover'){$('cv16').style.transform='scale('+(0.85+0.15*eo(q/0.5)+0.02*q)+') rotate('+(-2+2*eo(q/0.5))+'deg)';$('lb16').style.transform='translateX(-50%) scale('+(1+0.06*Math.sin(q*7))+')';$('cap').style.top='1180px'}
 else $('cap').style.top='1150px';
}</script></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  if (ONLY) { for (const t of ONLY) { await p.evaluate(t => R(t), t); await p.screenshot({ path: `${D}/_ov_${t}.png`, omitBackground: true }); } await b.close(); return; }
  const out = `${D}/v2_left_on_read.mp4`;
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-i', `${D}/bg.mp4`, '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-i', `${D}/mix.wav`,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,noise=alls=9:allf=t,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '21', '-maxrate', '9M', '-bufsize', '18M', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i++) { await p.evaluate(t => R(t), i / FPS); const buf = await p.screenshot({ omitBackground: true }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); if (i % 150 == 0) console.log('frame', i, '/', N); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('done', out);
})();
