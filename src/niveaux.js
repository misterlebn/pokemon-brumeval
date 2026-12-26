/* ================= V00.15 : les niveaux qui comptent. Chaque grand combat a un niveau plancher, celui de l'histoire ;
   si l'equipe est deja au-dessus, l'adversaire monte avec elle et garde un peu d'avance ================= */
const CHAMPS=/^(sorbe|basile|aldric|mortimer|jeannine|jasmine|inezia|auguste|bardane|fredo|sandra|peter|carolina|goyah)$/;
const MAJEURS=/^p(150|249|250|38[2-6]|48[3-7]|49[1-3])$/,MONST=()=>Object.values(STORY).map(S=>S.mons&&S.mons.sp);
/* le niveau de l'equipe : la moyenne de ses trois meilleurs, sans tomber trop loin du premier */
function nivEq(){const L=G.team.map(c=>c.lv).sort((a,b)=>b-a);if(!L.length)return 5;const t=L.slice(0,3);return Math.round(Math.max(t.reduce((a,b)=>a+b)/t.length,L[0]-4))}
/* l'avance de chacun, et de combien il peut monter au plus */
const avNT=k=>/^(sorbe|basile|aldric)$/.test(k||'')?[1,9]:CHAMPS.test(k||'')?[2,9]:k==='silver'?[1,9]:[-1,6];
const avNS=sp=>sp==='p245'?[1,6]:SP[sp]&&SP[sp].leg?[MAJEURS.test(sp)?4:3,24]:MONST().includes(sp)?[3,10]:[1,8];
const monte_=(m,[a,max])=>m<9||m>=100?0:cl(nivEq()+a-m,0,Math.min(max,100-m));
const nivT=(k,T)=>{const m=Math.max(...T.map(t=>t[1]));return m+monte_(m,avNT(k))},nivS=(sp,lv)=>lv+monte_(lv,avNS(sp));
function hausse(L,d){if(d<=0)return;for(const c of L){c.lv=Math.min(100,c.lv+d);c.mv=bons(c.sp,c.lv);c.hp=maxHp(c)}}
const battleN=battle;battle=function(o){const L=o.foes||[],t=o.tr;if(L.length&&!o.niv&&!(t&&t.tour===1)){const m=Math.max(...L.map(c=>c.lv));if(t)hausse(L,monte_(m,avNT(t.k)));else if(o.boss||o.mono)hausse(L,monte_(m,avNS(L[0].sp)))}return battleN(o)};
