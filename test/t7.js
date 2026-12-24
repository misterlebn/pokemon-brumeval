(async()=>{const save={v:1,p:[60,98],tod:.62,team:[{id:1,sp:'sylvard',lv:13,xp:20,mv:['griffe','feuille','mousse','ronce'],hp:90},{id:7,sp:'papillune',lv:9,xp:4,mv:['rafale','griffe','siphon'],hp:40}],box:[],seen:{p1:1,sylvard:1,papillune:1},own:{p1:1,sylvard:1,papillune:1},grelots:5,baies:2,f:{intro:1,starter:'p1',o2:1},opt:{son:true,auto:false,sec:true,q:2},played:900};
const T=await require('./h.js')({vp:{width:390,height:780},touch:true,save});const{p,ev,shot,b}=T;
await ev(()=>sim(.5));await shot('g0');
await p.locator("#bc").tap().catch(()=>{});
await ev(async()=>{if(!document.querySelector('#title').hidden)document.querySelector('#bc').click();await sim(1.5)});
console.log(await ev(()=>document.body.className+' '+G.mode+' '+G.team.map(c=>c.sp+c.lv+' '+c.hp)+' '+JSON.stringify(G.p)+' uid '+mkC('p1',2).id));await shot('g1');
// joystick
const box=await p.locator('#stick').boundingBox();console.log(JSON.stringify(box));
await ev(()=>{const e=document.querySelector('#stick'),r=e.getBoundingClientRect(),f=(t,x,y)=>new PointerEvent(t,{pointerId:5,pointerType:'touch',clientX:x,clientY:y,bubbles:true});e.dispatchEvent(f('pointerdown',r.x+64,r.y+64));e.dispatchEvent(f('pointermove',r.x+64,r.y+4));dispatchEvent(f('pointermove',r.x+64,r.y+4))});
console.log(await ev(async()=>{const z=G.p.z;await sim(1);const m=[G.joy&&+G.joy.y.toFixed(2),+(z-G.p.z).toFixed(2)];dispatchEvent(new PointerEvent('pointerup',{pointerId:5,bubbles:true}));document.querySelector('#stick').dispatchEvent(new PointerEvent('pointerup',{pointerId:5,bubbles:true}));await sim(.3);m.push(G.joy);return JSON.stringify(m)}));
await ev(async()=>{G.grace=9;battle({foes:[mkC('gresillon',8)],wild:1,x:58,z:102});await until(()=>BT.menu)});await shot('g2');
await ev(async()=>{BT.menu[0].click();await sim(.2)});await shot('g3');
await ev(async()=>{BT.menu[1].click();await until(()=>QTE.on);await until(()=>QTE.t/QTE.d>.6,5,1/60)});await shot('g4');
await ev(async()=>{await until(()=>BT.menu);BT.E.c.hp=5;plates();BT.menu.find(b=>b.dataset.v==='acc').click();await until(()=>!document.querySelector('#accw').hidden);await sim(.5)});await shot('g5');
await b.close();console.log('erreurs',T.errs.length)})();
