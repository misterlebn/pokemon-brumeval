// aides partagees : jouer les epreuves (filature, poursuite, suite, course, escorte)
module.exports=()=>{
window.vers=(x,z)=>{const p=G.p,dx=x-p.x,dz=z-p.z,d=Math.hypot(dx,dz)||1,c=Math.cos(R.cam.yaw),s=Math.sin(R.cam.yaw);return{x:(dx*c-dz*s)/d,y:(dx*s+dz*c)/d}};
window.tours=async(f,max=200)=>{render=RL;let t=0;while(t<max&&!f()){tick(1/30);await fl(6);botStep();t+=1/30}render=RR;return t<max};
window.fait=async()=>{const e=G.ep;if(!e)return'pas lancee';const p=G.p;let bl=0,px=0,pz=0;const r=await tours(()=>{if(!G.ep)return 1;if(G.mode!=='world')return 0;const E=G.ep;
 if(E.k==='suivre'){const d=Math.hypot(p.x-E.x,p.z-E.z);G.acc=E.st!=='va'?1:0;const q=avSur(E.P,Math.max(0,E.d-7));G.joy=E.st==='va'&&Math.hypot(q.x-p.x,q.z-p.z)>.6?vers(q.x,q.z):null}
 else if(E.k==='poursuite'){G.keys.run=1;const d=Math.hypot(p.x-E.x,p.z-E.z);G.joy=vers(E.x,E.z)}
 else if(E.k==='suite'){if(E.st==='joue'&&!E.ot){const q=E.o.p[E.S[E.j]];poser(q[0]+.8,q[1]+.9);G.lock=0;findNear();if(near)interact()}}
 else if(E.k==='temps'){const q=E.but();if(q){G.keys.run=1;let P=BOT.rt||(BOT.rt=route([p.x,p.z],q));while(P.length&&Math.hypot(P[0][0]-p.x,P[0][1]-p.z)<1)P.shift();const c=P[0]||q;G.joy=vers(c[0],c[1]);if(Math.hypot(q[0]-p.x,q[1]-p.z)<1.7){G.lock=0;findNear();if(near){interact();BOT.rt=null}}}}
 else if(E.k==='escorte'){const q=E.but();let P=BOT.rt||(BOT.rt=route([p.x,p.z],q));while(P.length&&Math.hypot(P[0][0]-p.x,P[0][1]-p.z)<1)P.shift();const c=P[0]||q;const mx=Math.max(...E.A.map(a=>Math.hypot(a.x-p.x,a.z-p.z)));G.joy=mx>8?null:vers(c[0],c[1])}
 return 0},260);G.joy=null;G.keys.run=0;G.acc=0;BOT.rt=null;return r?(BOT.ok===undefined?'?':BOT.ok):'LONG '+JSON.stringify([p.x,p.z,e.k,e.t])};
/* chemin le plus court sur une grille praticable */
window.route=(a,b)=>{const N=160,K=(x,z)=>z*N+x,D=new Map(),Q=[[Math.round(a[0]),Math.round(a[1])]],B=[Math.round(b[0]),Math.round(b[1])];D.set(K(...Q[0]),null);let i=0,F=null;while(i<Q.length){const[x,z]=Q[i++];if(Math.hypot(x-B[0],z-B[1])<1.5){F=[x,z];break}for(const[u,v]of[[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const X=x+u,Z=z+v;if(X<2||Z<2||X>157||Z>157||D.has(K(X,Z))||WORLD.blocked(X,Z,.34)||WORLD.blocked(x+u/2,z+v/2,.34))continue;D.set(K(X,Z),[x,z]);Q.push([X,Z])}}const o=[];while(F){o.unshift(F);F=D.get(K(...F))}o.push(b);return o};
const fe=finEp;finEp=function(o,t){BOT.ok=o;if(!o)BOT.why=t;fe(o,t)}};
