/* ================= V00.19 : Fil de Liaison. Les Pokemon qui evoluent par echange evoluent avec cet objet, a partir du niveau 40 ================= */
const FILN=40,FILE_={61:[186],64:[65],67:[68],75:[76],79:[199],93:[94],95:[208],112:[464],117:[230],123:[212],125:[466],126:[467],137:[233],233:[474],349:[350],356:[477],366:[367,368]};
/* on retire ces formes de l'evolution par niveau ; les autres branches (Tartard, Flagadoss) ne changent pas */
for(const n in FILE_){const S=SP['p'+n],L=FILE_[n].map(q=>'p'+q),R=[].concat(S.evo[1]).filter(q=>!L.includes(q));S.fil=L;if(R.length)S.evo=[S.evo[0],R.length>1?R:R[0]];else delete S.evo}
NOMI.fil='Fil de Liaison';
/* la tache « Faire evoluer » reste valable pour eux */
const tachF=taches;taches=function(sp){const T=tachF(sp),s=SP[sp];if(s.fil&&!s.evo&&!s.leg)T.push(['e','Faire évoluer',[1],2]);return T};
function lier(c,q){if(c.lv<FILN||bn('fil')<1||!(SP[c.sp].fil||[]).includes(q))return false;bs('fil',-1);const h=maxHp(c)-c.hp;floatTop(`Le fil s'illumine : ${SP[c.sp].n} évolue en ${SP[q].n} !`,1);rs(c.sp,'e');c.sp=q;c.hp=c.hp<=0?0:Math.max(1,maxHp(c)-h);c.me=[...new Set([...(c.me||[]),...c.mv])];G.own[q]=G.seen[q]=1;onEvo(q);AU.s('evo');save();return true}
const menuF=drawMenu;drawMenu=function(){menuF();if(tab!=='equipe')return;const c=[...G.team,...G.box].find(c=>c.id===selC),row=document.querySelector('#menu .fiche .row');if(!c||!row||!SP[c.sp].fil)return;
 const add=(t,f)=>{const x=document.createElement('button');x.textContent=t;if(f)x.onclick=()=>{f();hud();drawMenu()};else{x.disabled=true;x.style.opacity=.6}row.append(x)},L=SP[c.sp].fil;
 if(c.lv<FILN)add(`Évolue avec un Fil de Liaison, au niveau ${FILN}`);else if(!bn('fil'))add('Il te faut un Fil de Liaison (boutique)');else for(const q of L)add(`Fil de Liaison (${bn('fil')}) : évoluer en ${SP[q].n}`,()=>lier(c,q))};
const ficF=fiche;fiche=function(s){const r=ficF(s);return SP[s].fil&&(G.seen[s]||G.own[s])?r.replace('</small>',`. Évolue avec un Fil de Liaison, au niveau ${FILN}</small>`):r};
