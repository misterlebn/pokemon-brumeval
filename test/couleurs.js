// images de controle des palettes en jeu
(async()=>{const T=await require('./h.js')({vp:{width:960,height:540}});const{ev,shot}=T;
await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(5);G.opt.auto=true;G.tod=.42;Object.assign(G.f,{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1});for(let i=0;i<8;i++)GU().rl[i]=1;G.team=[mkC('p6',60)];mkNpc();G.lock=0});await ev(()=>sim(2));await shot('c0');
for(const[i,g,k,n]of[[1,'f','rival','Louka'],[2,'m','rival','Séléné'],[3,'f','rocketm','Sbire'],[4,'m','sorbe','Erika'],[5,'m','goyah','Goyah']]){
await ev(async([g,k,n])=>{G.L.ge=g;habille();battle({foes:[mkC('p149',60)],tr:{k,n},x:G.p.x,z:G.p.z}).catch(()=>{});await new Promise(r=>setTimeout(r,900));await sim(1.6)},[g,k,n]);await shot('c'+i+'a');await ev(async()=>{await until(()=>BT.menu,60);});await shot('c'+i+'b');await ev(async()=>{BT.on&&secours();await sim(3)})}
console.log('erreurs',T.errs);await T.b.close()})()
