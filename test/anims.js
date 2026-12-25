// planche des animations d'attaque. node test/anims.js cle,cle[:phys] sortie
(async()=>{const T=await require('./h.js')({vp:{width:640,height:360}});const{ev,b,p}=T;const K=(process.argv[2]||'').split(',').filter(Boolean),out=process.argv[3]||'an';const TT=(process.argv[4]||'.18,.36,.54,.75').split(',').map(Number);
await ev(async()=>{localStorage.clear();document.querySelector('#bn').click();await sim(5);G.opt.auto=true;G.tod=.42;Object.assign(G.f,{intro:1,starter:'p4',o2:1});G.team=[mkC('p6',60)];G.wild.length=0;for(const n of G.pas)n.x=2;poser(70,100);battle({foes:[mkC('p143',60,{hpx:50})],x:73,z:98});await sim(5);for(let i=0;i<60&&!(FXA.px.t&&FXA.lz.t);i++)await new Promise(r=>setTimeout(r,100));await sim(1);document.querySelector('#hud').style.display='none';document.querySelector('#bat').style.opacity=0});
const L=[];for(const kk of K){const[k,ph]=kk.split(':');const n=await ev(([k,ph])=>{FXL.length=0;PT.length=0;const m=MV[k],a=BT.A,b=BT.E;if(!m)return'?';shotB('moi',4.5);window.t0=G.t;window._fi=0;a.ox=a.oz=0;if(m.p||m.e==='croc'){const phys=!m.t||contact(m,k)&&m.c<=2;if(phys){a.ox=(b.x-a.x)*.7;a.oz=(b.z-a.z)*.7}fxHit(m.t||null,a,b,m,k,phys).then(()=>{_fi=G.t-t0;a.ox=a.oz=0})}else{fxStatut(a,b,m,k);_fi=.01}return m.n},[k,ph]);let t=0;const S=[];for(const q of TT){const f=await ev(async d=>{await sim(d);return[+_fi.toFixed(2),FXL.length]},q-t);t=q;await ev(()=>{render=RR;tick(1/60)});const f_=`/tmp/an_${L.length}_${S.length}.jpg`;await p.screenshot({path:f_,type:'jpeg',quality:85});S.push(f_)}const fin=await ev(async()=>{await sim(2);return[+_fi.toFixed(2),FXL.length,LIGHTS.length]});L.push([k,n,S,fin]);console.log(k,n,JSON.stringify(fin))}
require('fs').writeFileSync('/tmp/an.json',JSON.stringify(L));console.log('erreurs',T.errs.length,T.errs.slice(0,3));await b.close();
require('child_process').execSync(`python3 -c "
import json
from PIL import Image,ImageDraw
L=json.load(open('/tmp/an.json'));w,h=400,225;n=len(L[0][2]);W=Image.new('RGB',(w*n,h*len(L)));d=ImageDraw.Draw(W)
for i,(k,m,S,f) in enumerate(L):
  for j,s in enumerate(S):W.paste(Image.open(s).resize((w,h)),(j*w,i*h))
  d.rectangle((0,i*h,190,i*h+13),fill=(0,0,0));d.text((3,i*h+1),k+' '+m,fill=(255,255,0))
W.save('/tmp/${out}.jpg',quality=86)"`)})()
