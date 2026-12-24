(async()=>{const T=await require('./h.js')({vp:{width:960,height:540}});const{p,ev,shot,b}=T;
console.log(await ev(async()=>{document.querySelector('#bn').click();await sim(3.6);Object.assign(G.f,{intro:1,starter:'p1'});G.team=[mkC('p1',6)];G.own.p1=1;G.grelots=8;G.baies=3;G.opt.auto=true;hud();
const S={bat:0,win:0,ko:0,cap:0,fui:0,evo:0,bl:0};const b0=battle;window.battle=async o=>{S.bat++;const t0=G.t;const r=await b0(o);S[r]++;S.tps=(S.tps||0)+G.t-t0;return r};
let tot=0;const Z=WORLD.TALL;render=RL;for(let k=0;k<70;k++){const z=Z[k%Z.length];if(G.mode==='world'){let x,y,n=0;do{x=z[0]+rnd(-3,3);y=z[1]+rnd(-3,3)}while(WORLD.blocked(x,y,.3)&&n++<30);G.p.x=x;G.p.z=y;G.fol.x=x;G.fol.z=y;G.tod=(k*.137)%1;G.wild.length=0}
 for(let i=0;i<400;i++){if(i%25===0){G.keys={};G.keys[pick(['u','d','l','r'])]=1;if(rnd()<.4)G.keys[pick(['u','d','l','r'])]=1;if(rnd()<.3)G.keys.run=1}tick(1/20);await fl(10);tot+=1/20;
  if(CHO)CHO.f(0);if(DLG.on)DLG.next();
  if(BT.menu){const q=v=>BT.menu&&BT.menu.find(b=>b.dataset.v===v);if(q('att')){const e=BT.E.c,a=BT.A.c;if(q('acc')&&e.hp<maxHp(e)*.35&&rnd()<.6)q('acc').click();else if(q('baie')&&a.hp<maxHp(a)*.3)q('baie').click();else if(rnd()<.06&&q('fui'))q('fui').click();else if(q('eq')&&rnd()<.05)q('eq').click();else q('att').click()}else{const L=BT.menu.filter(b=>b.dataset.v!=='x');(L.length?pick(L):BT.menu[0]).click()}}
  if(WORLD.blocked(G.p.x,G.p.z,.2)&&!BT.on)S.bl++;if(!isFinite(G.p.x+G.p.z+R.cam.tx+R.cam.dist))throw new Error('NaN '+k)}
 if(k%12===11){healAll();G.grelots=8;G.baies=6}}
render=RR;G.keys={};return JSON.stringify([S,tot,G.team.map(c=>c.sp+c.lv+':'+c.mv.length),G.box.map(c=>c.sp+c.lv).join(),Object.keys(G.own).length,PT.length,LIGHTS.length,FLO.length,waits.length])}));
await b.close();console.log('erreurs',T.errs.length)})();
