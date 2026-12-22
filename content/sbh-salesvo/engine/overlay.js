// Generic overlay renderer: kinetic captions + one motion graphic per line (from a small fx library) + cut flashes.
// usage: node overlay.js <videoDir> [out.mp4]   (ONLY=t1,t2 renders preview PNGs instead)
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path'); const { spawn } = require('child_process');
const D = path.resolve(process.argv[2]), E = __dirname;
const V = JSON.parse(fs.readFileSync(D + '/video.json')), T = JSON.parse(fs.readFileSync(D + '/timing.json')), SC = V.scenes;
const OUT = process.argv[3] || path.join(D, V.id + '.mp4');
const FPS = 30, DUR = T.total + 1.0, N = Math.ceil(DUR * FPS), ONLY = process.env.ONLY ? process.env.ONLY.split(',').map(Number) : null;
const IMG = {};
for (const f of ['vault-01.png', 'vault-03.png', 'vault-06.png', 'vault-07.png', 'landing_cover.jpg'])
  IMG[f] = 'data:image/' + (f.endsWith('png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(path.join(E, '../p01/img', f)).toString('base64');
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Anton&family=Playfair+Display:ital,wght@1,700&family=Inter:wght@500;700;800&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;background:transparent;font-family:Inter}
#cap{position:absolute;left:60px;right:60px;top:1150px;text-align:center;font-family:Anton;font-size:112px;line-height:1.02;text-transform:uppercase;color:#fff;text-shadow:0 6px 0 rgba(0,0,0,.55),0 0 40px rgba(0,0,0,.6)}
#cap span{display:inline-block;margin:0 .12em;transform-origin:50% 70%}#cap span.em{color:#ff2d55}
#cap span.em.box{background:#ff2d55;color:#fff;padding:0 .14em;text-shadow:none;box-shadow:0 10px 30px rgba(255,45,85,.45)}
#flash{position:absolute;inset:0;background:#fff;opacity:0}
#bars{position:absolute;inset:0;background:linear-gradient(#000 0,transparent 13%,transparent 80%,rgba(0,0,0,.85) 100%)}
#handle{position:absolute;bottom:70px;width:100%;text-align:center;font:700 26px Inter;color:rgba(255,255,255,.75);letter-spacing:2px}
#fx{position:absolute;inset:0}.c{position:absolute;left:50%;transform:translateX(-50%)}
.bub{position:absolute;padding:28px 38px;border-radius:44px;font:600 54px Inter;max-width:820px;line-height:1.2}
.me{right:90px;background:#0a84ff;color:#fff}.him{left:90px;background:#2c2c2e;color:#eee}
.lbl{font:800 30px Inter;letter-spacing:8px;color:#ff2d55;text-align:center}
.big{font-family:Anton;color:#fff;text-transform:uppercase;line-height:.92;text-align:center;white-space:nowrap}
.card{background:#f4efe8;color:#141012;border-radius:10px;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.stamp{position:absolute;left:50%;font-family:Anton;font-size:120px;color:#ff2d55;border:12px solid #ff2d55;padding:6px 40px;border-radius:14px;text-transform:uppercase;white-space:nowrap;background:rgba(10,8,9,.35)}
.row{display:flex;align-items:center;gap:26px;font:800 62px Inter;color:#fff;margin:22px 0;text-shadow:0 4px 20px #000}
.row b{display:inline-flex;width:76px;height:76px;border-radius:50%;align-items:center;justify-content:center;font-size:44px;flex:none}
</style></head><body><div id="bars"></div><div id="fx"></div><div id="cap"></div><div id="handle">@she.became_her</div><div id="flash"></div>
<script>
const T=${JSON.stringify(T)},SC=${JSON.stringify(SC)},IMG=${JSON.stringify(IMG)};const segs=T.segs;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),eo=x=>1-Math.pow(1-cl(x),3),eb=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/</g,'&lt;');
const words=SC.map(s=>s.cap.split(' ').map(w=>({t:w.replace(/\\*/g,''),em:/\\*/.test(w)})));
// ---------- fx library: build(f) -> html ; anim(f,q,L) ----------
const B={
 chat:f=>(f.msgs||[]).map((m,i)=>'<div class="bub '+(m.me?'me':'him')+'" id="m'+i+'" style="top:'+(330+i*140)+'px">'+esc(m.t)+'</div>').join('')+
   (f.status?'<div id="st" style="position:absolute;right:100px;top:'+(330+(f.msgs.length)*170-14)+'px;font:700 34px Inter;color:#fff;opacity:0">'+esc(f.status)+'</div>':'')+
   (f.typing?'<div class="bub him" id="ty" style="top:'+(330+(f.msgs.length)*170+50)+'px;font-size:60px;padding:8px 40px;color:#bbb">• • •</div>':''),
 word:f=>'<div class="c big" id="w" style="top:'+(f.top||360)+'px;font-size:'+(f.size||280)+'px;'+(f.outline?'color:transparent;-webkit-text-stroke:6px #fff':'')+'">'+esc(f.text).replace(/\\|/g,'<br>').replace(/\\[(.*?)\\]/g,'<span style="color:#ff2d55;-webkit-text-stroke:0">$1</span>')+'</div>'+
   (f.strike?'<div id="sk" style="position:absolute;left:120px;top:'+((f.top||360)+(f.size||280)*0.45)+'px;height:30px;background:#ff2d55;width:0;transform:rotate(-8deg)"></div>':'')+
   (f.sub?'<div class="c lbl" style="top:'+((f.top||360)-60)+'px;width:900px">'+esc(f.sub)+'</div>':''),
 ring:f=>'<svg class="c" style="top:300px" width="560" height="560" viewBox="0 0 100 100"><g id="rg"><circle cx="50" cy="50" r="40" fill="none" stroke="#ff2d55" stroke-width="5" stroke-dasharray="60 15" stroke-linecap="round"/><path d="M86 38 l4 12 l-12 -2" fill="#ff2d55"/></g></svg><div class="c big" id="rt" style="top:'+(f.text.length>6?520:500)+'px;font-size:'+(f.text.length>6?80:110)+'px">'+esc(f.text)+'</div>',
 inf:f=>'<svg class="c" style="top:330px" width="900" height="460" viewBox="0 0 200 100"><path id="ip" d="M100 50 C 70 0, 20 0, 20 50 S 70 100, 100 50 S 130 0, 180 50 S 130 100, 100 50 Z" fill="none" stroke="#ff2d55" stroke-width="9" stroke-linecap="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>',
 card:f=>'<div class="card c" id="cd" style="top:300px;width:820px;padding:50px 56px"><div class="lbl" style="color:#b0102f;text-align:left">'+esc(f.label)+'</div><div style="font:italic 700 80px \\'Playfair Display\\';line-height:1;margin:20px 0">'+esc(f.title).replace(/\\|/g,'<br>')+'</div><div style="font:500 34px Inter;color:#444">'+esc(f.body)+'</div>'+
   (f.stamp?'<div class="stamp" id="sp" style="font-size:58px;border-width:7px;top:20px;left:auto;right:30px;transform:rotate(12deg);opacity:0">'+esc(f.stamp)+'</div>':'')+'</div>',
 bar:f=>'<div class="c" style="top:470px;width:820px"><div class="lbl" style="margin-bottom:24px" id="bl">'+esc(f.label)+'</div><div style="height:54px;border:5px solid #fff;border-radius:30px;padding:6px"><div id="bf" style="height:100%;background:#ff2d55;border-radius:20px;width:0"></div></div><div class="big" id="bp" style="font-size:150px;margin-top:20px">0%</div></div>',
 counter:f=>(f.label?'<div class="c lbl" style="top:360px;width:900px">'+esc(f.label)+'</div>':'')+'<div class="c big" id="cn" style="top:420px;font-size:'+(f.size||300)+'px;color:#ff2d55;text-shadow:0 10px 40px #000">0</div>',
 timer:f=>'<div class="c lbl" style="top:380px;width:900px">'+esc(f.label||'DO NOT REPLY')+'</div><div class="c big" id="tm" style="top:440px;font-size:210px;letter-spacing:4px">00:00:00</div>',
 meter:f=>'<div class="c big" style="top:300px;font-size:200px">'+esc(f.title).replace(/\\[(.*?)\\]/g,'<span style="color:#ff2d55">$1</span>')+'</div><div class="c" style="top:560px;width:760px"><div class="lbl" style="color:#fff;text-align:left">'+esc(f.label)+'</div><div style="height:40px;background:rgba(255,255,255,.2);border-radius:20px;margin-top:14px"><div id="mt" style="height:100%;background:#ff2d55;border-radius:20px"></div></div></div>',
 pill:f=>'<div class="c big" style="top:300px;font-size:200px">'+esc(f.title).replace(/\\[(.*?)\\]/g,'<span style="color:#ff2d55">$1</span>')+'</div><div class="c big" id="pl" style="top:560px;font-size:110px;background:#ff2d55;padding:10px 34px">'+esc(f.chip)+'</div>',
 half:f=>'<svg class="c" style="top:300px" width="520" height="520" viewBox="0 0 100 100"><circle cx="50" cy="50" r="44" fill="none" stroke="#fff" stroke-width="4"/><path id="hf" d="M50 6 A44 44 0 0 1 50 94 Z" fill="#ff2d55"/></svg><div class="c big" style="top:470px;font-size:120px;text-shadow:0 4px 20px #000">'+esc(f.text||'50%')+'</div>',
 lock:f=>'<div class="c lbl" style="top:360px;width:900px;color:#fff">'+esc(f.label)+'</div><div class="bub" id="lb" style="left:150px;right:150px;top:440px;background:#fff;color:#111;filter:blur(14px)">'+esc(f.text)+'</div><div class="c big" id="lk" style="top:520px;font-size:150px;opacity:0">🔒</div>',
 product:f=>'<img id="pa" src="'+IMG[f.a||'vault-03.png']+'" style="position:absolute;width:470px;left:70px;top:250px;box-shadow:0 30px 80px #000;border-radius:8px"><img id="pb" src="'+IMG[f.b||'vault-06.png']+'" style="position:absolute;width:470px;right:70px;top:300px;box-shadow:0 30px 80px #000;border-radius:8px">'+
   '<div class="c big" id="cn" style="top:620px;font-size:260px;color:#ff2d55;text-shadow:0 10px 40px #000">0</div>',
 stamps:f=>f.items.map((s,i)=>'<div class="stamp" id="s'+i+'" style="top:'+(300+i*220)+'px;font-size:'+(s.length>10?84:120)+'px;opacity:0">'+esc(s)+'</div>').join(''),
 cover:f=>'<img id="cv" src="'+IMG['landing_cover.jpg']+'" style="position:absolute;width:640px;left:220px;top:230px;box-shadow:0 40px 100px #000;border-radius:16px"><div class="c" id="lb2" style="top:1580px;background:#ff2d55;color:#fff;font:800 46px Inter;letter-spacing:4px;padding:26px 56px;border-radius:60px;white-space:nowrap">'+esc(f.pill||'LINK IN BIO ↗')+'</div>',
 list:f=>'<div class="c" style="top:'+(f.top||330)+'px;width:860px">'+(f.label?'<div class="lbl" style="text-align:left;margin-bottom:10px">'+esc(f.label)+'</div>':'')+f.items.map((s,i)=>{const bad=s.startsWith('x ');return '<div class="row" id="r'+i+'" style="opacity:0"><b style="background:'+(bad?'#ff2d55':'#fff')+';color:'+(bad?'#fff':'#ff2d55')+'">'+(bad?'✕':'✓')+'</b>'+esc(bad?s.slice(2):s)+'</div>'}).join('')+'</div>',
 icon:f=>'<div class="c big" id="ic" style="top:300px;font-size:300px">'+f.emoji+'</div>'+(f.text?'<div class="c big" style="top:660px;font-size:110px">'+esc(f.text).replace(/\\[(.*?)\\]/g,'<span style="color:#ff2d55">$1</span>')+'</div>':''),
 vs:f=>'<div class="c big" id="va" style="top:300px;font-size:150px">'+esc(f.a)+'</div><div class="c big" style="top:470px;font-size:90px;color:#ff2d55">VS</div><div class="c big" id="vb" style="top:580px;font-size:150px;color:#ff2d55">'+esc(f.b)+'</div>'
};
const A={
 chat:(f,q)=>{(f.msgs||[]).forEach((m,i)=>{const e=$('m'+i),p=(q-i*0.35)/0.3;e.style.opacity=p>0?1:0;e.style.transform='scale('+(0.6+0.4*eb(p))+')';e.style.transformOrigin=m.me?'100% 100%':'0 100%'});
   if($('st'))$('st').style.opacity=q>(f.msgs.length*0.35+0.4)?0.9:0;if($('ty'))$('ty').style.opacity=0.5+0.5*Math.sin(q*9)},
 word:(f,q)=>{$('w').style.transform='translateX(-50%) scale('+(1.8-0.8*eb(q/0.35))+')';if($('sk'))$('sk').style.width=(840*eo((q-0.35)/0.25))+'px'},
 ring:(f,q)=>{$('rg').setAttribute('transform','rotate('+(q*260)+' 50 50)');$('rt').style.opacity=0.55+0.45*Math.sin(q*14)},
 inf:(f,q)=>$('ip').setAttribute('stroke-dashoffset',100-100*eo(q/0.8)),
 card:(f,q)=>{$('cd').style.transform='translateX(-50%) rotate('+(-3+3*eo(q/0.4))+'deg) translateY('+(200*(1-eo(q/0.4)))+'px)';if($('sp')){const z=eb((q-0.9)/0.25);$('sp').style.opacity=q>0.9?1:0;$('sp').style.transform='rotate(12deg) scale('+(q>0.9?2.2-1.2*z:2)+')'}},
 bar:(f,q)=>{const to=f.to??99,p=Math.round(to*eo(q/1.4));$('bf').style.width=p+'%';$('bp').textContent=p+'%';if(f.stuck)$('bl').style.opacity=p>=to?(Math.floor(q*6)%2?1:0.2):1},
 counter:(f,q,L)=>{const v=(f.from||0)+((f.to||100)-(f.from||0))*eo(q/Math.min(1.4,L*0.7));$('cn').textContent=(f.prefix||'')+Math.round(v)+(f.suffix||'')},
 timer:(f,q,L)=>{const r=(f.hours||72)*3600*(1-cl(q/(L*0.95)));$('tm').textContent=[Math.floor(r/3600),Math.floor(r%3600/60),Math.floor(r%60)].map(v=>String(v).padStart(2,'0')).join(':')},
 meter:(f,q)=>$('mt').style.width=(f.from+(f.to-f.from)*eo(q/0.9))+'%',
 pill:(f,q)=>$('pl').style.transform='translateX(-50%) scale('+eb((q-0.5)/0.3)+')',
 half:(f,q)=>$('hf').style.opacity=0.4+0.6*eo(q/0.5),
 lock:(f,q)=>{$('lb').style.filter='blur('+(14+2*Math.sin(q*5))+'px)';$('lk').style.transform='translateX(-50%) scale('+eb((q-0.4)/0.3)+')';$('lk').style.opacity=q>0.4?1:0},
 product:(f,q,L)=>{$('pa').style.transform='rotate(-7deg) translateY('+(300*(1-eo(q/0.4)))+'px)';$('pb').style.transform='rotate(6deg) translateY('+(380*(1-eo((q-0.1)/0.4)))+'px)';$('cn').textContent=Math.round((f.to||120)*eo((q-0.3)/Math.min(1.4,L*0.6)))},
 stamps:(f,q,L)=>f.items.forEach((s,i)=>{const t0=0.05+i*Math.min(0.7,(L-0.4)/f.items.length),z=eb((q-t0)/0.18),e=$('s'+i);e.style.opacity=q>t0?1:0;e.style.transform='translateX(-50%) rotate('+(i%2?4:-5)+'deg) scale('+(q>t0?2.4-1.4*z:2.4)+')'}),
 cover:(f,q)=>{$('cv').style.transform='scale('+(0.85+0.15*eo(q/0.5)+0.02*q)+') rotate('+(-2+2*eo(q/0.5))+'deg)';$('lb2').style.transform='translateX(-50%) scale('+(1+0.06*Math.sin(q*7))+')'},
 list:(f,q,L)=>f.items.forEach((s,i)=>{const t0=i*Math.min(0.55,(L-0.3)/f.items.length),e=$('r'+i);e.style.opacity=cl((q-t0)/0.12);e.style.transform='translateX('+(-80*(1-eo((q-t0)/0.25)))+'px)'}),
 icon:(f,q)=>$('ic').style.transform='translateX(-50%) scale('+(0.4+0.6*eb(q/0.35))+') rotate('+(Math.sin(q*6)*4)+'deg)',
 vs:(f,q)=>{$('va').style.transform='translateX('+(-50-60*(1-eo(q/0.3)))+'%)';$('vb').style.transform='translateX('+(-50+60*(1-eo((q-0.25)/0.3)))+'%)'}
};
let cur=-1;
window.R=function(t){let k=0;for(let i=0;i<segs.length;i++)if(t>=(i?segs[i].t0:0))k=i;
 const a=k?segs[k].t0:0,s=segs[k],u=t-a,end=k+1<segs.length?segs[k+1].t0:T.total+1,f=SC[k].fx||{type:'none'};
 if(k!==cur){cur=k;$('cap').innerHTML=words[k].map(w=>'<span class="'+(w.em?'em'+(k%3==1?' box':''):'')+'">'+w.t+'</span>').join(' ');$('fx').innerHTML=B[f.type]?B[f.type](f):'';
  $('cap').style.top=(f.type=='cover'?1190:f.type=='list'&&f.items.length>4?1250:1150)+'px'}
 const sp=[...$('cap').children],tot=words[k].reduce((n,w)=>n+w.t.length+1,0);let acc=0;
 sp.forEach((e,i)=>{const w0=s.t0+(s.t1-s.t0)*acc/tot;acc+=words[k][i].t.length+1;const p=(t-w0)/0.16;
  e.style.opacity=p<0?0:1;e.style.transform='scale('+(p<0?1.6:1+0.6*(1-eb(p)))+') translateY('+(p<0?0:-14*(1-eo(p)))+'px)'});
 $('flash').style.opacity=k?cl(0.75-u*6,0,0.75):0;
 document.body.style.transform='translate('+(u<0.12&&k?(Math.sin(u*300)*10):0)+'px,0)';
 $('fx').style.opacity=cl(u/0.15)*cl((end-t)/0.12);if(A[f.type])A[f.type](f,u,end-a);
}</script></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html, { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  if (ONLY) { for (const t of ONLY) { await p.evaluate(t => R(t), t); await p.screenshot({ path: `${D}/_ov_${t}.png`, omitBackground: true }); } await b.close(); return; }
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-i', `${D}/bg.mp4`, '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-', '-i', `${D}/mix.wav`,
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,noise=alls=9:allf=t,format=yuv420p[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '21', '-maxrate', '9M', '-bufsize', '18M', '-preset', 'medium',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let i = 0; i < N; i++) { await p.evaluate(t => R(t), i / FPS); const buf = await p.screenshot({ omitBackground: true }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r)); }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.log('done', OUT);
})();
