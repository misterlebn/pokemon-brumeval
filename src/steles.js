/* ================= V00.14 : les steles d'Orvane. Trois par region ; elles tiennent le voile du Monarque et repondent aux badges de la Guilde ================= */
/* k : chef (le badge du Champion de l'histoire), village (celui du second Champion), garde (un Pokemon possede la defend) */
const STL={
marais:{g:[1.3,.6,2],l:'autour de Drascore',s:[
 {n:'Stèle des Murmures',k:'chef',p:[[84,116],[80,124],[84,92]],tx:'« Quand la terre était jeune, chaque pays reçut un gardien. Ici, ce fut Drascore, qui marche sous la vase. »'},
 {n:'Stèle des Racines',k:'village',p:[[54,70],[60,72],[43,59],[40,51]],tx:'« Le gardien dort, et le marais respire. S\'il se réveille en colère, c\'est que quelqu\'un a touché au ciel. »'},
 {n:'Stèle du Bois Mort',k:'garde',sp:'p342',lv:35,p:[[122,58],[110,69],[126,112],[116,36]],tx:'« Trois pierres tiennent le voile. Celui qui les réveille a le droit d\'entrer, et le devoir d\'apaiser. »'}]},
cote:{g:[.35,1.3,2.2],l:'du bassin de Léviator',s:[
 {n:'Stèle du Phare',k:'chef',p:[[53,85],[60,76],[62,86]],tx:'« Léviator ne garde pas la mer. Il garde ceux qui rentrent tard. »'},
 {n:'Stèle de l\'Orage',k:'village',p:[[110,60],[104,62],[128,46],[129,38]],tx:'« L\'orage est une question que le ciel pose. Le phare est la réponse. »'},
 {n:'Stèle des Profondeurs',k:'garde',sp:'p91',lv:45,p:[[56,29],[45,42],[70,28]],tx:'« Un soir, un enfant demanda à la mer où finissait le monde. La mer rit. L\'enfant, lui, ne rit pas. »'}]},
volcan:{g:[2.3,.9,.25],l:'autour du cratère',s:[
 {n:'Stèle de la Forge',k:'chef',p:[[76,120],[70,115],[86,119]],tx:'« Le feu fut donné à Maganon pour qu\'il réchauffe, pas pour qu\'il règne. »'},
 {n:'Stèle des Mineurs',k:'village',p:[[122,90],[114,100],[121,71],[106,105]],tx:'« Sous la montagne dort une porte. On la ferma avec des pierres, puis avec des chansons, puis avec l\'oubli. »'},
 {n:'Stèle des Cendres',k:'garde',sp:'p229',lv:55,p:[[37,64],[44,46],[56,38],[118,60]],tx:'« L\'enfant avait grandi. Il demanda au feu pourquoi les Pokémon obéissent aux hommes. Le feu se tut. »'}]},
gel:{g:[.6,1.3,2.1],l:'autour de Mammochon',s:[
 {n:'Stèle du Foyer',k:'chef',p:[[78,121],[84,113],[88,101]],tx:'« Mammochon a connu le premier hiver. Il n\'en parle pas. »'},
 {n:'Stèle des Dragons',k:'village',p:[[38,84],[34,66],[42,92],[48,98]],tx:'« Les dragons refusèrent de garder un pays. Ils dirent : nous garderons le ciel. »'},
 {n:'Stèle du Silence',k:'garde',sp:'p478',lv:65,p:[[124,54],[118,40],[100,33]],tx:'« L\'homme monta jusqu\'ici, seul. Il posa sa question à la neige. Puis il regarda la fente entre deux étoiles. »'}]},
temple:{g:[1.9,1.6,.7],l:'devant l\'escalier du temple',s:[
 {n:'Stèle du Serment',k:'chef',p:[[80,108],[81,99],[79,92]],tx:'« Ici furent cousus le temps et l\'espace. Le fil est solide, mais il n\'aime pas qu\'on tire dessus. »'},
 {n:'Stèle du Vent',k:'village',p:[[120,77],[118,84],[106,89],[96,91]],tx:'« Dialga compte les jours, Palkia compte les pas. Ensemble, ils empêchent le monde de se perdre. »'},
 {n:'Stèle du Premier Jour',k:'garde',sp:'p437',lv:70,p:[[40,70],[41,84],[50,90]],tx:'« Celui qui a tout créé n\'a laissé qu\'une chose sans réponse : une question, et quelqu\'un pour la poser. »'}]}};
const ETS={};for(const r in STL)ETS[r]=[{v:0},{v:0},{v:0}];
const TOPS={marais:[Kv.mousse,6,Kv.gris],cote:[Kv.mousse,6,Kv.sable],volcan:[undefined,0,Kv.lave],gel:[Kv.neige,13,Kv.gris],temple:[Kv.mousse,6,Kv.pierre]};
for(const r in STL)LIEUX[r].unshift(...STL[r].s.map((q,i)=>({n:q.n,R:2.5,h:1,p:q.p,o:[['stele3',{g:STL[r].g,c:TOPS[r][2],top:TOPS[r][0],tt:TOPS[r][1],st:ETS[r][i]},0,-1],['toro',{},-1.75,-.35,0,.8],['toro',{},1.75,-.35,0,.8]]})));
const IDS={};for(const r in STL)IDS[r]=STORY[r].steps.findIndex(s=>s.t==='stl');
const eveil=(r,i)=>stp(r)>IDS[r]||stp(r)===IDS[r]&&!!(G.L.si>>i&1),posS=(r,i)=>{const W=typeof DEH!=='undefined'&&DEH||WORLD;if(W.id!==r)return null;const L=(W.lieux||[]).find(l=>l[0]===STL[r].s[i].n);return L?[L[1],L[2]-1]:STL[r].s[i].p[0]};
const manque=(r,i)=>STL[r].s[i].k==='village'&&!GU().b[r];
/* ce qu'il faut faire maintenant : la stele la plus proche que l'on peut ouvrir, sinon le Champion qui manque */
function butStl(r){const T=STORY[r].steps[IDS[r]].o,L=[0,1,2].filter(i=>!eveil(r,i)),n=3-L.length;let b=null,bd=1e9;for(const i of L)if(!manque(r,i)){const q=posS(r,i),d=q?Math.hypot(q[0]-G.p.x,q[1]-G.p.z):i;if(d<bd){bd=d;b=i}}
 const V=VC[r],A=REG[r].arene;if(b===null&&L.length)return[`${T} (${n}/3). Il te faut le ${BDG.find(q=>q[1]===V.n.split(',')[0])[0]} : ${V.n.split(',')[0]}, ${V.lieu}`,WORLD.id===r&&A?[A[0],A[1]-1.4]:null];
 return[`${T} (${n}/3)${b===null?'':' : '+STL[r].s[b].n}`,b===null?null:posS(r,b)]}
/* ---- la Guilde ouvre les routes ---- */
function butGui(r){const k=GRQ[r],q=nBdg(),N=RGG[k/3];if(q>=k)return[`Voir Goyah à la Guilde : ${N==='Bronze'?'montrer tes trois badges':'passer au rang '+N}${WORLD.id==='clairval'?'':' (Vallée de Clairval)'}`,porteG()];
 const b=BDG.find(b=>!b[4]()&&(b[3]==='clairval'||stp(b[3])>0||fini(b[3])));return[`Rang ${N} de la Guilde : il te faut ${k} badges (${q}/${k})${b?`. Prochain : ${b[1]}, ${b[5]||'Vallée de Clairval'}`:''}`,b&&WORLD.id===b[3]&&REG[b[3]].arene?[REG[b[3]].arene[0],REG[b[3]].arene[1]-1.4]:null]}
const SG={3:['Avec cet insigne, les routes d\'Orvane te sont ouvertes. Écoute bien, maintenant.','Et méfie-toi : on a vu des gens de la Team Rocket tourner autour des Monarques. Ils ne viennent pas pour les nourrir.','Dans chaque région, trois stèles tiennent un voile autour du Monarque. Tant qu\'elles dorment, personne ne peut l\'approcher.','Et une stèle ne répond qu\'à celui qui porte les bons badges. C\'est pour ça que la Guilde existe. Enfin, pour ça et pour la soupe.','Deux Champions par région, une pierre sauvage, un Monarque. Tu connais la règle. Va leur montrer.'],
6:['Assieds-toi, il faut que je te parle. Les Champions m\'ont écrit, tous la même semaine.','Les cristaux ne tombent pas au hasard. Chaque fois, la veille, on a vu passer quelqu\'un. Poli. Casquette bleu nuit.','Je ne sais pas qui c\'est. Mais il connaît nos stèles mieux que nous. Monte au Mont Braisier, et garde les yeux ouverts.'],
9:['Il n\'y a que deux personnes en Orvane avec cet insigne. L\'autre, c\'est moi.','Frédo dit que la faille est juste au-dessus de chez lui. Après les Terres Gelées, il ne restera qu\'un Monarque, celui que personne n\'a jamais pu suivre. Puis les Colonnes Lances.','Quand tu y seras, la Guilde ne te laissera pas {seul|seule} là-haut. Promis.']};
/* ---- reveiller une stele ---- */
async function lumS(r,i){const q=posS(r,i),g=STL[r].g,S=ETS[r][i];G.camO={x:q[0],z:q[1]+.4,d:9.6,p:.30,y:1.5,yaw:.95};await wait(.9);AU.s('stele');const y=WORLD.ground(q[0],q[1]);await anim(1.7,u=>{S.v=u;const a=u*26;for(let k=0;k<2;k++)part({x:q[0]+Math.cos(a+k*3.14)*1.0,y:y+.2+u*2.4,z:q[1]+Math.sin(a+k*3.14)*.8,vy:rnd(.4,1.2),s:.14,s1:.02,c:g,l:1.3})});S.v=1;R.flashC=g.map(v=>Math.min(1,v*.6+.3));R.flash=.4;AU.s('victoire');for(let k=0;k<26;k++){const a=rnd(TAU);part({x:q[0],y:y+2.6,z:q[1],vx:Math.cos(a)*rnd(1,3),vy:rnd(.5,3),vz:Math.sin(a)*rnd(.5,2),g:2.4,s:.12,s1:.02,c:g,l:1.4})}await anim(.6,u=>R.flash=.4*(1-u))}
async function voileS(r){const S=STORY[r],m=S.mons?[S.mons.x,S.mons.z]:[80,42],k=STL[r];await fade(1,.35);G.camO={x:m[0],z:m[1]+2,d:19,p:.34,y:2.4,yaw:0};G.voile=1;await wait(.35);await fade(0,.6);AU.s('brume');await wait(1.2);AU.s('stele');shake(.35);await anim(2.2,u=>{G.voile=1-u;if(rnd()<.7)part({x:m[0]+rnd(-9,9),y:hy(m[0],m[1])+rnd(0,4),z:m[1]+rnd(-5,6),vy:rnd(1,3),s:.16,s1:.02,c:k.g,l:1.8})});G.voile=0;if(S.mons){AU.cri(S.mons.sp);await wait(.9)}await wait(.5);await fade(1,.3);G.camO=null;R.cam.tx=G.p.x;R.cam.tz=G.p.z;await wait(.2);await fade(0,.5)}
async function reveilS(r,i){const q=STL[r].s[i],d=STORY[r].n.split(',')[0];G.mode='cine';G.mt=0;const p=posS(r,i);G.p.dir=dirOf(p[0]-G.p.x,p[1]-G.p.z);
 const lis=async()=>{AU.s('stele');await DLG.say(null,q.n,[q.tx])};
 if(eveil(r,i)){await lis();G.mode='world';G.lock=.4;return}
 if(stp(r)<IDS[r]){await DLG.say(null,q.n,['La pierre est froide, et couverte de brume.',`Elle s'éveillera quand ${d} te fera confiance.`]);G.mode='world';G.lock=.4;return}
 if(manque(r,i)){const V=VC[r],n=V.n.split(',')[0],b=BDG.find(z=>z[1]===n)[0];await DLG.say(null,q.n,[`Un creux dans la pierre a la forme d'un badge. Le ${b}.`,`Il faut battre ${n}. Son terrain est ici : ${V.lieu}.`]);G.mode='world';G.lock=.4;hud();return}
 if(q.k==='garde'){if(!enForme()){toast('Tes Pokémon ont besoin de repos.');G.mode='world';G.lock=.4;return}const c=await choose(`${q.n} : quelque chose la garde, niveau ${nivS(q.sp,q.lv)}`,['Approcher','Me préparer encore']);if(c){G.mode='world';G.lock=.4;return}AU.s('brume');await DLG.say(null,null,[`Un ${SP[q.sp].n} aux yeux violets se dresse devant la pierre. Un éclat de cristal est planté dans son dos.`]);const w=await battle({foes:[mkC(q.sp,q.lv,{hpx:1.55})],wild:1,mono:1,boss:1,x:p[0],z:p[1]+2.4});if(w!=='win'){hud();return}G.mode='cine';await DLG.say(null,null,[`Le cristal tombe en poussière. ${SP[q.sp].n} secoue la tête, te regarde, et s'en va sans bruit.`])}
 else if(q.k==='chef')await DLG.say(null,q.n,[STORY[r].badge?`Tu poses le ${STORY[r].badge} contre la pierre. Elle le reconnaît.`:`La pierre reconnaît celui que ${d} a laissé passer.`]);
 else await DLG.say(null,q.n,[`Le ${BDG.find(z=>z[1]===VC[r].n.split(',')[0])[0]} entre dans le creux, juste comme il faut.`]);
 /* on enregistre d'abord : fermer le jeu pendant la scene ne fait rien perdre */
 G.L.si|=1<<i;const der=(G.L.si&7)===7;save();try{await lumS(r,i);G.camO=null;await lis();if(!der){const n=[0,1,2].filter(k=>G.L.si>>k&1).length;floatTop(`${q.n} éveillée (${n}/3)`,1)}else{floatTop('Les trois stèles brillent',1);if(stp(r)===IDS[r])avance(r);await voileS(r);toast(`Le voile se lève ${STL[r].l}.`,4200);if(r==='temple')gensT()}}finally{G.camO=null;G.voile=0}
 ETS[r][i].v=1;if(der&&stp(r)===IDS[r])avance(r);hud();save();G.mode='world';G.lock=.4}
const verifS=verif;verif=function(dt){verifS(dt);const s=cur();if(s&&s.t==='stl'&&(G.L.si&7)===7&&G.mode==='world')avance()};
const fnS=findNear;findNear=function(){fnS();const r=WORLD.id;if(WORLD.int||!STL[r]||G.ep||G.cc||G.sa||G.po||G.mt&&G.vol||near&&!/^(Caresser|Surfer|Ramasser|Cueillir|Extraire)/.test(near.t))return;const p=G.p;for(let i=0;i<3;i++){const q=posS(r,i),d=Math.hypot(q[0]-p.x,q[1]-p.z);if(d<2.5){near={x:q[0],z:q[1],t:eveil(r,i)?'Relire la stèle':stp(r)===IDS[r]&&!manque(r,i)?'Réveiller la stèle':'Observer la stèle',f:()=>reveilS(r,i)};return}}};
/* ---- la Guilde au pied du temple ---- */
const AMIS=[['sorbe','Erika',-3.5,.1,'Les fleurs poussent même ici, entre deux dalles. C\'est bon signe.'],['basile','Ondine',3.7,-.3,'Moi, j\'aurais mis moins de marches et plus d\'eau. Allez, fonce !'],['aldric','Pierre',-1.9,-1.8,'Cette pierre est plus vieille que tout ce que j\'ai touché. Elle te fait confiance.'],['mortimer','Mortimer',2.0,-1.9,'Je les vois, tous les deux, là-haut. Ils ont peur. Comme mon marais.']];
function gensT(){const s=stp('temple'),ok=WORLD.id==='temple'&&!WORLD.int&&s>IDS.temple+1&&s<STORY.temple.steps.length-1;const la=G.npc.filter(n=>n.gdt);if(!ok){la.forEach(oteG);return}if(la.length)return;const P=STORY.temple.steps[IDS.temple+2].p;
 poseG({k:'goyah',n:'Goyah, Maître de la Guilde',x:P[0],z:P[1],dir:.5,gdt:1,fx:n=>scene(n,async S=>{const c=cur('temple');if(c&&c.who==='goyah'){await S(c.tx);if(nBdg()>=12&&!GU().rw[12]){GU().rw[12]=1;AU.s('capture');floatTop('Rang Platine : '+give(RWG[12][0])+', '+donneObj(RWG[12][1]),1)}healAll();AU.s('soin');floatTop('Ton équipe est soignée',1);avance('temple')}else if(c&&c.t==='lac'&&nLac()<3)await S([`${butLac()[0]}. On tient, prends ton temps. Enfin, pas trop.`]);else await S(['On tient. Va, et ne regarde pas en bas. Enfin si, un peu, c\'est joli.'])})});
 for(const[k,n,dx,dz,t]of AMIS)poseG({k,n,x:P[0]+dx,z:P[1]+dz,dir:rnd(-.4,.4),gdt:1,fx:n=>scene(n,async S=>{await S([t])})})}
const mkNpcS=mkNpc;mkNpc=function(){mkNpcS();gensT()};
/* ---- un badge se donne des que le Champion est battu ---- */
const avanceS=avance;avance=function(r=WORLD.id){avanceS(r);if(r==='temple')gensT()};
/* ---- a l'ecran : lueur, voile, cartes ---- */
const tickS=tickL;tickL=function(dt){tickS(dt);const r=WORLD.id;if(WORLD.int||!STL[r])return;const c=R.cam,g=STL[r].g;for(let i=0;i<3;i++){const e=eveil(r,i),S=ETS[r][i];if(G.mode!=='cine')S.v=e?1:0;const q=posS(r,i),d=Math.hypot(q[0]-c.tx,q[1]-c.tz);if(d>26)continue;if(S.v>.3&&rnd()<dt*5)part({x:q[0]+rnd(-.6,.6),y:WORLD.ground(q[0],q[1])+rnd(.3,2.4),z:q[1]+rnd(-.2,.5),vy:rnd(.2,.6),s:.07,s1:.01,c:g,l:rnd(1,2)});else if(!e&&rnd()<dt*3)part({x:q[0]+rnd(-1,1),y:WORLD.ground(q[0],q[1])+rnd(.1,1.2),z:q[1]+rnd(-.3,.7),vx:rnd(-.2,.2),s:.5,s1:1.1,k:5,a:.22,c:[.55,.55,.7],l:rnd(1.5,3)})}
 const v=G.voile!==undefined&&G.voile>0?G.voile:stp(r)<=IDS[r]&&!G.camO?1:0;if(v){const m=STORY[r].mons?[STORY[r].mons.x,STORY[r].mons.z]:[80,40];if(Math.hypot(m[0]-c.tx,m[1]-c.tz)<34){const n=dt*62*v;for(let k=n;k>0;k--)if(k>=1||rnd()<k)part({x:m[0]+rnd(-9,9),y:hy(m[0],m[1])+rnd(.3,3.2),z:m[1]+rnd(-4,7),vx:rnd(-.6,.6),s:rnd(2.2,3.9),c:V3.mix((FR.D?FR.D.fog:[.6,.6,.7]).map(q=>q*1.15+.06),g.map(q=>q*.5),.35),k:5,a:.55,l:rnd(2.5,4.5),r:rnd(6),vr:rnd(-.2,.2)})}}};
const compS=compose;compose=function(){compS();const r=WORLD.id;if(WORLD.int||!STL[r])return;for(let i=0;i<3;i++){const v=ETS[r][i].v;if(v<.05)continue;const q=posS(r,i);FR.pl.push({x:q[0],y:WORLD.ground(q[0],q[1])+2.2,z:q[1]+.9,r:6,c:STL[r].g.map(k=>k*v*.8)})}};
const aVoir=r=>STL[r]&&stp(r)===IDS[r]?[0,1,2].filter(i=>!eveil(r,i)):[];
const miniS=drawMini;drawMini=function(){miniS();if(WORLD.int)return;const L=aVoir(WORLD.id);if(!L.length)return;const c=$('#mini'),x=c.getContext('2d'),s=c.width,a=R.cam.yaw;for(const i of L){const q=posS(WORLD.id,i),dx=(q[0]-G.p.x)*4,dy=(q[1]-G.p.z)*4;let X=dx*Math.cos(a)-dy*Math.sin(a),Y=dx*Math.sin(a)+dy*Math.cos(a);const d=Math.hypot(X,Y),m=s/2-14;if(d>m){X*=m/d;Y*=m/d}losange(x,s/2+X,s/2+Y,5.5,manque(WORLD.id,i)?'#8aa6a4':'#55e6cf')}};
const menuS=drawMenu;drawMenu=function(){menuS();if(tab!=='carte')return;const W=DEH?DEH.W||WORLD:WORLD,c=$('#bigmap');if(!c||!STL[W.id])return;for(const i of aVoir(W.id)){const q=posS(W.id,i);if(q)losange(c.getContext('2d'),q[0]*6,q[1]*6,11,manque(W.id,i)?'#8aa6a4':'#55e6cf')}};
/* ---- anciennes parties : deux etapes de plus dans l'histoire ---- */
function migS(o){if(!o||!o.L||o.L.sv>=18)return o;const s=o.L.st||(o.L.st={});if(!(o.L.sv>=14)){for(const r of['marais','cote','volcan','gel'])if(s[r]>6)s[r]=8;const t=s.temple||0;if(t>4)s.temple=7;else if(t===4)s.temple=6;else if(t===3)s.temple=5}
 /* V00.17 : l'etape des trois gardiens s'ajoute avant Dialga */if(!(o.L.sv>=17)&&s.temple>4)s.temple++;
 /* V00.18 : la Rocket s'ajoute juste apres les steles */for(const r of['marais','cote','volcan','gel'])if(s[r]>7)s[r]++;if(s.temple>2)s.temple++;
 /* le temple deja repare a moitie : les steles y sont forcement levees */o.L.sv=18;return o}
G.L.sv=18;const loadS=load;load=function(o){loadS(migS(o));G.L.sv=18};const peekS=peek;peek=function(){return migS(peekS())};
