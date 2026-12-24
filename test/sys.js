(async()=>{const T=await require('./h.js')({vp:{width:1280,height:720}});const{ev,b,p,shot}=T;await p.evaluate('('+require('./bot.js').toString().replace('module.exports=','')+')()');const ok=(n,v)=>console.log(v?'ok  ':'RATE',n,v===true?'':JSON.stringify(v));const S=(s)=>ev(s=>sim(s),s);
await ev(async()=>{localStorage.clear();G.opt.auto=true;document.querySelector('#bn').click();await sim(3.6);Object.assign(G.f,{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1});G.L.ch=1;G.L.rp=700;G.team=[mkC('p5',20)];G.L.st={marais:7};G.grelots=20;G.baies=9;hud();await goRegion('marais')});
// lancer avec F
let r=await ev(async()=>{const t=WORLD.TALL[0];poser(t[0],t[1]+t[2]+2);G.wild.length=0;G.grace=99;const w={sp:'p194',lv:12,x:G.p.x,z:G.p.z-5,z0:t,dir:Math.PI,an:0,st:'erre',tm:9,tx:0,tz:0,T:'curieux',sc:1};w.tx=w.x;w.tz=w.z;G.wild.push(w);G.p.dir=Math.PI;await sim(.2);return{tg:!!G.tg,box:G.team.length}});ok('cible',r.tg);
let g0=await ev(()=>G.grelots);await p.keyboard.press('KeyF');await S(.1);ok('F lance',await ev(g=>G.balls.length===1&&G.grelots===g-1,g0));
r=await ev(async()=>{let n=0;while(G.team.length<2&&n++<25){await sim(3);if(G.team.length<2){const w=G.wild.find(w=>w.sp==='p194');if(!w)return'parti';w.st='erre';w.x=G.p.x;w.z=G.p.z-4;w.tm=9;w.tx=w.x;w.tz=w.z;await sim(.1);G.tl=0;lancer()}}return[G.team.length,G.team[1]&&G.team[1].sp,G.L.res.p194]});ok('capture en exploration',r);
r=await ev(async()=>{const w={sp:'p194',lv:12,x:G.p.x,z:G.p.z-4,z0:WORLD.TALL[0],dir:Math.PI,an:0,st:'alerte',tm:9,tx:0,tz:0,T:'curieux',sc:1};G.wild=[w];G.lock=0;await sim(.1);appat();await sim(.8);return[w.st,G.baies]});ok('appat',r);
await p.keyboard.press('KeyR');r=await ev(()=>G.L.sel);ok('R change (sans autre ball : poke)',r);await ev(()=>{G.L.inv.super=3;hud()});await p.keyboard.press('KeyR');ok('R super',await ev(()=>G.L.sel));
// boutique, mission, atelier
r=await ev(async()=>{G.L.money=5000;const n=G.npc.find(n=>n.shop);poser(n.x+1,n.z+1);const a=[1,0,99];let i=0;BOT.ch=()=>{const L=document.querySelectorAll('#cho button').length;const v=i<2?i:L-1;i++;return v};await sim(.1);findNear();interact();await run(()=>G.mode==='world'&&!DLG.on&&!CHO,60);BOT.ch=null;return[near&&near.t,G.L.money,G.grelots,G.L.inv.super]});ok('boutique',r);
r=await ev(async()=>{const n=G.npc.find(n=>n.n==='Gaspard');G.L.inv.fer=12;poser(n.x+1,n.z+1);await sim(.1);G.lock=0;findNear();const t=near.t;interact();await run(()=>G.mode==='world'&&!DLG.on&&!CHO,60);const m=MIS.find(m=>m.n==='Gaspard'&&m.r==='marais');return[t,G.L.ms[m.id],G.L.inv.fer,G.L.inv.hyper]});ok('mission objets',r);
r=await ev(async()=>{const n=WORLD.nodes.find(n=>n.t==='noig');poser(n.x+.9,n.z+.9);G.wild.length=0;await sim(.1);G.lock=0;findNear();const t=near&&near.t;const a=bn('noig');interact();return[t,a,bn('noig')]});ok('recolte',r);
await ev(()=>{G.L.inv.noig=9;G.L.inv.fer=9;G.L.inv.herbe=9;G.L.inv.eclat=2;for(const s of ORDER.slice(0,60)){G.seen[s]=1;if(Math.random()<.6){G.own[s]=1;G.L.res[s]={c:3,b:1}}}G.team.push(mkC('p25',22,{sh:1}),mkC('p194',12,{al:1}))});
for(const t of['missions','atelier','journal','carte','equipe']){await ev(t=>{openMenu(t)},t);await p.waitForTimeout(400);await p.screenshot({path:`/tmp/m_${t}.jpg`,type:'jpeg',quality:88});}
await ev(()=>{openMenu('journal');document.querySelector('.dx').click()});await p.waitForTimeout(300);await p.screenshot({path:`/tmp/m_fiche.jpg`,type:'jpeg',quality:88});
r=await ev(()=>{openMenu('atelier');const a=G.grelots;document.querySelector('#mbody [data-i="0"]').click();return[a,G.grelots,G.L.inv.noig]});ok('fabriquer',r);
r=await ev(async()=>{openMenu('carte');const B=[...document.querySelectorAll('[data-r]')].map(x=>x.dataset.r+':'+x.dataset.c);const x=document.querySelector('[data-r="cote"]');if(!x)return B;x.click();await sim(.1);for(let i=0;i<400&&G.mode==='load';i++){await new Promise(r=>setTimeout(r,25))}return[B,WORLD.id,G.mode]});ok('voyage par la carte',r);
// montures
r=await ev(async()=>{G.L.mounts={cerf:1,surf:1,grimpe:1,vol:1};G.lock=0;return 1});await p.keyboard.press('KeyV');await S(.3);ok('V monture',await ev(()=>G.mt===1));
r=await ev(async()=>{poser(62,117);G.grace=99;G.wild.length=0;await sim(.1);const z0=G.p.z;G.keys.d=1;await sim(2);G.keys.d=0;return[z0,G.p.z,WORLD.h(G.p.x,G.p.z),mtSp()[1]]});ok('nage',r);
await ev(()=>{near=null});await p.keyboard.press('Space');await S(.8);ok('decollage',await ev(()=>[G.vol,mtSp()[1]]));
await ev(async()=>{G.keys.u=1;await sim(3);G.keys.u=0;await sim(.3)});await p.keyboard.press('Space');await S(.2);ok('atterrissage',await ev(()=>[G.vol,WORLD.h(G.p.x,G.p.z)]));
await p.keyboard.press('KeyV');await S(.3);ok('descente',await ev(()=>[G.mt,WORLD.h(G.p.x,G.p.z)]));
// evenement, baron
r=await ev(async()=>{poser(...WORLD.TALL[2].slice(0,2));G.mt=0;G.et=0;G.grace=999;await sim(.3);const e=G.ev&&[G.ev.k,G.ev.n];await sim(12);barons();return[e,G.wild.length,G.wild.filter(w=>w.al).map(w=>w.sp+w.lv)]});ok('evenement et barons',r);
r=await ev(async()=>{G.team=[mkC('p6',70)];const n=G.L.cnt.al||0;G.grace=0;const w={sp:'p130',lv:40,al:3,x:G.p.x+1,z:G.p.z,z0:WORLD.TALL[2],dir:0,an:0,st:'erre',tm:9,tx:0,tz:0,T:'charge',sc:1};G.wild=[w];await sim(.2);const m=G.mode;await run(()=>G.mode==='world',200);return[m,n,G.L.cnt.al,G.L.bar]});ok('baron en combat',r);
// sauvegarde
r=await ev(()=>{save();return localStorage.getItem('brumevalLeg1')});ok('sauvegarde',[r.length]);
const sv=JSON.parse(r);await b.close();const U=await require('./h.js')({save:sv});await U.ev(()=>{document.querySelector('#tbtn button').click()});r=await U.ev(async()=>{for(let i=0;i<500&&G.mode!=='world';i++){await sim(.03);await new Promise(r=>setTimeout(r,20))}return[G.mode,WORLD.id,G.p.x,G.p.z,G.team.map(c=>c.sp+c.lv),G.L.money]});ok('reprise dans la region',r);console.log([sv.p]);
await U.b.close();console.log('erreurs',T.errs.length,U.errs.length)})();
