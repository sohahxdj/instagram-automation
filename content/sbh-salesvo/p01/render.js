// Pilot sales VO reel (script 1 "The 2AM Draft"): deterministic HTML timeline -> frames -> mp4 with voice + ducked music.
const fs = require("fs"), path = require("path"), { spawn, execSync } = require("child_process");
const { chromium } = require("playwright");
const D = __dirname, FPS = 30;
const T = JSON.parse(fs.readFileSync(path.join(D, "timing.json")));
const DUR = T.total + 1.2;
const img = (f) => "data:image/" + (f.endsWith(".png") ? "png" : "jpeg") + ";base64," + fs.readFileSync(path.join(D, "img", f)).toString("base64");
// on-screen caption per segment (may differ from spoken words); words wrapped in *..* are emphasised
const SHOW = ["It's *2am.*", "You've typed the same text *eleven* times.", "*Deleted* it eleven times.", "Send it, and you *lose.*",
  "Don't, and you *can't sleep.*", "The problem was never *what to say.*", "It's that you're answering from the part of you that's *still hurting.*",
  "So I wrote the *calm* answers down.", "*120* of them.", "For when he goes *quiet.* When he *comes back.* When he says *\"I miss you\"* with no plan.",
  "The *Cold Reply* Kit.", "Link in bio.", "Tonight, you *sleep.*"];
const caps = T.segs.map((s, i) => {
  const parts = SHOW[i].split(/(\*[^*]+\*)/).filter(Boolean); const words = [];
  parts.forEach((p) => { const em = p.startsWith("*"); p.replace(/\*/g, "").trim().split(/\s+/).forEach((w) => words.push({ w, em })); });
  const span = (s.t1 - s.t0) * 0.88; const tot = words.reduce((a, x) => a + x.w.length + 1, 0); let acc = 0;
  words.forEach((x) => { x.t = s.t0 + span * (acc / tot); acc += x.w.length + 1; });
  return { t0: s.t0, t1: i < T.segs.length - 1 ? T.segs[i + 1].t0 : DUR, words };
});
const S = (i) => T.segs[i].t0;
const html = `<html><head><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Montserrat:wght@500;600&family=Inter:wght@400;500&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1920px;overflow:hidden;background:#f3ece6;font-family:'Playfair Display',serif}
#stage{position:absolute;inset:0;transform-origin:50% 45%}
#bg{position:absolute;inset:0;background:radial-gradient(120% 80% at 30% 20%,#fbf4ee 0%,#f6dde3 55%,#efd0d8 100%)}
#win{position:absolute;left:-200px;top:-120px;width:1500px;height:1700px;transform:rotate(-14deg) skewX(-8deg);mix-blend-mode:multiply;filter:blur(22px)}
#win i{position:absolute;background:rgba(120,80,80,.22)}
#night{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 35%,#2a2226 0%,#141012 75%)}
#moonwin{position:absolute;left:-150px;top:-80px;width:1400px;height:1500px;transform:rotate(-14deg) skewX(-8deg);filter:blur(30px);mix-blend-mode:screen}
#moonwin i{position:absolute;background:rgba(170,160,200,.10)}
.cap{position:absolute;left:90px;right:90px;text-align:center;font-weight:500;font-size:74px;line-height:1.16;letter-spacing:-.5px}
.cap span{display:inline-block;margin:0 .03em;opacity:0;transform:translateY(24px)}
.cap .em{font-style:italic;color:#c76b84}
.night .cap{color:#f6ece6}.night .cap .em{color:#f2a9bb}
.phone{position:absolute;width:520px;height:1060px;border-radius:78px;background:#111;padding:16px;box-shadow:0 60px 120px rgba(20,10,12,.45),inset 0 0 0 3px #3a3335}
.phone .scr{position:relative;width:100%;height:100%;border-radius:64px;overflow:hidden;background:#0d0b0c}
.phone .isl{position:absolute;top:26px;left:50%;width:150px;height:40px;margin-left:-75px;border-radius:30px;background:#000;z-index:5}
.phone img{width:100%;height:100%;object-fit:cover;display:block}
#lock{position:absolute;inset:0;background:linear-gradient(#1d1a24,#0d0b10);color:#f3ece6;text-align:center;font-family:Inter}
#lock .tm{margin-top:170px;font:500 170px Inter;letter-spacing:-4px}#lock .dt{font:500 30px Inter;opacity:.7}
#chat{position:absolute;inset:0;background:#0f0d0e;font-family:Inter;color:#f3ece6}
#chat .hd{padding:96px 0 24px;text-align:center;border-bottom:1px solid #222;font:500 30px Inter}
#chat .av{width:84px;height:84px;border-radius:50%;background:#3a3034;margin:0 auto 12px}
.b{position:absolute;max-width:76%;padding:20px 26px;border-radius:34px;font:400 30px/1.3 Inter}
.his{left:22px;background:#2b2628;border-bottom-left-radius:10px}
#draft{position:absolute;left:18px;right:18px;bottom:40px;min-height:84px;border-radius:44px;border:2px solid #2f2a2c;padding:22px 100px 22px 28px;font:400 30px/1.3 Inter;color:#f3ece6}
#cursor{display:inline-block;width:3px;height:32px;background:#f2a9bb;vertical-align:-5px;margin-left:2px}
#sendb{position:absolute;right:28px;bottom:52px;width:62px;height:62px;border-radius:50%;background:#f2a9bb;color:#2b1d1f;font:600 34px Montserrat;display:flex;align-items:center;justify-content:center}
.chip{position:absolute;padding:16px 30px;border-radius:50px;font:600 26px Montserrat;letter-spacing:3px;white-space:nowrap}
#cnt{position:absolute;left:0;right:0;text-align:center;font:600 260px 'Playfair Display';color:#2b1d1f;letter-spacing:-6px}
#cntl{position:absolute;left:0;right:0;text-align:center;font:italic 500 54px 'Playfair Display';color:#c76b84}
.sit{position:absolute;padding:22px 34px;border-radius:40px;background:#fff;color:#2b1d1f;font:500 34px Inter;box-shadow:0 20px 50px rgba(80,40,50,.18)}
#cover{position:absolute;left:150px;top:560px;width:780px;height:975px;border-radius:40px;overflow:hidden;box-shadow:0 60px 120px rgba(80,40,50,.35)}
#cover img{width:100%;height:100%;object-fit:cover}
#bio{position:absolute;left:50%;top:1600px;transform:translateX(-50%);padding:26px 56px;border-radius:60px;background:#2b1d1f;color:#f6ece6;font:600 34px Montserrat;letter-spacing:5px;white-space:nowrap}
#moon{position:absolute;left:50%;top:620px;width:220px;height:220px;margin-left:-110px;border-radius:50%;box-shadow:-46px 20px 0 0 #f2e6d8;transform:rotate(-20deg)}
#hd{position:absolute;bottom:70px;left:0;right:0;text-align:center;font:500 24px Montserrat;letter-spacing:6px}
</style></head><body><div id="stage">
<div id="bg"></div><div id="win"></div><div id="night"><div id="moonwin"></div></div>
<div id="capbox"></div>
<div class="phone" id="ph1"><div class="scr"><div class="isl"></div>
  <div id="lock"><div class="tm">2:14</div><div class="dt">Saturday, December 13</div></div>
  <div id="chat"><div class="hd"><div class="av"></div>him</div>
    <div class="b his" style="top:330px">sorry been busy</div><div class="b his" style="top:430px">wyd</div>
    <div id="draft"><span id="dtxt"></span><span id="cursor"></span></div><div id="sendb">↑</div></div></div></div>
<div class="chip" id="del" style="background:#f2a9bb;color:#2b1d1f">DELETED ×<b id="deln">1</b></div>
<div class="chip" id="lose" style="background:#2b1d1f;color:#f6ece6">SEND → YOU LOSE</div>
<div class="chip" id="nosl" style="background:#f6ece6;color:#2b1d1f">DON'T → 2:47 AM. STILL AWAKE.</div>
<div class="phone" id="ph2"><div class="scr"><div class="isl"></div><img id="p2img" src="${img("vault-01.png")}"></div></div>
<div class="phone" id="ph3"><div class="scr"><div class="isl"></div><img id="p3a" src="${img("vault-03.png")}" style="position:absolute;inset:0"><img id="p3b" src="${img("vault-06.png")}" style="position:absolute;inset:0"><img id="p3c" src="${img("vault-07.png")}" style="position:absolute;inset:0"></div></div>
<div id="cnt">0</div><div id="cntl">calm replies</div>
<div class="sit" id="s1">He went quiet</div><div class="sit" id="s2">He's back after weeks</div><div class="sit" id="s3">"I miss you"</div>
<div class="chip" id="t1" style="background:#fff;color:#2b1d1f">SOFT</div><div class="chip" id="t2" style="background:#2b1d1f;color:#f6ece6">QUEEN</div><div class="chip" id="t3" style="background:#f6ece6;color:#2b1d1f;border:2px solid #2b1d1f">VANISH</div>
<div id="cover"><img src="${img("landing_cover.jpg")}"></div><div id="bio">LINK IN BIO ↗</div>
<div id="moon"></div>
</div><div id="hd">@SHE.BECAME_HER</div>
<script>
const CAPS=${JSON.stringify(caps)}, S=${JSON.stringify(T.segs.map((s) => s.t0))}, DUR=${DUR};
const $=id=>document.getElementById(id);
// window bars
[[0,0,1500,90],[0,0,90,1700],[700,0,90,1700],[1410,0,90,1700],[0,800,1500,90],[0,1610,1500,90]].forEach(([x,y,w,h])=>{const i=document.createElement('i');i.style.cssText='left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px';$('win').appendChild(i)});
[[90,90,610,710],[790,90,620,710],[90,890,610,720],[790,890,620,720]].forEach(([x,y,w,h])=>{const i=document.createElement('i');i.style.cssText='left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px';$('moonwin').appendChild(i)});
// captions
const box=$('capbox');CAPS.forEach((c,k)=>{const d=document.createElement('div');d.className='cap';d.id='c'+k;
  d.innerHTML=c.words.map(w=>'<span class="'+(w.em?'em':'')+'">'+w.w+'</span>').join(' ');box.appendChild(d)});
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)), e=x=>1-Math.pow(1-cl(x),3), io=x=>{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const r=(t,a,b)=>cl((t-a)/(b-a));
function op(t,a,b,f=.35){return Math.min(e(r(t,a,a+f)),1-e(r(t,b-f,b)))}
function set(id,o,tf){const el=$(id);el.style.opacity=o;if(tf!==undefined)el.style.transform=tf}
window.R=function(t){
  // night amount
  const night=t<S[5]-0.3?1:t<S[12]-0.2?1-io(r(t,S[5]-0.3,S[5]+0.6)):io(r(t,S[12]-0.2,S[12]+0.8))*0.95;
  $('night').style.opacity=night;document.body.className=night>.5?'night':'';
  $('stage').style.transform='scale('+(1+0.035*((t%9)/9))+')';
  $('hd').style.color=night>.5?'rgba(246,236,230,.55)':'rgba(43,29,31,.5)';
  // captions: position by scene
  CAPS.forEach((c,k)=>{const d=$('c'+k);const vis=op(t,c.t0-0.05,c.t1+0.05,0.25);d.style.opacity=vis;
    let top=k<=4?230:k<=6?760:k<=9?210:k<=11?250:980; if(k>=7&&k<=9)top=170;
    d.style.top=top+'px';d.style.fontSize=(k==6||k==9?62:k>=10&&k<=11?80:76)+'px';
    [...d.children].forEach((s,j)=>{const a=e(r(t,c.words[j].t,c.words[j].t+0.32));s.style.opacity=a;s.style.transform='translateY('+(24*(1-a))+'px)'})});
  // scene A phone
  const pA=op(t,0,S[5]+0.2,0.5), drop=e(r(t,S[5]-0.2,S[5]+0.6));
  set('ph1',pA,'translate(280px,'+(600+80*(1-e(r(t,0,0.8)))+900*drop)+'px) rotate('+(-4+3*drop)+'deg)');
  $('lock').style.opacity=1-r(t,S[1]-0.2,S[1]+0.1);
  // typing / deleting loop between S1 and S3
  const msg="I just think we should talk about what happened because I can't keep pretending";
  let shown="",n=0;if(t>S[1]&&t<S[3]){const cyc=(S[3]-S[1])/5, k=Math.floor((t-S[1])/cyc), u=((t-S[1])%cyc)/cyc;n=k+7;
    shown=u<.7?msg.slice(0,Math.floor(msg.length*u/.7)):msg.slice(0,Math.floor(msg.length*(1-(u-.7)/.3)));}
  else if(t>=S[3])shown="I miss";
  $('dtxt').textContent=shown;$('cursor').style.opacity=Math.floor(t*2.2)%2?1:0;
  $('deln').textContent=Math.min(11,Math.max(7,n||11));
  set('del',op(t,S[1]+0.3,S[3],0.25),'translate(560px,'+(1260+Math.sin(t*3)*4)+'px) rotate(3deg)');
  set('lose',op(t,S[3],S[5]-0.2,0.25),'translate(170px,1150px) rotate(-3deg) scale('+(0.9+0.1*e(r(t,S[3],S[3]+0.3)))+')');
  set('nosl',op(t,S[4],S[5]-0.2,0.25),'translate(110px,1300px) rotate(2deg) scale('+(0.9+0.1*e(r(t,S[4],S[4]+0.3)))+')');
  $('sendb').style.transform='scale('+(t>S[3]&&t<S[4]?1+0.15*Math.sin(t*12):1)+')';
  // scene C product phones
  const pC=op(t,S[7]-0.2,S[10]+0.1,0.5), up=e(r(t,S[7]-0.2,S[7]+0.9));
  set('ph2',pC,'translate(110px,'+(930+500*(1-up))+'px) perspective(1600px) rotateY(18deg) rotate(-6deg) scale(.86)');
  set('ph3',pC,'translate(470px,'+(870+600*(1-e(r(t,S[7],S[7]+1.0))))+'px) perspective(1600px) rotateY(-14deg) rotate(5deg) scale(.92)');
  const w9=CAPS[9].words, tq=w9[4].t, tb=w9[8].t, tm=w9[12].t;
  $('p3a').style.opacity=1;$('p3b').style.opacity=e(r(t,tb,tb+0.3));$('p3c').style.opacity=e(r(t,tm,tm+0.3));
  const cn=op(t,S[8]-0.1,S[9]+0.1,0.3);set('cnt',cn,'translateY('+(330+30*(1-e(r(t,S[8]-0.1,S[8]+0.4))))+'px)');
  set('cntl',cn,'translateY(610px)');$('cnt').textContent=Math.round(120*io(r(t,S[8]-0.05,S[8]+1.2)));
  [['s1',tq,540],['s2',tb,650],['s3',tm,760]].forEach(([id,a,y],k)=>set(id,op(t,a-0.1,S[10]-0.1,0.3),'translate('+(k%2?330:120)+'px,'+(y+40*(1-e(r(t,a,a+0.35))))+'px) rotate('+(k%2?2:-2)+'deg)'));
  [['t1',150],['t2',430],['t3',720]].forEach(([id,x],k)=>set(id,op(t,S[8]+0.5+k*0.18,S[9]-0.1,0.25),'translate('+x+'px,'+(700+20*(1-e(r(t,S[8]+0.5+k*.18,S[8]+0.9+k*.18))))+'px)'));
  // scene D cover + link
  const pD=op(t,S[10]-0.15,S[12]+0.1,0.4);set('cover',pD,'scale('+(0.9+0.1*e(r(t,S[10]-0.15,S[10]+0.6)))+') rotate('+(-2+2*e(r(t,S[10],S[11])))+'deg)');
  set('bio',op(t,S[11]-0.05,S[12]+0.2,0.25),'translateX(-50%) scale('+(0.8+0.2*e(r(t,S[11]-0.05,S[11]+0.3)))+')');
  // scene E moon
  set('moon',op(t,S[12]+0.1,DUR+1,0.6),'rotate(-20deg) translateY('+(30*(1-e(r(t,S[12],S[12]+1))))+'px)');
};
</script></body></html>`;
(async () => {
  const br = await chromium.launch(); const p = await br.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(html, { waitUntil: "networkidle" }); await p.waitForTimeout(500);
  const only = process.argv[2] ? process.argv[2].split(",").map(Number) : null;
  if (only) { for (const t of only) { await p.evaluate((t) => R(t), t); await p.screenshot({ path: path.join(D, `frame_${t}.jpg`), type: "jpeg", quality: 80 }); } await br.close(); return; }
  const N = Math.round(DUR * FPS);
  const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", path.join(D, "video_silent.mp4")]);
  for (let f = 0; f < N; f++) { await p.evaluate((t) => R(t), f / FPS); const b = await p.screenshot({ type: "jpeg", quality: 92 }); if (!ff.stdin.write(b)) await new Promise((r) => ff.stdin.once("drain", r)); }
  ff.stdin.end(); await new Promise((r) => ff.on("close", r)); await br.close();
  const M = path.join(D, "../../music/Touching_Moments_Two_-_Higher.mp3");
  execSync(`ffmpeg -y -loglevel error -i "${path.join(D, "video_silent.mp4")}" -i "${path.join(D, "voice.wav")}" -i "${M}" -filter_complex ` +
    `"[1:a]aresample=48000,apad,atrim=0:${DUR},asplit=2[v][sc];[2:a]aresample=48000,atrim=0:${DUR},volume=0.32,afade=t=in:d=1,afade=t=out:st=${DUR - 1.5}:d=1.5[m];` +
    `[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];[v][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]" ` +
    `-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "${path.join(D, "p01_2am_draft.mp4")}"`);
  console.log("done", DUR);
})();
