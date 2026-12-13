let W=960;const cv=document.getElementById('c'),x=cv.getContext('2d'),H=540,G=460,$=s=>document.querySelector(s);
const img={},names=Object.keys(A).filter(k=>typeof A[k]=='string'&&/^data:image|\.(png|jpg)$/.test(A[k]));let loaded=0;
names.forEach(n=>{const i=new Image();i.onload=()=>loaded++;i.src=A[n];img[n]=i});
document.querySelectorAll('[data-i]').forEach(e=>{e.src=A[e.dataset.i];e.draggable=false});
const touch='ontouchstart' in window||navigator.maxTouchPoints>0;
const S={music:1,sfx:1,auto:0,pad:touch?1:0,all:0,fs:touch?1:0};
let SV={coins:0,owned:[0],sel:0,unl:1,g:3,s:2};
try{const j=JSON.parse(localStorage.getItem('twwa_save')||'null');if(j)SV=Object.assign(SV,j);else{const u=+localStorage.getItem('twwa_unl');if(u)SV.unl=u}}catch(e){}
const save=()=>{try{localStorage.setItem('twwa_save',JSON.stringify(SV))}catch(e){}};
const old=(id,wk,ju,at,ww,fps)=>({id,wk,ju,at,ww,wn:12,wh:128,pb:0,fps});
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
let sel=SV.sel|0;if(!SV.owned.includes(sel))sel=0;
// ---- musuh ----
const ET={g:{fly:1,w:56,h:84,hp:1,im:'ghost',dh:100},m:{w:46,h:100,hp:3,im:'man',dh:104,sp:60,ch:95,rg:350},
s:{w:78,h:56,hp:2,im:'sp',dh:66,sp:90,ch:170,rg:380},u:{w:50,h:96,hp:4,im:'mu',dh:100,sp:45,ch:80,rg:300},
w:{fly:1,w:46,h:80,hp:2,im:'wz',dh:90,by:200},k:{w:52,h:104,hp:5,im:'kn',dh:110,sp:70,ch:210,rg:330},
r:{w:100,h:88,hp:4,im:'rd',dh:96,sp:170,ch:250,rg:450,pr:450},b:{w:100,h:180,hp:16,im:'bs',dh:188,sp:55,ch:95,rg:600,pr:300},
t:{w:50,h:104,hp:3,im:'tc',dh:108,sp:55,ch:55,rg:200},c:{w:50,h:104,hp:4,im:'cb',dh:112,sp:50,ch:60,rg:520}};
const POOL=['gm','gmc','gmsc','mstcu','stucw','tucwk','ucwkr','kcrwtu'];
const FN=['Hutan Bintang','Padang Senja','Lembah Biru','Taman Merah Muda','Hutan Malam','Bukit Api','Lautan Kabut','Istana Bayangan'];
const TINT=['','rgba(255,170,80,.2)','rgba(90,150,255,.18)','rgba(255,90,150,.2)','rgba(40,10,110,.38)','rgba(255,80,40,.26)','rgba(20,40,90,.45)','rgba(110,0,0,.42)'];
// ---- generator level ----
function rng(s){return()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function gen(L,cave){
 const r=rng(L*131+(cave?7:3)),LW=cave?2400+L*140:4800+L*380,ms=cave?650:800,segs=[],pits=[];let px=0;
 for(;;){let len=Math.round(ms+r()*450);if(!segs.length)len=Math.max(len,cave?800:1000);if(LW-(px+len+220)<ms){segs.push([px,LW]);break}segs.push([px,px+len]);pits.push(px+len+110);px+=len+220}
 const occ=[[0,260]],pocc=[],free=(a,w)=>occ.every(o=>a+w<o[0]||a>o[1]),put=(a,w)=>occ.push([a-20,a+w+20]);
 const d={name:cave?'Ruang Bawah Tanah '+L:FN[L-1],L,LW,cave,segs,crates:[],plats:[],movers:[],spikes:[],en:[],items:[],doors:[],cg:[]};
 pits.forEach(p=>{const v=r()<.3;d.movers.push([p,G,v?0:70,v?60:0,1+r()*.5])});
 const rs=()=>segs[Math.floor(r()*segs.length)];
 if(cave){d.doors.push([40,'B']);const kx=LW-330;d.plats.push([kx,335,170]);d.items.push(['key',2,kx+85,287]);pocc.push([kx-40,kx+210]);put(kx,170)}
 else{const ia=Math.max(1,Math.floor(segs.length*.55)),ds=segs[Math.min(ia,segs.length-2)],dx=ds[1]-170;d.doors.push([dx,'A']);put(dx-60,200);
  const ks=segs[Math.max(0,Math.min(ia,segs.length-2)-1)],kx=(ks[0]+ks[1])/2-85;d.plats.push([kx,335,170]);d.items.push(['key',1,kx+85,287]);pocc.push([kx-40,kx+210]);put(kx,170);
  d.doors.push([LW-190,'X']);put(LW-330,330)}
 segs.forEach(s=>{const len=s[1]-s[0];
  for(let i=0;i<Math.floor(len/650);i++){const a=Math.round(s[0]+200+r()*(len-420));if(free(a,50)){d.crates.push(a);put(a,50)}}
  for(let i=0;i<Math.floor(len/(760-L*45));i++){const a=Math.round(s[0]+160+r()*(len-380));if(free(a,48)){d.spikes.push(a);put(a,48)}}
  for(let i=0;i<Math.floor(len/520);i++){const a=Math.round(s[0]+100+r()*(len-330)),w=150+Math.round(r()*50);if(pocc.every(o=>a+w<o[0]||a>o[1])){d.plats.push([a,350-Math.floor(r()*3)*15,w]);pocc.push([a-60,a+w+60])}}
  d.cg.push(Math.round((s[0]+s[1])/2-50))});
 for(let i=0;i<2+Math.floor(L/3);i++){const s=rs(),a=Math.round(s[0]+150+r()*(s[1]-s[0]-300));if(free(a,40)){d.items.push(['sushi',0,a,G-34]);put(a,40)}}
 [['gren',1+(L>4?1:0)],['shld',1]].forEach(q=>{for(let i=0;i<q[1];i++){const s=rs(),a=Math.round(s[0]+150+r()*(s[1]-s[0]-300));if(free(a,40)){d.items.push([q[0],0,a,G-34]);put(a,40)}}});
 const pool=POOL[L-1].replace('t','').replace('c','')||'g',nt=L>=3?2+Math.floor((L-3)/2):0,nc=L>=2?1+Math.floor((L-2)/2):0,N=cave?4+Math.floor(L*.9):7+L;let n=0,tries=0;
 while(n<N&&tries++<200){const s=rs(),a=Math.round(s[0]+150+r()*(s[1]-s[0]-320));if(a<420||d.doors.some(o=>Math.abs(o[0]-a)<170))continue;d.en.push([a,n<nt?'t':n<nt+nc?'c':pool[Math.floor(r()*pool.length)]]);n++}
 if(L==8&&!cave)d.en.push([LW-640,'b']);
 return d}
let V,areas,cur,keys,P,fb,fx,eb=[],gb=[],score,cam,cdF,tm=0,last=0,shake=0,st='menu',paused=false,msg='',msgT=0,fade=0,cool=0,dwell=0,lvl=1;
let solids,crates,plats,movers,spikes,en,coins,items,doors,LW;
function stepM(dt){movers.forEach(m=>{m.t+=dt*m.sp;const nx=m.cx+Math.sin(m.t)*m.ax-m.w/2,ny=m.cy+Math.sin(m.t)*m.ay;m.dx=m.init?nx-m.x:0;m.dy=m.init?ny-m.y:0;m.x=nx;m.y=ny;m.init=1})}
function mk(d){const o={LW:d.LW,name:d.name,cave:d.cave,L:d.L,segs:d.segs};
 o.solids=d.segs.map(s=>({x:s[0],y:G,w:s[1]-s[0],h:200,ow:0}));
 o.crates=d.crates.map(a=>({x:a,y:G-50,w:50,h:50,ow:0}));
 o.plats=d.plats.map(a=>({x:a[0],y:a[1],w:a[2],h:18,ow:1}));
 o.movers=d.movers.map(a=>({cx:a[0],cy:a[1],ax:a[2],ay:a[3],sp:a[4],x:0,y:0,w:90,h:18,ow:1,dx:0,dy:0,t:Math.random()*6}));
 o.spikes=d.spikes.map(a=>({x:a,y:G-34,w:48,h:34}));
 o.coins=[];o.plats.forEach(p=>{for(let i=0;i<3;i++)o.coins.push({x:p.x+25+i*(p.w-50)/2,y:p.y-34,got:0})});d.cg.forEach(a=>{for(let i=0;i<3;i++)o.coins.push({x:a+i*34,y:G-120,got:0})});
 o.items=d.items.map(a=>({t:a[0],id:a[1],x:a[2],y:a[3],got:0}));o.doors=d.doors.map(a=>({x:a[0],k:a[1],w:64,open:0}));
 o.en=d.en.map(a=>{const T=ET[a[1]],sg=d.segs.find(s=>a[0]>=s[0]&&a[0]<s[1])||d.segs[0],rg=T.pr||200;
  return{t:a[1],x:a[0],y:T.fly?G-170:G-T.h,by:T.fly?G-(T.by||170)-Math.random()*40:0,w:T.w,h:T.h,hp:T.hp,d:-1,xa:Math.max(sg[0]+20,a[0]-rg),xb:Math.min(sg[1]-90,a[0]+rg),ph:Math.random()*6,fl:0,cd:2,sc:0,spd:1+.05*(d.L-1)}});
 return o}
function setArea(n,sx){cur=n;V=areas[n];({solids,crates,plats,movers,spikes,en,coins,items,doors,LW}=V);stepM(0);P.x=sx;P.y=G-P.h;P.vx=P.vy=0;P.sx=sx;P.sy=P.y;fb=[];fx=[];eb=[];gb=[];fade=1;cool=1;toast('Level '+lvl+' · '+V.name,2)}
function toast(t,s){msg=t;msgT=s||2.5}
function reset(){const c=CH[sel];areas=[mk(gen(lvl,0)),mk(gen(lvl,1))];keys={1:0,2:0};P={x:80,y:G-98,w:34,h:98,vx:0,vy:0,face:1,on:null,gr:0,hp:c.hp,mhp:c.hp,inv:0,atk:0,anim:0,sx:80,sy:0,jb:0,sh:0};score=0;cam=0;cdF=0;setArea(0,80)}
// ---- audio ----
let ac;function beep(f,d,ty,v){if(!S.sfx)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();const o=ac.createOscillator(),g=ac.createGain();o.type=ty||'square';o.frequency.value=f;g.gain.value=v||.05;g.gain.exponentialRampToValueAtTime(.0001,ac.currentTime+d);o.connect(g);g.connect(ac.destination);o.start();o.stop(ac.currentTime+d)}catch(e){}}
function boomSnd(){if(!S.sfx)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();const n=ac.sampleRate*.5,b=ac.createBuffer(1,n,ac.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,2.5);const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;g.gain.value=.5;s.connect(g);g.connect(ac.destination);s.start()}catch(e){}}
const au={};['a_shoot','a_die','a_kill','a_bgm'].forEach(k=>{au[k]=new Audio(A[k]);au[k].preload='auto'});au.a_bgm.loop=true;au.a_bgm.volume=.35;
function snd(k){if(!S.sfx)return;const a=au[k];try{if(k=='a_kill'){const c=a.cloneNode();c.play().catch(()=>{})}else{if(k=='a_shoot'&&!a.paused&&a.currentTime<.45)return;a.currentTime=0;a.play().catch(()=>{})}}catch(e){}}
let bgmOn=false;function syncBgm(){const w=st=='play'&&!!S.music;if(w!==bgmOn){bgmOn=w;try{w?au.a_bgm.play().catch(()=>{}):au.a_bgm.pause()}catch(e){}}}
// ---- UI ----
const scr=['menu','levels','chars','shop','info','set'];
function show(id){scr.forEach(s=>$('#'+s).classList.toggle('hide',s!=id));$('#ui').style.display=id?'flex':'none';$('#pause').style.display=id?'none':'block';$('#pad').classList.toggle('on',!id&&!!S.pad);if(id=='levels')buildLevels();if(id=='chars')buildChars();if(id=='shop')buildShop()}
function startGame(){if(!paused)reset();paused=false;st='play';show(null);if(S.fs)enterFs();try{au.a_bgm.play().then(()=>{bgmOn=true;if(!S.music){au.a_bgm.pause();bgmOn=false}}).catch(()=>{})}catch(e){}beep(520,.1)}
function toMenu(){st='menu';paused=false;show('menu')}
function buildLevels(){const g=$('#lgrid');g.innerHTML='';for(let n=1;n<=8;n++){const i=document.createElement('img');i.src=A['n'+n];i.draggable=false;const lk=!S.all&&n>SV.unl;i.className='mb'+(lk?' lock':'');i.style.width='calc(var(--u)*15)';i.onclick=()=>{if(lk)return;lvl=n;paused=false;startGame()};g.appendChild(i)}}
function endTap(){if(st=='win'){if(lvl<8){lvl++;paused=false;startGame()}else toMenu()}else if(st=='over'){paused=false;startGame()}}
document.querySelectorAll('[data-go]').forEach(e=>e.addEventListener('click',()=>{const g=e.dataset.go;if(g=='start')startGame();else show(g)}));
const wrap=$('#wrap');
function fit(){const vw=innerWidth,vh=innerHeight,a=vw/vh;let cw,ch;if(a>=640/540){W=Math.min(1500,Math.round(540*a));ch=vh;cw=Math.min(vw,Math.round(vh*W/540))}else{W=640;cw=vw;ch=Math.round(vw*540/640)}
 if(cv.width!==W)cv.width=W;wrap.style.width=cw+'px';wrap.style.height=ch+'px';wrap.style.setProperty('--u',Math.min(cw,ch*16/9)/100+'px');$('#rot').style.display=a<1?'block':'none'}
addEventListener('resize',fit);addEventListener('orientationchange',fit);fit();
const inFs=()=>document.fullscreenElement||document.webkitFullscreenElement;
function enterFs(){const e=document.documentElement;try{if(!inFs()){(e.requestFullscreen||e.webkitRequestFullscreen||function(){}).call(e);if(screen.orientation&&screen.orientation.lock)screen.orientation.lock('landscape').catch(()=>{})}}catch(_){}}
$('#fs').onclick=()=>{try{if(inFs())(document.exitFullscreen||document.webkitExitFullscreen).call(document);else enterFs()}catch(_){}};
function updCoins(){document.querySelectorAll('.coinsN').forEach(e=>e.textContent=SV.coins)}
function say(id,t){const m=$('#'+id);m.textContent=t;clearTimeout(m._t);m._t=setTimeout(()=>m.textContent='',2200)}
const stat=c=>'❤ '+c.hp+' · '+(c.sp>315?'⚡ cepat':c.sp<260?'⚡ santai':'⚡ normal')+(c.dm>1?' · 💥 kuat':'');
function pickChar(i){sel=i;SV.sel=i;if(paused&&P){const c=CH[i],r=P.hp/P.mhp;P.mhp=c.hp;P.hp=Math.max(1,Math.round(r*c.hp));P.atk=0}save();buildChars()}
function buildChars(){updCoins();const g=$('#cards');g.innerHTML='';CH.forEach((c,i)=>{const own=SV.owned.includes(i),d=document.createElement('div');d.className='card'+(own&&i==sel?' sel':'')+(own?'':' lk');
 d.innerHTML=`<img class="ch" src="${A[c.id]}" alt=""><b>${c.n}</b><span>${stat(c)}</span><span class="pr">${own?(i==sel?'✔ Dipakai':'Pilih'):'🔒 🪙 '+c.price}</span>`;
 d.onclick=()=>{if(!own){say('cmsg','Beli dulu di Marketplace (🪙 '+c.price+')');return}pickChar(i)};g.appendChild(d)})}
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
$('#tabC').onclick=()=>{shopTab='c';buildShop()};$('#tabW').onclick=()=>{shopTab='w';buildShop()};
function lbl(){$('#sMusic').textContent='Musik: '+(S.music?'ON':'OFF');$('#sSfx').textContent='Suara: '+(S.sfx?'ON':'OFF');$('#sAuto').textContent='Auto-tembak: '+(S.auto?'ON':'OFF');$('#sPad').textContent='Tombol layar: '+(S.pad?'ON':'OFF');$('#sAll').textContent='Buka semua level: '+(S.all?'ON':'OFF');$('#sFs').textContent='Layar penuh otomatis: '+(S.fs?'ON':'OFF')}
[['sMusic','music'],['sSfx','sfx'],['sAuto','auto'],['sPad','pad'],['sAll','all'],['sFs','fs']].forEach(a=>$('#'+a[0]).onclick=()=>{S[a[1]]^=1;lbl()});lbl();
$('#pause').onclick=()=>{if(st=='play'){st='menu';paused=true;show('menu')}else if(st=='over'||st=='win')toMenu()};
// ---- input ----
const key={};
addEventListener('keydown',e=>{key[e.code]=1;if(['Space','ArrowUp','ArrowDown','ArrowLeft','ArrowRight'].includes(e.code))e.preventDefault();if(st!='play'){if(e.code=='Enter'){if(st=='over'||st=='win')endTap();else if($('#menu').offsetParent)startGame()}return}
 if(e.code=='KeyT')S.auto^=1;if(e.code=='KeyH'&&!e.repeat)useShield();if(e.code=='KeyG'&&!e.repeat)throwG();if(e.code=='Escape')$('#pause').click();if(e.code=='Space'||e.code=='ArrowUp'||e.code=='KeyW')P.jb=.12});
addEventListener('keyup',e=>key[e.code]=0);
function hold(id,code,fn){const b=$('#'+id);b.addEventListener('pointerdown',e=>{e.preventDefault();key[code]=1;b.classList.add('dn');if(fn)fn()});['pointerup','pointerleave','pointercancel'].forEach(t=>b.addEventListener(t,()=>{key[code]=0;b.classList.remove('dn')}))}
hold('bl','ArrowLeft');hold('br','ArrowRight');hold('bj','Space',()=>P.jb=.12);hold('bf','KeyJ');hold('bs','KeyH',useShield);hold('bg','KeyG',throwG);
addEventListener('contextmenu',e=>e.preventDefault());
cv.addEventListener('pointerdown',()=>{if(st=='over'||st=='win')endTap()});
// ---- helpers ----
const hit=(a,b)=>a.x<b.x+b.w&&a.x+a.w>b.x&&a.y<b.y+b.h&&a.y+a.h>b.y;
function boom(e){fx.push({x:e.x+e.w/2,y:e.y+e.h/2,t:0});score+=ET[e.t].hp*100;SV.coins+=ET[e.t].hp;snd('a_kill')}
function die(){st='over';snd('a_die');save()}
function hurt(hz){if(P.inv>0)return;if(P.sh>0&&!hz){if(!P.shc||P.shc<tm){P.shc=tm+.25;beep(900,.08,'square',.05)}return}P.hp--;P.inv=1.3;P.vy=-420;P.vx=-P.face*220;shake=.2;beep(110,.3,'sawtooth',.08);if(P.hp<=0)die()}
function shoot(){if(cdF>0)return;const c=CH[sel];cdF=c.cd;P.atk=.25;fb.push({x:P.x+P.w/2+P.face*24,y:P.y+30,vx:P.face*580,life:1.3,f:P.face,w:56,h:28,dm:c.dm});snd('a_shoot')}
function useShield(){if(st!='play'||P.sh>0||SV.s<=0)return;SV.s--;P.sh=5;beep(700,.2,'triangle',.07);save()}
function throwG(){if(st!='play'||SV.g<=0||gb.some(g=>g.t<.3))return;SV.g--;gb.push({x:P.x+P.w/2,y:P.y+30,vx:P.face*330+P.vx*.3,vy:-430,t:0,r:0});save();beep(300,.1,'square',.05)}
function explode(gx,gy){fx.push({k:'g',x:gx,y:gy,t:0});shake=.45;boomSnd();en.forEach(e=>{if(e.dead)return;if(Math.hypot(e.x+e.w/2-gx,e.y+e.h/2-gy)<150){e.hp-=6;e.fl=.2;if(e.hp<=0){e.dead=1;boom(e)}}});eb=eb.filter(o=>Math.hypot(o.x-gx,o.y-gy)>160)}
// ---- update ----
function update(dt){
 const c=CH[sel];tm+=dt;cdF-=dt;P.atk-=dt;P.inv-=dt;P.sh-=dt;P.jb-=dt;shake-=dt;msgT-=dt;fade=Math.max(0,fade-dt*2.2);cool-=dt;stepM(dt);
 const L=key.ArrowLeft||key.KeyA,R=key.ArrowRight||key.KeyD;
 const tv=(R?1:0)-(L?1:0);P.vx+=(tv*c.sp-P.vx)*Math.min(1,dt*(P.gr>0?14:7));if(tv)P.face=tv;
 if(P.on){P.x+=P.on.dx;P.y+=P.on.dy}
 if(P.on)P.gr=.1;else P.gr-=dt;
 if(P.jb>0&&P.gr>0){P.vy=-c.jv;P.gr=0;P.jb=0;P.on=null;beep(380,.15,'square',.04)}
 if(!(key.Space||key.ArrowUp||key.KeyW)&&P.vy<-250)P.vy=-250;
 P.vy=Math.min(P.vy+2000*dt,1100);
 P.x+=P.vx*dt;if(P.x<0)P.x=0;if(P.x>LW-P.w)P.x=LW-P.w;
 solids.concat(crates).forEach(s=>{if(hit(P,s)){if(P.vx>0)P.x=s.x-P.w;else if(P.vx<0)P.x=s.x+s.w;else P.x-=2;P.vx=0}});
 const pb=P.y+P.h;P.y+=P.vy*dt;P.on=null;
 solids.concat(crates,plats,movers).forEach(s=>{if(!hit(P,s))return;if(s.ow){if(P.vy>=0&&pb<=s.y+10+(s.dy>0?s.dy:0)){P.y=s.y-P.h;P.vy=0;P.on=s.dx!==undefined?s:{dx:0,dy:0}}}else if(P.vy>=0&&pb<=s.y+14){P.y=s.y-P.h;P.vy=0;P.on={dx:0,dy:0}}else if(P.vy<0){P.y=s.y+s.h;P.vy=0}});
 if(P.on&&P.on.dx===0&&P.x>40){P.sx=P.x-30;P.sy=P.y}
 if(P.y>H+80){P.hp--;snd('a_die');if(P.hp<=0)st='over';else{P.x=P.sx;P.y=P.sy-40;P.vx=P.vy=0;P.inv=1.5}}
 const hb={x:P.x+4,y:P.y+8,w:P.w-8,h:P.h-8};
 spikes.forEach(s=>{if(hit(hb,{x:s.x+6,y:s.y+8,w:s.w-12,h:s.h-8}))hurt(1)});
 coins.forEach(k=>{if(!k.got&&hit(hb,{x:k.x-10,y:k.y-10,w:20,h:20})){k.got=1;score+=50;SV.coins++;save();beep(990,.08,'square',.04)}});
 items.forEach(it=>{if(!it.got&&hit(hb,{x:it.x-22,y:it.y-24,w:44,h:48})){it.got=1;if(it.t=='key'){keys[it.id]=1;toast(it.id==1?'Kunci didapat! Cari pintu kayu.':'Kunci kedua didapat! Kembali ke pintu.',3);beep(1200,.3,'triangle',.07);score+=200}else if(it.t=='gren'){SV.g++;score+=50;toast('Granat +1 💣',1.5);beep(700,.15,'triangle',.07);save()}else if(it.t=='shld'){SV.s++;score+=50;toast('Tameng +1 🛡',1.5);beep(700,.15,'triangle',.07);save()}else{P.hp=Math.min(P.mhp,P.hp+1);score+=100;toast('Sushi enak! Nyawa +1',1.5);beep(660,.2,'triangle',.07)}}});
 let near1=0;
 doors.forEach(d=>{d.prog=0;if(!hit(hb,{x:d.x-24,y:G-150,w:d.w+48,h:150}))return;near1=1;
  const can=d.k=='B'||(d.k=='A'&&keys[1])||(d.k=='X'&&keys[2]);
  if(!can){if(msgT<=0)toast(d.k=='A'?'Pintu terkunci! Cari kunci emas dulu.':keys[1]?'Pintu keluar terkunci! Ambil kunci kedua di bawah tanah.':'Pintu keluar terkunci! Cari kuncinya dulu.',2.2);return}
  const still=P.on&&Math.abs(P.vx)<40;dwell=still?dwell+dt:0;d.prog=Math.min(1,dwell/.5);
  if(msgT<=0&&dwell<.05)toast('Diam sebentar di depan pintu untuk masuk',1.2);
  if((dwell>.5||key.KeyE||key.ArrowDown)&&cool<=0){dwell=0;
   if(d.k=='A'){d.open=1;setArea(1,150);beep(500,.3,'triangle',.07)}
   else if(d.k=='B'){setArea(0,areas[0].doors[0].x-90);beep(450,.3,'triangle',.07);if(!keys[2])toast('Kembali ke hutan. Kunci kedua masih di bawah tanah.',3)}
   else{d.open=1;st='win';SV.unl=Math.max(SV.unl,Math.min(8,lvl+1));SV.coins+=25;save();beep(880,.4)}}});
 if(!near1)dwell=0;
 const near=en.some(e=>!e.dead&&Math.abs(e.x-P.x)<430&&Math.abs((e.y+e.h/2)-(P.y+40))<110&&((e.x-P.x)*P.face>0));
 if(key.KeyJ||key.KeyK||(S.auto&&near))shoot();
 fb.forEach(f=>{f.x+=f.vx*dt;f.life-=dt;en.forEach(e=>{if(!e.dead&&f.life>0&&hit({x:f.x-f.w/2,y:f.y-f.h/2,w:f.w,h:f.h},e)){f.life=0;e.hp-=f.dm;e.fl=.15;if(e.hp<=0){e.dead=1;boom(e)}else beep(220,.08,'square',.05)}})});
 fb=fb.filter(f=>f.life>0);
 gb.forEach(g=>{g.t+=dt;g.vy+=1200*dt;g.x+=g.vx*dt;g.y+=g.vy*dt;g.r+=dt*10*(g.vx<0?-1:1);let ex=g.t>1.6;
  if(g.vy>0&&solids.concat(crates,plats).some(s=>g.x>s.x&&g.x<s.x+s.w&&g.y>=s.y&&g.y<s.y+Math.max(24,g.vy*dt+4)))ex=true;
  if(en.some(e=>!e.dead&&hit({x:g.x-12,y:g.y-12,w:24,h:24},e)))ex=true;
  if(g.y>H+50)g.dead=1;else if(ex){g.dead=1;explode(g.x,g.y)}});gb=gb.filter(g=>!g.dead);
 en.forEach(e=>{if(e.dead)return;const T=ET[e.t],dx=P.x-e.x,dist=Math.abs(dx);e.fl-=dt;
  if(T.fly){e.ph+=dt*2.2;
   if(e.t=='g'&&dist<420){e.x+=Math.sign(dx)*70*e.spd*dt;e.by+=Math.sign(P.y-20-e.by)*40*dt}
   if(e.t=='w'&&dist<520){e.x+=(dist>230?Math.sign(dx):-Math.sign(dx)*.5)*60*dt;e.cd-=dt;if(e.cd<=0){e.cd=2.4;const a=Math.atan2(P.y+40-e.y-30,P.x-e.x);eb.push({x:e.x+23,y:e.y+30,vx:Math.cos(a)*230,vy:Math.sin(a)*230,life:3})}}
   e.y=e.by+Math.sin(e.ph)*18;e.d=Math.sign(dx)||1}
  else{let ch=dist<(T.rg||300)&&P.x>e.xa-40&&P.x<e.xb+60;
   if(e.t=='t'){if(!e.sc&&dist<270){e.sc=1;e.w=62;e.h=140;e.y=G-140;shake=.25;beep(90,.4,'sawtooth',.08)}else if(e.sc&&dist>460){e.sc=0;e.w=50;e.h=104;e.y=G-104}ch=!!e.sc}
   if(e.t=='c'&&dist<540){e.d=dx>0?1:-1;const mv=dist<230?-e.d*55:dist>380?e.d*40:0;e.x+=mv*e.spd*dt;e.x=Math.max(e.xa-40,Math.min(e.xb+60,e.x));e.cd-=dt;
    if(e.cd<=0&&Math.abs((P.y+50)-(e.y+50))<150){e.cd=1.9/e.spd;eb.push({k:'b',x:e.x+e.w/2+e.d*34,y:e.y+54,vx:e.d*400,vy:0,life:2.2});beep(160,.12,'square',.06)}}
   else{e.d=ch?Math.sign(dx)||1:e.d;const sp=(ch?T.ch:T.sp)*e.spd*(e.t=='t'&&e.sc?2.7:1);e.x+=e.d*sp*dt;
   if(!ch&&(e.x<e.xa||e.x>e.xb))e.d*=-1;e.x=Math.max(e.xa-40,Math.min(e.xb+60,e.x))}}
  if(hit(hb,{x:e.x+6,y:e.y+6,w:e.w-12,h:e.h-8})){if(P.vy>200&&pb<=e.y+e.h*.45){e.hp--;e.fl=.15;P.vy=-520;if(e.hp<=0){e.dead=1;boom(e)}else beep(200,.1,'square',.05)}else hurt()}});
 eb.forEach(o=>{o.x+=o.vx*dt;o.y+=o.vy*dt;o.life-=dt;if(hit(hb,{x:o.x-9,y:o.y-9,w:18,h:18})){o.life=0;hurt()}});eb=eb.filter(o=>o.life>0);
 fx.forEach(f=>f.t+=dt);fx=fx.filter(f=>f.t<.7);
 cam=Math.max(0,Math.min(LW-W,P.x-W*.4));P.anim+=dt*(Math.abs(P.vx)>20?1:0)}
// ---- draw ----
function bg(){const w=960,off=cam*.18,b=Math.floor(off/w);for(let k=b;k<=b+Math.ceil(W/w)+1;k++){const px=k*w-off;if(((k%2)+2)%2){x.save();x.translate(px+w,0);x.scale(-1,1);x.drawImage(img.bg,0,0,w,H);x.restore()}else x.drawImage(img.bg,px,0,w,H)}
 if(V){const t=TINT[(V.L||1)-1];if(t){x.fillStyle=t;x.fillRect(0,0,W,H)}if(V.cave){x.fillStyle='rgba(28,12,66,.62)';x.fillRect(0,0,W,H)}}}
function spr(i,dx,dy,w,h,fl){x.save();if(fl){x.translate(dx+w,dy);x.scale(-1,1);x.drawImage(i,0,0,w,h)}else x.drawImage(i,dx,dy,w,h);x.restore()}
function drawPlayer(){if(P.inv>0&&Math.floor(tm*20)%2)return;const c=CH[sel],fx0=P.x+P.w/2,fy=P.y+P.h+3;let i;
 if(P.atk>0)i=img[c.at];else if(!P.on)i=img[c.ju];else if(Math.abs(P.vx)>25)i=null;else i=img[c.id];
 if(i){const sw=i.naturalWidth*.8,sh=i.naturalHeight*.8;spr(i,fx0-sw/2,fy-sh,sw,sh,0)}
 else{const n=Math.floor(P.anim*c.fps)%c.wn,sw=c.ww*.8,sh=c.wh*.8;x.save();x.translate(fx0,fy-sh+c.pb*.8);if(P.face<0)x.scale(-1,1);x.drawImage(img[c.wk],n*c.ww,0,c.ww,c.wh,-sw/2,0,sw,sh);x.restore()}}
function world(){
 const cv_=V.cave,gc=cv_?'#6b5a93':'#b9814e',gt=cv_?'#9a86cc':'#79c83d';
 for(let i=0;i<V.segs.length-1;i++){const a=V.segs[i][1],b=V.segs[i+1][0];if(b<cam||a>cam+W)continue;const g=x.createLinearGradient(0,G-6,0,H);g.addColorStop(0,'#3a2a5a');g.addColorStop(1,'#120a22');x.fillStyle=g;x.fillRect(a,G-16,b-a,H)}
 solids.forEach(s=>{if(s.x+s.w<cam||s.x>cam+W)return;x.fillStyle=gc;x.fillRect(s.x,s.y,s.w,H-s.y);x.fillStyle=gt;x.fillRect(s.x,s.y,s.w,14);x.fillStyle='rgba(0,0,0,.12)';for(let by=s.y+44;by<H;by+=40)x.fillRect(s.x,by,s.w,2);x.fillStyle='rgba(255,255,255,.2)';x.fillRect(s.x,s.y+14,s.w,3)});
 crates.forEach(c=>{x.fillStyle='#d9a05a';x.fillRect(c.x,c.y,c.w,c.h);x.strokeStyle='#7a4a1a';x.lineWidth=4;x.strokeRect(c.x+2,c.y+2,c.w-4,c.h-4);x.beginPath();x.moveTo(c.x+4,c.y+4);x.lineTo(c.x+c.w-4,c.y+c.h-4);x.moveTo(c.x+c.w-4,c.y+4);x.lineTo(c.x+4,c.y+c.h-4);x.stroke()});
 plats.concat(movers).forEach(p=>{x.fillStyle=p.dx!==undefined?'#ff8fc0':'#c98a4a';x.fillRect(p.x,p.y,p.w,p.h);x.fillStyle='rgba(255,255,255,.4)';x.fillRect(p.x,p.y,p.w,5);x.strokeStyle='#0003';x.lineWidth=2;x.strokeRect(p.x,p.y,p.w,p.h)});
 spikes.forEach(s=>{x.fillStyle='#eef1f5';x.strokeStyle='#666';x.lineWidth=2;for(let i=0;i<3;i++){x.beginPath();x.moveTo(s.x+i*16,s.y+s.h);x.lineTo(s.x+i*16+8,s.y);x.lineTo(s.x+i*16+16,s.y+s.h);x.closePath();x.fill();x.stroke()}});
 doors.forEach(d=>{const ex=d.k=='X';let i=ex?img.dexit:(d.open||(d.k=='A'&&keys[1])||d.k=='B')?img.dopen:img.dclosed;const h=ex?170:130,w=i.naturalWidth*h/i.naturalHeight;
  if(ex&&keys[2]){x.fillStyle='rgba(255,230,120,'+(.25+.15*Math.sin(tm*5))+')';x.beginPath();x.arc(d.x+d.w/2,G-80,95,0,7);x.fill()}
  x.drawImage(i,d.x+d.w/2-w/2,G-h+4,w,h);if(d.prog>0){x.strokeStyle='#ff3b7a';x.lineWidth=6;x.beginPath();x.arc(d.x+d.w/2,G-h-18,14,-1.57,-1.57+6.28*d.prog);x.stroke()}
  if(!ex&&d.k=='A'&&!keys[1]){x.font='bold 20px system-ui';x.fillStyle='#fff';x.textAlign='center';x.fillText('🔒',d.x+d.w/2,G-140)}x.textAlign='left'});
 coins.forEach(k=>{if(k.got)return;const w=Math.abs(Math.cos(tm*4+k.x))*9+2;x.fillStyle='#ffd23a';x.strokeStyle='#b8860b';x.lineWidth=2;x.beginPath();x.ellipse(k.x,k.y,w,10,0,0,7);x.fill();x.stroke()});
 items.forEach(it=>{if(it.got)return;const b=Math.sin(tm*4+it.x)*5;if(it.t=='key'){x.fillStyle='rgba(255,230,120,.35)';x.beginPath();x.arc(it.x,it.y+b,34,0,7);x.fill();x.drawImage(img.key,it.x-14,it.y+b-30,28,60)}else if(it.t=='gren'){const gi=img.gren,gh=42;x.drawImage(gi,it.x-gi.naturalWidth*gh/gi.naturalHeight/2,it.y+b-26,gi.naturalWidth*gh/gi.naturalHeight,gh)}else if(it.t=='shld')x.drawImage(img.shield,it.x-26,it.y+b-28,52,56);else x.drawImage(img.sushi,it.x-30,it.y+b-20,60,60)});
 en.forEach(e=>{if(e.dead)return;const T=ET[e.t],sc=e.t=='t'&&e.sc,i=img[sc?'ts':T.im],dh=sc?150:T.dh,dw=i.naturalWidth*dh/i.naturalHeight;
  if(sc){x.fillStyle='rgba(255,0,0,'+(.16+.08*Math.sin(tm*14))+')';x.beginPath();x.arc(e.x+e.w/2,e.y+e.h/2,85,0,7);x.fill()}
  x.save();if(e.fl>0)x.globalAlpha=.5;spr(i,e.x+e.w/2-dw/2,e.y+e.h-dh+(T.fly?8:0),dw,dh,e.t=='r'?e.d<0:false);x.restore();
  if(T.hp>2&&e.hp<T.hp){x.fillStyle='#000';x.fillRect(e.x,e.y-10,e.w,5);x.fillStyle='#e33';x.fillRect(e.x,e.y-10,e.w*e.hp/T.hp,5)}});
 eb.forEach(o=>{if(o.k=='b'){x.fillStyle='rgba(255,200,60,.35)';x.fillRect(o.x-(o.vx>0?22:-6),o.y-2,28,4);x.fillStyle='#ffd24a';x.beginPath();x.arc(o.x,o.y,5,0,7);x.fill();x.strokeStyle='#7a4a00';x.lineWidth=1.5;x.stroke();return}
  x.fillStyle='rgba(190,80,255,.4)';x.beginPath();x.arc(o.x,o.y,15,0,7);x.fill();x.fillStyle='#e9b6ff';x.beginPath();x.arc(o.x,o.y,8,0,7);x.fill()});
 fb.forEach(f=>{const n=Math.floor(tm*20)%A.fireN;x.save();x.translate(f.x,f.y);if(f.f<0)x.scale(-1,1);x.drawImage(img[CH[sel].f],n*A.fireW,0,A.fireW,A.fireH,-34,-20,68,43);x.restore()});
 drawPlayer();if(P.sh>0&&!(P.sh<1&&Math.floor(tm*10)%2)){const sx=P.x+P.w/2;x.fillStyle='rgba(120,200,255,.22)';x.strokeStyle='rgba(120,200,255,.8)';x.lineWidth=3;x.beginPath();x.arc(sx,P.y+P.h/2,66,0,7);x.fill();x.stroke();x.drawImage(img.shield,sx+P.face*30-26,P.y+12,52,56)}
 gb.forEach(g=>{x.save();x.translate(g.x,g.y);x.rotate(g.r);const gi=img.gren,gh=34,gw=gi.naturalWidth*gh/gi.naturalHeight;x.drawImage(gi,-gw/2,-gh/2,gw,gh);x.restore()})
 fx.forEach(f=>{if(f.k=='g'){const n=Math.min(A.gexpN-1,Math.floor(f.t/.7*A.gexpN));x.drawImage(img.gexp,n*A.gexpW,0,A.gexpW,A.gexpH,f.x-130,f.y-185,260,226);return}const n=Math.min(A.smokeN-1,Math.floor(f.t/.6*A.smokeN));x.drawImage(img.smoke,n*A.smokeW,0,A.smokeW,A.smokeH,f.x-60,f.y-42,120,84)})}
function hud(){x.font='bold 24px system-ui';x.textAlign='left';x.lineWidth=4;x.strokeStyle='#fff9';
 for(let i=0;i<P.mhp;i++){x.fillStyle=i<P.hp?'#ff3b7a':'#0004';x.strokeText('♥',14+i*27,36);x.fillText('♥',14+i*27,36)}
 x.fillStyle='#fff';x.strokeStyle='#c2185b';x.font='bold 21px system-ui';const t='Skor '+score;x.strokeText(t,14,66);x.fillText(t,14,66);
 [1,2].forEach((k,i)=>{x.globalAlpha=keys[k]?1:.35;x.drawImage(img.key,16+i*26,76,16,34);x.globalAlpha=1});
 x.font='bold 19px system-ui';x.fillStyle='#fff';x.strokeStyle='#c2185b';const inv='🪙 '+SV.coins+'   💣 '+SV.g+'   🛡 '+SV.s+(P.sh>0?' ('+Math.ceil(P.sh)+'s)':'');x.strokeText(inv,70,98);x.fillText(inv,70,98);
 x.textAlign='right';x.font='bold 15px system-ui';const a='Level '+lvl+' · '+V.name;x.strokeText(a,W-70,28);x.fillText(a,W-70,28);x.textAlign='left';
 if(msgT>0){x.font='bold 22px system-ui';x.textAlign='center';x.globalAlpha=Math.min(1,msgT*2);const w=x.measureText(msg).width+40;x.fillStyle='rgba(194,24,91,.9)';x.beginPath();x.roundRect(W/2-w/2,84,w,40,20);x.fill();x.fillStyle='#fff';x.fillText(msg,W/2,112);x.globalAlpha=1;x.textAlign='left'}}
function draw(){
 x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,W,H);
 if(st=='menu'&&!paused){cam=tm*40;V=null;bg()}
 else{bg();const sh=shake>0?(Math.random()-.5)*8:0;x.translate(-cam+sh,0);world();x.setTransform(1,0,0,1,0,0);hud()}
 if(fade>0){x.fillStyle='rgba(0,0,0,'+fade+')';x.fillRect(0,0,W,H)}
 if(st=='over'||st=='win'){x.fillStyle='rgba(120,10,60,.6)';x.fillRect(0,0,W,H);x.textAlign='center';x.fillStyle='#fff';x.font='bold 48px system-ui';
  const all=st=='win'&&lvl>=8;x.fillText(st=='win'?(all?'Semua Level Tamat! 🎉':'Level '+lvl+' Selesai! 🎉'):'Game Over',W/2,220);x.font='24px system-ui';x.fillText('Skor: '+score,W/2,270);x.fillStyle='#ffd6e8';
  x.fillText(st=='win'?(all?'Ketuk layar untuk kembali ke menu':'Ketuk layar / Enter untuk lanjut ke Level '+(lvl+1)):'Ketuk layar / Enter untuk coba lagi',W/2,330);x.textAlign='left'}
 else if(loaded<names.length){x.fillStyle='#fff';x.font='bold 24px system-ui';x.fillText('Memuat…',20,H-20)}}
let _inv='';function updInv(){const s=SV.g+','+SV.s+','+SV.coins;if(s!==_inv){_inv=s;$('#cg').textContent=SV.g;$('#cs').textContent=SV.s;updCoins()}}
function loop(ts){const dt=Math.min(.033,(ts-last)/1000||0);last=ts;if(st=='play')update(dt);else tm+=dt;syncBgm();updInv();draw();requestAnimationFrame(loop)}
show('menu');requestAnimationFrame(loop);
