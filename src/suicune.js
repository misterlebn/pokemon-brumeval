/* ================= V00.17 : Suicune, dernier Monarque. Au debut on le croise sans le combattre ; il attend au Cercle du sommet une fois les quatre autres apaises ================= */
const suiPret=()=>WORLD.id==='clairval'&&!WORLD.int&&suiFaire();
/* premiere rencontre : un film, aucun combat */
const RENC=()=>[
 {d:7.6,net:4,mus:'mystere',fi:1,fo:.5,a:[78,18,2.6,19,.10,.16,.5],b:[78,17.6,2,12.5,.05,-.05,.5],tod:[.24,.25],fog:1.3,foc:.6,txt:[[.8,3.9,'La brume s\'écarte. Une silhouette descend du cercle de pierre.'],[4.2,7.2,'Sa crinière ondule comme une aurore. L\'air devient pur et froid.']],
  step(u,t,dt){brouillard(78,15,dt,22,12);pousse_(78,17,[.8,1.5,1.9],18,dt,4,3)},draw(u,t){vit('p245',78,mix(13.4,17,ez(cl(t/5,0,1))),0,1.5,{up:Math.abs(Math.sin(t*2.6))*.12*(1-cl(t/5,0,1))})}},
 {d:7.2,net:4,fi:.5,fo:.5,a:[78,19.2,1.5,9.6,.06,.42,.5],b:[78,19,1.5,8,.03,.24,.5],tod:[.25,.255],fog:1,foc:.5,txt:[[.6,3.4,'Suicune te regarde droit dans les yeux. Il ne fuit pas.'],[3.7,6.8,'Il n\'attaque pas non plus. Il incline la tête, comme s\'il te connaissait.']],
  in(){AU.cri('p245')},step(u,t,dt){pousse_(78,17,[.8,1.5,1.9],14,dt,4,3)},draw(u,t){vit('p245',78,17,0,1.5,{lean:.05*ez(cl((t-3.8)/1.4,0,1))});drawEnt('hero',77.4,21.4,3.0,0,{s:1.04,sq:1+.006*Math.sin(t*2.4)})}},
 {d:9.4,net:5,mus:'faille',fi:.6,fo:1,a:[78,17,5.6,27,.05,0,.56],b:[78,17,5.8,22,.02,.05,.56],tod:[.9,.94],fog:.8,foc:.9,txt:[[1.8,4.6,'Au loin, le ciel se déchire.'],[5,8.8,'Suicune bondit et disparaît. Il court déjà vers la faille.']],
  step(u,t,dt){const o=ez(cl((t-1.4)/2.6,0,1));if(t>1.4)une('f',()=>{AU.s('foudre');AU.s('fort');R.flashC=[.8,.6,1];R.flash=.8;secouer(1)});faille(78,hy(78,14)+3.4,12.4,11,o*.7,dt);if(t>5)une('b',()=>{AU.cri('p245');AU.s('vent')});if(t>5&&t<6.6)for(let i=0;i<3;i++){const v=cl((t-5)/1.4,0,1);part({x:mix(78,100,v)+rnd(-.6,.6),y:hy(78,17)+Math.sin(v*Math.PI)*5+rnd(0,1),z:17,vy:rnd(-.4,.4),s:rnd(.1,.3),s1:.01,c:[.8,1.5,1.9],l:rnd(.6,1.6),ta:1})}},
  draw(u,t){const v=cl((t-5)/1.4,0,1);if(v<1)vit('p245',mix(78,100,v),17,v>0?1.4:0,1.5,{up:Math.sin(v*Math.PI)*5});drawEnt('hero',77.4,21.4,3.0,0,{s:1.04})}}];
finalB=async function(){if(G.f.cerf||CI.on)return;const c=R.cam,k={dist:c.dist},tod=G.tod,h0=$('#hud').hidden;G.mode='cine';G.mt=0;G.vol=0;await fade(1,.4);
 /* on enregistre d'abord : passer ou fermer le film ne fait rien perdre */
 G.f.cerf=1;G.seen.p245=1;save();try{await film(RENC(),{pre:['p245']})}catch(e){console.error('rencontre '+(e.stack||e))}
 Object.assign(c,{tx:G.p.x,tz:G.p.z,ty:hy(G.p.x,G.p.z)+.95,dist:Math.min(k.dist,G.cd||12),pitch:G.cp||.6,yaw:G.cy||0,fov:.52,sx:0,sy:0});G.tod=tod;$('#hud').hidden=h0;G.grace=Math.max(G.grace||0,3);R.flash=0;eclaircir(.9);
 G.mode='cine';await DLG.say(null,null,['Dans la neige, là où il se tenait, l\'eau d\'une flaque est restée claire.','Le Professeur Chen doit savoir ce que tout cela veut dire.']);hud();save();G.mode='world';G.lock=.4};
/* le combat : ce que monarque() attend d'une region */
const SUI={n:'Suicune',mons:{sp:'p245',n:'Suicune, Monarque de Clairval',lv:70,x:78,z:20},mount:null,
 tx:['Suicune baisse la tête. Un dernier éclat violet glisse de son front, et se change en eau claire.','Depuis la première nuit, il courait d\'une région à l\'autre pour purifier les cristaux. Il en avait trop pris sur lui.','Ce n\'est pas la brume qui t\'avait déposé{|e} à Clairval. C\'est Suicune qui t\'avait choisi{|e}, pour le jour où il ne tiendrait plus.','Les cinq Monarques d\'Orvane sont apaisés. Au nord, la brume s\'ouvre sur les Colonnes Lances.'],
 fin(){G.L.sui=1;hud();save()}};
/* une fois l'histoire finie, son souvenir se reveille comme celui des autres */
const souvM=()=>WORLD.id==='clairval'&&!WORLD.int&&FIN_()&&!G.npc.some(n=>Math.hypot(n.x-SUI.mons.x,n.z-SUI.mons.z)<7)?SUI.mons:null;
const fnU=findNear;findNear=function(){fnU();if(!suiPret()||G.ep||G.cc||G.sa||G.po||G.mt&&G.vol)return;const M=SUI.mons;if(Math.hypot(G.p.x-M.x,G.p.z-M.z)<5.5)near={x:M.x,z:M.z,t:'Affronter Suicune',f:()=>monarque()}};
const compU=composeL;composeL=function(){compU();if(!suiPret()||G.bo||BT.on||CI.on||G.mode==='title')return;const M=SUI.mons;if(Math.hypot(M.x-R.cam.tx,M.z-R.cam.tz)>50)return;const o={s:2.5,tint:[1.15,.85,1.2]};cbEnt(M.sp,M.x,M.z,0,0,o)||drawEnt(M.sp,M.x,M.z,0,0,o);if(rnd()<.5)part({x:M.x+rnd(-2,2),y:hy(M.x,M.z)+rnd(0,3.4),z:M.z,vy:rnd(.6,1.6),s:.2,s1:.01,c:rnd()<.5?[1.5,.6,2.2]:[.6,1.5,2],l:1})};
/* pendant le combat, les habitants quittent le cercle */
const monU=monarque;monarque=async function(o){const M=SUI.mons,I=n=>Math.hypot(n.x-M.x,n.z-M.z-2)<15,L=WORLD.id==='clairval'?G.npc.filter(I):[],O=L.length&&WORLD.ob.filter?WORLD.ob.filter(q=>!q.off&&L.some(n=>Math.hypot(q.x-n.x,q.z-n.z)<.05)):[];G.npc=G.npc.filter(n=>!L.includes(n));for(const q of O)q.off=true;try{return await monU(o)}finally{for(const q of O)q.off=false;if(WORLD.id==='clairval')for(const n of L)if(!G.npc.includes(n))G.npc.push(n)}};
