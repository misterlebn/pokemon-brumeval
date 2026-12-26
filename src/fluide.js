/* ================= fluidite : la finesse de l'image suit la carte graphique ================= */
const NIV=[{px:.42,aa:1,om:1024,gd:.35,fl:9},{px:.75,aa:1,om:1024,gd:.5,fl:12},{px:1.05,aa:1,om:1024,gd:.7,fl:14},{px:1.45,aa:1,om:1536,gd:.85,fl:16},{px:2,aa:1,om:1536,gd:1,fl:18},{px:2.8,aa:1,om:2048,gd:1,fl:22},{px:3.8,aa:2,om:2048,gd:1,fl:26},{px:9,aa:4,om:2048,gd:1,fl:26}];
const FLU={n:-1,I:0,N:0,g:0,gn:0,mal:0,bon:0,plaf:[],q:[],k:0,lent:0,ext:null,men:0};
function niveau(n){n=cl(n,0,NIV.length-1);const L=NIV[n];FLU.n=n;FLU.mal=FLU.bon=0;R.scale=1;R.px=L.px;R.msaa=L.aa;R.refl=true;R.refl2=n<5;R.gd=L.gd;R.dofN=L.fl;if(SH.n!==L.om){R.shadow=L.om;mkShadow()}resize(true)}
const coutN=L=>Math.min(L.px,innerWidth*innerHeight*Math.min(devicePixelRatio||1,1.5)**2/1e6)*(L.aa>2?1.7:L.aa>1?1.4:1)*(L.om>1500?1.05:1);
function nivDepart(){try{const v=localStorage.getItem('monarques1_niv');if(v!==null&&v>=0&&v<NIV.length)return+v}catch(e){}const x=gl.getExtension('WEBGL_debug_renderer_info'),c=x?String(gl.getParameter(x.UNMASKED_RENDERER_WEBGL)):'';return/RTX|Radeon (RX|Pro)|Apple M|Arc/i.test(c)?5:/Mali|Adreno|PowerVR|SwiftShader|Basic Render/i.test(c)?1:3}
/* 3 : automatique ; 0, 1, 2 : choix du joueur */
function choixQ(){return G.opt.qm?G.opt.q:3}
function metsQ(v){G.opt.qm=v<3?1:0;if(v<3)G.opt.q=v;quality()}
quality=function(){if(/shot/.test(location.hash))return;if(G.opt.qm)niveau([1,4,7][G.opt.q]);else if(FLU.n<0||FLU.main)niveau(nivDepart());FLU.main=G.opt.qm};
G.autoQ=0;
function mesureFlu(rd){if(rd>.25||document.visibilityState!=='visible'){/* moins de 4 images par seconde, plusieurs fois de suite : la machine est debordee, ou la page est cachee */
  const g=FLU.gn?FLU.g/FLU.gn:0;if(rd>.25&&++FLU.lent>3){if(!G.opt.qm&&FLU.n>0&&document.visibilityState==='visible'&&(g?g>25:document.hasFocus()))niveau(FLU.n-1);FLU.lent=0}FLU.I=FLU.N=0;return}FLU.lent=0;
 FLU.I+=rd;FLU.N++;if(FLU.I<.5)return;const i=FLU.I/FLU.N*1000,g=FLU.gn?FLU.g/FLU.gn:0,n=FLU.n,t=performance.now()/1000;FLU.I=FLU.N=FLU.g=FLU.gn=0;FLU.der=[i,g];
 if(G.opt.qm||n<0)return;
 if(i>(n>3?19.5:27)&&(!g||g>13)){FLU.bon=0;if(++FLU.mal>1){if(n>0){FLU.plaf[n]=t+120;niveau(n-(i>34&&n>3?2:1));try{localStorage.setItem('monarques1_niv',FLU.n)}catch(e){}}FLU.mal=0}}
 else{FLU.mal=0;const h=NIV[n+1];if(h&&i<17.9&&(!g||g*coutN(h)/coutN(NIV[n])<14)&&!(FLU.plaf[n+1]>t)){if(++FLU.bon>9){niveau(n+1);try{localStorage.setItem('monarques1_niv',FLU.n)}catch(e){}}}else FLU.bon=0}}
/* temps reel de la carte graphique, une image sur quatre */
const renderF=render;render=function(dt){if(FLU.n<0)return renderF(dt);if(G.mode==='menu'&&FLU.men++%4)return;
 const E=FLU.ext===null?FLU.ext=gl.getExtension('EXT_disjoint_timer_query_webgl2')||0:FLU.ext;let q=null;
 if(E){while(FLU.q.length&&gl.getQueryParameter(FLU.q[0],gl.QUERY_RESULT_AVAILABLE)){const a=FLU.q.shift();if(!gl.getParameter(E.GPU_DISJOINT_EXT)){FLU.g+=gl.getQueryParameter(a,gl.QUERY_RESULT)/1e6;FLU.gn++}gl.deleteQuery(a)}if(FLU.k++%4===0&&FLU.q.length<4&&!(OP.on)){q=gl.createQuery();gl.beginQuery(E.TIME_ELAPSED_EXT,q)}}
 try{renderF(dt)}finally{if(q){gl.endQuery(E.TIME_ELAPSED_EXT);FLU.q.push(q)}}};
const tickF=tick;tick=function(dt){tickF(dt);if(FLU.n<0&&G.mode==='title')quality();if(FLU.n>=0&&!OP.on)mesureFlu(G.rd||dt)};
/* menu ouvert : le monde est en pause, il ne doit rien ajouter a l'ecran */
const partF=part;part=function(o){if(G.mode!=='menu')partF(o)};
