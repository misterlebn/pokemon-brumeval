(async()=>{const T=await require('./h.js')();const{p,ev,shot,b}=T;const t=Date.now();
await ev(()=>sim(1));await shot('a0');console.log('title',Date.now()-t);
await ev(()=>{document.querySelector('#bn').click()});await ev(()=>sim(3.6));await shot('a1');
console.log(await ev(()=>JSON.stringify({m:G.mode,p:G.p,q:G.opt.q,scale:R.scale,near:near&&near.t,gl:gl.getError()})));
await ev(async()=>{G.p.x=74.9;G.p.z=121.2;await sim(1);act();await sim(3)});await shot('a2');
console.log(await ev(async()=>{let n=0;while(DLG.on&&n<40){act();await sim(.2);n++}await sim(.5);return[n,G.mode,goal()[0]].join('|')}));
await ev(async()=>{G.p.x=77.6;G.p.z=121.4;G.p.dir=Math.PI/2;await sim(1.2)});await shot('a3');
await b.close();console.log('erreurs',T.errs.length)})();
