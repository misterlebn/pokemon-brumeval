(async()=>{const T=await require('./h.js')();console.log(await T.ev(()=>{const o=[];const wild={};for(const k in BIO){const B=BIO[k];for(const[l,t]of[[B.j,'j'],[B.u,'n']])for(const q of l)(wild[q[0]]=wild[q[0]]||[]).push(B.r+'/'+k+'/'+t+'/'+B.lv)}
const used={};for(const k in REG)for(const c of [])0;
const pre=s=>ORDER.filter(q=>SP[q].evo&&[].concat(SP[q].evo[1]).includes(s));const ob=(s,d=0)=>!!wild[s]||d<4&&pre(s).some(q=>ob(q,d+1));
for(const m of MIS){const s=m.g.c||m.g.b;if(s)o.push(m.r+' '+m.n+' '+SP[s].n+' sauvage:'+(wild[s]||[]).slice(0,3).join(' ')+' | '+(m.g.b&&!wild[s]?'!!! ':'')+(ob(s)?'ok':'IMPOSSIBLE'))}
for(const r in STORY)for(const s of STORY[r].steps)if(s.sp&&s.t==='catch')for(const q of s.sp)o.push('HIST '+r+' '+q+' '+(wild[q]||'AUCUN'));
const all=ORDER.filter(s=>!ob(s)&&!Object.values(LEGS).flat(1).some(l=>'p'+l[0]===s));o.push('introuvables '+all.map(s=>SP[s].n));
let acc=0,seen=new Set;for(const r of ORD){for(const s in wild)if(wild[s].some(w=>w.startsWith(r+'/')))seen.add(s);const S=STORY[r];o.push(r+' especes sauvages cumulées '+seen.size+' rang requis suivant '+(S?RANG[S.rang]:0))}return o.join('\n')}));await T.b.close()})();
