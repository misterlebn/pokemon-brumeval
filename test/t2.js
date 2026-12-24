(async()=>{const T=await require('./h.js')();const{p,ev,shot,b}=T;
await ev(()=>{window.talkAll=async()=>{let n=0;while(DLG.on&&n<60){act();await sim(.15);n++}}});
await ev(async()=>{document.querySelector('#bn').click();await sim(3.6);G.p.x=74.9;G.p.z=121.2;await sim(.5);act();await sim(.3);await talkAll();await sim(.6);G.p.x=78.6;G.p.z=120.2;await sim(1);});
console.log('pres',await ev(()=>near&&near.t));
await ev(async()=>{act();await sim(.4);await talkAll();await sim(.4)});await shot('b0');
await ev(async()=>{CHO.f(0);await sim(1.3);await talkAll();await sim(1)});await shot('b1');
console.log(await ev(()=>JSON.stringify({m:G.mode,t:G.team,g:G.grelots,b:G.baies,goal:goal()[0]})));
// promenade vers la prairie
await ev(async()=>{G.p.x=60;G.p.z=101;G.p.dir=-1.2;G.fol.x=61;G.fol.z=101.5;G.wild.length=0;G.grace=60;await sim(5)});
console.log('sauvages',await ev(()=>G.wild.map(w=>w.sp+w.lv).join()));await shot('b2');
await ev(async()=>{const w=G.wild.sort((a,b)=>Math.hypot(a.x-G.p.x,a.z-G.p.z)-Math.hypot(b.x-G.p.x,b.z-G.p.z))[0];G.p.x=w.x+2.6;G.p.z=w.z+1.6;G.p.dir=dirOf(w.x-G.p.x,w.z-G.p.z);await sim(.4)});await shot('b3');
await ev(async()=>{G.grace=0;const w=G.wild[0];G.p.x=w.x+.5;G.p.z=w.z+.3;await sim(.1);window.nm=G.mode;await sim(1.0)});console.log(await ev(()=>nm+' '+(BT.E.c&&BT.E.c.sp+BT.E.c.lv)));await shot('b4');
console.log('menu',await ev(()=>until(()=>BT.menu)));await shot('b5');
await ev(async()=>{BT.menu[0].click();await sim(.2)});await shot('b6');
await ev(async()=>{BT.menu[1].click();await until(()=>QTE.on);await until(()=>QTE.t/QTE.d>.6,5,1/60)});await shot('b7');
await ev(async()=>{await until(()=>QTE.t/QTE.d>.775,5,1/120);act();await sim(.32,1/60)});await shot('b8');
await ev(async()=>{await until(()=>/subit|ANY/.test('')||document.querySelector('.flo.dmg,.flo.fort,.flo.faible'),6,1/60);await sim(.1,1/60)});await shot('b9');
console.log(await ev(()=>JSON.stringify({m:G.mode,a:BT.A.c,e:BT.E.c})));
await b.close();console.log('erreurs',T.errs.length)})();
