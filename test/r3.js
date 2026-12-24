(async()=>{const H=require('./h.js');let T=await H({vp:{width:1280,height:720}});let{ev,shot,b,p}=T;
const go=`window.go=async(x,z,tod,o={})=>{poser(x,z);G.p.dir=o.dir===undefined?3.1:o.dir;G.tod=tod;G.wild.length=0;G.grace=9;G.cd=o.cd||15.5;G.cp=o.cp||.56;G.cy=0;const c=R.cam;c.tx=G.p.x;c.tz=G.p.z;c.ty=hy(x,z)+1;for(let i=0;i<40;i++)spawnWild(1);G.fol.x=G.p.x+1.3;G.fol.z=G.p.z;await sim(3.2,1/20)}`;
const init=()=>ev(async()=>{document.querySelector('#bn').click();await sim(3.6);Object.assign(G.f,{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1});G.L.ch=1;G.L.rp=1200;G.L.inv.super=12;G.L.sel='super';G.L.money=4200;G.team=[mkC('p5',30),mkC('p25',31),mkC('p195',29)];G.grelots=20;G.baies=9;hud()});
await p.evaluate(go);await init();let i=0;const S=()=>shot('t'+i++);
await ev(async()=>{G.L.st={marais:7,cote:6};await goRegion('cote');await go(130,48,.5,{cd:24,cp:.36})});await S();
await ev(async()=>{const t=WORLD.TALL[1];await go(t[0],t[1]+t[2]+1.5,.4,{});G.p.dir=3.1;G.wild.length=0;for(const[x,z,sp,o]of[[-2,-5,'p279',{}],[2.4,-6,'p120',{sh:1}],[.4,-8.5,'p130',{al:1}]]){needS(sp+(o.sh?'s':''));G.wild.push(Object.assign({sp,lv:33,x:G.p.x+x,z:G.p.z+z,z0:t,dir:x>0?1.2:-1,an:0,st:'erre',tm:9,tx:G.p.x+x,tz:G.p.z+z,T:'curieux',sc:1},o))}await new Promise(r=>setTimeout(r,300));await sim(.3);lancer();await sim(.22)});await S();
await ev(async()=>{G.L.st.cote=6;await go(STORY.cote.mons.x,STORY.cote.mons.z+4,.45);monarque();for(let k=0;k<900&&G.mode!=='boss';k++){await sim(1/15);if(DLG.on)DLG.next()}await sim(.5);lancer();for(let k=0;k<400&&!(G.bo.fx.some(f=>f.k==='o'&&f.r>3));k++){G.bo.vie=6;await sim(1/30)}lancer();await sim(.15)});await S();
await b.close();
T=await H({vp:{width:412,height:880},touch:1});({ev,shot,b,p}=T);await p.evaluate(go);await init();
await ev(async()=>{document.body.classList.add('touch');G.L.mounts={cerf:1};await goRegion('marais');const t=WORLD.TALL[0];await go(t[0],t[1]+t[2]+1,.4)});await S();
await ev(()=>openMenu('missions'));await p.waitForTimeout(300);await p.screenshot({path:'/tmp/t4.jpg',type:'jpeg',quality:88});
await ev(async()=>{closeMenu();G.L.st.marais=6;await go(STORY.marais.mons.x,STORY.marais.mons.z+4,.4);monarque();for(let k=0;k<900&&G.mode!=='boss';k++){await sim(1/15);if(DLG.on)DLG.next()}await sim(1)});i=5;await S();
await b.close();console.log('erreurs',T.errs.length);
// ancienne sauvegarde
const old={v:1,p:[76,121],tod:.4,team:[{id:1,sp:'p6',lv:36,xp:0,hp:90,mv:['griffe']}],box:[{id:2,sp:'p25',lv:12,xp:0,hp:20,mv:['griffe']}],seen:{p6:1,p25:1},own:{p6:1,p25:1},grelots:5,baies:3,f:{intro:1,starter:'p4',o2:1,foret:1,lac:1,ruines:1,col:1,cerf:1},opt:{son:true},played:99};
T=await H({});await T.p.evaluate(o=>localStorage.setItem('brumevalPkm1',JSON.stringify(o)),old);await T.p.reload();await T.p.waitForTimeout(6000);console.log('ancienne',await T.ev(()=>{const s=peek();return JSON.stringify([!!s,s&&s.team[0],document.querySelector('#tbtn').textContent])}));console.log(await T.ev(async()=>{document.querySelector('#tbtn button').click();await new Promise(r=>setTimeout(r,800));return JSON.stringify([G.mode,G.team.map(c=>c.sp+c.lv+':'+c.mv),goal()[0],G.L.rp])}));await T.b.close()})();
