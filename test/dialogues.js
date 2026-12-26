(async()=>{const T=await require('./h.js')({vp:{width:320,height:180}});const{ev,p}=T;await p.evaluate('('+require('./bot.js').toString().replace('module.exports=','')+')()');
await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(3);render=()=>{};AU.s=()=>{};AU.cri=()=>{};
 window.VU=[];const say0=DLG.say;window.CUR=null;DLG.say=async(a,b,c)=>{CUR&&CUR.t.push(...[].concat(c).map(x=>tx?tx(String(x)):String(x)));return};
 battle=async o=>{CUR&&(CUR.b=o.foes.map(c=>[c.sp,c.lv]));return'lose'};BOT.ch=()=>document.querySelectorAll('#cho button').length-1;G.opt.auto=true;});
const etapes=[['debut',{},{intro:1,starter:'p4',o2:1}],['milieu',{marais:3,cote:3,volcan:3,gel:3,temple:0},{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1}],['fin',{marais:8,cote:8,volcan:8,gel:8,temple:7},{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1}]];
for(const[nom,st,f]of etapes)for(const r of['clairval','marais','cote','volcan','gel','temple']){if(nom==='debut'&&r!=='clairval')continue;
 const o=await ev(async([st,f,r])=>{G.L.st=st;G.f=Object.assign({},f);if(f.foret){WORLD.fogWall=false;G.L.ch=1}G.team=[mkC('p6',60),mkC('p9',60)];G.L.rp=9000;await goRegion(r);await run(()=>G.mode==="world",60);await sim(1);const L=[];
  const parle=async(n,ou)=>{CUR={n:n.n||n.k,k:n.k,ou,x:Math.round(n.x),z:Math.round(n.z),t:[]};G.mode='world';G.lock=0;let fini=0,er='';Promise.resolve().then(()=>talk(n)).then(()=>fini=1,e=>{fini=1;er=e.message});await run(()=>fini,60);CUR.er=er||(fini?'':'PAS FINI');G.mode='world';G.camO=null;L.push(CUR);CUR=null;if(WORLD.id!==r)er='region'};
  for(const n of [...G.npc])await parle(n,'dehors');
  return L},[st,f,r]);
 for(const c of o){const v=c.t.filter(x=>x&&x.trim()&&!/undefined|null|NaN|\[object/.test(x));const ko=!v.length||v.length!==c.t.length||c.er;if(ko)console.log('KO',nom,r,JSON.stringify(c).slice(0,300))}
 console.log(nom,r,o.length,'personnages, muets',o.filter(c=>!c.t.length).length,' textes identiques',(()=>{const m={};for(const c of o){const k=c.t.join('|');(m[k]=m[k]||[]).push(c.n)}return Object.entries(m).filter(([k,a])=>k&&a.length>1).map(([k,a])=>a.join('+')+' : '+k.slice(0,70)).slice(0,6)})());}
console.log(T.errs.slice(0,5));await T.b.close()})()
