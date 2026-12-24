# ecran titre et cinematiques (V00.04), a lancer apres patch2.py
import re,json
D='/home/claude/bvl/'
def lit(f): return open(D+f,encoding='utf8').read()
t=lit('src/index.tpl.html')
i=t.index('#title{position:fixed');j=t.index('</style>',i);k=t.index('<section id="title">');l=t.index('</section>',k)+10
A=lit('src/assets.js');A=A[A.index('IT='):];ball=re.search(r'["\']?ball["\']?\s*:\s*["\'](data:[^"\']+)',A).group(1)
T="L'Éveil <br><span class=\"nb\">des Monarques</span>"
H=f"""<section id="title"><div id="tcol"><h1><span class="pk">Pokémon</span><span class="or">{T}</span></h1><p id="tag">Le ciel s'est fendu, et les gardiens des cinq régions ne reconnaissent plus personne. À toi de les apaiser.</p><div id="tbtn"><div id="load"><b></b></div><small id="lt">Les Pokémon se réveillent</small></div><div id="tpan" hidden></div><p id="err" hidden></p></div><footer>Jeu de fan non officiel, V00.04</footer></section><div id="noir"></div><div id="cine" hidden><div id="gen" hidden></div><div id="logo"><span class="pk">Pokémon</span><span class="or">{T}</span></div><p id="cap" role="status"></p><button id="skip">Passer</button></div>"""
t=t[:i]+lit('titre.css').replace('@BALL@',ball)+t[j:k]+H+t[l:]
open(D+'src/index.tpl.html','w',encoding='utf8').write(t)
t=lit('src/main.js')
i=t.index("const sv=peek(),b=$('#tbtn')");j=t.index("}catch(e){FAIL(e)}})()",i);t=t[:i]+"menuTitre(peek())"+t[j:]
for a,b in [("$('#title').hidden=true;$('#hud').hidden=false;","$('#title').hidden=true;$('#hud').hidden=false;AU.joue(null);LIGHTS.length=0;R.flash=0;"),
 ("}else{G.mode='cine';Object.assign(R.cam,{tx:76","}else if(!/shot/.test(location.hash)){jouerIntro().then(depart)}else{G.mode='cine';Object.assign(R.cam,{tx:76")]:
    assert t.count(a)==1,a; t=t.replace(a,b)
open(D+'src/main.js','w',encoding='utf8').write(t)
