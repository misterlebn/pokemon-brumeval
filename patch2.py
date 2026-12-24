import re
S='/home/claude/bvp/src/';P='/home/claude/bvl/src/'
def go(f,L):
    t=open(S+f,encoding='utf8').read()
    for x in L:
        a,b=x[0],x[1];n=t.count(a);w=x[2] if len(x)>2 else 1
        assert (n>0 if w==0 else n==w),(f,n,a[:90]);t=t.replace(a,b)
    open(P+f,'w',encoding='utf8').write(t)
go('game.js',[
("const a=ASSETS[k];let r=dir-R.cam.yaw","const a=ASSETS[k]||needS(k);if(!a)return 0;let r=dir-R.cam.yaw"),
("const y=o.y!==undefined?o.y:WORLD.h(x,z);","const y=o.y!==undefined?o.y:hy(x,z);"),
("const a=ASSETS[k],c=document.createElement('canvas');","const pm=/^p(\\d+)(s?)$/.exec(k);if(pm){const M=PM[pm[1]],a=ASSETS[k]||lazyS(k),m=Math.max(M[4],M[5],17)*1.08,X=M[2]+M[4]/2-m/2,Y=M[3]+M[5]/2-m/2;return PC[id]='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"${sz}\" height=\"${sz}\" viewBox=\"${X} ${Y} ${m} ${m}\"><image href=\"${a.src}\" width=\"${M[0]*4}\" height=\"${M[0]*4}\" style=\"image-rendering:pixelated\"/></svg>`)}const a=ASSETS[k],c=document.createElement('canvas');"),
("else if(CHO","else if(CHO",0) if False else ("function rest(){","function rest(){") if False else ("const STARTERS=","const STARTERS="),
("tgt=G.sneak?1.5:G.run?6.1:3.5;","tgt=G.mt?mtSp()[2]*(k.run||G.joy&&il>.93?1:.72):G.sneak?1.7:G.run?6.4:3.9;"),
("const can=G.mode==='world'&&G.lock<=0;","const can=(G.mode==='world'||G.mode==='boss'&&!(G.bo&&G.bo.rol>0))&&G.lock<=0;"),
("WORLD.move(p,dx/l*p.mv*dt,dz/l*p.mv*dt,.28);","WORLD.move(p,dx/l*p.mv*dt,dz/l*p.mv*dt,.28,mtMode());"),
("if(tall)for(let i=0;i<4;i++)part","if(tall&&!G.vol)for(let i=0;i<4;i++)part"),
("ty=WORLD.h(G.p.x,G.p.z)+.95;d=G.cd;p=G.cp;","ty=hy(G.p.x,G.p.z)+.95+(G.mt?G.va||0:0);if(G.mode==='boss'&&G.bo){tx=mix(G.p.x,G.bo.x,.38);tz=mix(G.p.z,G.bo.z,.38);ty=hy(tx,tz)+1.3}d=G.mode==='boss'?19.5+.35*Math.hypot(G.p.x-G.bo.x,G.p.z-G.bo.z)*(innerWidth<innerHeight?2:1):G.cd+(G.mt?2:0);p=G.mode==='boss'?.72:G.cp;"),
("if(d>9){f.x=p.x-Math.sin","if(d>9||G.mt){f.x=p.x-Math.sin"),
("SP[c0.sp].fly);const m=","SP[c0.sp].fly?true:undefined);const m="),
("if(rnd()<dt*2.2)spawnWild();","if(rnd()<dt*2.4)spawnWild();"),
("WORLD.h(near.x,near.z)+2.15","hy(near.x,near.z)+2.15"),
("const snow=NOEL&&G.opt.neige!==false?1:","const CLV=WORLD.id==='clairval',snow=WORLD.C.snow?1:!CLV?0:NOEL&&G.opt.neige!==false?1:"),
("if(WORLD.forestM(c.tx,c.tz)>.4)","if(CLV&&WORLD.forestM(c.tx,c.tz)>.4)"),
("if(Math.hypot(c.tx-78,c.tz-44)<34&&WORLD.fogWall)","if(CLV&&Math.hypot(c.tx-78,c.tz-44)<34&&WORLD.fogWall)"),
("if(Math.hypot(76-c.tx,117.5-c.tz)<24)","if(CLV&&Math.hypot(76-c.tx,117.5-c.tz)<24)"),
("if(NOEL&&Math.hypot(SAPIN","if(CLV&&NOEL&&Math.hypot(SAPIN"),
("if(G.f[k]){const s=WORLD['st_'+k];if(Math.hypot","if(CLV&&G.f[k]){const s=WORLD['st_'+k];if(Math.hypot"),
("if(G.f[k]){const s=WORLD['st_'+k];FR.pl.push","if(G.f[k]&&WORLD['st_'+k]){const s=WORLD['st_'+k];FR.pl.push"),
("function mkNoel(){if(!NOEL)return;","function mkNoel(){if(!NOEL)return;GUIR.length=0;"),
("FR.snow=mix(FR.snow||0,NOEL&&G.opt.neige!==false?.92:0,G.mode==='load'?0:.05);","FR.snow=mix(FR.snow||0,WORLD.C.snow?1:WORLD.id==='clairval'&&NOEL&&G.opt.neige!==false?.92:0,G.mode==='load'?0:.08);"),
("if(B&&B.hide(d))continue;spr(d.k,d)}","if(d.off||B&&B.hide(d))continue;spr(d.k,d)}"),
("drawEnt(G.run&&p.mv>4?'herorun':'hero',p.x,p.z,p.dir,p.an,{sq:br*(G.sneak?.9:1),s:1.04});","if(G.bo&&G.bo.inv>0&&(G.t*12|0)%2){}else heroDraw(p,br);"),
("const c0=G.team[0];if(c0){const f=G.fol,s=SP[c0.sp];drawEnt(c0.sp,","const c0=G.team[0];if(c0&&!G.mt&&!G.bo){const f=G.fol,s=SP[c0.sp];drawEnt(spk(c0),"),
("for(const w of G.wild){const s=SP[w.sp];drawEnt(w.sp,w.x,w.z,w.dir,w.an,{s:s.s*.94*w.sc,up:s.fly?s.fly+.1*Math.sin(G.t*2+w.x):0,sq:1+.012*Math.sin(G.t*3+w.x)});if(!s.fly)FR.bend.push([w.x,w.z,.8,.8])}","for(const w of G.wild)wDraw(w);composeL();"),
("if(G.f.intro&&!G.f.starter)for(const s of STARTERS){const d","if(WORLD.id==='clairval'&&G.f.intro&&!G.f.starter)for(const s of STARTERS){const d"),
("Math.hypot((wx-76)*.9,(wz-118.5)*1.15)<6.5)c=[222,196,148];","WORLD.plaza(wx,wz)<6.5)c=[222,196,148];"),
("if(h<0)c=V3.mix([92,166,178],[34,92,116],cl(-h/2.4,0,1));else{","const PL=WORLD.C.pal,OL=WORLD.C.old;if(h<0)c=PL.lava?V3.mix([255,150,50],[220,70,20],cl(-h/2.4,0,1)):V3.mix([92,166,178],[34,92,116],cl(-h/2.4,0,1));else{"),
("if(h>7)c=V3.mix(c,[226,234,240],sst(7,10,h));else if(h>4)","if(!OL){const b=PL.bio;c=V3.mix(c,[226,205,150],b[0]*sst(3.4,1.5,h)*.85);c=V3.mix(c,[88,76,78],b[1]*.8);c=V3.mix(c,[112,98,126],b[2]*.5);if(WORLD.C.snow)c=V3.mix(c,[232,240,248],.8)}if(OL&&h>7)c=V3.mix(c,[226,234,240],sst(7,10,h));else if(OL&&h>4)"),
("const L=[['Clairval',76,130]","const L=WORLD.id!=='clairval'?[...WORLD.C.camps.map(c=>[c[0],c[1],c[2]+9]),...Object.values(WORLD.C.tall.reduce((o,t)=>{(o[t[3]]=o[t[3]]||[]).push(t);return o},{})).map(A=>[BN[A[0][3]],A.reduce((s,t)=>s+t[0],0)/A.length,A.reduce((s,t)=>s+t[1],0)/A.length])]:[['Clairval',76,130]"),
("for(const[k,q]of[['foret',[33,54]]","legPos();for(const l of legIci()){const q=WORLD.lp[l[0]];q&&D(q,'#ffe27a',11)}if(G.ev)D(G.ev.z,G.ev.k==='faille'?'#a884ff':'#ff7ab8',12);if(WORLD.id==='clairval')for(const[k,q]of[['foret',[33,54]]"),
("Avec toi (${G.team.length} sur 4)","Avec toi (${G.team.length} sur 6)"),("G.team.length<4?'Prendre","G.team.length<6?'Prendre"),("if(G.team.length>=4)G.box","if(G.team.length>=6)G.box"),
("portrait(c.sp,144)","portrait(spk(c),144)"),("portrait(s.sp,288)","portrait(spk(s),288)"),('src="${portrait(c.sp)}" alt=""><div><b>${SP[c.sp].n}</b><small>Niv.','src="${portrait(spk(c))}" alt=""><div><b>${SP[c.sp].n}</b><small>Niv.'),
("<h2>${SP[s.sp].n}</h2>","<h2>${s.sh?'★ ':''}${SP[s.sp].n}</h2>"),("<b>${SP[c.sp].n}</b> ${typs(c.sp)}","<b>${c.sh?'★ ':''}${SP[c.sp].n}</b> ${typs(c.sp)}"),
("<p>${SP[s.sp].d}</p>","<p>${SP[s.sp].d||SP[s.sp].h}${s.al?' C\\'est un Baron.':''}</p>"),
("<p><kbd>C</kbd> marcher sans bruit</p>","<p><kbd>C</kbd> marcher sans bruit</p><p><kbd>F</kbd> ou clic : lancer une Ball</p><p><kbd>R</kbd> changer de Ball</p><p><kbd>B</kbd> lancer une baie</p><p><kbd>V</kbd> monture</p>"),
("Revenir à la fontaine","Revenir au village"),("G.p.x=76;G.p.z=121.6;G.fol.x=75;G.fol.z=122;G.wild.length=0;closeMenu()","G.mt=0;G.vol=0;poser(WORLD.C.start[0],WORLD.C.start[1]);G.wild.length=0;closeMenu()"),
("localStorage.removeItem(SK)","localStorage.removeItem(SK);localStorage.removeItem('brumevalPkm1')"),
("const SK='brumevalPkm1'","const SK='brumevalLeg1'"),
("if(z==='Col des Brumes'&&WORLD.fogWall","if(WORLD.id==='clairval'&&z==='Col des Brumes'&&WORLD.fogWall"),
("x:78,z:18});G.cerfV=0;","x:78,z:18});G.cerfV=0;if(w==='cap')G.L.leg[245]=1;"),
("if(w==='win'){f[n.g]=1;","if(w==='win'){floatTop('+'+give({a:1200,super:4}));{const k0=rnk();G.L.rp+=60;if(rnk()>k0)etoile(rnk())}f[n.g]=1;"),
])
t=open(P+'game.js',encoding='utf8').read()
go('battle.js',[
("drawEnt(a.c.sp,a.x+a.ox","drawEnt(spk(a.c),a.x+a.ox"),
("(a.boss?1.3:1);","(a.boss?1.35:1)*(a.c.al?1.45:1);"),
("c.lv<30)","c.lv<100)"),
("const x=Math.round(base*(act?1:.55));","const x=Math.round(base*(act?1:.8)*(foe.al?1.8:1));"),
("await gainXp(f);","onBeat(f);await gainXp(f);"),
("*(3+A.lv*.55)/16.5*ty","*(3.4+A.lv*.45)/16.5*ty"),
("b.fl=.22;shake(ty>1","if(mine&&ty>1)rs(D.sp,'p');b.fl=.22;shake(ty>1"),
("G.seen[nw]=G.own[nw]=1;","G.seen[nw]=G.own[nw]=1;rs(old,'e');onEvo(nw);"),
("if(G.team.length<4){G.team.push(n)","onCatch(n,false);if(G.team.length<6){G.team.push(n)"),
("t'attendra au village.","t'attendra au camp."),
("b.tr||!G.grelots?'disabled'","b.tr||b.mono||!bn(G.L.sel)?'disabled'"),("${b.tr?'impossible':ICO.grelot+G.grelots}","${b.tr||b.mono?'impossible':`<img class=\"it\" src=\"${IT[G.L.sel==='poke'?'ball':G.L.sel]}\" alt=\"\">`+bn(G.L.sel)}"),
("b.boss=!!o.boss;","b.boss=!!o.boss;b.mono=!!o.mono;b.dur=o.dur||1;b.fn=o.foes[0].sp;"),
("G.grelots--;","bs(G.L.sel,-1);BT.bk=G.L.sel;"),
("spr('ball',{x:q.x","spr(BA[BT.bk||'poke'],{x:q.x"),
("const w=cl(.20+(1-hp)*.62*(.55+SP[c.sp].r)+st-(boss?.10:0)-c.lv*.006,.17,1.05);","const w=BT.bk==='master'?6:cl((.22+(1-hp)*.62*(.55+SP[c.sp].r)+st-(boss?.08:0)-c.lv*.0022)*Math.sqrt(BM[BT.bk]||1),.17,1.3);"),
("'Suicune te défie !'","`${fn} te défie !`"),("`Un ${fn} sauvage apparaît !`","`${b.foes[0].al?'Le Baron':'Un'} ${fn}${b.foes[0].sh?' chromatique':b.foes[0].al?'':' sauvage'} ${b.foes[0].al?'te charge':'apparaît'} !`"),
("G.p.x=76;G.p.z=121.8;G.fol.x=74.8;G.fol.z=122.4;","poser(WORLD.C.start[0],WORLD.C.start[1]+(WORLD.id==='clairval'?0:1.8));"),
("Tu te réveilles près de la fontaine.","Tu te réveilles au camp."),
("${b.tr.n.split(',')[0]} reconnaît","${b.tr.n.split(',')[0]} reconnaît",0),
("G.wild=keep.filter(w=>","G.wild=keep.filter(w=>!w.cap&&"),
("${portrait(c.sp)}","${portrait(spk(c))}"),
("const y=WORLD.ground(","const y=WORLD.ground(") if False else ("a.y=WORLD.ground(a.x,a.z)","a.y=hy(a.x,a.z)"),
])
t=open(P+'battle.js',encoding='utf8').read()
t=t.replace("for(const[l,k]of SP[c.sp].m)if(l===c.lv&&!c.mv.includes(k)){","for(const[l,k]of SP[c.sp].m)if(l===c.lv&&!c.mv.includes(k)&&!act)appr(c,k);else if(l===c.lv&&!c.mv.includes(k)){")
assert 'ASSETS[a.c.sp].H' in t
t=t.replace('ASSETS[a.c.sp].H','needS(a.c.sp).H').replace("b.evo=[];","b.evo=[];for(const c of[...o.foes,...G.team])needS(spk(c));")
assert "if(!mine&&BT.boss)dmg*=.76;" in t
t=t.replace("if(!mine&&BT.boss)dmg*=.76;","if(!mine)dmg*=(BT.boss?.84:1)*(BT.dur||1);")
def rb(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
rb("G.wild=keep.filter(w=>","for(const w of keep)w.gone=0;G.wild=keep.filter(w=>")
rb("let act=null;while(!act){","let act=null;while(!act){if(!bn(G.L.sel))G.L.sel=['poke','super','hyper'].find(k=>bn(k))||G.L.sel;const nbB=['poke','super','hyper','master'].filter(k=>bn(k)).length;")
rb("""<button data-v="baie" ${G.baies""","""${!b.tr&&!b.mono&&nbB>1?`<button data-v="bal">Changer de Ball</button>`:''}<button data-v="baie" ${G.baies""")
rb("if(r==='acc')act={k:'acc'};","if(r==='bal'){tourBall();continue}if(r==='acc'&&bn(G.L.sel))act={k:'acc'};")
rb("s'est libéré !`,.95)","s'est libéré !`,.95);save()")
rb("while(c.xp>=xpNext(c.lv)&&c.lv<100)","if(c.lv>=100)c.xp=0;while(c.xp>=xpNext(c.lv)&&c.lv<100)")
open(P+'battle.js','w',encoding='utf8').write(t)
go('main.js',[
("lastT=ms;tick(dt)}","lastT=ms;try{tick(dt);nErr=Math.max(0,nErr-.05)}catch(e){errBoucle(e)}}"),
("if(!BT.on)stepWorld(dt);","if(!BT.on){stepWorld(dt);tickL(dt)}"),
("if(sv){load(sv);AU.on=G.opt.son;AU.set();G.mode='world';","if(sv){load(sv);AU.on=G.opt.son;AU.set();if(G.L.reg!=='clairval'){const P0=[G.p.x,G.p.z];goRegion(G.L.reg).then(()=>poser(...P0));return}mkNpc();mkMap();poser(G.p.x,G.p.z);for(const n of WORLD.nodes)n.d.off=nodK()[n.i]?1:0;G.mode='world';"),
("Marche avec Z Q S D ou les flèches. Espace pour parler.","Marche avec Z Q S D ou les flèches. Espace pour parler."),
])
go('audio.js',[("const q=(s>>4)%4,ch=CH[q],k=s%16;","const TR={marais:-3,cote:2,volcan:-5,gel:4,temple:-7}[WORLD.id]||0,q=(s>>4)%4,ch=CH[q].map(n=>n+TR),k=s%16;"),("const sc=nt?[69,72,76,79,81,84]:[74,76,78,81,83,86];","const sc=(nt?[69,72,76,79,81,84]:[74,76,78,81,83,86]).map(n=>n+TR);")])
go('index.tpl.html',[
("trois Champions et plus de soixante Pokémon cachés dans les hautes herbes. L'un d'eux t'attend.","cinq régions à explorer, des Monarques en furie et 493 Pokémon cachés dans les hautes herbes."),
("plus de soixante Pokémon.","493 Pokémon, avec captures en temps réel, recherches de Pokédex, Barons, missions et montures, dans l'esprit de Légendes Pokémon : Arceus."),
('<button id="ta">Agir</button></div>','<button id="ta">Agir</button><button id="tb">Ball</button><button id="tm">Monture</button><button id="ts">Changer</button><div id="rk" hidden><i></i></div><button id="balls" hidden></button><div id="feed"></div><div id="ret" hidden><i></i><span></span></div></div><div id="boss" hidden><b></b><div><i></i></div><span></span></div><div id="trav" hidden><small>En route vers</small><b></b><div><i></i></div></div>'),
('<button data-t="carte">Carte</button>','<button data-t="missions">Missions</button><button data-t="atelier">Atelier</button><button data-t="carte">Carte</button>'),
("#bmenuo{position:absolute;","""#feed{position:absolute;right:16px;top:244px;display:flex;flex-direction:column;align-items:flex-end;gap:6px;max-width:min(330px,60vw)}#feed div{background:var(--pan);border-radius:8px;padding:6px 13px;font-weight:700;font-size:15px;animation:fd .25s ease;text-align:right}#feed .big{background:var(--saf);color:var(--ink)}@keyframes fd{from{opacity:0;transform:translateX(24px)}}
#balls{position:absolute;right:20px;bottom:18px;pointer-events:auto;background:var(--pan);display:flex;align-items:center;gap:8px;padding:6px 16px 6px 8px}#balls img{width:44px;height:44px;image-rendering:pixelated}#balls b{font-size:24px}#balls small{font-weight:700}#rk{position:absolute;left:18px;top:calc(var(--gy,76px) + 6px);width:150px;height:5px;border-radius:3px;background:#0008;overflow:hidden}#rk i{display:block;height:100%;background:var(--saf)}
#ret{position:absolute;left:0;top:0;--k:var(--saf)}#ret.vert{--k:#9be86a}#ret.rouge{--k:#ff6a55}#ret i{position:absolute;width:58px;height:58px;margin:-29px;border-radius:50%;border:4px solid var(--k);box-shadow:0 0 0 2px #10241f99,inset 0 0 0 2px #10241f66}#ret span{position:absolute;top:34px;transform:translateX(-50%);white-space:nowrap;font-weight:800;font-size:15px;background:var(--pan);border-radius:6px;padding:2px 10px;color:var(--k)}
#hud.bo #goal,#hud.bo #rk,#hud.bo #inv,#hud.bo #mw,#hud.bo #bmenuo,#hud.bo #ban,#hud.bo #ts,#hud.bo #tm,#hud.bo #balls{display:none}#hud #inv{top:calc(var(--gy,76px) + 17px)}#boss{position:fixed;left:50%;top:20px;transform:translateX(-50%);width:min(560px,86vw);text-align:center;z-index:6;pointer-events:none;text-shadow:0 1px 6px #000}#boss b{font-size:21px}#boss div,#trav div{height:14px;background:#0009;border-radius:7px;overflow:hidden;margin:6px 0}#boss i,#trav i{display:block;height:100%;background:var(--saf);transition:width .2s}#boss span{font-size:26px;color:#ff7a6a;letter-spacing:3px}
#trav{position:fixed;inset:0;z-index:18;background:#0c1b18;display:grid;place-content:center;text-align:center;gap:6px}#trav b{font:600 clamp(44px,8vw,92px)/1 "Grenze Gotisch",Georgia,serif}#trav div{width:min(420px,70vw);margin:16px auto}
.ms{background:#10241f;border-radius:9px;padding:12px 16px;margin-bottom:9px}.ms b{font-size:18px}.ms small{display:block;margin-top:3px}.ms.ok{box-shadow:inset 0 0 0 2px var(--saf)}.ms .row{margin-top:8px}.ms.cr{display:flex;gap:10px;align-items:center}.ms.cr div{flex:1}.mat{background:#10241f;border-radius:7px;padding:8px 14px;font-weight:700}.ds{display:flex;gap:18px;align-items:center}.ds img{width:132px;height:132px;flex:none}.tk i{font-style:normal;font-weight:800;display:inline-block;min-width:24px;text-align:center;background:#0006;border-radius:5px;margin-left:6px;opacity:.6}.tk i.on{background:var(--saf);color:var(--ink);opacity:1}#mbody .ms button{background:#1c3a33}#mbody .ms button:hover{background:var(--saf)}.voy{margin-bottom:22px}
#tb,#tm,#ts{display:none}.touch #tb,.touch #tm,.touch #ts{display:block;position:absolute;pointer-events:auto;border-radius:50%;background:#10241fcc;padding:0}.touch #tb{right:22px;bottom:200px;width:92px;height:92px;font-size:19px}.touch #tm{right:124px;bottom:92px;width:70px;height:70px;font-size:13px}.touch #ts{right:124px;bottom:206px;width:62px;height:62px;font-size:12px}.touch #balls{bottom:300px;padding:3px 10px 3px 4px}.touch #balls small{display:none}.touch #balls img{width:32px;height:32px}
#bmenuo{position:absolute;"""),
("width:166px}.chip img","width:158px}.chip img"),("top:92px;display:flex;gap:14px","top:94px;display:flex;gap:14px"),
(".dx{background:#10241f;",".dx{text-align:center;display:block;background:#10241f;"),
("minmax(210px,1fr));gap:10px}.dx","minmax(132px,1fr));gap:10px}.dx"),(".dx img{width:112px;height:112px",".dx img{width:92px;height:92px"),
])

# nom definitif (24/12/2026) : Pokemon : L'Eveil des Monarques. Les cles de sauvegarde gardent l'ancien nom.
f='/home/claude/bvl/src/index.tpl.html';t=open(f,encoding='utf8').read()
N="Pokémon : L'Éveil des Monarques"
for a,b in [("<title>Pokémon Brumeval</title>",f"<title>{N}</title>"),
 ('content="Pokémon Brumeval,',f'content="{N},'),
 ('</span>Brumeval</h1>','</span>L\'Éveil <span class="nb">des Monarques</span></h1>'),
 ('<h2>Brumeval</h2>',"<h2>L'Éveil des Monarques</h2>"),
 ('clamp(84px,15vw,190px)/.8','clamp(50px,9.4vw,124px)/.86'),
 ('margin:0 0 .12em .06em','margin:0 0 .42em .06em'),
 ('#title .pk{','#title .nb{white-space:nowrap}#title .pk{')]:
    assert a in t,a; t=t.replace(a,b)
open(f,'w',encoding='utf8').write(t)
