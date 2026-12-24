// node test/film.js intro|fin|titre [w h]
(async()=>{const[,,q,w,h]=process.argv;const T=await require('./h.js')({vp:{width:+w||960,height:+h||540}});const{ev,b,p}=T;const out=[];const{execSync}=require('child_process');
const snap=async n=>{await p.evaluate(()=>{render=RR;tick(1/60)});await p.screenshot({path:'/tmp/'+n+'.jpg',type:'jpeg',quality:80,timeout:120000});out.push(n)};
await ev(()=>{window.pret=async()=>{for(let i=0;i<12;i++)await new Promise(r=>setTimeout(r,60))}});
if(q==='titre'){await ev(()=>sim(4));await ev(()=>pret());await snap('f0')}else{await ev(()=>{render=RR;tick(1/60)});
await ev(q=>{window.FINI=0;const E={team:[mkC('p6',72),mkC('p25',70,{sh:1}),mkC('p149',71),mkC('p131',69),mkC('p448',70),mkC('p282',70)],own:Object.fromEntries(ORDER.slice(0,212).map(s=>[s,1])),played:16320,L:{cnt:{c:341}}};document.querySelector('#title').hidden=true;(q==='fin'?jouerFin(E):jouerIntro()).then(r=>FINI=r?1:2)},q);await ev(()=>pret());
const L=await ev(()=>CI.L.map(s=>s.d));const F=q==='fin'?[.3,.75]:[.45,.85];for(let i=0;i<L.length;i++)for(const f of L[i]<2?[.6]:i===L.length-1&&q==='fin'?[.05,.25,.45,.62,.85]:F){const r=await ev(([i,f])=>until(()=>CI.i===i&&CI.t>=CI.sh.d*f,60),[i,f]);if(r<0)console.log('jamais',i,f);await snap('f'+out.length)}
await ev(()=>until(()=>FINI,60));console.log('fini',await ev(()=>[FINI,CI.on,LIGHTS.length,PT.length]))}
console.log(out.length,'images, erreurs',T.errs.length);await b.close()})();
