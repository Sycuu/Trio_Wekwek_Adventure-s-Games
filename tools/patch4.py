import re,json
t=open('tpl3.html').read()
def rep(old,new,cnt=1):
    global t
    assert t.count(old)==cnt,(t.count(old),old[:70])
    t=t.replace(old,new)
def U(s): return re.sub(r'(?<![\w.#])(\d*\.?\d+)u(?![a-z\w])',lambda m:f'calc(var(--u)*{m.group(1)})',s)
# ---------- CSS ----------
css=U('''
:root{--u:9.6px;--bg:#12060e;--fg:#5b1033;box-sizing:border-box}
html,body{margin:0;height:100%}
body{position:fixed;inset:0;background:var(--bg);color:var(--fg);font-family:"Trebuchet MS",system-ui,sans-serif;touch-action:none;user-select:none;-webkit-user-select:none;overflow:hidden}
#wrap{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:100vw;height:56.25vw;overflow:hidden}
canvas{width:100%;height:100%;display:block;background:#7cc8ff}
#ui{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}
.scr{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1.2u;width:100%;height:100%;background:rgba(255,240,248,.42);backdrop-filter:blur(2px);box-sizing:border-box;padding:1u;text-align:center}
.hide{display:none!important}
#logo{width:44u;animation:fl 2.4s ease-in-out infinite}
@keyframes fl{50%{transform:translateY(-1u) rotate(-1deg)}}
.mb{cursor:pointer;transition:transform .1s;filter:drop-shadow(0 .5u .6u #0004)}
.mb:hover{transform:scale(1.05)}.mb:active{transform:scale(.94)}
.mb.lock{opacity:.35;filter:grayscale(1)}
.row{display:flex;gap:1.4u;align-items:center;justify-content:center}
#lgrid{display:grid;grid-template-columns:repeat(4,16u);gap:1u 2u;justify-items:center}
.pill{font:700 2.1u "Trebuchet MS",system-ui,sans-serif;color:#fff;background:linear-gradient(#ff8fc0,#e0468a);border:.3u solid #9b1d58;border-radius:3u;padding:.7u 2.4u;cursor:pointer;box-shadow:0 .5u 0 #9b1d58}
.pill:active{transform:translateY(.3u)}.pill.on{background:linear-gradient(#ffd23a,#f5a300);border-color:#9a6400}
h2{margin:0;font-size:3.2u;color:#c2185b;text-shadow:0 .2u 0 #fff}
.coinbar{font-size:2.3u;font-weight:700;color:#8a4b00;background:#fff3c4;border:.3u solid #f5a300;border-radius:3u;padding:.2u 2u}
.cards{display:grid;grid-template-columns:repeat(3,18u);gap:1u;max-height:31u;overflow-y:auto;touch-action:pan-y;padding:.6u 1.2u}
.card{background:#fff;border:.35u solid #f48fb1;border-radius:1.6u;padding:.6u;cursor:pointer;box-sizing:border-box;color:#5b1033;text-align:center}
.card.sel{border-color:#c2185b;box-shadow:0 0 0 .5u #ffb6d5}.card.lk img.ch{opacity:.4;filter:grayscale(.8)}
.card img.ch{height:11u;max-width:100%;object-fit:contain}.card b{display:block;font-size:1.7u}.card span{font-size:1.25u;display:block}
.card .pr{font-size:1.5u;font-weight:700;color:#8a4b00}
.card img.bb{width:9u;margin-top:.2u}
.msg{font-size:1.8u;font-weight:700;color:#c2185b;min-height:2.4u}
.txt{background:#fff;color:#5b1033;border:.35u solid #f48fb1;border-radius:1.8u;padding:1u 2u;font-size:1.65u;line-height:1.35;text-align:left;max-width:90u}
.txt p{margin:.3u 0}
#pad{position:absolute;left:1.5u;right:1.5u;bottom:1.5u;display:none;justify-content:space-between;align-items:flex-end;pointer-events:none}
#pad.on{display:flex}#pad>div{display:flex;gap:1.2u;align-items:flex-end}
#pad .col{flex-direction:column;align-items:flex-end}
#pad img{pointer-events:auto;opacity:.88;-webkit-touch-callout:none;touch-action:none}#pad .dn{opacity:1;transform:scale(.92)}
.rb{pointer-events:auto;position:relative;width:9u;height:9u;border-radius:50%;background:linear-gradient(#ffc2dd,#ff6fa8);border:.5u solid #c2185b;display:flex;align-items:center;justify-content:center;opacity:.9;touch-action:none}
.rb img{height:5.6u;opacity:1!important;pointer-events:none}
.rb i{position:absolute;right:-.6u;top:-.8u;background:#fff;color:#c2185b;font:700 2u system-ui;border-radius:50%;min-width:3.2u;text-align:center;border:.2u solid #c2185b}
#pause,#fs{position:absolute;top:1.2u;display:none;font-size:2.8u;line-height:1;background:#ffffffaa;border:.3u solid #e0468a;border-radius:1.4u;padding:.5u 1.1u;cursor:pointer}
#pause{right:1.2u}#fs{right:8u;display:block}
#rot{display:none;position:fixed;top:0;left:0;right:0;padding:6px;text-align:center;background:#c2185b;color:#fff;font:600 14px system-ui;z-index:9}
''')
a=t.index('<style>');b=t.index('</style>');t=t[:a]+'<style>\n'+css+'\n'+t[b:]
# ---------- body ----------
body=U('''<body>
<div id="wrap"><canvas id="c" width="960" height="540"></canvas>
<div id="ui">
 <div id="menu" class="scr"><img id="logo" data-i="logo" alt="Trio Wek Wek Adventure’s"><img class="mb" data-i="bstart" data-go="start" style="width:26u" alt="Start"><div class="row"><img class="mb" data-i="blevel" data-go="levels" style="width:17u" alt="Level"><img class="mb" data-i="bchar" data-go="chars" style="width:17u" alt="Pilih Karakter"><img class="mb" data-i="bmarket" data-go="shop" style="width:19u" alt="Marketplace"><img class="mb" data-i="binfo" data-go="info" style="width:17u" alt="Informasi"><img class="mb" data-i="bset" data-go="set" style="width:17u" alt="Setting"></div></div>
 <div id="levels" class="scr hide"><img data-i="blevel" style="width:20u" alt="Level"><div id="lgrid"></div><button class="pill" data-go="menu">‹ Kembali</button></div>
 <div id="chars" class="scr hide"><h2>Pilih Karakter</h2><div class="coinbar">🪙 <span class="coinsN"></span></div><div class="msg" id="cmsg"></div><div class="cards" id="cards"></div><div class="row"><button class="pill" data-go="menu">‹ Kembali</button><img class="mb" data-i="bstart" data-go="start" style="width:15u" alt="Start"></div></div>
 <div id="shop" class="scr hide"><img data-i="bmarket" style="width:22u" alt="Marketplace"><div class="coinbar">🪙 <span class="coinsN"></span></div><div class="row"><button class="pill" id="tabC">Karakter</button><button class="pill" id="tabW">Senjata</button></div><div class="msg" id="smsg"></div><div class="cards" id="shopcards"></div><button class="pill" data-go="menu">‹ Kembali</button></div>
 <div id="info" class="scr hide"><h2>Informasi</h2><div class="txt"><p><b>Tujuan tiap level:</b> cari <b>kunci emas</b> → masuk pintu ke <b>Ruang Bawah Tanah</b> → ambil <b>kunci kedua</b> → kembali lewat pintu itu → cari <b>pintu keluar</b>. Masuk pintu dengan <b>berdiri diam sebentar</b> di depannya.</p><p><b>Kontrol:</b> ← → / A D jalan · Spasi / W lompat · J / K tembak · <b>H tameng</b> · <b>G granat</b> · T auto-tembak · Esc jeda. Di HP pakai tombol layar. Tombol ⛶ untuk layar penuh.</p><p><b>Senjata terbatas:</b> 🛡 tameng menahan semua serangan musuh selama 5 detik. 💣 granat meledak dan melukai musuh di sekitarnya. Jumlahnya terbatas: temukan di level atau beli di Marketplace.</p><p><b>Koin:</b> ambil koin, kalahkan musuh, dan selesaikan level untuk membeli karakter baru. <b>Awas koboi</b>: dia menembak dari jauh, lompat atau pakai tameng! Monster <b>Tugas</b> berubah seram kalau didekati.</p></div><button class="pill" data-go="menu">‹ Kembali</button></div>
 <div id="set" class="scr hide"><h2>Setting</h2><div class="row"><button class="pill" id="sMusic"></button><button class="pill" id="sSfx"></button></div><div class="row"><button class="pill" id="sAuto"></button><button class="pill" id="sPad"></button></div><div class="row"><button class="pill" id="sFs"></button><button class="pill" id="sAll"></button></div><button class="pill" data-go="menu">‹ Kembali</button></div>
</div>
<div id="fs">⛶</div><div id="pause">⏸</div>
<div id="pad"><div><img data-i="bleft" id="bl" style="width:12u" alt="Kiri"><img data-i="bright" id="br" style="width:12u" alt="Kanan"></div><div class="col"><div class="row" style="gap:1.2u"><div class="rb" id="bs"><img data-i="shield" alt="Tameng"><i id="cs">0</i></div><div class="rb" id="bg"><img data-i="gren" alt="Granat"><i id="cg">0</i></div></div><div class="row" style="gap:1.2u"><img data-i="bjump" id="bj" style="width:19u" alt="Jump"><img data-i="bfire" id="bf" style="width:19u" alt="Tembak"></div></div></div>
</div>
<div id="rot">📱 Putar HP ke posisi landscape untuk layar yang lebih luas</div>
''')
a=t.index('<body>');b=t.index('<script>');t=t[:a]+body+t[b:]
t=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Game platformer 2D bergaya Mario Bros berjudul Trio Wek Wek Adventure’s dengan 8 level, 10 karakter chibi yang bisa dibeli dengan koin di marketplace, tameng dan granat terbatas, serta musuh seperti hantu, mumi, laba-laba, koboi penembak, dan monster Tugas yang berubah seram. Mainkan layar penuh di HP maupun laptop dengan tombol sentuh atau keyboard.">',t)
# ---------- JS ----------
rep("const cv=document.getElementById('c'),x=cv.getContext('2d'),W=960,H=540,G=460,$=s=>document.querySelector(s);","let W=960;const cv=document.getElementById('c'),x=cv.getContext('2d'),H=540,G=460,$=s=>document.querySelector(s);")
rep("typeof A[k]=='string'&&A[k].startsWith('data:image'));","typeof A[k]=='string'&&/^data:image|\\.(png|jpg)$/.test(A[k]));")
rep("""const S={music:1,sfx:1,auto:1,pad:touch?1:0,all:0};
let unl=1;try{unl=+localStorage.getItem('twwa_unl')||1}catch(e){}
const saveU=()=>{try{localStorage.setItem('twwa_unl',unl)}catch(e){}};""","""const S={music:1,sfx:1,auto:1,pad:touch?1:0,all:0,fs:touch?1:0};
let SV={coins:0,owned:[0],sel:0,unl:1,g:3,s:2};
try{const j=JSON.parse(localStorage.getItem('twwa_save')||'null');if(j)SV=Object.assign(SV,j);else{const u=+localStorage.getItem('twwa_unl');if(u)SV.unl=u}}catch(e){}
const save=()=>{try{localStorage.setItem('twwa_save',JSON.stringify(SV))}catch(e){}};""")
a=t.index("const CH=[");b=t.index("let sel=0;")+len("let sel=0;")
t=t[:a]+"""const old=(id,wk,ju,at,ww,fps)=>({id,wk,ju,at,ww,wn:12,wh:128,pb:0,fps});
const nw=s=>({id:'id_'+s,wk:'walk_'+s,ju:'jump_'+s,at:'atk_'+s,ww:A['walkW_'+s],wn:A['walkN_'+s],wh:A['walkH_'+s],pb:(s=='rb'||s=='rk'||s=='rp')?10:0,fps:s=='rb'||s=='rk'||s=='rp'?10:12});
const CH=[
Object.assign(nw('fl'),{n:'Si Bunga',d:'Seimbang dan ceria. Karakter awal.',sp:290,jv:800,hp:5,f:'fire2',cd:.4,dm:1,price:0}),
Object.assign(old('cblack','walk_b','jump_b','atk_b',A.walkW_b,20),{n:'Si Kacamata',d:'Tangguh. Jurus es kuat.',sp:255,jv:790,hp:7,f:'fire1',cd:.6,dm:2,price:60}),
Object.assign(old('cpink','walk_p','jump_p','atk_p',A.walkW_p,10),{n:'Si Pink',d:'Lincah, tembakan cepat.',sp:330,jv:880,hp:4,f:'fire2',cd:.28,dm:1,price:80}),
Object.assign(nw('bl'),{n:'Si Biru',d:'Tenang dan stabil.',sp:275,jv:820,hp:6,f:'fire1',cd:.38,dm:1,price:120}),
Object.assign(nw('ck'),{n:'Si Kotak-kotak',d:'Galak, nyawa banyak, tembakan kuat.',sp:240,jv:780,hp:8,f:'fire1',cd:.7,dm:2,price:160}),
Object.assign(nw('st'),{n:'Si Garis Lembut',d:'Gesit dan lincah.',sp:310,jv:850,hp:5,f:'fire2',cd:.3,dm:1,price:200}),
Object.assign(nw('rb'),{n:'Si Tas Hitam',d:'Serba bisa. Tembakan cepat.',sp:280,jv:800,hp:6,f:'fire0',cd:.34,dm:1,price:250}),
Object.assign(nw('rk'),{n:'Si Almamater',d:'Kuat dan tangguh.',sp:275,jv:810,hp:7,f:'fire0',cd:.45,dm:2,price:300}),
Object.assign(nw('rp'),{n:'Si Sneakers Pink',d:'Paling cepat, lompat tinggi.',sp:335,jv:890,hp:5,f:'fire0',cd:.26,dm:1,price:350}),
Object.assign(old('idle','walk','jump','atk',A.walkW,13),{n:'Si Jas Hijau',d:'Karakter utama. Nyawa banyak, tembakan kuat.',sp:300,jv:850,hp:9,f:'fire0',cd:.3,dm:2,price:500})];
let sel=SV.sel|0;if(!SV.owned.includes(sel))sel=0;"""+t[b:]
rep("t:{w:50,h:104,hp:3,im:'tc',dh:108,sp:55,ch:55,rg:200}};","t:{w:50,h:104,hp:3,im:'tc',dh:108,sp:55,ch:55,rg:200},c:{w:50,h:104,hp:4,im:'cb',dh:112,sp:50,ch:60,rg:520}};")
rep("const POOL=['gm','gms','gmst','msstu','stuwg','tuwks','uwkrt','krwtu'];","const POOL=['gm','gmc','gmsc','mstcu','stucw','tucwk','ucwkr','kcrwtu'];")
rep("nt=L>=3?2+Math.floor((L-3)/2):0,N=","nt=L>=3?2+Math.floor((L-3)/2):0,nc=L>=2?1+Math.floor((L-2)/2):0,N=")
rep("d.en.push([a,n<nt?'t':pool[Math.floor(r()*pool.length)]])","d.en.push([a,n<nt?'t':n<nt+nc?'c':pool[Math.floor(r()*pool.length)]])")
rep("if(free(a,40)){d.items.push(['sushi',0,a,G-34]);put(a,40)}}","if(free(a,40)){d.items.push(['sushi',0,a,G-34]);put(a,40)}}\n [['gren',1+(L>4?1:0)],['shld',1]].forEach(q=>{for(let i=0;i<q[1];i++){const s=rs(),a=Math.round(s[0]+150+r()*(s[1]-s[0]-300));if(free(a,40)){d.items.push([q[0],0,a,G-34]);put(a,40)}}});")
rep("fx,eb=[],score,","fx,eb=[],gb=[],score,")
rep("fb=[];fx=[];eb=[];fade=1;","fb=[];fx=[];eb=[];gb=[];fade=1;")
rep("sx:80,sy:0,jb:0};","sx:80,sy:0,jb:0,sh:0};")
rep("const au={};","""function boomSnd(){if(!S.sfx)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();const n=ac.sampleRate*.5,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,2.5);const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;g.gain.value=.5;s.connect(g);g.connect(ac.destination);s.start()}catch(e){}}
const au={};""")
rep("const scr=['menu','levels','chars','info','set'];","const scr=['menu','levels','chars','shop','info','set'];")
rep("""$('#pad').classList.toggle('on',!id&&!!S.pad);if(id=='levels')buildLevels()}""","""$('#pad').classList.toggle('on',!id&&!!S.pad);if(id=='levels')buildLevels();if(id=='chars')buildChars();if(id=='shop')buildShop()}""")
rep("show(null);try{au.a_bgm.play()","show(null);if(S.fs)enterFs();try{au.a_bgm.play()")
rep("const lk=!S.all&&n>unl;","const lk=!S.all&&n>SV.unl;")
rep("i.style.width='15cqw'","i.style.width='calc(var(--u)*15)'")
a=t.index("const cards=$('#cards');");b=t.index("cards.appendChild(d)});")+len("cards.appendChild(d)});")
ui="""const wrap=$('#wrap');
function fit(){const vw=innerWidth,vh=innerHeight,a=vw/vh;let cw,ch;if(a>=640/540){W=Math.min(1500,Math.round(540*a));ch=vh;cw=Math.min(vw,Math.round(vh*W/540))}else{W=640;cw=vw;ch=Math.round(vw*540/640)}
 if(cv.width!==W)cv.width=W;wrap.style.width=cw+'px';wrap.style.height=ch+'px';wrap.style.setProperty('--u',Math.min(cw,ch*16/9)/100+'px');$('#rot').style.display=a<1?'block':'none'}
addEventListener('resize',fit);addEventListener('orientationchange',fit);fit();
const inFs=()=>document.fullscreenElement||document.webkitFullscreenElement;
function enterFs(){const e=document.documentElement;try{if(!inFs()){(e.requestFullscreen||e.webkitRequestFullscreen||function(){}).call(e);if(screen.orientation&&screen.orientation.lock)screen.orientation.lock('landscape').catch(()=>{})}}catch(_){}}
$('#fs').onclick=()=>{try{if(inFs())(document.exitFullscreen||document.webkitExitFullscreen).call(document);else enterFs()}catch(_){}};
function updCoins(){document.querySelectorAll('.coinsN').forEach(e=>e.textContent=SV.coins)}
function say(id,t){const m=$('#'+id);m.textContent=t;clearTimeout(m._t);m._t=setTimeout(()=>m.textContent='',2200)}
const stat=c=>'❤ '+c.hp+' · '+(c.sp>315?'⚡ cepat':c.sp<260?'⚡ santai':'⚡ normal')+(c.dm>1?' · 💥 kuat':'');
function buildChars(){updCoins();const g=$('#cards');g.innerHTML='';CH.forEach((c,i)=>{const own=SV.owned.includes(i),d=document.createElement('div');d.className='card'+(own&&i==sel?' sel':'')+(own?'':' lk');
 d.innerHTML=`<img class="ch" src="${A[c.id]}" alt=""><b>${c.n}</b><span>${stat(c)}</span><span class="pr">${own?(i==sel?'✔ Dipakai':'Pilih'):'🔒 🪙 '+c.price}</span>`;
 d.onclick=()=>{if(!own){say('cmsg','Beli dulu di Marketplace (🪙 '+c.price+')');return}sel=i;SV.sel=i;paused=false;save();buildChars()};g.appendChild(d)})}
let shopTab='c';
function buy(kind,i){if(kind=='c'){const c=CH[i];if(SV.coins<c.price){say('smsg','Koin belum cukup 🪙');return}SV.coins-=c.price;SV.owned.push(i);say('smsg','Berhasil membeli '+c.n+'!')}
 else{const p=kind=='g'?40:50;if(SV.coins<p){say('smsg','Koin belum cukup 🪙');return}SV.coins-=p;if(kind=='g')SV.g+=3;else SV.s+=2;say('smsg',kind=='g'?'Granat +3!':'Tameng +2!')}
 save();buildShop(true)}
function buildShop(keep){updCoins();$('#tabC').classList.toggle('on',shopTab=='c');$('#tabW').classList.toggle('on',shopTab=='w');const g=$('#shopcards');g.innerHTML='';
 if(shopTab=='c')CH.forEach((c,i)=>{const own=SV.owned.includes(i),d=document.createElement('div');d.className='card'+(own?' sel':'');
  d.innerHTML=`<img class="ch" src="${A[c.id]}" alt=""><b>${c.n}</b><span>${stat(c)}</span>`+(own?'<span class="pr">✔ Dimiliki</span>':`<span class="pr">🪙 ${c.price}</span><img class="bb mb" src="${A.bbeli}" alt="Beli">`);
  if(!own)d.querySelector('.bb').onclick=()=>buy('c',i);g.appendChild(d)});
 else[['g','Granat x3','gren',40,SV.g,'Meledak, melukai musuh di sekitar'],['s','Tameng x2','shield',50,SV.s,'Menahan serangan 5 detik']].forEach(w=>{const d=document.createElement('div');d.className='card';
  d.innerHTML=`<img class="ch" src="${A[w[2]]}" alt=""><b>${w[1]}</b><span>${w[5]}</span><span>Punya: ${w[4]}</span><span class="pr">🪙 ${w[3]}</span><img class="bb mb" src="${A.bbeli}" alt="Beli">`;d.querySelector('.bb').onclick=()=>buy(w[0]);g.appendChild(d)})}
$('#tabC').onclick=()=>{shopTab='c';buildShop()};$('#tabW').onclick=()=>{shopTab='w';buildShop()};"""
t=t[:a]+ui+t[b:]
rep("$('#sAll').textContent='Buka semua level: '+(S.all?'ON':'OFF')}","$('#sAll').textContent='Buka semua level: '+(S.all?'ON':'OFF');$('#sFs').textContent='Layar penuh otomatis: '+(S.fs?'ON':'OFF')}")
rep("['sAll','all']].forEach(","['sAll','all'],['sFs','fs']].forEach(")
rep("if(e.code=='KeyT')S.auto^=1;","if(e.code=='KeyT')S.auto^=1;if(e.code=='KeyH'&&!e.repeat)useShield();if(e.code=='KeyG'&&!e.repeat)throwG();")
rep("hold('bf','KeyJ');","hold('bf','KeyJ');hold('bs','KeyH',useShield);hold('bg','KeyG',throwG);")
rep("score+=ET[e.t].hp*100;snd('a_kill')}","score+=ET[e.t].hp*100;SV.coins+=ET[e.t].hp;snd('a_kill')}")
rep("function die(){st='over';snd('a_die')}","function die(){st='over';snd('a_die');save()}")
rep("function hurt(){if(P.inv>0)return;P.hp--;","function hurt(hz){if(P.inv>0)return;if(P.sh>0&&!hz){if(!P.shc||P.shc<tm){P.shc=tm+.25;beep(900,.08,'square',.05)}return}P.hp--;")
rep("snd('a_shoot')}\n// ---- update ----","""snd('a_shoot')}
function useShield(){if(st!='play'||P.sh>0||SV.s<=0)return;SV.s--;P.sh=5;beep(700,.2,'triangle',.07);save()}
function throwG(){if(st!='play'||SV.g<=0||gb.some(g=>g.t<.3))return;SV.g--;gb.push({x:P.x+P.w/2,y:P.y+30,vx:P.face*330+P.vx*.3,vy:-430,t:0,r:0});save();beep(300,.1,'square',.05)}
function explode(gx,gy){fx.push({k:'g',x:gx,y:gy,t:0});shake=.45;boomSnd();en.forEach(e=>{if(e.dead)return;if(Math.hypot(e.x+e.w/2-gx,e.y+e.h/2-gy)<150){e.hp-=6;e.fl=.2;if(e.hp<=0){e.dead=1;boom(e)}}});eb=eb.filter(o=>Math.hypot(o.x-gx,o.y-gy)>160)}
// ---- update ----""")
rep("P.inv-=dt;P.jb-=dt;","P.inv-=dt;P.sh-=dt;P.jb-=dt;")
rep("{if(hit(hb,{x:s.x+6,y:s.y+8,w:s.w-12,h:s.h-8}))hurt()}","{if(hit(hb,{x:s.x+6,y:s.y+8,w:s.w-12,h:s.h-8}))hurt(1)}")
rep("k.got=1;score+=50;beep(990,.08,'square',.04)}","k.got=1;score+=50;SV.coins++;save();beep(990,.08,'square',.04)}")
rep("}else{P.hp=Math.min(P.mhp,P.hp+1);score+=100;","}else if(it.t=='gren'){SV.g++;score+=50;toast('Granat +1 💣',1.5);beep(700,.15,'triangle',.07);save()}else if(it.t=='shld'){SV.s++;score+=50;toast('Tameng +1 🛡',1.5);beep(700,.15,'triangle',.07);save()}else{P.hp=Math.min(P.mhp,P.hp+1);score+=100;")
rep("unl=Math.max(unl,Math.min(8,lvl+1));saveU();","SV.unl=Math.max(SV.unl,Math.min(8,lvl+1));SV.coins+=25;save();")
rep("fb=fb.filter(f=>f.life>0);","""fb=fb.filter(f=>f.life>0);
 gb.forEach(g=>{g.t+=dt;g.vy+=1200*dt;g.x+=g.vx*dt;g.y+=g.vy*dt;g.r+=dt*10*(g.vx<0?-1:1);let ex=g.t>1.6;
  if(g.vy>0&&solids.concat(crates,plats).some(s=>g.x>s.x&&g.x<s.x+s.w&&g.y>=s.y&&g.y<s.y+Math.max(24,g.vy*dt+4)))ex=true;
  if(en.some(e=>!e.dead&&hit({x:g.x-12,y:g.y-12,w:24,h:24},e)))ex=true;
  if(g.y>H+50)g.dead=1;else if(ex){g.dead=1;explode(g.x,g.y)}});gb=gb.filter(g=>!g.dead);""")
rep("   e.d=ch?Math.sign(dx)||1:e.d;const sp=(ch?T.ch:T.sp)*e.spd*(e.t=='t'&&e.sc?2.7:1);e.x+=e.d*sp*dt;\n   if(!ch&&(e.x<e.xa||e.x>e.xb))e.d*=-1;e.x=Math.max(e.xa-40,Math.min(e.xb+60,e.x))}",
"""   if(e.t=='c'&&dist<540){e.d=dx>0?1:-1;const mv=dist<230?-e.d*55:dist>380?e.d*40:0;e.x+=mv*e.spd*dt;e.x=Math.max(e.xa-40,Math.min(e.xb+60,e.x));e.cd-=dt;
    if(e.cd<=0&&Math.abs((P.y+50)-(e.y+50))<150){e.cd=1.9/e.spd;eb.push({k:'b',x:e.x+e.w/2+e.d*34,y:e.y+54,vx:e.d*400,vy:0,life:2.2});beep(160,.12,'square',.06)}}
   else{e.d=ch?Math.sign(dx)||1:e.d;const sp=(ch?T.ch:T.sp)*e.spd*(e.t=='t'&&e.sc?2.7:1);e.x+=e.d*sp*dt;
   if(!ch&&(e.x<e.xa||e.x>e.xb))e.d*=-1;e.x=Math.max(e.xa-40,Math.min(e.xb+60,e.x))}}""")
rep("fx=fx.filter(f=>f.t<.6);","fx=fx.filter(f=>f.t<.7);")
rep("else x.drawImage(img.sushi,it.x-30,it.y+b-20,60,60)});","else if(it.t=='gren'){const gi=img.gren,gh=42;x.drawImage(gi,it.x-gi.naturalWidth*gh/gi.naturalHeight/2,it.y+b-26,gi.naturalWidth*gh/gi.naturalHeight,gh)}else if(it.t=='shld')x.drawImage(img.shield,it.x-26,it.y+b-28,52,56);else x.drawImage(img.sushi,it.x-30,it.y+b-20,60,60)});")
rep(" eb.forEach(o=>{x.fillStyle='rgba(190,80,255,.4)';x.beginPath();x.arc(o.x,o.y,15,0,7);x.fill();x.fillStyle='#e9b6ff';x.beginPath();x.arc(o.x,o.y,8,0,7);x.fill()});",
""" eb.forEach(o=>{if(o.k=='b'){x.fillStyle='rgba(255,200,60,.35)';x.fillRect(o.x-(o.vx>0?22:-6),o.y-2,28,4);x.fillStyle='#ffd24a';x.beginPath();x.arc(o.x,o.y,5,0,7);x.fill();x.strokeStyle='#7a4a00';x.lineWidth=1.5;x.stroke();return}
  x.fillStyle='rgba(190,80,255,.4)';x.beginPath();x.arc(o.x,o.y,15,0,7);x.fill();x.fillStyle='#e9b6ff';x.beginPath();x.arc(o.x,o.y,8,0,7);x.fill()});""")
rep("const n=Math.floor(P.anim*c.fps)%12,sw=c.ww*.8;x.save();x.translate(fx0,fy-102);if(P.face<0)x.scale(-1,1);x.drawImage(img[c.wk],n*c.ww,0,c.ww,128,-sw/2,0,sw,102);x.restore()}}",
"const n=Math.floor(P.anim*c.fps)%c.wn,sw=c.ww*.8,sh=c.wh*.8;x.save();x.translate(fx0,fy-sh+c.pb*.8);if(P.face<0)x.scale(-1,1);x.drawImage(img[c.wk],n*c.ww,0,c.ww,c.wh,-sw/2,0,sw,sh);x.restore()}}")
rep(" drawPlayer();\n"," drawPlayer();if(P.sh>0&&!(P.sh<1&&Math.floor(tm*10)%2)){const sx=P.x+P.w/2;x.fillStyle='rgba(120,200,255,.22)';x.strokeStyle='rgba(120,200,255,.8)';x.lineWidth=3;x.beginPath();x.arc(sx,P.y+P.h/2,66,0,7);x.fill();x.stroke();x.drawImage(img.shield,sx+P.face*30-26,P.y+12,52,56)}\n gb.forEach(g=>{x.save();x.translate(g.x,g.y);x.rotate(g.r);const gi=img.gren,gh=34,gw=gi.naturalWidth*gh/gi.naturalHeight;x.drawImage(gi,-gw/2,-gh/2,gw,gh);x.restore()})\n")
rep("fx.forEach(f=>{const n=Math.min(A.smokeN-1,Math.floor(f.t/.6*A.smokeN));x.drawImage(img.smoke,n*A.smokeW,0,A.smokeW,A.smokeH,f.x-60,f.y-42,120,84)})}","""fx.forEach(f=>{if(f.k=='g'){const n=Math.min(A.gexpN-1,Math.floor(f.t/.7*A.gexpN));x.drawImage(img.gexp,n*A.gexpW,0,A.gexpW,A.gexpH,f.x-130,f.y-185,260,226);return}const n=Math.min(A.smokeN-1,Math.floor(f.t/.6*A.smokeN));x.drawImage(img.smoke,n*A.smokeW,0,A.smokeW,A.smokeH,f.x-60,f.y-42,120,84)})}""")
rep("x.textAlign='right';x.font='bold 15px system-ui';const a=","""x.font='bold 19px system-ui';x.fillStyle='#fff';x.strokeStyle='#c2185b';const inv='🪙 '+SV.coins+'   💣 '+SV.g+'   🛡 '+SV.s+(P.sh>0?' ('+Math.ceil(P.sh)+'s)':'');x.strokeText(inv,70,98);x.fillText(inv,70,98);
 x.textAlign='right';x.font='bold 15px system-ui';const a=""")
rep("function bg(){const w=W,off=cam*.18,b=Math.floor(off/w);for(let k=b;k<=b+1;k++){","function bg(){const w=960,off=cam*.18,b=Math.floor(off/w);for(let k=b;k<=b+Math.ceil(W/w)+1;k++){")
rep("syncBgm();draw();","syncBgm();updInv();draw();")
rep("function loop(ts){","let _inv='';function updInv(){const s=SV.g+','+SV.s+','+SV.coins;if(s!==_inv){_inv=s;$('#cg').textContent=SV.g;$('#cs').textContent=SV.s;updCoins()}}\nfunction loop(ts){")
open('tpl4.html','w').write(t)
print('patched',len(t))
