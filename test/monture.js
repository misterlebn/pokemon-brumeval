// qui porte le joueur : vol, surf, escalade
(async()=>{const T=await require('./h.js')();const{ev,b,p}=T;let ko=0;const ok=(n,v,d)=>{if(!v)ko++;console.log(v?'ok  ':'RATE',n,d===undefined?'':JSON.stringify(d))};
await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(3.6);Object.assign(G.f,{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1});G.L.ch=1;G.grace=999;G.tod=.4;WORLD.fogWall=false;G.L.mounts={cerf:1,surf:1,grimpe:1,vol:1}});
const q=(...L)=>ev(async L=>{G.team=L.map(k=>mkC(k,50));return[porteur('vol')[1],porteur('surf')[1],porteur('grimpe')[1]]},L);
let r=await q('p130','p226','p279','p84');ok('Leviator, Demanta, Bekipan, Doduo : aucun ne vole ni ne nage',r.join()==='Roucarnage,Lokhlass,Mackogneur',r);
r=await q('p130','p9','p6','p448');ok('le bon Pokemon pour chaque capacite',r.join()==='Dracaufeu,Tortank,Lucario',r);
r=await q('p464','p95','p143','p129');ok('Rhinastoc, Onix, Ronflex, Magicarpe : non',r.join()==='Roucarnage,Lokhlass,Mackogneur',r);
r=await ev(async()=>{G.team=[mkC('p448',50),mkC('p18',50)];G.team[0].hp=0;return[porteur('grimpe')[1],porteur('vol')[1]]});ok('un Pokemon K.O. ne porte personne',r.join()==='Mackogneur,Roucarnage',r);
r=await ev(()=>Object.keys(SP).filter(k=>/^p\d+$/.test(k)&&(PEUT.vol(k)&&SP[k].t!=='vol'&&SP[k].t2!=='vol'||PEUT.vol(k)&&PEUT.surf(k))));ok('tous les voleurs sont de type Vol, aucun ne surfe',r.length===0,r);
for(const[n,k]of[['prete',null],['lucario','p448']]){r=await ev(async k=>{G.team=k?[mkC(k,50)]:[mkC('p143',50)];const s=WORLD.sites.find(s=>s.k==='corniche');poser(s.bx,s.bz);G.mt=1;await sim(4);window.PR=grimpe(s,1);await sim(1.1);return[G.gr&&G.gr[1],G.p.dir]},k);await T.shot('m_'+n);
 const e=await ev(async()=>{await sim(2.5);await PR;G.camO=null;return[G.gr,G.mt,G.mode]});ok('escalade '+n+' : visible puis monture rendue',r[0]===(k?'Lucario':'Mackogneur')&&e[0]===null&&e[1]===1&&e[2]==='world',[r[0],e])}
r=await ev(async()=>{G.team=[mkC('p143',50)];poser(...WORLD.C.start);G.mt=1;G.vol=0;await sim(.3);decoller();await sim(4);return[G.vol,mtSp()[1]]});ok('vol avec Roucarnage',r[0]===1&&r[1]==='Roucarnage',r);await T.shot('m_vol');
await ev(async()=>{openMenu('missions');await sim(.2)});await T.shot('m_menu');
console.log(ko,'KO, erreurs',T.errs.length,T.errs.slice(0,3));await b.close()})()
