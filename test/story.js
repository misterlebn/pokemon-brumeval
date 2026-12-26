(async()=>{const T=await require('./h.js')();const{ev,b,p}=T;await p.evaluate('('+require('./bot.js').toString().replace('module.exports=','')+')()');
await p.evaluate('('+require('./ep.js').toString()+')()');await ev(()=>{G.opt.auto=true;window.at=async(x,z)=>{poser(x,z);G.p.mv=0;G.lock=0;G.grace=99;await sim(.12)};window.use=async(re)=>{findNear();if(!near||!re.test(near.t)){BOT.log.push('PAS '+re+' -> '+(near&&near.t)+' '+goal()[0]);return false}G.lock=0;interact();await run(()=>G.mode==='world'&&!DLG.on&&!CHO,900);return true};document.querySelector('#bn').click()});
await ev(()=>sim(3.6));
const L=await ev(async()=>{const out=[];let last='',same=0;const lvl=l=>{G.baies=Math.max(G.baies,8);for(const c of G.team){c.lv=Math.max(c.lv,l);for(let e;(e=SP[c.sp].evo)&&c.lv>=e[0];)c.sp=[].concat(e[1])[0];c.hp=maxHp(c)}};
for(let it=0;it<140;it++){const g=goal();const key=g[0]+WORLD.id;if(key===last){if(++same>4){out.push('BLOQUE '+key+' '+G.mode+JSON.stringify(G.p));break}}else{same=0;out.push(it+' ['+WORLD.id+'] '+g[0]+(g[1]?'':' (sans repère)')+'  t='+G.played.toFixed(0))}last=key;
 if(G.mode!=='world')await run(()=>G.mode==='world',60);
 if(/étoile de recherche/.test(g[0])){G.L.rp+=400;continue}
 if(/Pokédex/.test(g[0]))break;
 let r=ORD.find(q=>!fini(q)),s=r&&r!=='clairval'?cur(r):null;if(G.team.length===1)G.team.push(mkC('p43',9));if(G.team.length){lvl(({clairval:24,marais:36,cote:48,volcan:60,gel:72,temple:80})[r||'temple']);healAll()}
 const W=s&&s.t==='fin'||!G.L.ch?'clairval':r;if(WORLD.id!==W){await goRegion(W);G.grace=99;continue}
 if(!G.f.starter&&G.f.intro){await at(g[1][0]+1,g[1][1]);await use(/Observer/);continue}
 if(s&&s.t==='catch'){for(const sp of s.sp)recu(mkC(sp,20),0);G.team.length=Math.min(G.team.length,6);await sim(1);continue}
 if(s&&s.t==='items'){for(const k in s.need)bs(k,s.need[k])}
 if(s&&s.t==='baron'){onBeat(mkC('p130',40,{al:1}));await sim(1);continue}
 if(s&&s.t==='ep'){const d=depEp(s);await at(d[0]+.6,d[1]+.6);findNear();if(!near||near.t!==s.pr){out.push('DEPART '+(near&&near.t));continue}G.lock=0;interact();await sim(.1);const x=await fait();if(x!==true)out.push('EPREUVE '+s.k+' '+x+' '+BOT.why);await run(()=>G.mode==='world'&&!DLG.on,60);continue}
 if(!g[1])continue;await at(g[1][0]+(s&&(s.t==='boss'||s.t==='leg')?0:.9),g[1][1]+(s&&s.t==='boss'?4:1));if(G.mode!=='world')continue;await use(/./);}
out.push(...BOT.log,'st '+JSON.stringify(G.L.st)+' mounts '+JSON.stringify(G.L.mounts)+' rp '+G.L.rp+' ₽'+G.L.money+' joué '+G.played.toFixed(0)+'s fin visible? '+!document.querySelector('#fin').hidden);return out});
console.log(L.join('\n'));await b.close();console.log('erreurs',T.errs.length)})();
