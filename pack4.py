# graphismes ajoutes en V00.07 (dossier Pokemon de Nolan, copies dans ch3/) -> src/sprites3.js
import json,os,io,base64,numpy as np,cv2
from PIL import Image
os.chdir('/home/claude/bvl');src=open('pack.py').read();A={}
def enc(im,**k): b=io.BytesIO();im.save(b,'WEBP',method=6,**k);return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
i=src.index('def sheet(');j=src.index("G='/home/claude/everything");exec(src[i:j])
C=lambda n:Image.open('ch3/'+n+'.png').convert('RGBA')
def rogne(im):  # planches 80 px -> 64 px, pour garder la meme taille de personnage
    S=im.width//4
    if S==64:return im
    q=Image.new('RGBA',(256,256));k=(S-64)//2
    for r in range(4):
        for c in range(4):
            t=im.crop((c*S,r*S,c*S+S,r*S+S));b=t.getbbox()
            if not b:continue
            t=t.crop((k,0,S-k,b[3]));h=min(t.height,64);t=t.crop((0,t.height-h,64,t.height));q.paste(t,(c*64,r*64+62-h if h<=62 else r*64))
    return q
T=dict(o_bleu='trchar010',o_vert='trchar011',o_jaune='trchar012',o_blanc='traveller_hoenn',o_or='traveller_johto',o_neige='traveller_kalos',o_leaf='trainer_POKEMONTRAINER_Leaf',o_rival='trchar004',o_kimono='BW_kimono',o_karate='BWBlackbelt')
V=dict(v_garcon='BWBoy',v_fillette='BWGirl',v_homme='BWMan1',v_dame='BWLady',v_monsieur='BWGentleman',v_mamie='BWOldWoman',v_burt='BWBurt',v_guitare='BWGuitarist_male',v_danse='BWDancer',v_ombrelle='BWParasolLady',v_ecoliere='BWSchoolKid_female',v_ecolier='BWSchoolKid_male',morgane='BW_Sabrina')
N=dict(h_f='traveller_alola',h_m='traveller_sinnoh',jeannine='jeannine',inezia='inezia',bardane='bardane',sandra='BW_Clair',carolina='carolina',goyah='goyah',firmin='BWJanitor',e_combat='BWBattleGirl',e_insecte='BWBugCatcher_male',e_riche='BWRichboy',e_montagne='BWHiker',e_feu='BWPyro',e_sac='BWBackpacker_male',o_guilde='traveller_unova',noe='noe')
for k,f in {**T,**V,**N}.items():sheet(k,rogne(C(f)),'h')
# objets de jardin
def un(im,S=64,cols=4):
    q=Image.new('RGBA',(S*4,S));im=im.crop(im.getbbox())
    for c in range(4):q.paste(im,(c*S+(S-im.width)//2,S-2-im.height))
    return q
def bloc(im,haut):  # ne garder que la partie du haut (ou du bas) quand un vide separe deux dessins
    im=im.crop(im.getbbox());a=np.array(im)[...,3].max(1)>0;v=np.where(~a)[0]
    return im if not len(v) else im.crop((0,0,im.width,v[0])) if haut else im.crop((0,v[-1]+1,im.width,im.height))
o=C('BWObjects')
sheet('d_trophee',un(bloc(o.crop((128,100,192,192)),0),96),'h',rows=1,wpp=.030,em=22)
f=C('flowers')
for r,k in enumerate(('rose','rouge','bleu','jaune')):sheet('d_fl_'+k,un(f.crop((0,r*32,32,r*32+32)),32),'h',rows=1,wpp=.030,em=18)
p=C('piano');sheet('d_piano',un(p.crop((0,0,96,96)),96),'h',rows=1,wpp=.026,em=20)
sheet('d_citrouille',un(bloc(C('pumpkin').crop((0,0,128,64)),1),64),'h',rows=1,wpp=.026,em=20)
sheet('d_gateau',un(C('cake').crop((0,0,64,64)),64),'h',rows=1,wpp=.022,em=30)
ico=lambda n:'data:image/png;base64,'+base64.b64encode(open(f'ch3/{n}.png','rb').read()).decode()
I=dict(restes='LEFTOVERS',orbe='LIFEORB',vgriffe='QUICKCLAW',grelotc='SHELLBELL',ceinture='FOCUSSASH',bandeau='MUSCLEBAND',casque='ROCKYHELMET',evoluroc='EVIOLITE',piece='AMULETCOIN',oeuf='LUCKYEGG',lum='LUMBERRY',b_feu='CHARCOAL',b_eau='MYSTICWATER',b_plante='MIRACLESEED',b_elec='MAGNET',b_glace='NEVERMELTICE',b_psy='TWISTEDSPOON',b_combat='BLACKBELT',b_dragon='DRAGONFANG',b_sol='SOFTSAND',b_spectre='SPELLTAG')
js='Object.assign(ASSETS,'+json.dumps(A,separators=(',',':')).replace('},"','},\n"')+');\nconst ICOBJ='+json.dumps({k:ico(v) for k,v in I.items()})+';\n'
open('brut/sprites3.js','w').write(js);print(len(js)/1e3,'ko',{k:(A[k]['ext'],A[k]['H']) for k in A})
import subprocess;subprocess.run(['python3','teinte.py'],check=True)
