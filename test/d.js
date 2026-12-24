(async()=>{const T=await require('./h.js')();const{p,ev,shot,b}=T;
await ev(()=>{window.talkAll=async()=>{let n=0;while(DLG.on&&n<60){act();await sim(.15);n++}}});
const st=()=>ev(()=>JSON.stringify({m:G.mode,f:G.f,near:near&&near.t,lock:G.lock,d:DLG.on,p:G.p}));
await ev(async()=>{document.querySelector('#bn').click();await sim(3.6);});console.log(await st());
await ev(async()=>{G.p.x=74.9;G.p.z=121.2;await sim(.5)});console.log(await st());
await ev(async()=>{act();await sim(.3)});console.log(await st());
await ev(async()=>{await talkAll();await sim(.6);});console.log(await st());
await ev(async()=>{G.p.x=78.6;G.p.z=120.2;await sim(1);});console.log(await st());
await b.close()})();
