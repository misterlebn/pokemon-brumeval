/* ================= V00.20 : objets d'evolution. Pierres : a tout niveau. Evolutions par echange : niveau 40, avec le Fil de Liaison ou l'objet propre au Pokemon ================= */
const FILN=40,
/* cle : [nom, prix, etoiles, famille p(ierre) ou r(are), niveau minimum, [[de, vers]...]] */
OBEV={
feu:['Pierre Feu',2500,1,'p',1,[[37,38],[58,59],[133,136]]],
eau:['Pierre Eau',2500,1,'p',1,[[61,62],[90,91],[120,121],[133,134],[271,272]]],
foudre:['Pierre Foudre',2500,1,'p',1,[[25,26],[133,135]]],
plante:['Pierre Plante',2500,1,'p',1,[[44,45],[70,71],[102,103],[274,275],[133,470]]],
lune:['Pierre Lune',2500,1,'p',1,[[30,31],[33,34],[35,36],[39,40],[300,301]]],
soleil:['Pierre Soleil',2500,1,'p',1,[[44,182],[191,192]]],
glace:['Pierre Glace',3500,2,'p',1,[[133,471]]],
nuit:['Pierre Nuit',3500,2,'p',1,[[198,430],[200,429]]],
pecl:['Pierre Éclat',3500,2,'p',1,[[176,468],[315,407]]],
aube:['Pierre Aube',3500,2,'p',1,[[281,475],[361,478]]],
fil:['Fil de Liaison',8000,3,'r',FILN,[[64,65],[67,68],[75,76],[93,94]]],
electr:['Électriseur',8000,3,'r',FILN,[[125,466]]],
magmar:['Magmariseur',8000,3,'r',FILN,[[126,467]]],
protec:['Protecteur',8000,3,'r',FILN,[[112,464]]],
amelio:['Améliorator',8000,3,'r',FILN,[[137,233]]],
cd:['CD Douteux',8000,3,'r',FILN,[[233,474]]],
metal:['Peau Métal',8000,3,'r',FILN,[[95,208],[123,212]]],
roche:['Roche Royale',8000,3,'r',FILN,[[61,186],[79,199]]],
draco:['Écaille Draco',8000,3,'r',FILN,[[117,230]]],
belec:['Bel\'Écaille',8000,3,'r',FILN,[[349,350]]],
tissu:['Tissu Fauche',8000,3,'r',FILN,[[356,477]]],
dento:['Dent Océan',8000,3,'r',FILN,[[366,367]]],
ecailo:['Écaille Océan',8000,3,'r',FILN,[[366,368]]],
griffe:['Griffe Rasoir',5000,2,'r',1,[[215,461]]],
croc:['Croc Rasoir',5000,2,'r',1,[[207,472]]]};
/* SP[x].obe : liste [objet, forme, niveau]. Ces formes sortent de l'evolution par niveau */
for(const k in OBEV){NOMI[k]=OBEV[k][0];for(const[a,b]of OBEV[k][5]){const S=SP['p'+a];(S.obe=S.obe||[]).push([k,'p'+b,OBEV[k][4]])}}
for(const p of ORDER){const S=SP[p];if(!S.obe)continue;S.fil=S.obe.map(o=>o[1]);const R=S.evo?[].concat(S.evo[1]).filter(q=>!S.fil.includes(q)):[];/* br : plusieurs voies, le joueur choisit dans le menu */if(R.length){S.evo=[S.evo[0],R.length>1?R:R[0]];S.br=1}else delete S.evo}
/* la tache « Faire evoluer » reste valable pour eux */
const tachF=taches;taches=function(sp){const T=tachF(sp),s=SP[sp];if(s.obe&&!s.evo&&!s.leg)T.push(['e','Faire évoluer',[1],2]);return T};
function lier(c,q){const o=(SP[c.sp].obe||[]).find(o=>o[1]===q);if(!o||c.lv<o[2]||bn(o[0])<1)return false;bs(o[0],-1);const h=maxHp(c)-c.hp;floatTop(`${NOMI[o[0]]} : ${SP[c.sp].n} évolue en ${SP[q].n} !`,1);rs(c.sp,'e');c.sp=q;c.hp=c.hp<=0?0:Math.max(1,maxHp(c)-h);c.me=[...new Set([...(c.me||[]),...c.mv])];G.own[q]=G.seen[q]=1;onEvo(q);AU.s('evo');save();return true}
const besO=o=>`${NOMI[o[0]]}${o[2]>1?`, niveau ${o[2]}`:''}`;
const menuF=drawMenu;drawMenu=function(){menuF();const b=document.querySelector('#menu');
 if(tab==='atelier'){const L=Object.keys(OBEV).filter(k=>bn(k)>0),h=b.querySelector('h3');if(h&&L.length)h.nextElementSibling.insertAdjacentHTML('afterend',`<h3 style="margin-top:22px">Objets d'évolution</h3><div class="row">${L.map(k=>`<span class="mat">${NOMI[k]} <b>${bn(k)}</b></span>`).join('')}</div><p>À utiliser dans l'onglet Équipe, sur la fiche du Pokémon.</p>`);return}
 if(tab!=='equipe')return;const c=[...G.team,...G.box].find(c=>c.id===selC),row=b.querySelector('.fiche .row');if(!c||!row||!SP[c.sp].obe)return;const L=SP[c.sp].obe,non=[];
 for(const o of L){if(c.lv>=o[2]&&bn(o[0])){const x=document.createElement('button');x.textContent=`${NOMI[o[0]]} (${bn(o[0])}) : évoluer en ${SP[o[1]].n}`;x.onclick=()=>{lier(c,o[1]);hud();drawMenu()};row.append(x)}else non.push(besO(o))}
 if(non.length)row.insertAdjacentHTML('afterend',`<p class="obev">${non.length<L.length?'Évolue aussi avec':'Évolue avec'} : ${non.join(' ; ')}.</p>`)};
const ficF=fiche;fiche=function(s){const r=ficF(s),o=SP[s].obe;return o&&(G.seen[s]||G.own[s])?r.replace('</small>',`. Évolue avec : ${o.map(besO).join(' ; ')}</small>`):r};
/* boutique : un rayon de plus. Le nom d'un Pokemon de l'equipe qui peut s'en servir est indique */
document.head.insertAdjacentHTML('beforeend','<style>#cho{max-height:calc(100vh - 52px);overflow-y:auto}</style>');
async function rayonEv(){for(;;){const f=await choose(`Tu as ${G.L.money} ₽`,['Pierres d\'évolution','Objets rares','Retour']);if(f===2)return;const F=f?'r':'p';for(;;){const L=Object.keys(OBEV).filter(k=>OBEV[k][3]===F&&rnk()>=OBEV[k][2]);if(!L.length){toast(`Ce rayon ouvre à ${F==='p'?1:2} étoile${F==='p'?'':'s'} de recherche.`);break}
 const i=await choose(`Tu as ${G.L.money} ₽`,[...L.map(k=>{const q=[...G.team,...G.box].find(c=>(SP[c.sp].obe||[]).some(o=>o[0]===k));return`${NOMI[k]} : ${OBEV[k][1]} ₽${bn(k)?` (${bn(k)} en poche)`:''}${q?`, pour ${SP[q.sp].n}`:''}`}),'Retour']);if(i>=L.length)break;const k=L[i];if(G.L.money<OBEV[k][1]){AU.s('non');toast('Pas assez d\'argent.')}else{G.L.money-=OBEV[k][1];bs(k,1);AU.s('capture');floatTop('+1 '+NOMI[k])}hud()}}}
/* gisements : une pierre de temps en temps, selon la region */
const PIR={clairval:['lune','plante','foudre'],marais:['nuit','eau','plante'],cote:['eau','soleil','foudre'],volcan:['feu','soleil','nuit'],gel:['glace','aube','lune'],temple:['pecl','aube','feu']};
const cueP=cueillir;cueillir=function(n){const d=nodK()[n.i];cueP(n);if(!d&&nodK()[n.i]&&n.t==='fer'&&rnd()<.15){const k=pick(PIR[WORLD.id]||PIR.clairval);bs(k,1);AU.s('capture');floatTop('Dans la roche : '+NOMI[k]+' !',1);hud()}};
