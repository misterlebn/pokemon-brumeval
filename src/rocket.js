/* ================= V00.18 : la Team Rocket dans l'histoire principale, et les badges remis des la victoire =================
 Le plan de la Rocket : amplifier la colere des Monarques avec des cristaux, les capturer, et se servir de leur cri pour attirer les legendaires. */
/* ---- le badge, a l'ecran, juste apres le dernier K.O. ---- */
document.head.insertAdjacentHTML('beforeend','<style>#bdgv{position:fixed;inset:0;z-index:60;display:flex;flex-direction:column;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 44%,#10241fd9 0,#0a1613f2 62%);opacity:0;transition:opacity .25s;color:#fff;text-align:center;padding:20px}#bdgv.on{opacity:1}#bdgv svg{width:min(34vmin,230px);height:auto;transform:scale(.3) rotate(-160deg);transition:transform .7s cubic-bezier(.2,1.3,.4,1);filter:drop-shadow(0 0 26px #ffe9a866)}#bdgv.on svg{transform:none}#bdgv b{font-size:clamp(26px,5vmin,44px);margin-top:18px}#bdgv span{font-size:clamp(17px,2.8vmin,23px);opacity:.88;margin-top:6px}</style>');
async function badgeVue(nom){const i=BDG.findIndex(b=>b[0]===nom);if(i<0)return;const b=BDG[i],d=document.createElement('div');let vu=0;d.id='bdgv';d.setAttribute('role','status');d.innerHTML=`${gem(b[2],1,i)}<b>${nom} obtenu !</b><span>${b[1]} est vaincu${/^(Mortimer|Pierre|Auguste|Bardane|Frédo)$/.test(b[1])?'':'e'}. ${nBdg()} badge${nBdg()>1?'s':''} sur 12.</span>`;document.body.append(d);const f=()=>vu=1,k=e=>{if(!e.repeat&&/Space|Enter|Escape/.test(e.code)){e.preventDefault();e.stopImmediatePropagation();vu=1}};G.mode='cine';AU.s('capture');await wait(.05);d.classList.add('on');AU.s('victoire');await wait(.6);d.addEventListener('pointerdown',f);addEventListener('keydown',k,true);try{for(let t=0;t<2.4&&!vu;t+=.05)await wait(.05)}finally{removeEventListener('keydown',k,true);d.classList.remove('on')}await wait(.25);d.remove();palierG();hud()}
/* ---- la Rocket devant chaque Monarque ---- */
const MARTIN=['policier','Agent Martin'];
const RKT={
marais:{k:'rocketr',n:'Sbire chef de la Rocket',f:.5,T:[['p20',33],['p24',33],['p110',35]],a:'Trois rayons violets serrent Drascore. La Team Rocket l\'a encerclé !',
 pre:['Recule, {petit|petite} ! Ce Monarque est la propriété de la Team Rocket.','Ces cristaux sont des amplificateurs. Plus Drascore est en colère, plus il devient fort. Et une fois assez fort, il sera à nous.'],
 win:['Il n\'obéit à personne, ce monstre ! Il a failli me pincer !','On dira au patron que l\'essai numéro un est... en cours. On file !'],
 po:['Agent Martin, police de la vallée. Belle victoire. Alors c\'est ça, le mal des Monarques : des amplificateurs.','Ils veulent les capturer et s\'en servir. Leur machine est cassée, mais Drascore est hors de lui. Toi seul{|e} peux l\'approcher.']},
cote:{k:'lambda_',n:'Lambda, Commandant Rocket',f:.8,T:[['p42',43],['p89',43],['p110',45]],a:'Un filet de lumière se referme sur Léviator. Il hurle, et la mer recule.',
 pre:['Lambda, Commandant de la Team Rocket. Tu applaudiras après.','Au marais, on a raté la capture. Ici, j\'ai triplé la dose. Léviator est énorme, furieux, et presque à nous !','Un Monarque amplifié crie si fort que même les légendes l\'entendent. Elles viennent voir... et on referme le filet.'],
 win:['Mon filet ! Mon beau filet à légendes !','Tant pis. Un Commandant a toujours un deuxième plan. Et un deuxième visage.'],
 po:['Un filet à légendes... Les Monarques ne sont donc qu\'un appât. C\'est pire que ce que je croyais.','Léviator est libre, mais il ne sait plus qui est son ennemi. Fais vite.']},
volcan:{k:'rocketr',n:'Lieutenant Rocket',f:1.1,T:[['p24',53],['p430',53],['p45',55]],a:'Un collier de cristaux brûle au cou de Maganon. Des hommes en uniforme tirent sur les chaînes.',
 pre:['Halte ! Zone Rocket. Casque obligatoire, témoins interdits.','On a mis un collier à ton Maganon. Il crache deux fois plus haut, et il commence à nous écouter.','Entei rôde ici depuis ce matin. Le cri du Monarque l\'a attiré. Exactement comme prévu.'],
 win:['Le collier a fondu ! Qui a acheté un collier en métal pour un volcan ?','Amos va me tuer.'],
 po:['Entei leur a filé entre les doigts. Mais leur idée marche : un Monarque en colère attire bien les légendaires.','Calme Maganon avant qu\'ils ne reviennent avec un meilleur collier.']},
gel:{k:'amos',n:'Amos, Commandant Rocket',f:.6,T:[['p110',63],['p229',63],['p461',64],['p169',65]],a:'Mammochon est à genoux au milieu des rayons. Un homme note quelque chose dans un carnet.',
 pre:['Amos. Lambda s\'amuse. Moi, je travaille.','Nous avons déjà enregistré le cri de trois Monarques. Il nous manque celui-ci.','Raikou nous échappe encore. Peu importe. Le patron vise beaucoup plus haut que lui.'],
 win:['Tu gagnes le combat. Nous, nous avons le cri. Fais le compte.','Profite de ton Monarque. Le patron, lui, est déjà en route.'],
 po:['Ils enregistrent les cris, maintenant ? Mais pour appeler qui ?','Occupe-toi de Mammochon. Moi, j\'essaie de sentir mes doigts.']},
temple:{k:'giovanni',n:'Giovanni, chef de la Rocket',f:1.2,T:[['p53',68],['p31',68],['p34',69],['p51',70],['p112',72]],a:'Une machine hurle au pied du temple. Cinq cris de Monarques, tous en même temps.',
 pre:['Tu arrives juste à temps. Écoute.','Cinq cris de Monarques, amplifiés mille fois. Là-haut, Dialga et Palkia ne peuvent plus faire autrement que de se montrer.','Ils se battent, ils s\'épuisent, et moi, je ramasse. Le temps dans une Ball, l\'espace dans l\'autre. Écarte-toi.'],
 win:['Non... La machine s\'emballe. Ils ne m\'écoutent plus. Ils n\'écoutent plus personne !','Tu voulais les sauver ? Alors sauve-les. Moi, je sais quand un marché est perdu.'],
 po:['Il a filé. Et là-haut, ces deux-là vont tout déchirer.','Goyah arrive avec ses Champions. Lui saura quoi faire.']}};
const rokF=()=>G.L.rk||(G.L.rk={});
function posR(){const W=WORLD,r=W.id;if(r==='temple')return[80,66];if(W.rkp)return W.rkp;const F=champG(STORY[r].mons),s=W.C.start;let k=cellG(F,s[0],s[1]);if(k<0)return[STORY[r].mons.x,STORY[r].mons.z+13];for(let i=0;i<400&&F.D[k]>15;i++)k=descG(F,k);return W.rkp=[k%F.N,k/F.N|0]}
const rokIci=()=>{const s=cur();return!WORLD.int&&s&&s.t==='roc'?RKT[WORLD.id]:null};
function rokNpc(){const D=rokIci(),L=G.npc.filter(n=>n.rok);if(!D){L.filter(n=>!n.part).forEach(oteG);return}if(L.length)return;const[x,z]=posR(),r=WORLD.id;poseG({k:D.k,n:D.n,x,z,dir:0,rok:1,fx:rokScene});for(const[k,d]of[['rocketm',-2.6],['rocketf',2.6]])poseG({k,n:'Sbire Rocket',x:x+d,z:z-1.2,dir:Math.PI,rok:2,fx:n=>scene(n,async S=>{await S([pick(['Pas le temps ! Le rayon doit rester droit !','Parle au chef. Moi, je tiens la machine.'])])})})}
let rokT=0;
async function rokScene(n){const D=rokIci();if(!D)return;const r=WORLD.id;rokT=9;let gagne=0;
 await scene(n,async S=>{if(!enForme()){await S(['Reviens avec des Pokémon qui tiennent debout. Ce sera plus drôle.']);return}
  if(!rokF()['v'+r]){rokF()['v'+r]=1;const M=STORY[r].mons||{x:80,z:57};G.camO={x:M.x,z:M.z+1.5,d:16,p:.32,y:2.4,yaw:0};AU.s('alerte');await wait(.8);if(M.sp)AU.cri(M.sp);else AU.s('foudre');shake(.5);await wait(.6);await DLG.say(null,null,[D.a]);G.camO=null;await wait(.5);await S(D.pre)}
  const lv=nivT(D.k,D.T),i=await choose(`Combat contre ${D.n.split(',')[0]}, niveau ${lv}`,['Se battre','Me préparer encore']);if(i)return;
  const w=await battle({feux:1,foes:D.T.map(t=>mkC(t[0],t[1],{hpx:1.12})),tr:Object.assign(malins(n,r),{f:D.f}),dur:1.05,x:n.x,z:n.z});if(w!=='win')return'ko';
  G.mode='cine';avance(r);gagne=1;healAll();floatTop('+'+give({a:lv*80,hyper:2}),1);const k0=rnk();G.L.rp+=50;if(rnk()>k0)etoile(rnk());save();await S(D.win)});
 if(!gagne){rokT=9;return}
 G.mode='cine';const L=G.npc.filter(q=>q.rok);L.forEach(q=>q.part=1);AU.s('roche');shake(.4);await Promise.all(L.map(part_));
 const m=poseG({k:MARTIN[0],n:MARTIN[1],x:G.p.x+1.6,z:G.p.z+.8,dir:dirOf(-1.6,-.8)});try{await DLG.say(MARTIN[0],MARTIN[1],D.po);AU.s('soin');floatTop('L\'Agent Martin a soigné ton équipe',1)}finally{oteG(m);hud();save();G.mode='world';G.lock=.4}}
/* apres Suicune : Giovanni se montre enfin */
async function gioScene(){rokF().gio=1;G.mode='cine';G.mt=0;let n=null;try{await wait(.8);n=poseG({k:'giovanni',n:'Giovanni',x:G.p.x+2.2,z:G.p.z+1.6,dir:0});n.d0=n.dir=dirOf(G.p.x-n.x,G.p.z-n.z);G.p.dir=dirOf(n.x-G.p.x,n.z-G.p.z);AU.s('alerte');await DLG.say('giovanni','Giovanni',['Magnifique. Tu les as tous calmés, un par un.','Giovanni. La Team Rocket, c\'est moi. Les cristaux aussi.','Il me fallait cinq colères de Monarque, et je viens d\'enregistrer la dernière. Merci d\'avoir tenu Suicune en place.','Un Monarque amplifié attire une légende. Cinq ensemble attirent ceux qui ont fait le temps et l\'espace. Viens donc voir, aux Colonnes Lances.']);n.part=1;await part_(n)}finally{if(n&&G.npc.includes(n))oteG(n);hud();save();G.mode='world';G.lock=.4}}
const tickR=tickL;tickL=function(dt){tickR(dt);if(G.mode!=='world'||BT.on||CI.on||DLG.on||CHO||WORLD.int)return;rokT=Math.max(0,rokT-dt);
 if(WORLD.id==='clairval'&&G.L.sui&&!rokF().gio&&!stp('temple')&&!G.vol&&!G.ep&&!G.cc&&Math.hypot(G.p.x-78,G.p.z-22)<26){gioScene();return}
 rokNpc();const n=G.npc.find(q=>q.rok===1&&!q.part);if(!n)return;if(rokT<=0&&!G.vol&&!G.ep&&!G.cc&&!G.sa&&!G.po&&!(G.ro>0)&&!G.pe&&G.lock<=0&&enForme()&&Math.hypot(n.x-G.p.x,n.z-G.p.z)<4.6){G.mt=0;G.p.dir=dirOf(n.x-G.p.x,n.z-G.p.z);rokScene(n)}};
/* le Monarque pris dans les rayons */
const compR=composeL;composeL=function(){compR();const D=rokIci();if(!D||BT.on||CI.on||G.bo||G.mode==='title')return;const M=STORY[WORLD.id].mons,m=M||{x:80,z:58};if(Math.hypot(m.x-R.cam.tx,m.z-R.cam.tz)>50)return;if(M){const o={s:2.5,tint:[1.25,.8,1.3],lean:.03*Math.sin(G.t*21)};cbEnt(M.sp,M.x,M.z,0,0,o)||drawEnt(M.sp,M.x,M.z,0,0,o)}
 const y=hy(m.x,m.z);for(let q=0;q<3;q++){const a=q/3*TAU+.5+(M?0:G.t*.5),x0=m.x+Math.cos(a)*5,z0=m.z+Math.sin(a)*4,y0=hy(x0,z0)+.4,x1=M?m.x:x0,y1=M?y+2:y+16,z1=M?m.z+.2:z0;for(let i=0;i<=20;i++){const u=i/20;part({x:mix(x0,x1,u),y:mix(y0,y1,u),z:mix(z0,z1,u),s:.2+.06*Math.sin(G.t*18+i),c:[1.7,.45,2.2],k:0,l:.02,ta:1,a:.8})}part({x:x0,y:y0,z:z0,s:.55,c:[1.6,.5,2.3],k:4,l:.02,ta:1,vr:3})}};
/* partie fermee entre la victoire sur le troisieme Champion et l'ouverture du col : le col s'ouvre au chargement */
const loadR=load;load=function(o){loadR(o);if(G.f.foret&&G.f.lac&&G.f.ruines&&!G.f.col){G.f.col=1;WORLD.fogWall=false}};
