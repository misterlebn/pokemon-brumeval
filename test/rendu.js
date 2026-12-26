// compare l'image d'une version a l'autre, meme endroit, meme instant : node test/rendu.js nom
(async()=>{const n=process.argv[2]||'n';const T=await require('./h.js')({vp:{width:1100,height:620}});const{ev,shot}=T;
await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(5);Object.assign(G.f,{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1});WORLD.fogWall=false;G.L.ch=1});
const L=[['clairval',76,116,.42],['clairval',60,70,.6],['marais',0,0,.5],['cote',0,0,.4],['volcan',0,0,.55],['gel',0,0,.45],['temple',0,0,.9]];let i=0;
for(const[r,x,z,t]of L){await ev(async([r,x,z,t])=>{if(WORLD.id!==r)await goRegion(r);if(!x){const P=WORLD.PATHS[0];[x,z]=P[P.length>>1]}poser(x,z);G.p.x=x;G.p.z=z;await sim(1.5);G.tod=R.tod=t;R.t=50;G.t=50;for(const e of document.querySelectorAll('.toast'))e.remove()},[r,x,z,t]);await shot('rendu_'+n+'_'+i++)}
console.log('err',T.errs);await T.b.close()})()
