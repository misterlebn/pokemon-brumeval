module.exports=()=>{window.BOT={log:[],q:.5};
window.botStep=()=>{if(G.mode==='title')return;if(DLG.on){if(G.t-(BOT.d||0)>.05){BOT.d=G.t;DLG.next()}return}
 if(CHO&&G.t-CHO.t0>.1){const f=CHO.f;f(BOT.ch?BOT.ch():0);return}
 if(BT.menu&&!document.querySelector('#bmenu').hidden){const L=BT.menu,bs=L.map(b=>b.dataset.v);
  if(bs.includes('att')){const h=BT.A.c.hp/maxHp(BT.A.c);if(h<.35&&bs.includes('baie')){L[bs.indexOf('baie')].click();return}if(BOT.cap&&!BT.tr&&BT.E.c.hp/maxHp(BT.E.c)<.4&&bs.includes('acc')){L[bs.indexOf('acc')].click();return}
   if(h>0&&bs.includes('eq')&&!BOT.sw&&BOT.smart){const e=BT.E.c.sp,sc=c=>Math.max(...c.mv.map(k=>MV[k].p?MV[k].p*(MV[k].t?typeMul(MV[k].t,e):1)*(stab(MV[k].t,c.sp)?1.12:1):0))*statOf(c,1)*Math.min(1,.4+c.hp/maxHp(c))/Math.max(.7,Math.max(typ1(SP[e].t,SP[c.sp].t)*typ1(SP[e].t,SP[c.sp].t2),SP[e].t2?typ1(SP[e].t2,SP[c.sp].t)*typ1(SP[e].t2,SP[c.sp].t2):0));const best=G.team.filter(c=>c.hp>0).sort((a,b)=>sc(b)-sc(a))[0];if(best!==BT.A.c&&sc(best)>1.7*sc(BT.A.c)){BOT.sw=best.id;L[bs.indexOf('eq')].click();return}}
   BOT.sw=0;L[bs.indexOf('att')].click();return}
  if(L[0].classList.contains('tm')){let b=L[0];if(BOT.sw){b=L.find(x=>+x.dataset.v===BOT.sw)||b}b.click();return}
  const m=bs.map((k,i)=>[i,k==='x'?-1:MV[k].p&&facteur(BT.A,BT.E,MV[k],k,1).im?0:MV[k].p?MV[k].p*(MV[k].t?typeMul(MV[k].t,BT.E.c.sp):1)*(stab(MV[k].t,BT.A.c.sp)?1.12:1):1]).sort((a,b)=>b[1]-a[1])[0];BOT.sw=0;if(m[1]<=0){const x=L[bs.indexOf('x')];if(x&&bs.length>1&&!BOT.ret){BOT.ret=1;BOT.sw=(G.team.find(c=>c.hp>0&&c!==BT.A.c)||{}).id||0}else BOT.ret=0}else BOT.ret=0;L[m[0]].click();return}};
window.run=async(f,max=300,dt=1/30)=>{window.render=RL;render=RL;let t=0;while(t<max&&!f()){tick(dt);await fl(6);botStep();if(G.mode==='boss')botBoss(dt);t+=dt}render=RR;return t<max?+t.toFixed(1):-1};
window.botBoss=dt=>{const B=G.bo;if(!B)return;const p=G.p;G.joy=null;if(BOT.noDodge){lancer();return}
 BOT.bt=(BOT.bt||0)-dt;if(BOT.bt>0&&BOT.bd){G.joy=BOT.bd;}else{BOT.bt=.10+Math.random()*.12/(BOT.q||.5);const c=Math.cos(R.cam.yaw),s=Math.sin(R.cam.yaw);let best=null,bv=1e9;for(let k=-1;k<16;k++){const a=k/16*6.283,x=k<0?0:Math.sin(a),z=k<0?0:Math.cos(a);let v=0;for(const t of[.12,.35,.7])v+=B.peril(p.x+x*6*t,p.z+z*6*t,t)*(1.4-t);const dB=Math.hypot(p.x+x*4-B.x,p.z+z*4-B.z);v+=Math.abs(dB-6)*.02+(k<0?.02:0)+Math.random()*(.5-(BOT.q||.5)*.4);if(v<bv){bv=v;best=[x,z]}}
  BOT.bd=G.joy=best&&(best[0]||best[1])?{x:best[0]*c-best[1]*s,y:best[0]*s+best[1]*c}:null;if(bv>1.6&&B.rc<=0&&Math.random()<(BOT.q||.5)){if(best&&(best[0]||best[1]))p.dir=Math.atan2(best[0],best[1]);B.esq()}}
 if(Math.random()<.13)lancer()}};
