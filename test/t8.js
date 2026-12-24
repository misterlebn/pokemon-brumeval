(async()=>{const T=await require('./h.js')({vp:{width:960,height:540}});const{p,ev,shot,b}=T;const K=async(k,s=.3)=>{await p.keyboard.down(k);await ev(s=>sim(s),s);await p.keyboard.up(k);await ev(()=>sim(.12))};const st=()=>ev(()=>JSON.stringify([G.mode,+G.p.x.toFixed(1),+G.p.z.toFixed(1),near&&near.t,DLG.on,!!CHO,BT.menu&&document.activeElement.textContent]));
await ev(()=>sim(.3));await K('Enter');await ev(()=>sim(3.5));console.log('titre entree',await st());
await K('KeyA',.55);await K('KeyW',.1);console.log('marche',await st()); // KeyA=Q azerty, KeyW=Z
await K('Space');console.log('parler',await st());for(let i=0;i<9;i++)await K('Space',.1);console.log('fin dialogue',await st());
await K('KeyD',1.5);console.log(await st());await K('Space');for(let i=0;i<3;i++)await K('Space',.1);console.log('choix',await st());
await K('ArrowDown',.1);await K('ArrowUp',.1);await K('Space',1.2);for(let i=0;i<16;i++)await K('Space',.1);console.log('compagnon',await st(),await ev(()=>G.team.map(c=>c.sp)+''));
await ev(async()=>{battle({foes:[mkC('p187',3)],wild:1,x:60,z:101});await until(()=>BT.menu)});console.log('combat',await st());
await K('ArrowDown',.1);console.log('bas',await st());await K('ArrowRight',.1);console.log('droite',await st());await K('ArrowUp',.1);console.log('haut',await st());await K('Space',.1);console.log('attaques',await st());await K('ArrowRight',.1);await K('Space',.1);
console.log('qte',await ev(async()=>{const t=await until(()=>QTE.on,6);await until(()=>QTE.t/QTE.d>.77,5,1/120);return t}));await p.keyboard.press('Space');console.log(await ev(()=>[...document.querySelectorAll('.flo')].map(e=>e.textContent).join()));
console.log(await ev(async()=>{G.opt.auto=true;let n=0;while(BT.on&&n++<40){await until(()=>BT.menu||!BT.on,30);if(!BT.on)break;BT.menu[0].click();await sim(.1)}await sim(1);return JSON.stringify([G.mode,G.team,localStorage.getItem('brumevalPkm1').length])}));
await K('Tab');console.log('menu',await st());await K('Escape');console.log('ferme',await st());
await b.close();console.log('erreurs',T.errs.length)})();
