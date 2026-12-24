(async()=>{const T=await require('./h.js')({vp:{width:1280,height:720}});const{p,ev,shot,b}=T;
await ev(()=>sim(2));await shot('i0');
await ev(async()=>{document.querySelector('#bn').click();await sim(3.6);Object.assign(G.f,{intro:1,starter:'p4'});G.team=[mkC('p4',11),mkC('p7',8)];G.team[0].xp=xpNext(11)-5;G.grelots=8;G.baies=3;G.opt.auto=true;hud();document.querySelector('#toast').classList.remove('on');
G.p.x=42;G.p.z=52.5;G.fol.x=43;G.fol.z=53;G.tod=.88;const c=R.cam;c.tx=42;c.tz=52;c.ty=3;G.grace=30;for(let i=0;i<60;i++)spawnWild(1);await sim(2);const w=G.wild[0];if(w){G.p.x=w.x+1.8;G.p.z=w.z+1.6;await sim(.8)}});await shot('i1');
await ev(async()=>{battle({foes:[mkC('p92',7)],wild:1,x:42,z:50});await until(()=>BT.menu);BT.E.c.hp=2;BT.menu[0].click();await sim(.1);BT.menu[1].click();await until(()=>G.t&&LIGHTS.length&&/briller/.test(document.querySelector('#blog').textContent),30);await sim(1.5)});await shot('i2');
await ev(async()=>{await until(()=>/est devenu/.test(document.querySelector('#blog').textContent),30);await sim(.8)});await shot('i3');
console.log(await ev(async()=>{await until(()=>G.mode==='world',30);G.team.forEach(c=>c.hp=1);battle({foes:[mkC('cairnou',30)],wild:1,x:60,z:101});let n=0;while(BT.on||G.mode==='battle'){await until(()=>BT.menu||G.mode==='world',30);if(G.mode==='world')break;BT.menu[0].click();await sim(.1);if(n++>30)break}await sim(1);return JSON.stringify([G.mode,G.p.x,G.p.z,G.team.map(c=>c.sp+c.hp)])}));await shot('i4');
await b.close();console.log('erreurs',T.errs.length)})();
